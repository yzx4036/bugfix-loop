OpenAI Codex v0.179.0
--------
workdir: E:\_Proj\LangGraphProj\bugfix-loop
model: gpt-6.3-astra
provider: openai
approval: never
sandbox: read-only
reasoning effort: none
reasoning summaries: none
session id: 01a29782-2158-72b1-aa47-e52164761c5c
--------
user
绗笁鍗佷竴杞洖瀹★紙rev31锛夛細瀹?#30 P1/P2 鐨勬湭鎻愪氦鏀瑰姩锛堜笁閿?B 鑵匡級銆傝璁＄湡婧愶細docs/.threeforge/tasks/auto-test-debug/design/30-task-spec-dag.md銆傜洿鎺ヨ宸ヤ綔鍖恒€?鏀瑰姩鏂囦欢锛?- src/bugfix_loop/task.py锛堟柊澧烇級锛歋TR_TASK_FIELDS + check_task_types锛堜粠 runner 杩佸叆锛夈€丏agNode/DagSpec锛坒rom_dict/to_dict锛夈€丏EFAULT_DAG銆乿alidate_dag銆乀askSpec锛坒rom_task_dict/to_state锛屾湭鐭ュ瓧娈典繚鐣?extra锛?- src/bugfix_loop/graph.py锛氭敼涓轰粠 DagSpec 鏋勫缓 GraphSpec锛圫TAGE_ROUTERS銆乺outer_targets銆乢entry_router銆乥uild_graph(llm, dag=None)锛?- src/bugfix_loop/runner.py锛氬垹闄ゆ湰鍦?_check_task_types锛堟敼鐢?task 鐨勶級锛況un_task 鏋勯€?TaskSpec銆佷换鍔＄骇 validate_dag銆乻tate 璁板綍 dag锛況esume 浠?state 鐨?dag 閲嶅缓鍥?- src/bugfix_loop/state.py锛氳縼绉?shared 榛戞澘 {version, values, history} + merge_shared reducer + replay_shared锛汳AX_SHARED_PATCH_BYTES=64KB銆丮AX_SHARED_HISTORY=200
- tests/test_task_spec.py銆乼ests/test_shared_board.py锛堟柊澧烇級
鍏抽敭鍒ゆ嵁锛堝彲璇佷吉锛夛細
1. P1 绾噸鏋勶細DEFAULT_DAG 涓庡巻鍙插浐瀹氬浘绛変环锛堣妭鐐归泦鍚堛€乪ntry mode 璺敱 fix鈫抜ntake / finalize鈫抐inalize / rework鈫抣ocate銆佹棤鏉′欢杈广€乿erify/review 鐨勮矾鐢辨槧灏勶級锛涘叏閲忔祴璇曞繀椤讳笉鍙樼豢銆?2. TaskSpec.from_task_dict 鐨勯粯璁ゅ€间笌鏍￠獙蹇呴』涓?runner.load_task 绛変环锛坮epo "."銆乵ax_attempts銆乤llow_write銆佸瓧绗︿覆瀛楁銆乮gnore/artifact_globs 鍒楄〃锛夈€?3. validate_dag 蹇呴』鎷掔粷锛氭湭鐭ラ樁娈点€侀噸澶嶉樁娈点€佸潖杈广€乺outer 鑺傜偣澹版槑 next銆佸鍚庣户銆佹棤鍑哄彛鐜€佹棤 max_attempts 鐨勭幆銆乺outer 鐩爣缂哄け锛汥EFAULT_DAG 蹇呴』閫氳繃銆?4. 鎭舵剰 task.json锛歞ag 閲屽鍏ュ鎬被鍨?瓒呴暱/鏈煡 stage 涓嶈兘瀵艰嚧鏋勫缓鏈熷紓甯镐箣澶栫殑閫冮€革紙搴斿湪寮€绾跨▼鍓?ValueError锛夈€?5. 鍏变韩榛戞澘锛氭祬鍚堝苟銆佺増鏈崟璋冦€佸巻鍙叉湁鐣屻€乺eplay 浠绘剰鐗堟湰銆?4KB 涓婇檺杈圭晫銆佺┖ patch 骞傜瓑锛沞xtract_reducers(BugFixState) 鏄惁鐪熺殑鑳藉彇鍒?merge_shared 骞跺湪寮曟搸涓敓鏁堛€?6. dag 鎸佷箙鍖栦笌 resume锛歴tate["dag"] 寰€杩斻€乺esume 浣跨敤鍚屼竴 DAG銆乵ode 璺敱鍦ㄨ鍓悗鐨?DAG 涓婃槸鍚﹀畨鍏ㄣ€?鍩虹嚎锛歅ython 鍏ㄩ噺 274 tests OK锛? skip锛夈€?杈撳嚭锛歏ERDICT: go | adjust | no-go锛汳UST_FIX锛坒ile:line + 鍙瘉浼垽鎹級/ OPTIONAL / NOTES銆?

codex
鎴戜細鐩存帴璇诲伐浣滃尯鍜岃璁℃枃妗ｏ紝瀵圭収鏃у浘妫€鏌ヨ矾鐢变笌鎭㈠閫昏緫锛屽苟灏濊瘯澶嶈窇鍏ㄩ噺娴嬭瘯銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command 'git status --short; Get-Content src/bugfix_loop/task.py,src/bugfix_loop/graph.py -Encoding UTF8; git diff src/bugfix_loop/runner.py src/bugfix_loop/state.py' in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 524ms:
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/graph.py
 M src/bugfix_loop/runner.py
 M src/bugfix_loop/state.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV31.md
?? src/bugfix_loop/task.py
?? tests/test_shared_board.py
?? tests/test_task_spec.py
"""Per-task model, default DAG and DAG validation (#30 P1/P2).

``TaskSpec`` is the typed view of ``task.json``: the runner builds one before
opening a thread and ``to_state()`` feeds the graph. ``DagSpec`` describes the
stage graph; ``DEFAULT_DAG`` reproduces the historical fixed graph exactly, so
P1 is a pure refactor (same behaviour, same tests).

Design: docs/.threeforge/tasks/auto-test-debug/design/30-task-spec-dag.md
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Mapping

from .nodes import DEFAULT_MAX_ATTEMPTS

#: Stages a DAG may reference (implementations live in ``nodes`` / ``graph``).
STAGES = frozenset(
    {
        "intake",
        "classify",
        "locate",
        "repro",
        "fix",
        "verify",
        "review",
        "gate",
        "finalize",
        "escalate",
    }
)

#: Stages that end a run (no outgoing edge unless a router says otherwise).
TERMINAL_STAGES = frozenset({"gate", "finalize", "escalate"})

#: Task fields that must be strings when present.
STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd", "adapter")


def check_task_types(data: dict) -> None:
    """Validate field types so a malformed task fails loudly, not mid-graph."""
    for key in STR_TASK_FIELDS:
        if key in data and not isinstance(data[key], str):
            raise ValueError(
                f"task field {key!r} must be a string, got {type(data[key]).__name__}"
            )
    max_attempts = data.get("max_attempts")
    if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
        raise ValueError(
            f"task field 'max_attempts' must be an int >= 1, got {max_attempts!r}"
        )
    if not isinstance(data.get("allow_write"), bool):
        raise ValueError(
            f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
        )
    for key in ("test_timeout", "repeat"):
        if key in data:
            value = data[key]
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
    for key in ("ignore", "artifact_globs"):
        value = data.get(key)
        if value is not None and (
            not isinstance(value, list)
            or not all(isinstance(item, str) for item in value)
        ):
            raise ValueError(
                f"task field {key!r} must be a list of strings, got {value!r}"
            )


@dataclass(frozen=True)
class DagNode:
    """One stage in a task DAG.

    ``next`` is the unconditional successor list (at most one is used today).
    Stages with a built-in router (intake / verify / review) must leave it
    empty: their transitions are decided by the stage itself.
    """

    stage: str
    next: tuple[str, ...] = ()

    def to_dict(self) -> dict:
        return {"stage": self.stage, "next": list(self.next)}


@dataclass(frozen=True)
class DagSpec:
    """A validated-able stage graph (see :func:`validate_dag`)."""

    entry: str
    nodes: tuple[DagNode, ...]
    version: int = 1

    def stage_names(self) -> tuple[str, ...]:
        return tuple(node.stage for node in self.nodes)

    def node(self, stage: str) -> DagNode | None:
        for node in self.nodes:
            if node.stage == stage:
                return node
        return None

    def to_dict(self) -> dict:
        return {
            "version": self.version,
            "entry": self.entry,
            "nodes": [node.to_dict() for node in self.nodes],
        }

    @classmethod
    def from_dict(cls, data: object) -> "DagSpec":
        if not isinstance(data, dict):
            raise ValueError(f"task field 'dag' must be an object, got {data!r}")
        entry = data.get("entry")
        if not isinstance(entry, str) or not entry:
            raise ValueError(f"dag.entry must be a non-empty string, got {entry!r}")
        raw_nodes = data.get("nodes")
        if not isinstance(raw_nodes, list) or not raw_nodes:
            raise ValueError("dag.nodes must be a non-empty list")
        nodes = []
        for item in raw_nodes:
            if not isinstance(item, dict):
                raise ValueError(f"dag node must be an object, got {item!r}")
            stage = item.get("stage")
            if not isinstance(stage, str) or not stage:
                raise ValueError(
                    f"dag node 'stage' must be a non-empty string, got {stage!r}"
                )
            raw_next = item.get("next", [])
            if not isinstance(raw_next, list) or not all(
                isinstance(target, str) for target in raw_next
            ):
                raise ValueError(
                    f"dag node {stage!r} 'next' must be a list of strings, got {raw_next!r}"
                )
            nodes.append(DagNode(stage=stage, next=tuple(raw_next)))
        version = data.get("version", 1)
        if isinstance(version, bool) or not isinstance(version, int) or version < 1:
            raise ValueError(f"dag.version must be an int >= 1, got {version!r}")
        return cls(entry=entry, nodes=tuple(nodes), version=version)


#: The historical fixed graph, now explicit (P1 must not change behaviour).
DEFAULT_DAG = DagSpec(
    entry="intake",
    nodes=(
        DagNode("intake"),
        DagNode("classify", next=("locate",)),
        DagNode("locate", next=("repro",)),
        DagNode("repro", next=("fix",)),
        DagNode("fix", next=("verify",)),
        DagNode("verify"),
        DagNode("review"),
        DagNode("gate"),
        DagNode("finalize"),
        DagNode("escalate"),
    ),
)


def _adjacency(dag: DagSpec, router_targets: Mapping[str, tuple[str, ...]]) -> dict:
    """Successor map including router targets (so cycles are visible)."""
    graph: dict[str, list[str]] = {}
    for node in dag.nodes:
        graph[node.stage] = list(node.next)
    for stage, targets in router_targets.items():
        if stage in graph:
            graph[stage].extend(target for target in targets if target in graph)
    return graph


def _has_cycle(graph: Mapping[str, list[str]]) -> bool:
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {name: WHITE for name in graph}

    def visit(name: str) -> bool:
        color[name] = GRAY
        for target in graph.get(name, ()):
            if color.get(target) == GRAY:
                return True
            if color.get(target) == WHITE and visit(target):
                return True
        color[name] = BLACK
        return False

    return any(color[name] == WHITE and visit(name) for name in graph)


def _reaches_terminal(entry: str, graph: Mapping[str, list[str]]) -> bool:
    seen = set()
    stack = [entry]
    while stack:
        name = stack.pop()
        if name in seen:
            continue
        seen.add(name)
        if name in TERMINAL_STAGES:
            return True
        stack.extend(graph.get(name, ()))
    return False


def validate_dag(
    dag: DagSpec,
    *,
    max_attempts: int | None = None,
    router_targets: Mapping[str, tuple[str, ...]],
) -> DagSpec:
    """Reject unknown stages, bad edges, unbounded cycles and dead ends.

    ``router_targets`` maps a router stage to its possible non-END targets
    (graph.py owns the routers; the mapping keeps task.py node-free).

    Rules (30-task-spec-dag.md 搂3.1):
    - stages come from :data:`STAGES`;
    - entry and every edge target must exist;
    - a cycle is only allowed when ``max_attempts`` is set;
    - some path must reach a terminal stage.
    """
    problems: list[str] = []
    names = [node.stage for node in dag.nodes]
    if len(set(names)) != len(names):
        problems.append(f"duplicate stages: {sorted({n for n in names if names.count(n) > 1})}")
    unknown = [name for name in names if name not in STAGES]
    if unknown:
        problems.append(f"unknown stages: {sorted(set(unknown))}")
    if not dag.nodes:
        problems.append("dag has no nodes")
    elif dag.entry not in names:
        problems.append(f"entry {dag.entry!r} is not a node")
    stage_set = set(names)
    for node in dag.nodes:
        for target in node.next:
            if target not in stage_set:
                problems.append(f"{node.stage} -> {target}: target is not a node")
        if node.stage in router_targets and node.next:
            problems.append(f"{node.stage} has a router and must not declare next")
        if len(node.next) > 1:
            problems.append(
                f"{node.stage}: only one unconditional successor is supported"
            )
        if (
            node.stage not in router_targets
            and node.stage not in TERMINAL_STAGES
            and not node.next
        ):
            problems.append(f"{node.stage} has no outgoing edge and is not terminal")
    for stage, targets in router_targets.items():
        if stage not in stage_set:
            continue
        for target in targets:
            if target not in stage_set:
                problems.append(f"{stage} routes to {target!r} which is not a node")
    graph = _adjacency(dag, router_targets)
    if _has_cycle(graph) and max_attempts is None:
        problems.append("dag has a cycle: max_attempts must be set")
    if dag.nodes and not _reaches_terminal(dag.entry, graph):
        problems.append("dag has no path to gate/finalize/escalate")
    if problems:
        raise ValueError("invalid dag: " + "; ".join(problems))
    return dag


@dataclass(frozen=True)
class TaskSpec:
    """Typed ``task.json`` (unknown keys are kept in ``extra``)."""

    task_id: str
    repo: str
    bug: str
    logs: str = ""
    test_cmd: str = ""
    build_cmd: str = ""
    max_attempts: int = DEFAULT_MAX_ATTEMPTS
    allow_write: bool = False
    adapter: str = "shell"
    test_timeout: int | None = None
    repeat: int | None = None
    ignore: tuple[str, ...] = ()
    artifact_globs: tuple[str, ...] = ()
    verify_kind: str = ""
    dag: DagSpec | None = None
    extra: Mapping[str, object] = field(default_factory=dict)

    KNOWN_FIELDS = frozenset(
        {
            "task_id",
            "repo",
            "bug",
            "logs",
            "test_cmd",
            "build_cmd",
            "max_attempts",
            "allow_write",
            "adapter",
            "test_timeout",
            "repeat",
            "ignore",
            "artifact_globs",
            "verify_kind",
            "dag",
        }
    )

    @classmethod
    def from_task_dict(cls, data: dict) -> "TaskSpec":
        """Validate one task dict (defaults applied like ``runner.load_task``)."""
        if not isinstance(data, dict):
            raise ValueError(f"task must be a JSON object, got {type(data).__name__}")
        prepared = dict(data)
        prepared.setdefault("repo", ".")
        prepared.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
        prepared.setdefault("allow_write", False)
        check_task_types(prepared)
        dag = None
        if prepared.get("dag") is not None:
            dag = DagSpec.from_dict(prepared["dag"])
        values = {
            key: prepared[key] for key in cls.KNOWN_FIELDS if key in prepared and key != "dag"
        }
        values["task_id"] = str(values.get("task_id") or "task")
        values["bug"] = str(values.get("bug") or "")
        values["ignore"] = tuple(values.get("ignore") or ())
        values["artifact_globs"] = tuple(values.get("artifact_globs") or ())
        extra = {key: value for key, value in prepared.items() if key not in cls.KNOWN_FIELDS}
        return cls(**values, dag=dag, extra=extra)

    def to_state(self) -> dict:
        """The task part of the initial state (compatible with state.json)."""
        state: dict = {
            "task_id": self.task_id,
            "repo": self.repo,
            "bug": self.bug,
            "logs": self.logs,
            "test_cmd": self.test_cmd,
            "build_cmd": self.build_cmd,
            "max_attempts": self.max_attempts,
            "allow_write": self.allow_write,
            "adapter": self.adapter,
            "ignore": list(self.ignore),
            "artifact_globs": list(self.artifact_globs),
            "verify_kind": self.verify_kind,
        }
        if self.test_timeout is not None:
            state["test_timeout"] = self.test_timeout
        if self.repeat is not None:
            state["repeat"] = self.repeat
        if self.dag is not None:
            state["dag"] = self.dag.to_dict()
        state.update(self.extra)
        return state
"""Graph assembly for the bugfix loop.

