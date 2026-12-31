"""Graph nodes for the bugfix loop.

Every node has the signature ``(state) -> dict`` and returns only the state
delta it produced.  Nodes never raise for expected failures; they record the
error in ``log`` so the graph can route on state instead of exceptions.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from .adapters import get_test_adapter
from .llm import LLM
from .probe import debug_context
from .state import BugFixState
from .tools import (
    DEFAULT_TIMEOUT,
    archive_artifact,
    check_rel_path,
    extract_keywords,
    grep_repo,
    parse_patch,
    patch_real_path,
    patch_target_paths,
    patch_unavailable_reason,
    read_text,
    repo_sandbox,
    run_cmd,
    safe_repo_path,
)

DEFAULT_MAX_ATTEMPTS = 3

#: Bounds for the source evidence carried from locate to fix.
MAX_EVIDENCE_FILES = 5
MAX_EVIDENCE_CHARS = 12_000
SNIPPET_CHARS = 4_000

#: Suffixes that count as source evidence. Historical patches, task JSON and
#: reports must not become "context": they carry earlier inventions forward.
SOURCE_SUFFIXES = frozenset(
    {
        ".py", ".pyi", ".ts", ".tsx", ".js", ".jsx", ".mjs", ".cjs",
        ".gd", ".cs", ".go", ".rs", ".java", ".kt", ".kts",
        ".c", ".h", ".cc", ".cpp", ".hpp", ".lua", ".sh", ".ps1",
        ".rb", ".php", ".swift", ".m", ".mm", ".vue", ".svelte", ".dart",
    }
)

#: Path components that never provide source evidence.
NON_SOURCE_PARTS = frozenset(
    {".bugfix-loop", ".git", "node_modules", "__pycache__", ".venv"}
)


def _is_source_path(rel: str) -> bool:
    """True for code files outside state / VCS / dependency directories."""
    path = Path(rel)
    if any(part.lower() in NON_SOURCE_PARTS for part in path.parts[:-1]):
        return False
    return path.suffix.lower() in SOURCE_SUFFIXES


# --------------------------------------------------------------------------- #
# helpers
# --------------------------------------------------------------------------- #

def _parse_json(text: str) -> dict:
    """Best-effort JSON extraction from an LLM response."""
    text = text.strip()
    fenced = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", text, re.S)
    if fenced:
        text = fenced.group(1)
    else:
        brace = re.search(r"\{.*\}", text, re.S)
        if brace:
            text = brace.group(0)
    try:
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    except json.JSONDecodeError:
        return {}


def _parse_fence(text: str, lang: str) -> str:
    """Extract a fenced block, keeping exactly one trailing newline.

    Unified diffs must end with a newline: ``patch`` (notably Apple patch 2.0)
    rejects a hunk whose last context line has no terminator.  ``.strip()` used
    to drop it, which only surfaced when the mock patch was applied for real.
    """
    match = re.search(rf"```(?:{lang})?\s*\n(.*?)```", text, re.S)
    if not match:
        return ""
    body = match.group(1).strip()
    return f"{body}\n" if body else ""


def _write_artifact(state: BugFixState, name: str, content: str) -> str | None:
    out_dir = state.get("artifacts_dir")
    if not out_dir:
        return None
    path = Path(out_dir) / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return str(path)


# --------------------------------------------------------------------------- #
# nodes
# --------------------------------------------------------------------------- #

def entry(state: BugFixState) -> dict:
    mode = state.get("mode") or "fix"
    return {"mode": mode, "log": [f"entry: mode={mode}"]}


def route_entry(state: BugFixState) -> str:
    return state.get("mode") or "fix"


def intake(state: BugFixState) -> dict:
    problems = []
    if not state.get("bug"):
        problems.append("missing 'bug' description")
    if not state.get("repo"):
        problems.append("missing 'repo' path")
    if problems:
        return {"status": "failed", "log": [f"intake: {'; '.join(problems)}"]}
    repo = str(Path(state["repo"]).expanduser())
    return {
        "repo": repo,
        "attempts": state.get("attempts", 0),
        "max_attempts": state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS,
        "status": "running",
        "log": [f"intake: task={state.get('task_id', '?')} repo={repo}"],
    }


def classify(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[classify] You triage game-client bug reports. "
        "Reply with JSON: {\"category\": one of [engine-crash, logic, asset, perf, build], "
        "\"severity\": one of [low, medium, high], \"suspects\": [files], \"summary\": str}"
    )
    user = f"Bug: {state.get('bug')}\nLogs:\n{state.get('logs', '')[:4000]}"
    data = _parse_json(llm.complete(system, user, json_mode=True))
    return {
        "category": data.get("category", "logic"),
        "severity": data.get("severity", "medium"),
        "suspects": list(data.get("suspects", [])),
        "hypothesis": data.get("summary", ""),
        "log": [f"classify: {data.get('category', 'logic')}/{data.get('severity', 'medium')}"],
    }


#: Suffixes of executable/verification scripts protected from self-modification.
_TEST_SCRIPT_SUFFIXES = frozenset(
    {".sh", ".bat", ".cmd", ".ps1", ".py", ".js", ".ts", ".mjs", ".cjs", ".gd", ".cs"}
)


def _test_command_targets(test_cmd: str, repo: str) -> set[str]:
    """Repo-relative files referenced by ``test_cmd`` (#31, item 2).

    A patch must never modify the command that verifies it: such a "fix"
    can turn any suite green without fixing the product.
    """
    import shlex

    try:
        # posix=False preserves Windows backslashes instead of treating them
        # as shell escapes (rev42 M1).
        tokens = shlex.split(test_cmd or "", posix=False)
    except ValueError:
        tokens = (test_cmd or "").split()
    targets: set[str] = set()
    for token in tokens:
        cleaned = token.strip("\"'")
        if not cleaned or cleaned.startswith("-"):
            continue
        normalized = cleaned.replace("\\", "/")
        if "/" not in normalized and not Path(normalized).suffix:
            continue
        if Path(normalized).suffix.lower() not in _TEST_SCRIPT_SUFFIXES:
            continue
        try:
            resolved = safe_repo_path(repo, normalized)
        except ValueError:
            continue
        try:
            rel = resolved.relative_to(Path(repo).expanduser().resolve()).as_posix()
        except ValueError:
            continue
        targets.add(rel)
    return targets


def _window_around(text: str, line: int, limit: int) -> str:
    """Slice ``text`` around ``line`` (1-based), keeping at most ``limit`` chars.

    Short files are returned whole; for long ones the window grows line by
    line around the target so the hit line (and its context) is preserved
    instead of the file head.
    """
    if len(text) <= limit:
        return text
    lines = text.splitlines(keepends=True)
    if not lines:
        return ""
    index = min(max(line - 1, 0), len(lines) - 1)
    begin = end = index
    size = len(lines[index])
    while True:
        grown = False
        if end + 1 < len(lines) and size + len(lines[end + 1]) <= limit:
            end += 1
            size += len(lines[end])
            grown = True
        if begin > 0 and size + len(lines[begin - 1]) <= limit:
            begin -= 1
            size += len(lines[begin])
            grown = True
        if not grown:
            break
    return "".join(lines[begin : end + 1])[:limit]


def locate(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    repo = state.get("repo", ".")
    keywords = extract_keywords(state.get("bug", "") + " " + state.get("logs", ""))
    hits: list[dict] = []
    for kw in keywords:
        hits.extend(grep_repo(repo, kw, limit=10))
        if len(hits) >= 30:
            break
    evidence_lines = [
        f"{h['file']}:{h['line']}: {h['text']}"
        for h in hits
        if _is_source_path(h["file"])
    ][:30] or [f"{h['file']}:{h['line']}: {h['text']}" for h in hits[:30]]
    # Evidence is kept in state (not only in this prompt) so the fix node can
    # read real source instead of inventing paths and hunk context (#29).
    evidence: list[dict] = []
    files = list(dict.fromkeys(h["file"] for h in hits))
    # Source files first: a thread's old patch or task JSON is not context, it
    # is the previous round's guess (rev25 root cause). Fall back to any file
    # only when the repo has no source hit at all.
    source_files = [rel for rel in files if _is_source_path(rel)]
    for raw_rel in source_files or files:
        if len(evidence) >= MAX_EVIDENCE_FILES:
            break
        rel = Path(raw_rel).as_posix()  # one separator style for the LLM
        try:
            path = safe_repo_path(repo, rel)
        except ValueError:
            continue
        hits_for_file = [h["line"] for h in hits if Path(h["file"]).as_posix() == rel]
        evidence.append(
            {
                "file": rel,
                "lines": hits_for_file[:5],
                "snippet": _window_around(
                    read_text(path, 256_000),
                    hits_for_file[0] if hits_for_file else 1,
                    SNIPPET_CHARS,
                ),
            }
        )
    blocks: list[str] = []
    used = 0
    for item in evidence:
        block = (
            f"--- {item['file']} (hits: {item['lines']}) ---\n{item['snippet']}"
        )
        remaining = MAX_EVIDENCE_CHARS - used
        if remaining <= 0:
            break
        block = block[:remaining]
        blocks.append(block)
        used += len(block)
    system = (
        "[locate] You localise bugs in a repository. "
        "Reply with JSON: {\"hypothesis\": str, \"suspects\": [relative file paths], \"evidence\": [str]}"
    )
    user = (
        f"Bug: {state.get('bug')}\nLogs: {state.get('logs', '')[:2000]}\n"
        f"Grep hits:\n" + "\n".join(evidence_lines[:30]) +
        "\n\nFile snippets:\n" + "\n\n".join(blocks)
    )
    artifacts_dir = state.get("artifacts_dir") or ""
    debug_text = debug_context(artifacts_dir) if artifacts_dir else ""
    if debug_text:
        user += f"\n\nDebug probe dumps:\n{debug_text}"
    data = _parse_json(llm.complete(system, user, json_mode=True))
    suspects = [s for s in data.get("suspects", []) if isinstance(s, str)]
    return {
        "hypothesis": data.get("hypothesis", ""),
        "suspects": suspects or state.get("suspects", []),
        "locate_evidence": evidence,
        "log": [
            f"locate: {len(hits)} grep hits"
            + (", debug dumps attached" if debug_text else "")
            + f", evidence={len(evidence)} file(s)"
            + f", suspects={suspects[:3]}"
        ],
    }


_FENCE_BLOCK_RE = re.compile(r"```(?:json)?\s*(.*?)```", re.S | re.I)


def _extract_experiment(text: str, repo: str = ".") -> dict | None:
    """Parse an optional structured A/B/C discriminating experiment from repro.

    Accepts a fenced JSON block anywhere in the reply (prose and repro code
    may surround it) or a whole-text JSON object.  A discriminating experiment
    needs baseline + treatment commands and a non-empty expected outcome.
    """
    raw = str(text or "")
    candidates = [match.group(1).strip() for match in _FENCE_BLOCK_RE.finditer(raw)]
    candidates.append(raw.strip())
    data = None
    for candidate in candidates:
        try:
            parsed = json.loads(candidate)
        except json.JSONDecodeError:
            continue
        if isinstance(parsed, dict) and isinstance(parsed.get("experiment"), dict):
            data = parsed
            break
    if data is None:
        return None
    experiment = data["experiment"]
    commands = {
        key: experiment.get(key)
        for key in ("baseline_cmd", "treatment_cmd", "control_cmd")
        if isinstance(experiment.get(key), str) and experiment[key].strip()
    }
    expected = str(experiment.get("expected") or "").strip()
    if "baseline_cmd" not in commands or "treatment_cmd" not in commands or not expected:
        return None
    return {
        "commands": commands,
        "expected": expected,
        "matrix": {
            "batch_id": "repro-discrimination",
            "repo": repo or ".",
            "entries": [
                {"id": key.replace("_cmd", ""), "cmd": cmd, "skip_if": False}
                for key, cmd in commands.items()
            ],
        },
    }


def repro(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[repro] You write minimal reproductions for bugs. "
        "Reply with a short fenced code block or steps that reproduce the defect. "
        "If the root cause may be test/automation rather than product code, "
        "also include a JSON object with an 'experiment' key giving "
        "baseline_cmd / treatment_cmd / control_cmd and expected outcomes "
        "so the conclusion can be verified by an executable A/B/C comparison."
    )
    user = (
        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
        f"Suspects: {state.get('suspects', [])}"
    )
    text = llm.complete(system, user)
    artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
    experiment = _extract_experiment(text, str(state.get("repo") or "."))
    matrix_path = None
    if experiment is not None:
        matrix_path = _write_artifact(
            state,
            f"discrimination-matrix-{state.get('attempts', 0)}.json",
            json.dumps(experiment["matrix"], ensure_ascii=False, indent=2) + "\n",
        )
    out = {
        "repro": text,
        "artifacts": [artifact] if artifact else [],
        "log": [
            "repro: reproduction drafted"
            + (" + discriminating experiment" if experiment else "")
        ],
    }
    if experiment is not None:
        out["repro_experiment"] = {
            "commands": experiment["commands"],
            "expected": experiment["expected"],
            "matrix_path": matrix_path,
        }
    return out


def fix(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[fix] You are a senior game-client engineer. Produce a minimal patch. "
        "Only modify files that exist in the repository; never invent paths. "
        "Reply with one fenced ```diff block (unified diff) and nothing else."
    )
    evidence_blocks: list[str] = []
    used = 0
    for item in state.get("locate_evidence") or []:
        remaining = MAX_EVIDENCE_CHARS - used
        if remaining <= 0:
            break
        block = (
            f"--- {item.get('file')} ---\n{item.get('snippet', '')}"
        )[:remaining]
        evidence_blocks.append(block)
        used += len(block)
    evidence_text = "\n\n".join(evidence_blocks) or "(none)"
    user = (
        f"Bug: {state.get('bug')}\nHypothesis: {state.get('hypothesis', '')}\n"
        f"Repro:\n{state.get('repro', '')[:3000]}\n"
        f"Suspects: {state.get('suspects', [])}\n"
        f"Source evidence (real files):\n{evidence_text}\n"
        f"Previous verification failure:\n{state.get('verify_output', '')[-3000:]}"
    )
    text = llm.complete(system, user)
    # Unified diffs need a terminating newline (Apple patch rejects the last
    # context line otherwise); _parse_fence guarantees exactly one.
    patch = _parse_fence(text, "diff") or text
    note = ""
    try:
        # Same parser as verify/apply: the declared file set cannot drift from
        # the patch body (the old "+++" regex could).
        files = patch_target_paths(patch)
    except ValueError as exc:
        files = []
        note = f" (unparsable patch: {exc})"
    artifact = _write_artifact(state, f"patch-{state.get('attempts', 0)}.diff", patch)
    return {
        "patch": patch,
        "patch_files": files,
        "artifacts": [artifact] if artifact else [],
        "log": [f"fix: patch for {len(files)} file(s){note}"],
    }


