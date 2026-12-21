/**
 * @jsxImportSource @opentui/solid
 *
 * bugfix-loop status sidebar for OpenCode's TUI (issue #25).
 *
 * Data flow: state.json -> collector (mtime-cached, polled every
 * `pollIntervalMs`, 10s by default) -> session-keyed store -> sidebar slot.
 *
 * Isolation (attribution.js): only threads of the current session family are
 * shown; unrecorded threads appear only in a root session of their project.
 *
 * Keys: alt+j / alt+k select the next / previous task, alt+b opens its
 * details, escape closes the panel.
 */
import { Plugin } from "@opencode/plugin/tui";
import {
  For,
  Show,
  createEffect,
  createMemo,
  createSignal,
  onCleanup,
  onMount,
} from "solid-js";

import { attributeTask } from "./attribution.js";
import { scanThreadsCached } from "./collector.js";
import { MAX_TASKS_LIMIT, normalizeOptions, resolveHome } from "./config.js";
import { createPoller } from "./scheduler.js";
import { PROJECT_SESSION, createStore, upsertTask } from "./store.js";
import {
  applyCollapsed,
  moveSelection,
  sessionView,
  visibleTasks,
} from "./view.js";

/** Threads older than this are dropped from the sidebar. */
const TASK_MAX_AGE_MS = 24 * 60 * 60 * 1000;

const STAGE_COLOR: Record<string, string> = {
  done: "green",
  failed: "red",
  awaiting_approval: "yellow",
  gate: "yellow",
  verify: "cyan",
  review: "magenta",
  fix: "blue",
  locate: "blue",
  repro: "blue",
  running: "blue",
};

function shortThread(threadID: string): string {
  const value = String(threadID ?? "");
  return value.length > 18 ? `${value.slice(0, 18)}…` : value;
}

function Sidebar(props: {
  sessionID: string;
  root: string;
  store: ReturnType<typeof createStore>;
  options: ReturnType<typeof normalizeOptions>;
  projectDir: string;
  selected: string | null;
  collapsed: Record<string, boolean>;
  setActive: (value: { sessionID: string; root: string } | null) => void;
}) {
  // The keymap commands act on whatever the sidebar currently shows; this
  // registration disappears with the component (rev26 M3).
  createEffect(() =>
    props.setActive({ sessionID: props.sessionID, root: props.root }),
  );
  onCleanup(() => props.setActive(null));
  const model = createMemo(() =>
    applyCollapsed(
      sessionView(props.store, {
        sessionID: props.sessionID,
        root: props.root,
        projectDir: props.projectDir,
        options: props.options,
      }),
      props.collapsed,
      props.options.defaultCollapsed,
    ),
  );

  return (
    <Show when={model().total > 0}>
      <box flexDirection="column" paddingY={1}>
        <text fg="gray">
          bugfix ({model().total}) · alt+j/k select · alt+b details
        </text>
        <For each={model().groups}>
          {(group) => (
            <box flexDirection="column">
              <text fg="gray">
                {group.collapsed ? "▶" : "▼"} {group.label} ({group.count})
              </text>
              <For each={group.tasks}>
                {(task) => (
                  <text
                    fg={
                      props.selected === task.thread_id
                        ? "yellow"
                        : STAGE_COLOR[task.stage] ?? "gray"
                    }
                  >
                    {props.selected === task.thread_id ? "▶ " : "  "}
                    {shortThread(task.thread_id)} {task.stage}
                  </text>
                )}
              </For>
              <Show when={group.hidden > 0}>
                <text fg="gray">  … {group.hidden} more</text>
              </Show>
            </box>
          )}
        </For>
      </box>
    </Show>
  );
}

function Details(props: {
  sessionID: string;
  root: string;
  store: ReturnType<typeof createStore>;
  options: ReturnType<typeof normalizeOptions>;
  projectDir: string;
  selected: string | null;
  panel: { focus: () => void };
}) {
  // Take keyboard focus so the host's Escape handling reaches this panel.
  onMount(() => props.panel.focus());
  const options = createMemo(() => ({ ...props.options, maxTasks: MAX_TASKS_LIMIT }));
  const model = createMemo(() =>
    sessionView(props.store, {
      sessionID: props.sessionID,
      root: props.root,
      projectDir: props.projectDir,
      options: options(),
    }),
  );
  const selectedTask = createMemo(() => {
    const items = visibleTasks(model());
    return items.find((item) => item.task.thread_id === props.selected)?.task ?? null;
  });
  return (
    <box flexDirection="column" paddingX={1}>
      <text fg="gray">
        bugfix-loop · {props.sessionID.slice(0, 12)} · alt+j/k select · esc closes
      </text>
      <Show
        when={selectedTask()}
        fallback={
          <box flexDirection="column">
            <Show when={model().total === 0}>
              <text fg="gray">no tasks for this session</text>
            </Show>
            <For each={model().groups}>
              {(group) => (
                <box flexDirection="column" paddingY={1}>
                  <text fg="gray">
                    {group.label} ({group.count})
                  </text>
                  <For each={group.tasks}>
                    {(task) => (
                      <text
                        fg={
                          props.selected === task.thread_id
                            ? "yellow"
                            : STAGE_COLOR[task.stage] ?? "gray"
                        }
                      >
                        {props.selected === task.thread_id ? "▶ " : "  "}
                        {task.thread_id} [{task.stage}]
                      </text>
                    )}
                  </For>
                </box>
              )}
            </For>
          </box>
        }
      >
        {(task) => (
          <box flexDirection="column" paddingY={1}>
            <For each={Object.entries(task())}>
              {([key, value]) => (
                <text>
                  <b>{key}</b>: {String(value)}
                </text>
              )}
            </For>
          </box>
        )}
      </Show>
    </box>
  );
}

