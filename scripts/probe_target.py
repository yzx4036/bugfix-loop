"""Manual VS Code debugging target (see issue #20).

Open this file in VS Code, set a breakpoint on the ``value`` line, choose the
"bugfix-loop: Python" launch configuration and press F5.  Expected session:

1. stops on the ``value`` line with ``n = 21`` in the variables panel,
2. Step Over -> ``value = 42``,
3. Continue -> uncaught ``ZeroDivisionError``.

It is intentionally not a test: it exists to verify the debugger wiring.
"""


def boom(n):
    value = n * 2
    return 1 / 0


if __name__ == "__main__":
    boom(21)