def verify(state: BugFixState) -> dict:
    """Prove the fix in a throw-away copy: red before, green after.

    The real repository is never touched: it is copied with
    :func:`~bugfix_loop.tools.repo_sandbox`, the defect test must fail on the
    copy, the patch is applied there, and the test must pass afterwards.
    """
    repo = state.get("repo") or None
    patch = state.get("patch") or ""
    attempts = state.get("attempts", 0)
    build_cmd = (state.get("build_cmd") or "").strip()
    test_cmd = (state.get("test_cmd") or "").strip()

    #: Full command output is archived; only the tail goes back into state.
    output_limit = 20_000
    artifacts_dir = state.get("artifacts_dir")
    manifest: list[dict] = []

    def tail(text: str) -> str:
        return text[-output_limit:]

    def archive(name, data, kind="text", source=""):
        if not artifacts_dir:
            return
        manifest.append(
            archive_artifact(artifacts_dir, name, data, kind=kind, source=source)
        )

    def archive_globs(sandbox_root):
        for pattern in state.get("artifact_globs") or []:
            try:
                matches = sorted(Path(sandbox_root).glob(pattern))
            except (OSError, ValueError):
                continue
            for path in matches:
                if not path.is_file():
                    continue
                kind = (
                    "report"
                    if path.suffix.lower() in {".xml", ".json"}
                    else "file"
                )
                try:
                    archive(path.name, path.read_bytes(), kind, f"glob:{pattern}")
                except OSError:
                    continue

    if not repo or not patch.strip():
        return {
            "verify_ok": False,
            "verify_kind": "cannot_prove",
            "verify_output": "nothing to verify: repo or patch is empty",
            "attempts": attempts + 1,
            "log": ["verify: skipped (empty repo or patch)"],
            "artifact_manifest": manifest,
        }
    if not test_cmd:
        # No defect test means no evidence: a patch that merely keeps a green
        # suite green proves nothing.
        return {
            "verify_ok": False,
            "verify_kind": "cannot_prove",
            "verify_output": "cannot prove fix: no test_cmd configured",
            "attempts": attempts + 1,
            "log": ["verify: cannot_prove_fix (no test_cmd)"],
            "artifact_manifest": manifest,
        }

    # #31 item 2: forbid a patch from editing the command that verifies it.
    protected = _test_command_targets(test_cmd, repo)
    touched = {Path(p).as_posix().replace("\\", "/") for p in (state.get("patch_files") or [])}
    try:
        touched.update(p.replace("\\", "/") for p in patch_target_paths(patch))
    except ValueError:
        pass
    overlap = sorted(protected & touched)
    if overlap:
        return {
            "verify_ok": False,
            "verify_kind": "test_tampered",
            "verify_output": (
                "cannot prove fix: patch modifies verification target(s): "
                + ", ".join(overlap)
            ),
            "attempts": attempts + 1,
            "log": [f"verify: rejected self-modifying test script ({', '.join(overlap)})"],
            "artifact_manifest": manifest,
        }

    adapter_name = (state.get("adapter") or "shell").strip()
    try:
        test_adapter = get_test_adapter(adapter_name)
    except ValueError as exc:
        return {
            "verify_ok": False,
            "verify_kind": "environment",
            "verify_output": str(exc),
            "attempts": attempts + 1,
            "log": [f"verify: unknown test adapter {adapter_name!r}"],
            "artifact_manifest": manifest,
        }
    timeout = int(state.get("test_timeout") or DEFAULT_TIMEOUT)
    repeat = int(state.get("repeat") or 1)

    repo_path = str(Path(repo).expanduser().resolve())
    if not Path(repo_path).is_dir():
        return {
            "verify_ok": False,
            "verify_kind": "environment",
            "verify_output": f"repository is not a directory: {repo}",
            "attempts": attempts + 1,
            "log": [f"verify: repository is not a directory: {repo}"],
            "artifact_manifest": manifest,
        }
    try:
        with repo_sandbox(
            repo_path, extra_ignores=tuple(state.get("ignore") or ())
        ) as sandbox:
            sandbox_str = str(sandbox)
            # Validate every target inside the copy *before running anything*:
            # -p1-stripped header paths plus the declared patch_files.  A
            # symlinked parent that points outside the copy is refused here.
            targets = patch_target_paths(patch)
            for rel in state.get("patch_files") or []:
                rel = check_rel_path(rel)
                if rel not in targets:
                    targets.append(rel)
            for rel in targets:
                safe_repo_path(sandbox_str, rel)

            # A patch that edits a file which does not exist can only fail at
            # apply time; catch it here with a path hint instead.
            missing: list[str] = []
            for entry in parse_patch(patch):
                # Rename/copy metadata paths are already repo-relative (no -p1).
                normalize = (
                    check_rel_path
                    if entry.kind in ("rename", "copy")
                    else patch_real_path
                )
                for raw, must_exist in (
                    (entry.old_path, entry.kind != "create"),
                    (entry.new_path, False),
                ):
                    if raw is None:
                        continue
                    try:
                        rel = normalize(raw)
                    except ValueError:
                        continue  # rejected above
                    if must_exist and not (Path(sandbox_str) / rel).exists():
                        missing.append(rel)
            if missing:
                hints = []
                for rel in dict.fromkeys(missing):
                    name = Path(rel).name
                    candidates = []
                    for path in Path(sandbox_str).rglob(name):
                        if path.is_file():
                            candidates.append(path.relative_to(sandbox_str).as_posix())
                            if len(candidates) >= 3:
                                break
                    hint = (
                        f" (did you mean: {', '.join(candidates)})"
                        if candidates
                        else ""
                    )
                    hints.append(f"{rel}{hint}")
                message = "patch target does not exist: " + "; ".join(hints)
                return {
                    "verify_ok": False,
                    "verify_kind": "patch_failed",
                    "verify_output": message,
                    "attempts": attempts + 1,
                    "log": [f"verify: {message}"],
                    "artifact_manifest": manifest,
                }

            code, output = test_adapter(
                test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
            )
            archive("verify-pre-patch.log", output, source="pre-patch test")
            archive_globs(sandbox_str)
            if code == 0:
                return {
                    "verify_ok": False,
                    "verify_kind": "cannot_prove",
                    "verify_output": tail(output),
                    "attempts": attempts + 1,
                    "log": ["verify: cannot_prove_fix (defect test is green before the patch)"],
                    "artifact_manifest": manifest,
                }
            pre_code, pre_output = code, tail(output)

            patch_problem = patch_unavailable_reason()
            if patch_problem:
                # Applying the patch is the only proof of the fix: without the
                # system `patch` this is an explicit failure, never a green.
                return {
                    "verify_ok": False,
                    "verify_kind": "environment",
                    "verify_output": f"{pre_output}\ncannot prove fix: {patch_problem}",
                    "attempts": attempts + 1,
                    "log": [
                        f"verify: pre-patch red (exit={pre_code})",
                        "verify: cannot_prove_fix (patch unavailable)",
                    ],
                    "artifact_manifest": manifest,
                }

            code, apply_output = run_cmd(
                "patch -p1 --batch --forward", cwd=sandbox_str, input_text=patch
            )
            archive("verify-patch.log", apply_output, source="patch apply")
            if code != 0:
                return {
                    "verify_ok": False,
                    "verify_kind": "patch_failed",
                    "verify_output": (
                        f"{pre_output}\npatch failed (exit {code}):\n{apply_output}"
                    ),
                    "attempts": attempts + 1,
                    "log": [
                        f"verify: pre-patch red (exit={pre_code})",
                        f"verify: patch apply failed (exit={code})",
                    ],
                    "artifact_manifest": manifest,
                }

            log = [f"verify: pre-patch red (exit={pre_code})", "verify: patch applied"]
            if build_cmd:
                code, output = run_cmd(build_cmd, cwd=sandbox_str)
                archive("verify-build.log", output, source="build")
                if code != 0:
                    return {
                        "verify_ok": False,
                        "verify_kind": "test_failed",
                        "verify_output": tail(output),
                        "attempts": attempts + 1,
                        "log": log + [f"verify: post-patch build failed (exit={code})"],
                        "artifact_manifest": manifest,
                    }
            failures = 0
            for iteration in range(1, repeat + 1):
                code, output = test_adapter(
                    test_cmd, cwd=sandbox_str, timeout=timeout, max_output=None
                )
                archive(
                    f"verify-post-patch-{iteration}.log",
                    output,
                    source=f"post-patch test (iteration {iteration})",
                )
                archive_globs(sandbox_str)
                if code != 0:
                    failures = iteration
                    break
            ok = failures == 0
            if repeat > 1:
                note = (
                    f"verify: post-patch green ({repeat} runs)"
                    if ok
                    else f"verify: post-patch still failing "
                    f"(exit={code}, iteration {failures}/{repeat})"
                )
                log.append(note)
            else:
                log.append(
                    "verify: post-patch green"
                    if ok
                    else f"verify: post-patch still failing (exit={code})"
                )
            return {
                "verify_ok": ok,
                "verify_kind": "ok" if ok else "test_failed",
                "verify_output": tail(output),
                "attempts": attempts + (0 if ok else 1),
                "log": log,
                "artifact_manifest": manifest,
            }
    except OSError as exc:
        # Environment failure (disk full, permissions...): explicitly NOT a
        # product defect, so the escalation report can say so.
        return {
            "verify_ok": False,
            "verify_kind": "environment",
            "verify_output": f"verify environment failure (not a product defect): {exc}",
            "attempts": attempts + 1,
            "log": [f"verify: environment failure (not a product defect): {exc}"],
            "artifact_manifest": manifest,
        }
    except ValueError as exc:
        return {
            "verify_ok": False,
            "verify_kind": "patch_failed",
            "verify_output": f"verify failed: {exc}",
            "attempts": attempts + 1,
            "log": [f"verify: unsafe or unreadable patch/repo: {exc}"],
            "artifact_manifest": manifest,
        }