export default Plugin.define({
  id: "bugfix-loop",
  setup(context) {
    const options = normalizeOptions(context.options);
    const projectDir = context.location?.directory ?? "";
    const home = resolveHome(options, { projectDir });
    const [tasks, setTasks] = context.storage.store("bugfix-loop.tasks", {
      initial: createStore(),
    });
    const [selected, setSelected] = createSignal<string | null>(null);
    const [collapsed, setCollapsed] = createSignal<Record<string, boolean>>({});
    const [active, setActive] = createSignal<{ sessionID: string; root: string } | null>(null);
    const cache = new Map();

    const poller = createPoller({
      intervalMs: options.pollIntervalMs,
      tick: async () => {
        const scanned = scanThreadsCached(home, cache);
        const cutoff = Date.now() - TASK_MAX_AGE_MS;
        const fresh = scanned.filter((task) => {
          const stamp = Date.parse(task.updated_at);
          return Number.isFinite(stamp) && stamp >= cutoff;
        });
        const sessions = context.data.session.list();
        const rootOf = (id: string) => context.data.session.root(id);
        // Rebuild from the scan: the store is a projection of the disk, so a
        // thread that expired or moved buckets cannot linger (rev22 M2/M3).
        let next = createStore();
        for (const task of fresh) {
          const where = attributeTask(task, { sessions, rootOf });
          next = upsertTask(
            next,
            where?.sessionID ?? PROJECT_SESSION,
            where?.subagentID ?? (task.project_dir || task.repo || "unknown"),
            task,
          );
        }
        if (JSON.stringify(tasks) === JSON.stringify(next)) {
          return; // no change: skip the setter (and its persisted write)
        }
        await setTasks((draft) => {
          for (const key of Object.keys(draft)) {
            delete draft[key];
          }
          Object.assign(draft, next);
        });
      },
    });
    poller.start();

    /** The session's view before collapsing (the sidebar's data model). */
    function currentModel() {
      const current = active();
      if (!current) {
        return { groups: [], total: 0 };
      }
      return sessionView(tasks, {
        sessionID: current.sessionID,
        root: current.root,
        projectDir,
        options,
      });
    }

    /** Flattened visible tasks (selector order, collapsed groups excluded). */
    function currentItems() {
      return visibleTasks(
        applyCollapsed(currentModel(), collapsed(), options.defaultCollapsed),
      );
    }

    const releaseSidebar = context.ui.slot({
      append: "sidebar.content",
      render: (input) => (
        <Sidebar
          sessionID={input.sessionID}
          root={context.data.session.root(input.sessionID)}
          store={tasks}
          options={options}
          projectDir={projectDir}
          selected={selected()}
          collapsed={collapsed()}
          setActive={setActive}
        />
      ),
    });

    const releasePanel = context.ui.slot({
      append: "session.panel",
      render: (input) => (
        <Show when={input.name === "bugfix-details"}>
          <Details
            sessionID={input.sessionID}
            root={context.data.session.root(input.sessionID)}
            store={tasks}
            options={options}
            projectDir={projectDir}
            selected={selected()}
            panel={input}
          />
        </Show>
      ),
    });

    context.keymap.layer(() => ({
      commands: [
        {
          id: "bugfix.next",
          title: "bugfix-loop: select next task",
          group: "bugfix",
          bind: "alt+j",
          enabled: () => currentItems().length > 0,
          run: () => setSelected((prev) => moveSelection(currentItems(), prev, 1)),
        },
        {
          id: "bugfix.prev",
          title: "bugfix-loop: select previous task",
          group: "bugfix",
          bind: "alt+k",
          enabled: () => currentItems().length > 0,
          run: () => setSelected((prev) => moveSelection(currentItems(), prev, -1)),
        },
        {
          id: "bugfix.toggle-group",
          title: "bugfix-loop: collapse/expand group",
          group: "bugfix",
          bind: "alt+o",
          enabled: () => currentModel().groups.length > 0,
          run: () => {
            const groups = currentModel().groups;
            const isCollapsed = (id: string) =>
              collapsed()[id] ?? options.defaultCollapsed;
            const selectedGroup = groups.find((group) =>
              group.tasks.some((task) => task.thread_id === selected()),
            );
            if (selectedGroup) {
              setCollapsed((prev) => ({
                ...prev,
                [selectedGroup.id]: !isCollapsed(selectedGroup.id),
              }));
            } else {
              // nothing selected: flip every group
              setCollapsed(
                Object.fromEntries(groups.map((group) => [group.id, !isCollapsed(group.id)])),
              );
            }
          },
        },
        {
          id: "bugfix.details",
          title: "bugfix-loop: task details",
          group: "bugfix",
          bind: "alt+b",
          enabled: () => active() !== null,
          run: () => {
            context.ui.panel.open("bugfix-details");
          },
        },
        {
          // The host owns the panel layout, so closing is ours to bind.
          id: "bugfix.close-panel",
          title: "bugfix-loop: close details",
          group: "bugfix",
          bind: "escape",
          // panel.current() is reactive: no local flag to drift (rev25 M3).
          enabled: () => context.ui.panel.current()?.name === "bugfix-details",
          run: () => {
            context.ui.panel.close();
          },
        },
      ],
    }));

    return () => {
      poller.stop();
      releaseSidebar?.();
      releasePanel?.();
    };
  },
});