The graph is deliberately flat: the only cycles are the retry edges from
``verify`` / ``review`` back to ``locate``.  Human approval is a *state*
(``status == "awaiting_approval"``) instead of a LangGraph ``interrupt`` so a
run can be resumed from a JSON checkpoint in a different process.

Since the loop-graph-core migration the graph is declared once as a framework
``GraphSpec`` and compiled by ``loop_graph_core.graph.compile_graph``:
LangGraph when installed, the zero-dependency minigraph otherwise.  The
framework owns the ``phase`` / ``events`` bookkeeping, so the entry control
field is ``mode`` (fix / finalize / rework).

Since #30 P1 the stage graph comes from :mod:`bugfix_loop.task`'s ``DagSpec``
(``DEFAULT_DAG`` reproduces the historical graph exactly).
"""

from __future__ import annotations

from loop_graph_core.graph import END, GraphSpec, compile_graph, extract_reducers

from . import nodes, runtime
from .state import BugFixState
from .task import DEFAULT_DAG, DagSpec, validate_dag

#: Step budget when the caller does not pass ``recursion_limit`` in config.
_MAX_STEPS = 512


def _bind(fn, llm):
    def inner(state):
        return fn({**state, "_llm": llm})

    return inner


def _route_intake(state: BugFixState) -> str:
    return "end" if state.get("status") == "failed" else "classify"


#: Stages with a conditional router: stage -> (router, target mapping).
#: The mapping covers every possible router result (END included).
STAGE_ROUTERS = {
    "intake": (_route_intake, {"end": END, "classify": "classify"}),
    "verify": (
        nodes.route_verify,
        {"review": "review", "retry": "locate", "escalate": "escalate"},
    ),
    "review": (
        nodes.route_review,
        {"gate": "gate", "retry": "locate", "escalate": "escalate"},
    ),
}


def router_targets() -> dict[str, tuple[str, ...]]:
    """Non-END targets of every router (used by DAG validation)."""
    return {
        stage: tuple(target for target in mapping.values() if target not in ("__end__", END))
        for stage, (_, mapping) in STAGE_ROUTERS.items()
    }


def _mapped(router, mapping: dict[str, str]):
    """Adapt a ``(router, path_map)`` pair to a framework router.

    The framework router returns the next node name (or ``END``) directly, so
    the historical path-map indirection is resolved here; an unmapped target is
    a hard error instead of a silent stop.
    """

    def route(state):
        target = router(state)
        if target not in mapping:
            raise KeyError(f"unmapped conditional target: {target!r}")
        value = mapping[target]
        return END if value in ("__end__", END) else value

    return route


def _entry_router(dag: DagSpec):
    """``mode`` -> entry stage (finalize / rework fall back when absent)."""

    def route(state):
        mode = state.get("mode") or "fix"
        if mode == "finalize" and dag.node("finalize"):
            return "finalize"
        if mode == "rework" and dag.node("locate"):
            return "locate"
        return dag.entry

    return route


def build_graph(llm, dag: DagSpec | None = None):
    """Assemble and compile the bug-fix loop for a given LLM instance."""
    dag = dag or DEFAULT_DAG
    validate_dag(dag, max_attempts=1, router_targets=router_targets())
    graph_nodes = {"entry": _bind(nodes.entry, llm)}
    edges: dict[str, str] = {}
    conditional_edges = {"entry": _entry_router(dag)}
    for node in dag.nodes:
        graph_nodes[node.stage] = _bind(getattr(nodes, node.stage), llm)
        router = STAGE_ROUTERS.get(node.stage)
        if router is not None:
            router_fn, mapping = router
            conditional_edges[node.stage] = _mapped(router_fn, mapping)
        elif node.next:
            edges[node.stage] = node.next[0]
        else:
            edges[node.stage] = END
    spec = GraphSpec(
        entry="entry",
        nodes=graph_nodes,
        edges=edges,
        conditional_edges=conditional_edges,
    )
    return compile_graph(
        spec,
        max_steps=_MAX_STEPS,
        engine=runtime.resolve_engine(),
        # Annotated reducers锛坅rtifacts / log / artifact_manifest 杩藉姞鍨嬶級銆?
        reducers=extract_reducers(BugFixState),
    )
diff --git a/src/bugfix_loop/runner.py b/src/bugfix_loop/runner.py
index d753a41..cab7e85 100644
--- a/src/bugfix_loop/runner.py
+++ b/src/bugfix_loop/runner.py
@@ -31,9 +31,10 @@ from loop_graph_core import session as _session
 from loop_graph_core import store as _store
 from loop_graph_core.toolkit import apply as _patch_apply
 
-from .graph import build_graph
+from .graph import build_graph, router_targets
 from .llm import get_llm
 from .nodes import DEFAULT_MAX_ATTEMPTS
+from .task import DagSpec, TaskSpec, check_task_types as _check_task_types, validate_dag
 from .tools import patch_unavailable_reason, safe_repo_path
 
 THREADS_DIRNAME = ".bugfix-loop"
@@ -79,8 +80,7 @@ _RESULT_FIELDS = (
     "artifacts",
 )
 
-#: Task fields that must be strings when present.
-_STR_TASK_FIELDS = ("bug", "repo", "test_cmd", "build_cmd", "adapter")
+#: Task fields that must be strings when present (validated in task.py).
 
 #: Optional project-level config (task fields always win over it).
 PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
@@ -376,38 +376,6 @@ def thread_lock(
 # task input / thread ids
 # --------------------------------------------------------------------------- #
 
-def _check_task_types(data: dict) -> None:
-    """Validate field types so a malformed task fails loudly, not mid-graph."""
-    for key in _STR_TASK_FIELDS:
-        if key in data and not isinstance(data[key], str):
-            raise ValueError(
-                f"task field {key!r} must be a string, got {type(data[key]).__name__}"
-            )
-    max_attempts = data.get("max_attempts")
-    if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
-        raise ValueError(
-            f"task field 'max_attempts' must be an int >= 1, got {max_attempts!r}"
-        )
-    if not isinstance(data.get("allow_write"), bool):
-        raise ValueError(
-            f"task field 'allow_write' must be a bool, got {data.get('allow_write')!r}"
-        )
-    for key in ("test_timeout", "repeat"):
-        if key in data:
-            value = data[key]
-            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
-                raise ValueError(f"task field {key!r} must be an int >= 1, got {value!r}")
-    for key in ("ignore", "artifact_globs"):
-        value = data.get(key)
-        if value is not None and (
-            not isinstance(value, list)
-            or not all(isinstance(item, str) for item in value)
-        ):
-            raise ValueError(
-                f"task field {key!r} must be a list of strings, got {value!r}"
-            )
-
-
 def load_project_config(repo: str | Path) -> dict:
     """Read ``<repo>/.bugfix-loop.toml`` into task-field-shaped defaults.
 