def route_verify(state: BugFixState) -> str:
    if state.get("verify_ok"):
        return "review"
    # #31 item 1: a non-discriminating test or a self-modifying patch cannot
    # be fixed by another retry with the same test_cmd: stop early.
    if state.get("verify_kind") in ("cannot_prove", "test_tampered"):
        return "escalate"
    if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
        return "escalate"
    return "retry"


def review(state: BugFixState) -> dict:
    llm: LLM = state["_llm"]  # type: ignore[typeddict-item]
    system = (
        "[review] You adversarially review bug-fix patches. "
        "Reply with JSON: {\"verdict\": one of [pass, warn, fail], \"notes\": str}"
    )
    user = (
        f"Bug: {state.get('bug')}\nPatch:\n{state.get('patch', '')[:6000]}\n"
        f"Verification output:\n{state.get('verify_output', '')[-3000:]}"
    )
    data = _parse_json(llm.complete(system, user, json_mode=True))
    verdict = data.get("verdict", "warn")
    return {
        "review_verdict": verdict,
        "review_notes": data.get("notes", ""),
        # A failed review consumes one attempt so the retry cycle always
        # converges to escalate instead of looping forever.
        "attempts": state.get("attempts", 0) + (1 if verdict == "fail" else 0),
        "log": [f"review: {verdict}"],
    }


