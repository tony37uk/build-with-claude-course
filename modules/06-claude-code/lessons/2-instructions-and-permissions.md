# 2. Instructions and permissions

Two questions shape how Claude Code behaves. What has it been **told**? And what is it **allowed** to do?

## Told: CLAUDE.md

`CLAUDE.md` is read at the start of every session. There can be several:

| File | Who it is for |
|---|---|
| A managed file, set by IT | Everyone in the organisation |
| `~/.claude/CLAUDE.md` | You, in every project |
| `./CLAUDE.md` or `./.claude/CLAUDE.md` | Everyone on this project, through Git |
| `./CLAUDE.local.md` | You, in this project. Do not commit it |
| `CLAUDE.md` in a subfolder | Loaded when Claude works with files there |

**They add up.** All of them are loaded, from the broadest to the most specific. Nothing is switched off. If two disagree, Claude may follow either, so remove the conflict.

**Keep it short.** Aim for under 200 lines. Put in what Claude cannot guess and needs every time:

| Include | Leave out |
|---|---|
| How to run the tests | "Write clean code" |
| Rules that differ from the usual | What Claude can see by reading the code |
| Why a strange decision was made | Long procedures (use a Skill) |
| Where things are | Passwords. Ever |

A good test for each line: **would Claude get something wrong without it?** If not, delete it.

If an instruction is ignored, run `/context` to check that the file was loaded. Then look for conflicts, vague wording or a file that is too long.

## Allowed: permissions

Rules in `settings.json` decide what happens when Claude wants to use a tool:

```json
{
  "permissions": {
    "allow": ["Bash(python -m pytest *)", "Bash(git diff *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)"]
  }
}
```

**Deny beats ask, and ask beats allow**, whichever file they are in.

The **permission mode** sets what happens the rest of the time:

| Mode | Runs without asking | Use it for |
|---|---|---|
| `default` (shown as Manual, or `manual` on the command line) | Reading | Sensitive work |
| `acceptEdits` | Reading, and editing files | Work that you are watching |
| `plan` | Reading only | Deciding what to do |
| `auto` | Most things, with a safety check on each | Longer tasks |
| `dontAsk` | Only what you allowed. Refuses the rest | Scripts |
| `bypassPermissions` | Everything | A throwaway container only |

Press Shift+Tab to change mode. On many recent installations, `auto` is the starting mode, so check which one you are in.

**Deny rules work in every mode**, even `bypassPermissions`.

## Told or allowed?

> If breaking the rule would be annoying, put it in `CLAUDE.md`.
> If it would be serious, use a permission or a hook.

## Which settings win?

Module 2 covered this. From strongest to weakest: managed, command line, local, project, user. Single settings replace each other. Permission lists join together.

## Check yourself

The project's `CLAUDE.md` says "Use tabs", and your personal one says "Use spaces". Which does Claude follow?

<details><summary>Answer</summary>

You cannot be sure. Both are loaded, and neither overrides the other. Remove yours for this project or agree a rule with the team. Better still, let a code formatter decide, and run it from a hook.
</details>

**Official docs:** [CLAUDE.md and memory](https://code.claude.com/docs/en/memory) · [Permission modes](https://code.claude.com/docs/en/permission-modes)

Next: [3. Extending Claude Code](3-extending.md)
