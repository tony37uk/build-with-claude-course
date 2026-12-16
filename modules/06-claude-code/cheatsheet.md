# Module 6 revision sheet

*Last checked 16 December 2026*

## Where things go

| Need | Use |
|---|---|
| Always know | `CLAUDE.md` |
| Know for certain files | Rule with `paths` |
| Know sometimes, or a procedure | Skill |
| Keep clutter out | Subagent |
| Must happen every time | Hook |
| Reach another system | MCP |
| Share across projects | Plugin |
| Nobody may switch it off | Managed settings |

## Sessions

New task: `/clear`. Same task, long session: `/compact`. Wrong path: `/rewind`. What is loaded? `/context`.

## Permissions

Deny beats ask beats allow, in every mode.

| Mode | For |
|---|---|
| `plan` | Deciding |
| `default` | Sensitive work |
| `acceptEdits` | Work you are watching |
| `auto` | Longer tasks |
| `dontAsk` | Scripts |
| `bypassPermissions` | Throwaway containers only |

## Hook exit codes

**0** no objection · **2** block · **anything else** the hook failed, and the action normally goes ahead

## Traps

1. `CLAUDE.md` files add up. They do not override each other.
2. `CLAUDE.md` guides. It does not enforce.
3. A hook that exits with 1 blocks nothing.
4. `PostToolUse` is too late to prevent anything.
5. Things said only in the chat can be lost after `/compact`.
6. In headless mode nobody can approve, so decide beforehand.
7. A web session does not have your uncommitted files or personal settings.