def route_review(state: BugFixState) -> str:
    if state.get("review_verdict") == "fail":
        if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
            return "escalate"
        return "retry"
    return "gate"


def gate(state: BugFixState) -> dict:
    return {
        "status": "awaiting_approval",
        "log": ["gate: waiting for human approval (resume with --approve/--reject)"],
    }


def finalize(state: BugFixState) -> dict:
    report = "\n".join(
        [
            f"# Bugfix report: {state.get('task_id', '?')}",
            f"- llm provider: {state.get('llm_provider') or 'unknown'}",
            f"- category: {state.get('category', '?')} / {state.get('severity', '?')}",
            f"- attempts: {state.get('attempts', 0)}",
            f"- verify: {'ok' if state.get('verify_ok') else 'failed'}",
            f"- review: {state.get('review_verdict', '?')} {state.get('review_notes', '')}",
            f"- patch files: {', '.join(state.get('patch_files', [])) or 'none'}",
            f"- hypothesis: {state.get('hypothesis', '')}",
        ]
    )
    artifact = _write_artifact(state, "report.md", report)
    return {
        "status": "done",
        "approved": True,
        "report": report,
        "artifacts": [artifact] if artifact else [],
        "log": ["finalize: approved"],
    }


#: Human labels for ``verify_kind`` in the escalation report.
_VERIFY_KIND_LABELS = {
    "ok": "验证通过",
    "test_failed": "补丁后测试仍失败",
    "patch_failed": "补丁不可应用",
    "cannot_prove": "无法证明修复（测试不区分缺陷或缺少 test_cmd）",
    "test_tampered": "补丁修改了验证命令的目标文件（自我验证，拒绝）",
    "environment": "验证环境异常（非产品缺陷）",
}