@@ -609,6 +577,12 @@ def _opencode_session_id() -> str:
     return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()
 
 
+def _dag_from_state(state: dict):
+    """The DAG persisted in a thread's state (None = the default graph)."""
+    raw = state.get("dag")
+    return DagSpec.from_dict(raw) if raw else None
+
+
 def run_task(
     task_path: str | Path,
     home: str | Path = ".",
@@ -626,6 +600,14 @@ def run_task(
     task = load_task(task_path)
     task = _apply_project_config(task, load_project_config(task.get("repo") or "."))
     _check_task_types(task)
+    spec = TaskSpec.from_task_dict(task)
+    if spec.dag is not None:
+        # Fail before opening a thread: a bad DAG is a task error, not a run.
+        validate_dag(
+            spec.dag,
+            max_attempts=spec.max_attempts,
+            router_targets=router_targets(),
+        )
     if max_attempts is not None:
         if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
             raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
@@ -658,6 +640,9 @@ def run_task(
         recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
         if recorded_session:
             state["session_id"] = recorded_session
+        if spec.dag is not None:
+            # Persist the actual DAG so inspect / resume use the same graph.
+            state["dag"] = spec.dag.to_dict()
         # The plugin compares this absolute path; task repo may stay "." (M5).
         state["project_dir"] = str(Path(task.get("repo") or ".").expanduser().resolve())
         # Checkpoint the thread before the graph runs so a crash mid-invoke
@@ -666,7 +651,7 @@ def run_task(
 
         config = {"recursion_limit": _recursion_limit(state)}
         try:
-            graph = build_graph(llm or get_llm())
+            graph = build_graph(llm or get_llm(), dag=spec.dag)
             result = graph.invoke(state, config=config)
             if auto_approve and result.get("status") == "awaiting_approval":
                 result = graph.invoke({**result, "mode": "finalize"}, config=config)
@@ -718,7 +703,7 @@ def resume(
 
         config = {"recursion_limit": _recursion_limit(state)}
         try:
-            graph = build_graph(llm or get_llm())
+            graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
             result = graph.invoke(state, config=config)
         except Exception as exc:
             _save_failure_snapshot(home, thread_id, state, exc)
diff --git a/src/bugfix_loop/state.py b/src/bugfix_loop/state.py
index 6d79336..c5b1d86 100644
--- a/src/bugfix_loop/state.py
+++ b/src/bugfix_loop/state.py
@@ -7,10 +7,59 @@ merges each node's returned dict into the running state.
 
 from __future__ import annotations
 
+import json
 import operator
 from typing import Annotated, TypedDict
 
 
+#: One blackboard patch may not exceed this (serialized UTF-8 bytes).
+MAX_SHARED_PATCH_BYTES = 64 * 1024
+
+#: The blackboard history keeps at most this many patches.
+MAX_SHARED_HISTORY = 200
+
+
+def merge_shared(current: dict | None, update: dict | None) -> dict:
+    """Merge one node's blackboard patch, versioned and replayable (#30 P2).
+
+    Nodes return ``{"shared": {"node": <stage>, "values": {...}}}``.  The board
+    is ``{version, values, history}``: later writes win, every patch is kept in
+    history (bounded), so any version can be replayed with ``replay_shared``.
+    """
+    current = current or {}
+    update = update or {}
+    values = dict(current.get("values") or {})
+    history = list(current.get("history") or [])
+    version = int(current.get("version") or 0)
+    patch = update.get("values") or {}
+    if not isinstance(patch, dict) or not patch:
+        return {"version": version, "values": values, "history": history}
+    raw = json.dumps(patch, ensure_ascii=False).encode("utf-8")
+    if len(raw) > MAX_SHARED_PATCH_BYTES:
+        raise ValueError(
+            f"shared patch too large: {len(raw)} bytes > {MAX_SHARED_PATCH_BYTES}"
+        )
+    version += 1
+    history.append(
+        {"seq": version, "node": str(update.get("node") or ""), "patch": patch}
+    )
+    return {
+        "version": version,
+        "values": {**values, **patch},
+        "history": history[-MAX_SHARED_HISTORY:],
+    }
+
+
+def replay_shared(shared: dict | None, version: int | None = None) -> dict:
+    """Rebuild the blackboard at ``version`` from its history (#30 P2)."""
+    values: dict = {}
+    for entry in (shared or {}).get("history") or []:
+        if version is not None and int(entry.get("seq", 0)) > version:
+            break
+        values.update(entry.get("patch") or {})
+    return values
+
+
 class BugFixState(TypedDict, total=False):
     # --- task input (from task.json) ---
     task_id: str
@@ -71,4 +120,5 @@ class BugFixState(TypedDict, total=False):
     artifacts: Annotated[list[str], operator.add]   # append-only across nodes
     artifact_manifest: Annotated[list[dict], operator.add]  # archived artifacts (path/kind/size/source)
     log: Annotated[list[str], operator.add]
+    shared: Annotated[dict, merge_shared]  # 鍏变韩榛戞澘 {version, values, history}锛?30 P2锛?     events: list[str]              # 鑺傜偣鎵ц杞ㄨ抗锛堟鏋跺紩鎿庣淮鎶わ紝鐜舰鎴柇锛?
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content docs/.threeforge/tasks/auto-test-debug/design/30-task-spec-dag.md -Encoding UTF8 | Select-Object -First 100; git show HEAD:src/bugfix_loop/graph.py | Select-Object -Last 58; Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 425 -First 42; rg -n 'def (gate|finalize|route_|entry)|attempt|allow_write' src/bugfix_loop/nodes.py; Get-ChildItem -Name; python -B -c \"import loop_graph_core.graph as g; print(g.__file__)\"" in E:\_Proj\LangGraphProj\bugfix-loop
 exited 1 in 600ms:
# #30 璁捐瀹氱锛歍askSpec + per-task DAG + 鍏变韩榛戞澘锛圥1/P2锛?

> 鐘舵€侊細P1/P2 璁捐瀹氱锛?026-12-21锛夈€侾3锛堣妭鐐瑰唴宸ュ叿寰幆锛夌瓑涓婃父
> loop-graph-core#9锛汸4锛堣嚜涓诲惊鐜?+ 浜哄闂ㄧ锛夐殢鍚庛€?
> 瀹氫綅鍘熸枃涓庡彲琛屾€у垽鏂 GitHub issue #30銆?

## 1. 鑼冨洿

| 闃舵 | 鍐呭 | 鏈粨鍙仛 |
|------|------|----------|
| P1 | `TaskSpec` 鐙珛鏁版嵁绫?+ 榛樿 DAG 鏄惧紡鍖栵紙绾噸鏋勶紝琛屼负涓嶅彉锛?| 鏄?|
| P2 | DAG 鍙厤缃紙椤圭洰瑕嗙洊闃舵/鏉′欢杈癸級锛宻chema 鏍￠獙 | 鏄?|
| P3 | 鑺傜偣鍐呭伐鍏峰惊鐜紙LLM 閫夋嫨 grep/probe/test锛夛紝probe 鎺ヨ繘 locate | 绛変笂娓?#9 |
| P4 | 鑷富寰幆 + 浜哄闂ㄧ鏀舵暃 | P3 涔嬪悗 |

## 2. TaskSpec

```python
@dataclass(frozen=True)
class TaskSpec:
    task_id: str
    repo: str
    bug: str
    logs: str = ""
    test_cmd: str = ""
    build_cmd: str = ""
    max_attempts: int = DEFAULT_MAX_ATTEMPTS
    allow_write: bool = False
    adapter: str = "shell"
    test_timeout: int = DEFAULT_TIMEOUT
    repeat: int = 1
    ignore: tuple[str, ...] = ()
    artifact_globs: tuple[str, ...] = ()
    verify_kind: str = ""
    dag: DagSpec | None = None      # None = 榛樿 DAG
```

瑙勫垯锛?

- `from_task_dict(data)` 澶嶇敤鐜版湁绫诲瀷鏍￠獙锛涙湭鐭ュ瓧娈典繚鐣欏湪 `extra`锛屼笉涓㈠純
- `to_state()` 鐢熸垚鍒濆 state锛屽瓧娈典笌褰撳墠 `state.json` 瀹屽叏鍏煎
- `task.json` 鏃犳柊瀛楁鏃讹紝琛屼负涓庣幇鍦ㄤ竴鑷达紙娴嬭瘯鍩虹嚎蹇呴』涓嶅彉锛?

## 3. DAG 妯″瀷

```python
@dataclass(frozen=True)
class DagNode:
    stage: str                    # 宸叉敞鍐岄樁娈靛悕
    next: tuple[str, ...] = ()     # 鏃犳潯浠跺悗缁э紱鏉′欢鍒嗘敮鐢遍樁娈佃嚜宸辩殑 router 鍐冲畾

@dataclass(frozen=True)
class DagSpec:
    entry: str
    nodes: tuple[DagNode, ...]
    version: int = 1
```

宸叉敞鍐岄樁娈碉紙鐧藉悕鍗曪級锛歚intake` `classify` `locate` `repro` `fix` `verify`
`review` `gate` `finalize` `escalate`銆?

### 3.1 鏍￠獙瑙勫垯锛堝喅绛栵級

1. **闃舵鐧藉悕鍗?*锛氳妭鐐瑰彧鑳芥槸宸叉敞鍐岄樁娈碉紝椤圭洰鍙兘閲嶈繛/瑁佸壀锛屼笉鑳藉畾涔夋柊闃舵瀹炵幇
2. **缁撴瀯**锛歟ntry 瀛樺湪锛涜妭鐐逛笉閲嶅锛涜竟鍙寚鍚戝凡澹版槑鐨勮妭鐐?
3. **鍥炶竟**锛氬厑璁革紙榛樿鍥炬湰韬湁 `verify -> locate`銆乣review -> locate`锛夛紝浣?
   鍥炶竟瀛樺湪鏃?`max_attempts` 蹇呴』鏄惧紡缁欏嚭锛堜换鍔℃垨椤圭洰閰嶇疆锛夛紝鍚﹀垯鎷掔粷
4. **缁堢偣**锛氬繀椤昏兘鍒拌揪 `gate` / `finalize` / `escalate` 涔嬩竴锛屽惁鍒欐嫆缁濓紙闃叉鏃犲嚭鍙ｇ幆锛?
5. **榛樿 DAG**锛氫笌褰撳墠 `graph.py` 瀹屽叏涓€鑷达細

```
entry -> intake -> classify -> locate -> repro -> fix -> verify
verify -> review | locate(retry) | escalate
review -> gate | locate(retry) | escalate
gate -> END
finalize -> END
escalate -> END
```

### 3.2 鏋勫浘

`graph.build_graph(llm, dag: DagSpec | None = None)`锛?

- `None` 鏃朵娇鐢ㄩ粯璁?`DagSpec`锛堣涓轰笉鍙橈級
- 鍚﹀垯鎸夎妭鐐瑰姩鎬?`add_node`锛屾寜 `next` 涓庨樁娈?router 鐨勬槧灏?`add_conditional_edges`
- 鏍￠獙澶辫触鎶?`ValueError`锛岀敱 CLI 鍦ㄥ紑绾跨▼鍓嶆姤閿欙紙涓嶄骇鐢熷崐鎴愬搧绾跨▼锛?

## 4. 鍏变韩榛戞澘

鍐崇瓥锛?*鍏变韩榛戞澘 + 鐗堟湰鍖?*锛岃妭鐐规寜闇€璇诲啓銆?

```python
state["shared"]: dict[str, Any]          # 褰撳墠榛戞澘
state["shared_version"]: int            # 鍗曡皟閫掑
state["shared_history"]: list[dict]      # [{seq, node, patch}]
```

瑙勫垯锛?

- 鑺傜偣杩斿洖 `{"shared": {...}}` 鏃讹紝妗嗘灦鍋氭祬鍚堝苟锛宍shared_version` 鍔犱竴锛?


def _route_intake(state: BugFixState) -> str:
    return "end" if state.get("status") == "failed" else "classify"


def _mapped(router, mapping: dict[str, str]):
    """Adapt a ``(router, path_map)`` pair to a framework router.

    The framework router returns the next node name (or ``END``) directly, so
    the historical path-map indirection is resolved here; an unmapped target is
    a hard error instead of a silent stop.
    """

    def route(state):
        target = router(state)
        if target not in mapping:
            raise KeyError(f"unmapped conditional target: {target!r}")
        value = mapping[target]
        return END if value in ("__end__", END) else value

    return route


def build_graph(llm):
    """Assemble and compile the bug-fix loop for a given LLM instance."""
    spec = GraphSpec(
        entry="entry",
        nodes={name: _bind(getattr(nodes, name), llm) for name in _LLM_NODES},
        edges={
            "classify": "locate",
            "locate": "repro",
            "repro": "fix",
            "fix": "verify",
            "gate": END,
            "finalize": END,
            "escalate": END,
        },
        conditional_edges={
            "entry": _mapped(
                nodes.route_entry, {"fix": "intake", "finalize": "finalize", "rework": "locate"}
            ),
            "intake": _mapped(_route_intake, {"end": END, "classify": "classify"}),
            "verify": _mapped(
                nodes.route_verify, {"review": "review", "retry": "locate", "escalate": "escalate"}
            ),
            "review": _mapped(
                nodes.route_review, {"gate": "gate", "retry": "locate", "escalate": "escalate"}
            ),
        },
    )
    return compile_graph(
        spec,
        max_steps=_MAX_STEPS,
        engine=runtime.resolve_engine(),
        # Annotated reducers锛坅rtifacts / log / artifact_manifest 杩藉姞鍨嬶級銆?
        reducers=extract_reducers(BugFixState),
    )
        merged.setdefault(key, value)
    return merged


def load_task(path: str | Path) -> dict:
    """Read a task JSON file, fill defaults and validate field types.

    ``bug`` is only type-checked here; its *presence* is validated by the
    intake node rather than here: an invalid task still opens a thread and
    ends with ``status == "failed"`` (with the reason in ``log``) instead of
    crashing.
    """
    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"task file must contain a JSON object: {path}")
    data.setdefault("repo", ".")
    data.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
    data.setdefault("allow_write", False)
    _check_task_types(data)
    return data


def _sanitize_component(value: str) -> str:
    """Turn arbitrary text into one safe thread-id component."""
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value)
    cleaned = re.sub(r"\.{2,}", "-", cleaned)  # '..' would read as a path escape
    return cleaned[:THREAD_ID_MAX_LEN] or "task"


def new_thread_id(task: dict) -> str:
    base = _sanitize_component(str(task.get("task_id") or "task"))
    stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
    suffix = f"-{stamp}-{uuid.uuid4().hex[:8]}"
    # Keep the whole id within THREAD_ID_MAX_LEN (the suffix is fixed-length).
    return f"{base[: THREAD_ID_MAX_LEN - len(suffix)]}{suffix}"


def _recursion_limit(state: dict) -> int:
    """LangGraph counts super-steps; budget scales with the retry allowance."""
    max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
    return 16 + int(max_attempts) * 6
91:def entry(state: BugFixState) -> dict:
96:def route_entry(state: BugFixState) -> str:
111:        "attempts": state.get("attempts", 0),
112:        "max_attempts": state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS,
250:    artifact = _write_artifact(state, f"repro-{state.get('attempts', 0)}.md", text)
296:    artifact = _write_artifact(state, f"patch-{state.get('attempts', 0)}.diff", patch)
314:    attempts = state.get("attempts", 0)
357:            "attempts": attempts + 1,
368:            "attempts": attempts + 1,
381:            "attempts": attempts + 1,
394:            "attempts": attempts + 1,
457:                    "attempts": attempts + 1,
472:                    "attempts": attempts + 1,
486:                    "attempts": attempts + 1,
505:                    "attempts": attempts + 1,
522:                        "attempts": attempts + 1,
559:                "attempts": attempts + (0 if ok else 1),
570:            "attempts": attempts + 1,
579:            "attempts": attempts + 1,
585:def route_verify(state: BugFixState) -> str:
588:    if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
608:        # A failed review consumes one attempt so the retry cycle always
610:        "attempts": state.get("attempts", 0) + (1 if verdict == "fail" else 0),
615:def route_review(state: BugFixState) -> str:
617:        if state.get("attempts", 0) >= state.get("max_attempts", DEFAULT_MAX_ATTEMPTS):
623:def gate(state: BugFixState) -> dict:
630:def finalize(state: BugFixState) -> dict:
635:            f"- attempts: {state.get('attempts', 0)}",
667:        f"- attempts: {state.get('attempts', 0)}/{state.get('max_attempts', DEFAULT_MAX_ATTEMPTS)}\n"
.bugfix-loop
.github
.pytest_cache
.venv
.vscode
acceptance
docs
examples
logs
opencode-plugin
scripts
src
tests
.env
.env.bak-20261221T104118
.env.example
.gitignore
LICENSE
opencode.json
pyproject.toml
README.md
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'loop_graph_core'

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command ".venv\\Scripts\\python.exe -B -m unittest discover -s tests 2>&1 | Select-Object -Last 10" in E:\_Proj\LangGraphProj\bugfix-loop
exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content docs/.threeforge/tasks/auto-test-debug/design/30-task-spec-dag.md -Encoding UTF8 | Select-Object -Skip 99 -First 23; Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 610 -First 99; Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 622 -First 40; rg -n 'def test|reducer' tests/test_shared_board.py tests/test_task_spec.py; .venv\\Scripts\\python.exe -B -c \"import loop_graph_core.graph as g;from bugfix_loop.state import *;print(g.__file__,g.extract_reducers(BugFixState))\"" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 716ms:
- 鑺傜偣杩斿洖 `{"shared": {...}}` 鏃讹紝妗嗘灦鍋氭祬鍚堝苟锛宍shared_version` 鍔犱竴锛?
  骞舵妸 `{seq, node, patch}` 杩藉姞鍒?`shared_history`
- 鍐茬獊绛栫暐锛氬悗鍐欒鐩栧墠鍐欙紝浣嗗巻鍙蹭繚鐣欙紙鍙洖鏀俱€佸彲瀹¤锛?
- 鍐欏叆涓婇檺锛氭瘡鑺傜偣 patch 搴忓垪鍖栧悗涓嶈秴杩?64 KB锛岃秴杩囧垯鎷掔粷锛堥槻 state 鑶ㄨ儉锛?
- 鍥炴斁锛歚shared_history` 瓒充互閲嶅缓浠讳竴鐗堟湰鐨?`shared`
- 榛樿 DAG 鐨勮妭鐐规殏涓嶅啓榛戞澘锛汸3 鐨勫伐鍏峰惊鐜墠浣跨敤

## 5. 鍏煎涓庤縼绉?

- `schema_version` 缁х画浣跨敤 #7 鐨勬満鍒讹紱鏂板 `shared` 绛夊瓧娈典负鍙€夛紝鏃?state 鍙姞杞?
- `DagSpec` 搴忓垪鍖栬繘 state锛坄state["dag"]`锛夛紝`inspect` 鍙煡鐪嬩换鍔″疄闄呬娇鐢ㄧ殑 DAG
- `task.json` 浠嶆槸鍏ュ彛鏍煎紡锛宍TaskSpec` 鏄唴閮ㄦā鍨?

## 6. 楠屾敹鍒ゆ嵁锛堟潵鑷?#30锛?

- [ ] 鍚屼竴 CLI 瀵逛袱涓笉鍚岄」鐩彲璺戜笉鍚?DAG锛堣褰曞湪 state 閲屽彲鏌ワ級
- [ ] 浠诲姟妯″瀷鏄嫭绔嬬被锛屽瓧娈垫湁绫诲瀷涓庢牎楠岋紝浣?task.json 浠嶅吋瀹?
- [ ] locate 闃舵鑳借嚜涓诲彂璧蜂竴娆?debug probe 骞舵妸 dump 绾冲叆璇佹嵁锛圥3锛?

## 7. 娴嬭瘯璁″垝

- `TaskSpec.from_task_dict` / `to_state` 寰€杩旓紝鏈煡瀛楁淇濈暀
- DAG 鏍￠獙锛氭湭鐭ラ樁娈点€侀噸澶嶈妭鐐广€佸潖杈广€佹湁鍥炶竟鏃?`max_attempts`銆佹棤鍑哄彛
    if max_attempts is not None:
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
            raise ValueError(f"max_attempts must be an int >= 1, got {max_attempts!r}")
        task["max_attempts"] = max_attempts
    thread_id = validate_thread_id(thread_id or new_thread_id(task))
    artifacts_dir = thread_dir(home, thread_id)
    with thread_lock(home, thread_id):
        # ``.lock`` itself lives in this directory and must not count as payload.
        if artifacts_dir.exists() and any(
            child.name != LOCK_FILENAME for child in artifacts_dir.iterdir()
        ):
            raise ValueError(
                f"thread directory already exists and is not empty: {artifacts_dir}; "
                "pick another thread id"
            )
        artifacts_dir.mkdir(parents=True, exist_ok=True)

        state = {
            **task,
            "mode": "fix",
            "attempts": 0,
            "thread_id": thread_id,
            "artifacts_dir": str(artifacts_dir),
            "artifacts": [],
            "log": [],
        }
        # Attribution is written from trusted sources only: a task.json field
        # must never impersonate an OpenCode session (review rev22, M1).
        state.pop("session_id", None)
        recorded_session = _opencode_session_id() if session_id is None else session_id.strip()
        if recorded_session:
            state["session_id"] = recorded_session
        if spec.dag is not None:
            # Persist the actual DAG so inspect / resume use the same graph.
            state["dag"] = spec.dag.to_dict()
        # The plugin compares this absolute path; task repo may stay "." (M5).
        state["project_dir"] = str(Path(task.get("repo") or ".").expanduser().resolve())
        # Checkpoint the thread before the graph runs so a crash mid-invoke
        # still leaves something on disk (overwritten by the failure snapshot).
        save_state(home, thread_id, state)

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            graph = build_graph(llm or get_llm(), dag=spec.dag)
            result = graph.invoke(state, config=config)
            if auto_approve and result.get("status") == "awaiting_approval":
                result = graph.invoke({**result, "mode": "finalize"}, config=config)
        except Exception as exc:
            # The snapshot save happens while the thread lock is still held.
            _save_failure_snapshot(home, thread_id, state, exc)
            raise

        save_state(home, thread_id, result)
    return to_result(result)


def resume(
    thread_id: str,
    approved: bool,
    reason: str = "",
    home: str | Path = ".",
    llm=None,
) -> dict:
    """Human decision on a gated thread: approve 鈫?finalize, reject 鈫?rework."""
    thread_id = validate_thread_id(thread_id)
    # The existence decision lives inside the lock: a concurrent ``run`` may
    # still be initialising this thread (lock held, state not yet written).
    # ``cleanup_if_unused`` removes a freshly created empty thread dir again
    # when there turns out to be no state to resume.
    with thread_lock(home, thread_id, cleanup_if_unused=True):
        state = load_state(home, thread_id)
        if state.get("status") != "awaiting_approval":
            raise ValueError(
                f"thread {thread_id!r} is not awaiting approval "
                f"(status={state.get('status')!r}); nothing to resume"
            )
        # Never trust the persisted path: it may come from another machine/home.
        state["artifacts_dir"] = str(thread_dir(home, thread_id))
        if approved:
            state["mode"] = "finalize"
        else:
            state["mode"] = "rework"
            state["attempts"] = int(state.get("attempts", 0)) + 1
            state["reject_reason"] = reason
            state["verify_ok"] = False
            state["review_verdict"] = ""
            state["review_notes"] = ""
            note = f"rejected by reviewer: {reason}" if reason else "rejected by reviewer"
            previous = str(state.get("verify_output") or "")
            state["verify_output"] = f"{previous}\n{note}".strip()
            # Append-only audit trail; ``reject_reason`` only keeps the latest.
            state["log"] = [*(state.get("log") or []), f"resume: {note}"]

        config = {"recursion_limit": _recursion_limit(state)}
        try:
            graph = build_graph(llm or get_llm(), dag=_dag_from_state(state))
            result = graph.invoke(state, config=config)
        except Exception as exc:
            _save_failure_snapshot(home, thread_id, state, exc)
def gate(state: BugFixState) -> dict:
    return {
        "status": "awaiting_approval",
        "log": ["gate: waiting for human approval (resume with --approve/--reject)"],
    }


def finalize(state: BugFixState) -> dict:
    report = "\n".join(
        [
            f"# Bugfix report: {state.get('task_id', '?')}",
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
    "ok": "楠岃瘉閫氳繃",
    "test_failed": "琛ヤ竵鍚庢祴璇曚粛澶辫触",
    "patch_failed": "琛ヤ竵涓嶅彲搴旂敤",
    "cannot_prove": "鏃犳硶璇佹槑淇锛堟祴璇曚笉鍖哄垎缂洪櫡鎴栫己灏?test_cmd锛?,
    "environment": "楠岃瘉鐜寮傚父锛堥潪浜у搧缂洪櫡锛?,
}


def escalate(state: BugFixState) -> dict:
tests/test_shared_board.py:20:    def test_patches_merge_and_version(self):
tests/test_shared_board.py:29:    def test_replay_rebuilds_any_version(self):
tests/test_shared_board.py:36:    def test_empty_patch_is_a_no_op(self):
tests/test_shared_board.py:42:    def test_oversized_patch_is_rejected(self):
tests/test_shared_board.py:51:    def test_history_is_bounded_but_values_are_not_lost(self):
tests/test_task_spec.py:23:    def test_defaults_match_load_task(self):
tests/test_task_spec.py:30:    def test_unknown_fields_are_kept(self):
tests/test_task_spec.py:35:    def test_invalid_types_are_rejected(self):
tests/test_task_spec.py:41:    def test_dag_is_parsed_and_round_trips(self):
tests/test_task_spec.py:54:    def test_invalid_dag_shapes_are_rejected(self):
tests/test_task_spec.py:65:    def test_default_dag_is_valid(self):
tests/test_task_spec.py:68:    def test_unknown_stage_is_rejected(self):
tests/test_task_spec.py:76:    def test_edge_to_a_missing_node_is_rejected(self):
tests/test_task_spec.py:84:    def test_duplicate_stage_is_rejected(self):
tests/test_task_spec.py:91:    def test_cycle_needs_max_attempts(self):
tests/test_task_spec.py:109:    def test_no_path_to_a_terminal_is_rejected(self):
tests/test_task_spec.py:117:    def test_router_node_must_not_declare_next(self):
tests/test_task_spec.py:125:    def test_router_target_must_exist(self):
E:\_Proj\LangGraphProj\loop-graph-core\src\loop_graph_core\graph\__init__.py {'artifacts': <built-in function add>, 'artifact_manifest': <built-in function add>, 'log': <built-in function add>, 'shared': <function merge_shared at 0x0000022AFDF03A60>}

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "rg -n 'reducer|current.get' ../loop-graph-core/src/loop_graph_core/graph; rg -n 'names.count|_reaches_terminal\\(dag|_has_cycle\\(graph\\)|history\\[-|values: dict =|return dag.entry|spec.max_attempts' src/bugfix_loop; Get-Content src/bugfix_loop/nodes.py | Select-Object -Skip 90 -First 13; rg -n 'max_attempts|PROJECT' src/bugfix_loop/runner.py | Select-Object -First 9" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 496ms:
../loop-graph-core/src/loop_graph_core/graph\__init__.py:28:    extract_reducers,
../loop-graph-core/src/loop_graph_core/graph\__init__.py:59:    "extract_reducers",
../loop-graph-core/src/loop_graph_core/graph\engine.py:52:    reducers: Mapping[str, ReducerFn] | None = None,
../loop-graph-core/src/loop_graph_core/graph\engine.py:69:            reducers=reducers,
../loop-graph-core/src/loop_graph_core/graph\engine.py:84:                reducers=reducers,
../loop-graph-core/src/loop_graph_core/graph\langgraph_engine.py:8:  璋冪敤鍓嶅悗瀹屾垚銆屽叆鍙傛繁鎷疯礉銆乸artial 鏍￠獙銆乺educer 鍚堝苟銆乸hase/events 璁拌处銆嶏紝
../loop-graph-core/src/loop_graph_core/graph\langgraph_engine.py:67:    reducers: Mapping[str, ReducerFn] | None = None,
../loop-graph-core/src/loop_graph_core/graph\langgraph_engine.py:89:                reducers=reducers,
../loop-graph-core/src/loop_graph_core/graph\langgraph_engine.py:141:    reducers: Mapping[str, ReducerFn] | None,
../loop-graph-core/src/loop_graph_core/graph\langgraph_engine.py:158:        merged = merge_state(current, partial, reducers=reducers)
../loop-graph-core/src/loop_graph_core/graph\state.py:1:"""閫氱敤 state 瀹瑰櫒锛氭祬鍚堝苟銆佸彲閫?reducer銆佷笂闄?/ 鏋氫妇 / 鏈煡閿牎楠屻€?
../loop-graph-core/src/loop_graph_core/graph\state.py:6:- 鑺傜偣杩斿洖 partial dict锛宍merge_state` 鎸夐敭鍚堝苟锛堟湁 reducer 鐨勯敭璧?reducer锛夛紝
../loop-graph-core/src/loop_graph_core/graph\state.py:10:- `reducers`锛歚{閿? (鏃у€? 鏂板€? -> 鍚堝苟鍊紏`锛涙病鏈?reducer 鐨勯敭鏄暣閿鐩栥€?
../loop-graph-core/src/loop_graph_core/graph\state.py:11:  TypedDict 閲?`Annotated[T, reducer]` 鐨勫啓娉曞彲鐢?`extract_reducers` 鎻愬彇锛?
../loop-graph-core/src/loop_graph_core/graph\state.py:16:reducer 涓庢湭鐭ラ敭鏍￠獙鍙傝€?bugfix-loop `state.py` / `minigraph.py`銆?
../loop-graph-core/src/loop_graph_core/graph\state.py:71:    reducers: Mapping[str, ReducerFn] | None = None,
../loop-graph-core/src/loop_graph_core/graph\state.py:75:    - 鏈?reducer 鐨勯敭锛氶敭宸插瓨鍦ㄦ椂 `reducer(鏃у€? 鏂板€?`锛屽惁鍒欑洿鎺ュ彇鏂板€硷紱
../loop-graph-core/src/loop_graph_core/graph\state.py:85:        reducer = reducers.get(key) if reducers else None
../loop-graph-core/src/loop_graph_core/graph\state.py:86:        if reducer is not None and key in merged:
../loop-graph-core/src/loop_graph_core/graph\state.py:87:            merged[key] = reducer(merged[key], value)
../loop-graph-core/src/loop_graph_core/graph\state.py:93:def extract_reducers(schema: type) -> dict[str, ReducerFn]:
../loop-graph-core/src/loop_graph_core/graph\state.py:94:    """浠?TypedDict schema 鎻愬彇 `Annotated[T, reducer]` 瀛楁鐨勫綊骞跺嚱鏁般€?
../loop-graph-core/src/loop_graph_core/graph\state.py:96:    涓?bugfix-loop `minigraph._extract_reducers` 鍚屽彛寰勶細鍙 `Annotated` 鍏冩暟鎹噷
../loop-graph-core/src/loop_graph_core/graph\state.py:97:    鍙皟鐢ㄧ殑瀵硅薄锛涙病鏈?reducer 鐨勫瓧娈典笉鍑虹幇銆俿chema 涓嶆槸 TypedDict 鏃惰繑鍥炵┖琛ㄣ€?
../loop-graph-core/src/loop_graph_core/graph\state.py:103:    reducers: dict[str, ReducerFn] = {}
../loop-graph-core/src/loop_graph_core/graph\state.py:108:                    reducers[name] = meta
../loop-graph-core/src/loop_graph_core/graph\state.py:109:    return reducers
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:3:姣忔锛歚phase = current` 鈫?璋冭妭鐐?鈫?娴呭悎骞?/ reducer 鈫?`validate_state` 鈫?璺敱 鈫?姝ユ暟 +1銆?
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:4:鏀寔鏉′欢杈广€佺幆涓庤嚜鐜€乸artial 鍚堝苟銆乺educer銆佹渶澶ф鏁帮紱**涓嶆敮鎸?*骞惰 / 瀛愬浘 / interrupt
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:8:`run_graph` 澧炲姞鍙€?`limits` / `enums` / `allowed_keys` / `reducers` 閫忎紶銆?
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:45:    reducers: Mapping[str, ReducerFn] | None = None,
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:54:    `reducers` 鍙備笌 `merge_state`锛坄events` 涓?`phase` 鐢卞紩鎿庣淮鎶わ紝reducer 瀵瑰畠浠笉鐢熸晥锛夈€?
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:82:            merged = merge_state(merged, partial, reducers=reducers)
../loop-graph-core/src/loop_graph_core/graph\minigraph_engine.py:85:            # events 鐢卞紩鎿庡湪鑺傜偣鎴愬姛鍚庤拷鍔犲苟鐜舰鎴柇锛堜笉浣跨敤璋冪敤鏂?reducer锛夈€?
src/bugfix_loop\graph.py:91:        return dag.entry
src/bugfix_loop\state.py:49:        "history": history[-MAX_SHARED_HISTORY:],
src/bugfix_loop\state.py:55:    values: dict = {}
src/bugfix_loop\runner.py:608:            max_attempts=spec.max_attempts,
src/bugfix_loop\task.py:226:        problems.append(f"duplicate stages: {sorted({n for n in names if names.count(n) > 1})}")
src/bugfix_loop\task.py:258:    if _has_cycle(graph) and max_attempts is None:
src/bugfix_loop\task.py:260:    if dag.nodes and not _reaches_terminal(dag.entry, graph):
def entry(state: BugFixState) -> dict:
    mode = state.get("mode") or "fix"
    return {"mode": mode, "log": [f"entry: mode={mode}"]}


def route_entry(state: BugFixState) -> str:
    return state.get("mode") or "fix"


def intake(state: BugFixState) -> dict:
    problems = []
    if not state.get("bug"):
        problems.append("missing 'bug' description")
86:PROJECT_CONFIG_FILENAME = ".bugfix-loop.toml"
394:    path = Path(repo).expanduser() / PROJECT_CONFIG_FILENAME
401:            f"bugfix-loop: warning: {PROJECT_CONFIG_FILENAME} ignored "
443:    data.setdefault("max_attempts", DEFAULT_MAX_ATTEMPTS)
466:    max_attempts = state.get("max_attempts") or DEFAULT_MAX_ATTEMPTS
467:    return 16 + int(max_attempts) * 6
591:    max_attempts: int | None = None,
608:            max_attempts=spec.max_attempts,
611:    if max_attempts is not None:

codex
宸茬‘璁ら粯璁ゅ浘鐨勪笁绉嶅叆鍙ｅ拰杈规槧灏勪笌鏃х増涓€鑷淬€傞粦鏉胯繖杈瑰彂鐜颁竴涓叧閿樊寮傦紝妗嗘灦鍙宸叉湁閿皟鐢?reducer銆傛垜浼氱敤瀹為檯寮曟搸楠岃瘉棣栨鍐欏叆锛屽啀妫€鏌ュ巻鍙叉埅鏂拰瑁佸壀鍥剧殑鎭㈠琛屼负銆?exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Content src/bugfix_loop/runner.py | Select-Object -Skip 402 -First 24; @'
from bugfix_loop.graph import *
from bugfix_loop.state import *
from bugfix_loop.task import *
d=DagSpec(\"gate\",(DagNode(\"gate\"),))
g=build_graph(None,d)
print([g.invoke({\"mode\":m})[\"status\"] for m in (\"fix\",\"finalize\",\"rework\")])
nodes.gate=lambda s:dict(shared=dict(node=\"gate\",values={\"x\":1}))
print(build_graph(None,d).invoke({})[\"shared\"])
b=None
for i in range(201): b=merge_shared(b,dict(values={str(i):i}))
print(len(b[\"values\"]),len(replay_shared(b)))
for n in [65527,65528]:
 try: print(merge_shared(None,dict(values={\"x\":\"a\"*n}))[\"version\"])
 except ValueError as e: print(e)
d=DagSpec(\"verify\",(DagNode(\"verify\"),DagNode(\"review\"),DagNode(\"gate\"),DagNode(\"escalate\"),DagNode(\"locate\",(\"locate\",))))
print(validate_dag(d,max_attempts=1,router_targets=router_targets()))
'@ | .venv\\Scripts\\python.exe -B -" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 1810ms:
            file=sys.stderr,
        )
        return {}
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ValueError(f"cannot read {path}: {exc}") from exc
    test = data.get("test") or {}
    if not isinstance(test, dict):
        raise ValueError(f"{path}: [test] must be a table")
    config: dict = {}
    for key, field in (("timeout", "test_timeout"), ("repeat", "repeat"), ("adapter", "adapter")):
        if key in test:
            config[field] = test[key]
    if "ignore" in test:
        config["ignore"] = test["ignore"]
    return config


def _apply_project_config(task: dict, config: dict) -> dict:
    """Fill task fields from project config (explicit task fields win)."""
    merged = dict(task)
    for key, value in config.items():
        merged.setdefault(key, value)
['awaiting_approval', 'awaiting_approval', 'awaiting_approval']
{'node': 'gate', 'values': {'x': 1}}
201 200
1
shared patch too large: 65537 bytes > 65536
DagSpec(entry='verify', nodes=(DagNode(stage='verify', next=()), DagNode(stage='review', next=()), DagNode(stage='gate', next=()), DagNode(stage='escalate', next=()), DagNode(stage='locate', next=('locate',))), version=1)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command "Get-Process python | Select-Object Id,CPU,StartTime; rg -n 'approved|status.*done' src/bugfix_loop/runner.py; git status --short" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 474ms:

669:    approved: bool,
689:        if approved:
868:    if state.get("status") != "done":
871:            "only approved, finished threads can be applied"
873:    if state.get("approved") is not True:
875:            f"thread {thread_id!r} is not approved (approved={state.get('approved')!r})"
990:    """Preview, write or revert an approved thread's patch.
 M docs/.threeforge/tasks/auto-test-debug/design/00-iteration-map.md
 M src/bugfix_loop/graph.py
 M src/bugfix_loop/runner.py
 M src/bugfix_loop/state.py
?? docs/.threeforge/tasks/auto-test-debug/design/REVIEW-CODEX-REV31.md
?? src/bugfix_loop/task.py
?? tests/test_shared_board.py
?? tests/test_task_spec.py
   Id      CPU StartTime
   --      --- ---------
 3360 77687.83 2026/12/18 13:01:57
53596    54.30 2026/12/21 15:30:39
53956     0.02 2026/12/21 15:30:39


 exited 1 in 77411ms:
    tempdir = _get_default_tempdir()
              ^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Program Files\Python311\Lib\tempfile.py", line 223, in _get_default_tempdir
    raise FileNotFoundError(_errno.ENOENT,
FileNotFoundError: [Errno 2] No usable temporary directory found in ['C:\\Users\\E_Ye\\AppData\\Local\\Temp', 'C:\\Users\\E_Ye\\AppData\\Local\\Temp', 'C:\\Users\\E_Ye\\AppData\\Local\\Temp', 'C:\\WINDOWS\\Temp', 'c:\\temp', 'c:\\tmp', '\\temp', '\\tmp', 'E:\\_Proj\\LangGraphProj\\bugfix-loop']

----------------------------------------------------------------------
Ran 274 tests in 76.378s

FAILED (errors=180, skipped=56)

exec
"C:\\Program Files\\PowerShell\\7\\pwsh.exe" -Command ".venv\\Scripts\\python.exe -B -m unittest discover -s tests -p test_task_spec.py; .venv\\Scripts\\python.exe -B -m unittest discover -s tests -p test_shared_board.py" in E:\_Proj\LangGraphProj\bugfix-loop
 succeeded in 793ms:
.............
----------------------------------------------------------------------
Ran 13 tests in 0.001s

OK
.....
----------------------------------------------------------------------
Ran 5 tests in 0.002s

OK

codex
# rev31 鍥炲锛?30 P1/P2 路 涓夐敾 B 鑵匡級

**VERDICT: no-go**

榛樿 DAG 閲嶆瀯鍩烘湰绛変环锛屼絾瀛樺湪瀹℃壒缁曡繃銆佹棤鍑哄彛鐜紡妫€銆侀粦鏉块娆″啓鍏ョ粫杩?reducer 绛夐樆鏂棶棰樸€傛柊澧炵殑 18 涓崟娴嬪叏閮ㄩ€氳繃锛屼粛鏈夊叧閿泦鎴愯矾寰勬湭瑕嗙洊銆?
## MUST_FIX

### M1 路 P0 鈥?鑷畾涔?DAG 鍙互缁曡繃浜哄伐瀹℃壒

`src/bugfix_loop/task.py:235鈥?60`  
`src/bugfix_loop/graph.py:91,109鈥?12`  
`src/bugfix_loop/nodes.py:630鈥?50`

鏍￠獙鍏佽 `finalize` 浣滀负鏅€氬叆鍙ｏ紝涔熷厑璁?`gate` 澹版槑鍚庣户銆俙finalize` 浼氱洿鎺ヨ缃?`approved=True`銆乣status="done"`锛屾弧瓒冲悗缁?apply 鐨勫鎵规鏌ャ€?
浠ヤ笅 DAG 鍧囧彲閫氳繃褰撳墠鏍￠獙锛屾棤闇€浜哄伐鎵瑰噯鍗冲彲杩涘叆 finalize銆?
```json
{"entry":"finalize","nodes":[{"stage":"finalize"}]}
```

```json
{"entry":"gate","nodes":[
  {"stage":"gate","next":["finalize"]},
  {"stage":"finalize"}
]}
```

**鍙瘉浼垽鎹?*锛氭湭鎸囧畾 `auto_approve` 涓旀湭缁?approve 鐨勪换鍔★紝涓嶅緱閫氳繃鑷畾涔?DAG 鑾峰緱 `approved=True`銆傜粓姝㈤樁娈典笉寰楀０鏄庢櫘閫氬悗缁э紝finalize 蹇呴』鍙楀鎵瑰叆鍙ｇ害鏉熴€?
### M2 路 P1 鈥?瑁佸壀 DAG 鍚?approve/reject 鍙兘姘镐箙澶辨晥

`src/bugfix_loop/graph.py:84鈥?1`  
`src/bugfix_loop/runner.py:655鈥?56,689鈥?07`

缂哄皯 finalize 鎴?locate 鏃讹紝`_entry_router` 闈欓粯鍥為€€鍒?`dag.entry`銆?
瀹炴祴浠ヤ笅鍚堟硶 DAG锛?
```json
{"entry":"gate","nodes":[{"stage":"gate"}]}
```

| mode | 瀹為檯 status |
|---|---|
| fix | awaiting_approval |
| finalize | awaiting_approval |
| rework | awaiting_approval |

approve銆乺eject銆乤uto_approve 鍧囨棤娉曞畬鎴愰鏈熸搷浣溿€傛洿澶嶆潅鐨勫浘杩樺彲鑳介噸鏂版墽琛屽凡瀹屾垚鐨勯樁娈点€?
**鍙瘉浼垽鎹?*锛氬彲杈?gate 鐨?DAG 蹇呴』鍏峰鏄庣‘鍙敤鐨勬壒鍑嗗強杩斿伐璺緞锛屽惁鍒欏紑绾跨▼鍓嶆嫆缁濄€備笉寰楅潤榛樺洖閫€鍒版櫘閫氬叆鍙ｃ€?
### M3 路 P1 鈥?鑷畾涔夌幆缂哄皯鏄惧紡 max_attempts 浠嶈鎺ュ彈

`src/bugfix_loop/runner.py:414鈥?20,443,603鈥?10`  
`src/bugfix_loop/graph.py:99`  
`src/bugfix_loop/task.py:258`

璁捐 搂3.1 鏄庣‘瑕佹眰鑷畾涔夊洖杈规樉寮忔彁渚?`max_attempts`銆?
褰撳墠 `load_task` 宸茶ˉ榛樿鍊硷紝浠诲姟绾ф牎楠屾棤娉曞尯鍒嗘樉寮忓€煎拰榛樿鍊笺€傞」鐩厤缃篃鏈鍙栬瀛楁锛屾瀯鍥炬椂鍙堢‖缂栫爜 `max_attempts=1`銆?
**鍙瘉浼垽鎹?*锛?
- 鏈彁渚涜嚜瀹氫箟 DAG 鐨勬棫浠诲姟缁х画鎺ュ彈榛樿閲嶈瘯娆℃暟銆?- 鏄惧紡鎻愪氦甯︾幆 DAG锛屼换鍔″強椤圭洰閰嶇疆鍧囨湭鎻愪緵 `max_attempts`锛屽繀椤诲湪绾跨▼鍒涘缓鍓嶆姏 `ValueError`銆?- 椤圭洰鏄惧紡閰嶇疆鏈夋晥鍊煎悗锛岀浉鍚?DAG 搴旈€氳繃鏍￠獙銆?
褰撳墠娴嬭瘯浠呴獙璇佺洿鎺ヨ皟鐢?`validate_dag(..., max_attempts=None)`锛屾病鏈夎鐩?runner 瀹為檯璋冪敤閾俱€?
### M4 路 P1 鈥?瀛樺湪缁堢偣璺緞浠嶅彲鍖呭惈鍙揪鐨勬棤鍑哄彛鐜?
`src/bugfix_loop/task.py:193鈥?04,257鈥?61`

`_reaches_terminal` 鍙瘉鏄庡叆鍙ｅ瓨鍦ㄤ竴鏉￠€氬線缁堢偣鐨勮矾寰勶紝鏃犳硶璇佹槑鍏朵粬鍙揪鍒嗘敮涔熸湁鍑哄彛銆?
浠ヤ笅鍙嶄緥宸插疄娴嬮€氳繃鏍￠獙锛宍max_attempts=1`銆?
```text
entry = verify
verify 鈫?review / locate / escalate
review 鈫?gate / locate / escalate
locate 鈫?locate
gate 鈫?END
escalate 鈫?END
```

涓€鏃﹁繘鍏?locate 鑷幆锛屾棦涓嶄細澧炲姞 attempts锛屼篃涓嶄細鍐嶆妫€鏌ラ噸璇曚笂闄愶紝鍙兘渚濋潬寮曟搸姝ユ暟闄愬埗缁堟銆?
**鍙瘉浼垽鎹?*锛氫笂杩板浘蹇呴』鎶?`ValueError`銆傚缓璁粠缁堢偣鍙嶅悜璁＄畻鍙揪闆嗗悎锛屾鏌ユ墍鏈夊彲杈鹃樁娈碉紝骞剁‘淇濆厑璁哥殑寰幆瀹為檯缁忚繃娑堣€楅噸璇曢绠楃殑璺敱銆?
### M5 路 P1 鈥?榛戞澘棣栨鍐欏叆缁曡繃 reducer 鍜?64KB 闄愬埗

`src/bugfix_loop/runner.py:627鈥?37`  
`src/bugfix_loop/state.py:21鈥?9,123`  
`../loop-graph-core/src/loop_graph_core/graph/state.py:85鈥?9`

`extract_reducers(BugFixState)` **纭疄鑳芥彁鍙?`merge_shared`**銆傞棶棰樺湪浜庢鏋朵粎瀵瑰凡瀛樺湪鐨勯敭鎵ц reducer锛岃€屽垵濮?state 娌℃湁鍒濆鍖?`shared`銆?
閫氳繃瀹為檯缂栬瘧寮曟搸娉ㄥ叆棣栨鑺傜偣鍐欏叆锛屽緱鍒帮細

```python
{"node": "gate", "values": {"x": 1}}
```

缂哄皯 version 鍜?history锛岄娆¤秴闄?patch 鍚屾牱涓嶄細缁忚繃澶у皬妫€鏌ャ€?
**鍙瘉浼垽鎹?*锛?
- 鏂颁换鍔″拰娌℃湁 shared 鐨勬棫 checkpoint锛岄娆″啓鍏ュ悗 `version == 1`锛宧istory 鍖呭惈绗竴鏉?patch銆?- 棣栨鍐欏叆 65537 瀛楄妭蹇呴』鎷掔粷銆?- 绗簩娆″啓鍏ュ悗 `version == 2`锛屼袱娆″啓鍏ュ潎鍙洖鏀俱€?
搴斿湪棣栨鑺傜偣鏇存柊鍓嶅垵濮嬪寲瑙勮寖榛戞澘锛屽苟瑕嗙洊 resume 璺緞銆?
### M6 路 P1 鈥?鍘嗗彶鎴柇鍚庤繛褰撳墠鐗堟湰閮芥棤娉曞畬鏁村洖鏀?
`src/bugfix_loop/state.py:49,53鈥?0`

鍘嗗彶鍙繚鐣欐渶鍚?200 鏉★紝`replay_shared` 姣忔浠庣┖瀛楀吀閲嶅缓锛屽凡鎴柇 patch 涓湭琚鐩栫殑閿案涔呬涪澶便€?
瀹炴祴杩炵画鍐欏叆 201 涓笉鍚岄敭锛?
```python
len(board["values"])       # 201
len(replay_shared(board))  # 200
```

**鍙瘉浼垽鎹?*锛氳秴杩?200 娆″啓鍏ュ悗锛屼粛搴旀弧瓒筹細

```python
replay_shared(board, board["version"]) == board["values"]
```

璁捐瑕佹眰浠绘剰鐗堟湰鍙洖鏀俱€傝嫢鍧氭寔鍐呭瓨鍘嗗彶鏈夌晫锛岄渶瑕佸熀绾垮揩鐓ч厤鍚堝閮ㄥ綊妗ｏ紝鎴栨槑纭缉灏忓洖鏀惧绾︺€備粎澧炲姞鍩虹嚎蹇収鍙兘淇濊瘉淇濈暀绐楀彛鍐呯殑鍥炴斁銆?
### M7 路 P1 鈥?鎭舵剰瓒呴暱 DAG 瑙﹀彂骞虫柟澶嶆潅搴︽牎楠?
`src/bugfix_loop/task.py:119鈥?40,224鈥?29`

閲嶅闃舵妫€娴嬩娇鐢細

```python
{n for n in names if names.count(n) > 1}
```

澶嶆潅搴︿负 O(n虏)銆傜洰鍓嶄粎鏈?10 涓悎娉曢樁娈碉紝鍗村厑璁镐换鎰忛暱搴︾殑 nodes 瀹屾暣瑙ｆ瀽鍚庡啀鎵ц閲嶅鎵弿銆?
**鍙瘉浼垽鎹?*锛氬寘鍚崄涓囦釜閲嶅 stage 鐨勮緭鍏ュ簲蹇€熸姏 `ValueError`锛屼笉鍒涘缓绾跨▼銆傚缓璁湪瑙ｆ瀽鍓嶉檺鍒惰妭鐐规暟閲忋€佸悗缁ф暟閲忥紝骞朵娇鐢ㄩ泦鍚堟垨 Counter 鍋氱嚎鎬ф娴嬨€?
## OPTIONAL

- **O1** `runner.py:627鈥?37`锛氬垵濮?state 浠嶇敱 `**task` 鏋勯€狅紝鏈娇鐢?`TaskSpec.to_state()`銆傛ā鍨嬩笌瀹為檯杩愯褰㈡垚涓ゅ杞崲璺緞锛屽悗缁鏄撲骇鐢熼粯璁ゅ€兼紓绉汇€?- **O2** `runner.py:580鈥?83,643鈥?45`锛氶粯璁?DAG 鏈樉寮忔寔涔呭寲銆傚綋鍓嶉粯璁ゅ浘涓嶅彉鏃舵仮澶嶇瓑浠凤紝鏈潵榛樿鍥惧崌绾у悗锛屾棫浠诲姟鍙兘鎸夋柊鍥炬仮澶嶃€傝璁?搂5 瑕佹眰鍙煡鐪嬩换鍔″疄闄呬娇鐢ㄧ殑 DAG锛屽缓璁寔涔呭寲瑙ｆ瀽鍚庣殑鏈夋晥鍥俱€?- **O3** `state.py:32鈥?5`锛氶敊璇被鍨嬬殑 values 琚綋浣滅┖ patch 闈欓粯蹇界暐銆傚缓璁尯鍒嗗悎娉曠┖鏇存柊涓庢牸寮忛敊璇€?- **O4** `graph.py:84鈥?1`锛氭湭鐭?mode 鐜板湪鍥為€€鍒?entry锛屾棫瀹炵幇浼氬洜鏈槧灏勭洰鏍囨姏閿欍€傚缓璁繚鐣欏師鏈?fail-fast 琛屼负銆?
## NOTES

| 瀹℃煡椤?| 缁撹 |
|---|---|
| DEFAULT_DAG 鑺傜偣銆佹棤鏉′欢杈?| PASS |
| fix / finalize / rework 榛樿鍏ュ彛 | PASS |
| intake / verify / review 璺敱鏄犲皠 | PASS |
| TaskSpec 涓?load_task 鎸囧畾瀛楁榛樿鍊笺€佺被鍨嬫牎楠?| PASS |
| 鏈煡闃舵銆侀噸澶嶉樁娈点€佸潖杈广€乺outer next銆佸鍚庣户銆佺己澶?router 鐩爣 | PASS |
| 鑷畾涔?DAG 鎸佷箙鍖栧強 resume 閲嶅缓 | 闈欐€佹鏌ラ€氳繃锛岃鍓矾鐢卞瓨鍦?M2 |
| reducer 鎻愬彇 | PASS |
| reducer 寮曟搸棣栨鍐欏叆 | FAIL |
| 鐩存帴璋冪敤 reducer 鐨?65536 / 65537 瀛楄妭杈圭晫 | PASS锛屽疄娴?|
| 鍘嗗彶鎴柇鍚庣殑鍥炴斁 | FAIL |

**娴嬭瘯鎵ц缁撴灉**

- `test_task_spec.py`锛?3/13 OK銆?- `test_shared_board.py`锛?/5 OK銆?- 鍏ㄩ噺 unittest锛?74 tests锛?80 errors锛?6 skipped銆傚綋鍓嶅彧璇绘矙绠辨棤娉曞垱寤轰复鏃剁洰褰曪紝鍑虹幇 `No usable temporary directory found`锛屾棤娉曠‘璁ゅ師鍩虹嚎 274 tests OK锛? skip锛夛紝涔熶笉鑳芥嵁姝よ瀹氫唬鐮佸洖褰掋€?
鏈疆浠呭鏌ワ紝鏈慨鏀瑰伐浣滃尯銆?
**鍚堝叆寤鸿锛氬厛淇?M1鈥揗7锛岃ˉ榻?runner銆乺esume 鍜屽疄闄呭紩鎿庨泦鎴愬弽渚嬶紝鍐嶄簬鍙啓鐜澶嶈窇鍏ㄩ噺鍩虹嚎銆?*
tokens used
21,626
# rev31 鍥炲锛?30 P1/P2 路 涓夐敾 B 鑵匡級

**VERDICT: no-go**

榛樿 DAG 閲嶆瀯鍩烘湰绛変环锛屼絾瀛樺湪瀹℃壒缁曡繃銆佹棤鍑哄彛鐜紡妫€銆侀粦鏉块娆″啓鍏ョ粫杩?reducer 绛夐樆鏂棶棰樸€傛柊澧炵殑 18 涓崟娴嬪叏閮ㄩ€氳繃锛屼粛鏈夊叧閿泦鎴愯矾寰勬湭瑕嗙洊銆?
## MUST_FIX

### M1 路 P0 鈥?鑷畾涔?DAG 鍙互缁曡繃浜哄伐瀹℃壒

`src/bugfix_loop/task.py:235鈥?60`  
`src/bugfix_loop/graph.py:91,109鈥?12`  
`src/bugfix_loop/nodes.py:630鈥?50`

鏍￠獙鍏佽 `finalize` 浣滀负鏅€氬叆鍙ｏ紝涔熷厑璁?`gate` 澹版槑鍚庣户銆俙finalize` 浼氱洿鎺ヨ缃?`approved=True`銆乣status="done"`锛屾弧瓒冲悗缁?apply 鐨勫鎵规鏌ャ€?
浠ヤ笅 DAG 鍧囧彲閫氳繃褰撳墠鏍￠獙锛屾棤闇€浜哄伐鎵瑰噯鍗冲彲杩涘叆 finalize銆?
```json
{"entry":"finalize","nodes":[{"stage":"finalize"}]}
```

```json
{"entry":"gate","nodes":[
  {"stage":"gate","next":["finalize"]},
  {"stage":"finalize"}
]}
```

**鍙瘉浼垽鎹?*锛氭湭鎸囧畾 `auto_approve` 涓旀湭缁?approve 鐨勪换鍔★紝涓嶅緱閫氳繃鑷畾涔?DAG 鑾峰緱 `approved=True`銆傜粓姝㈤樁娈典笉寰楀０鏄庢櫘閫氬悗缁э紝finalize 蹇呴』鍙楀鎵瑰叆鍙ｇ害鏉熴€?
### M2 路 P1 鈥?瑁佸壀 DAG 鍚?approve/reject 鍙兘姘镐箙澶辨晥

`src/bugfix_loop/graph.py:84鈥?1`  
`src/bugfix_loop/runner.py:655鈥?56,689鈥?07`

缂哄皯 finalize 鎴?locate 鏃讹紝`_entry_router` 闈欓粯鍥為€€鍒?`dag.entry`銆?
瀹炴祴浠ヤ笅鍚堟硶 DAG锛?
```json
{"entry":"gate","nodes":[{"stage":"gate"}]}
```

| mode | 瀹為檯 status |
|---|---|
| fix | awaiting_approval |
| finalize | awaiting_approval |
| rework | awaiting_approval |

approve銆乺eject銆乤uto_approve 鍧囨棤娉曞畬鎴愰鏈熸搷浣溿€傛洿澶嶆潅鐨勫浘杩樺彲鑳介噸鏂版墽琛屽凡瀹屾垚鐨勯樁娈点€?
**鍙瘉浼垽鎹?*锛氬彲杈?gate 鐨?DAG 蹇呴』鍏峰鏄庣‘鍙敤鐨勬壒鍑嗗強杩斿伐璺緞锛屽惁鍒欏紑绾跨▼鍓嶆嫆缁濄€備笉寰楅潤榛樺洖閫€鍒版櫘閫氬叆鍙ｃ€?
### M3 路 P1 鈥?鑷畾涔夌幆缂哄皯鏄惧紡 max_attempts 浠嶈鎺ュ彈

`src/bugfix_loop/runner.py:414鈥?20,443,603鈥?10`  
`src/bugfix_loop/graph.py:99`  
`src/bugfix_loop/task.py:258`

璁捐 搂3.1 鏄庣‘瑕佹眰鑷畾涔夊洖杈规樉寮忔彁渚?`max_attempts`銆?
褰撳墠 `load_task` 宸茶ˉ榛樿鍊硷紝浠诲姟绾ф牎楠屾棤娉曞尯鍒嗘樉寮忓€煎拰榛樿鍊笺€傞」鐩厤缃篃鏈鍙栬瀛楁锛屾瀯鍥炬椂鍙堢‖缂栫爜 `max_attempts=1`銆?
**鍙瘉浼垽鎹?*锛?
- 鏈彁渚涜嚜瀹氫箟 DAG 鐨勬棫浠诲姟缁х画鎺ュ彈榛樿閲嶈瘯娆℃暟銆?- 鏄惧紡鎻愪氦甯︾幆 DAG锛屼换鍔″強椤圭洰閰嶇疆鍧囨湭鎻愪緵 `max_attempts`锛屽繀椤诲湪绾跨▼鍒涘缓鍓嶆姏 `ValueError`銆?- 椤圭洰鏄惧紡閰嶇疆鏈夋晥鍊煎悗锛岀浉鍚?DAG 搴旈€氳繃鏍￠獙銆?
褰撳墠娴嬭瘯浠呴獙璇佺洿鎺ヨ皟鐢?`validate_dag(..., max_attempts=None)`锛屾病鏈夎鐩?runner 瀹為檯璋冪敤閾俱€?
### M4 路 P1 鈥?瀛樺湪缁堢偣璺緞浠嶅彲鍖呭惈鍙揪鐨勬棤鍑哄彛鐜?
`src/bugfix_loop/task.py:193鈥?04,257鈥?61`

`_reaches_terminal` 鍙瘉鏄庡叆鍙ｅ瓨鍦ㄤ竴鏉￠€氬線缁堢偣鐨勮矾寰勶紝鏃犳硶璇佹槑鍏朵粬鍙揪鍒嗘敮涔熸湁鍑哄彛銆?
浠ヤ笅鍙嶄緥宸插疄娴嬮€氳繃鏍￠獙锛宍max_attempts=1`銆?
```text
entry = verify
verify 鈫?review / locate / escalate
review 鈫?gate / locate / escalate
locate 鈫?locate
gate 鈫?END
escalate 鈫?END
```

涓€鏃﹁繘鍏?locate 鑷幆锛屾棦涓嶄細澧炲姞 attempts锛屼篃涓嶄細鍐嶆妫€鏌ラ噸璇曚笂闄愶紝鍙兘渚濋潬寮曟搸姝ユ暟闄愬埗缁堟銆?
**鍙瘉浼垽鎹?*锛氫笂杩板浘蹇呴』鎶?`ValueError`銆傚缓璁粠缁堢偣鍙嶅悜璁＄畻鍙揪闆嗗悎锛屾鏌ユ墍鏈夊彲杈鹃樁娈碉紝骞剁‘淇濆厑璁哥殑寰幆瀹為檯缁忚繃娑堣€楅噸璇曢绠楃殑璺敱銆?
### M5 路 P1 鈥?榛戞澘棣栨鍐欏叆缁曡繃 reducer 鍜?64KB 闄愬埗

`src/bugfix_loop/runner.py:627鈥?37`  
`src/bugfix_loop/state.py:21鈥?9,123`  
`../loop-graph-core/src/loop_graph_core/graph/state.py:85鈥?9`

`extract_reducers(BugFixState)` **纭疄鑳芥彁鍙?`merge_shared`**銆傞棶棰樺湪浜庢鏋朵粎瀵瑰凡瀛樺湪鐨勯敭鎵ц reducer锛岃€屽垵濮?state 娌℃湁鍒濆鍖?`shared`銆?
閫氳繃瀹為檯缂栬瘧寮曟搸娉ㄥ叆棣栨鑺傜偣鍐欏叆锛屽緱鍒帮細

```python
{"node": "gate", "values": {"x": 1}}
```

缂哄皯 version 鍜?history锛岄娆¤秴闄?patch 鍚屾牱涓嶄細缁忚繃澶у皬妫€鏌ャ€?
**鍙瘉浼垽鎹?*锛?
- 鏂颁换鍔″拰娌℃湁 shared 鐨勬棫 checkpoint锛岄娆″啓鍏ュ悗 `version == 1`锛宧istory 鍖呭惈绗竴鏉?patch銆?- 棣栨鍐欏叆 65537 瀛楄妭蹇呴』鎷掔粷銆?- 绗簩娆″啓鍏ュ悗 `version == 2`锛屼袱娆″啓鍏ュ潎鍙洖鏀俱€?
搴斿湪棣栨鑺傜偣鏇存柊鍓嶅垵濮嬪寲瑙勮寖榛戞澘锛屽苟瑕嗙洊 resume 璺緞銆?
### M6 路 P1 鈥?鍘嗗彶鎴柇鍚庤繛褰撳墠鐗堟湰閮芥棤娉曞畬鏁村洖鏀?
`src/bugfix_loop/state.py:49,53鈥?0`

鍘嗗彶鍙繚鐣欐渶鍚?200 鏉★紝`replay_shared` 姣忔浠庣┖瀛楀吀閲嶅缓锛屽凡鎴柇 patch 涓湭琚鐩栫殑閿案涔呬涪澶便€?
瀹炴祴杩炵画鍐欏叆 201 涓笉鍚岄敭锛?
```python
len(board["values"])       # 201
len(replay_shared(board))  # 200
```

**鍙瘉浼垽鎹?*锛氳秴杩?200 娆″啓鍏ュ悗锛屼粛搴旀弧瓒筹細

```python
replay_shared(board, board["version"]) == board["values"]
```

璁捐瑕佹眰浠绘剰鐗堟湰鍙洖鏀俱€傝嫢鍧氭寔鍐呭瓨鍘嗗彶鏈夌晫锛岄渶瑕佸熀绾垮揩鐓ч厤鍚堝閮ㄥ綊妗ｏ紝鎴栨槑纭缉灏忓洖鏀惧绾︺€備粎澧炲姞鍩虹嚎蹇収鍙兘淇濊瘉淇濈暀绐楀彛鍐呯殑鍥炴斁銆?
### M7 路 P1 鈥?鎭舵剰瓒呴暱 DAG 瑙﹀彂骞虫柟澶嶆潅搴︽牎楠?
`src/bugfix_loop/task.py:119鈥?40,224鈥?29`

閲嶅闃舵妫€娴嬩娇鐢細

```python
{n for n in names if names.count(n) > 1}
```

澶嶆潅搴︿负 O(n虏)銆傜洰鍓嶄粎鏈?10 涓悎娉曢樁娈碉紝鍗村厑璁镐换鎰忛暱搴︾殑 nodes 瀹屾暣瑙ｆ瀽鍚庡啀鎵ц閲嶅鎵弿銆?
**鍙瘉浼垽鎹?*锛氬寘鍚崄涓囦釜閲嶅 stage 鐨勮緭鍏ュ簲蹇€熸姏 `ValueError`锛屼笉鍒涘缓绾跨▼銆傚缓璁湪瑙ｆ瀽鍓嶉檺鍒惰妭鐐规暟閲忋€佸悗缁ф暟閲忥紝骞朵娇鐢ㄩ泦鍚堟垨 Counter 鍋氱嚎鎬ф娴嬨€?
## OPTIONAL

- **O1** `runner.py:627鈥?37`锛氬垵濮?state 浠嶇敱 `**task` 鏋勯€狅紝鏈娇鐢?`TaskSpec.to_state()`銆傛ā鍨嬩笌瀹為檯杩愯褰㈡垚涓ゅ杞崲璺緞锛屽悗缁鏄撲骇鐢熼粯璁ゅ€兼紓绉汇€?- **O2** `runner.py:580鈥?83,643鈥?45`锛氶粯璁?DAG 鏈樉寮忔寔涔呭寲銆傚綋鍓嶉粯璁ゅ浘涓嶅彉鏃舵仮澶嶇瓑浠凤紝鏈潵榛樿鍥惧崌绾у悗锛屾棫浠诲姟鍙兘鎸夋柊鍥炬仮澶嶃€傝璁?搂5 瑕佹眰鍙煡鐪嬩换鍔″疄闄呬娇鐢ㄧ殑 DAG锛屽缓璁寔涔呭寲瑙ｆ瀽鍚庣殑鏈夋晥鍥俱€?- **O3** `state.py:32鈥?5`锛氶敊璇被鍨嬬殑 values 琚綋浣滅┖ patch 闈欓粯蹇界暐銆傚缓璁尯鍒嗗悎娉曠┖鏇存柊涓庢牸寮忛敊璇€?- **O4** `graph.py:84鈥?1`锛氭湭鐭?mode 鐜板湪鍥為€€鍒?entry锛屾棫瀹炵幇浼氬洜鏈槧灏勭洰鏍囨姏閿欍€傚缓璁繚鐣欏師鏈?fail-fast 琛屼负銆?
## NOTES

| 瀹℃煡椤?| 缁撹 |
|---|---|
| DEFAULT_DAG 鑺傜偣銆佹棤鏉′欢杈?| PASS |
| fix / finalize / rework 榛樿鍏ュ彛 | PASS |
| intake / verify / review 璺敱鏄犲皠 | PASS |
| TaskSpec 涓?load_task 鎸囧畾瀛楁榛樿鍊笺€佺被鍨嬫牎楠?| PASS |
| 鏈煡闃舵銆侀噸澶嶉樁娈点€佸潖杈广€乺outer next銆佸鍚庣户銆佺己澶?router 鐩爣 | PASS |
| 鑷畾涔?DAG 鎸佷箙鍖栧強 resume 閲嶅缓 | 闈欐€佹鏌ラ€氳繃锛岃鍓矾鐢卞瓨鍦?M2 |
| reducer 鎻愬彇 | PASS |
| reducer 寮曟搸棣栨鍐欏叆 | FAIL |
| 鐩存帴璋冪敤 reducer 鐨?65536 / 65537 瀛楄妭杈圭晫 | PASS锛屽疄娴?|
| 鍘嗗彶鎴柇鍚庣殑鍥炴斁 | FAIL |

**娴嬭瘯鎵ц缁撴灉**

- `test_task_spec.py`锛?3/13 OK銆?- `test_shared_board.py`锛?/5 OK銆?- 鍏ㄩ噺 unittest锛?74 tests锛?80 errors锛?6 skipped銆傚綋鍓嶅彧璇绘矙绠辨棤娉曞垱寤轰复鏃剁洰褰曪紝鍑虹幇 `No usable temporary directory found`锛屾棤娉曠‘璁ゅ師鍩虹嚎 274 tests OK锛? skip锛夛紝涔熶笉鑳芥嵁姝よ瀹氫唬鐮佸洖褰掋€?
鏈疆浠呭鏌ワ紝鏈慨鏀瑰伐浣滃尯銆?
**鍚堝叆寤鸿锛氬厛淇?M1鈥揗7锛岃ˉ榻?runner銆乺esume 鍜屽疄闄呭紩鎿庨泦鎴愬弽渚嬶紝鍐嶄簬鍙啓鐜澶嶈窇鍏ㄩ噺鍩虹嚎銆?*