def escalate(state: BugFixState) -> dict:
    kind = state.get("verify_kind") or ""
    label = _VERIFY_KIND_LABELS.get(kind, "未知（旧线程无分类）")
    allow_write = state.get("allow_write") is True
    failure_kind = "verify-failed" if allow_write else "write-denied"
    experiment = state.get("repro_experiment") or {}
    experiment_line = ""
    if experiment.get("matrix_path"):
        experiment_line = (
            f"\n- discriminating experiment: "
            f"`bugfix-loop batch --matrix {experiment['matrix_path']}`\n"
            f"- expected: {experiment.get('expected', '')}\n"
        )
    report = (
        f"# Bugfix escalated: {state.get('task_id', '?')}\n"
        f"- llm provider: {state.get('llm_provider') or 'unknown'}\n"
        f"- allow_write: {str(allow_write).lower()} (failure: {failure_kind})\n"
        f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
        f"- verify kind: {label}" + (f" ({kind})" if kind else "") + "\n"
        f"- last verify output:\n```\n{state.get('verify_output', '')[-4000:]}\n```\n"
        f"- review notes: {state.get('review_notes', '')}\n"
        f"{experiment_line}"
    )
    artifact = _write_artifact(state, "escalation.md", report)
    return {
        "status": "failed",
        "approved": False,
        "failure_kind": failure_kind,
        "report": report,
        "artifacts": [artifact] if artifact else [],
        "log": ["escalate: retry budget exhausted"],
    }
