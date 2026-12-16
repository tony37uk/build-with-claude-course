# 3. Extending Claude Code

There are several ways to extend it. Each answers a different need.

| You want | Use | It loads |
|---|---|---|
| Something Claude should always know | `CLAUDE.md` | Every session |
| Advice for certain files only | A **rule** in `.claude/rules/` | When Claude works with matching files |
| A procedure or reference, now and then | A **Skill** | When it is used |
| A side job kept out of your conversation | A **subagent** | In its own context |
| Something that must happen every time | A **hook** | It runs outside the conversation |
| Access to another system | An **MCP server** | Names first, details when needed |
| All of this, in many projects | A **plugin** | Depends on what is inside |

## Let problems lead you

Do not set up everything on the first day. Add each when you feel the need:

| When this happens | Add |
|---|---|
| Claude gets the same thing wrong twice | A line in `CLAUDE.md` |
| You paste the same steps for the third time | A Skill |
| Searching fills up your conversation | A subagent |
| A step is sometimes forgotten | A hook |
| You copy data from another system | An MCP server |
| A second project needs the same setup | A plugin |

## Skills

A folder with a `SKILL.md` file:

```markdown
---
name: release
description: Prepare a new release, with tests, version number, changelog and tag.
disable-model-invocation: true
---

Prepare release $ARGUMENTS.

1. Run all the tests. If any fail, stop and show them.
2. ...
```

- It lives in `.claude/skills/release/SKILL.md`, and you run it with `/release 2.1.0`.
- **The description decides when Claude uses it.** Say what it does and when it applies.
- `disable-model-invocation: true` means only a person can start it. Use this for anything with side effects.
- Keep `SKILL.md` under 500 lines. Put long reference material in other files in the folder, and mention them.

You may also see *slash commands* in `.claude/commands/`. They still work, but Skills do the same and more, so use Skills for new work.

## Rules

A Markdown file that can apply to certain files only:

```markdown
---
paths:
  - "tests/**"
---

Name each test after the behaviour it checks.
```

Without `paths`, a rule loads in every session.

## Hooks

A hook runs your program at a fixed moment. It receives details as JSON and answers with its exit code:

| Exit code | Meaning |
|---|---|
| 0 | No objection. The normal permission rules still apply |
| **2** | **Block it**, and show Claude what you wrote to standard error |
| Any other | The hook itself failed. **The action normally goes ahead** |

That last row is a common trap. A guard that crashes, or exits with 1, blocks nothing. Catch errors and exit with 2.

Only some moments can be blocked. `PreToolUse` can. `PostToolUse` cannot, as the tool has already run.

**A pattern is not a wall.** A hook that looks for `rm -rf` can be missed by the same thing written another way. Use hooks to catch mistakes. For real protection, combine them with deny rules, a sandbox and limited access.

## Sharing with your team

| Share through | When |
|---|---|
| The project's Git repository (`.claude/`, `CLAUDE.md`, `.mcp.json`) | One project |
| A plugin | Several projects or teams |
| Managed settings | Rules that nobody may switch off |

A plugin bundles Skills, hooks, subagents and MCP servers. Its Skills carry its name, as in `/team-tools:release`, so they do not clash with yours. Plugins can run code on your computer, so install only those you trust.

## Check yourself

A team wants every file formatted after Claude edits it. A colleague adds "Always run the formatter" to `CLAUDE.md`. It works most of the time. What is better?

<details><summary>Answer</summary>

A `PostToolUse` hook that matches `Edit|Write` and runs the formatter. It runs every time, costs no tokens, and needs no decision from Claude. `PostToolUse` is right here, as there must be an edit before there is something to format.
</details>

**Official docs:** [Extend Claude Code](https://code.claude.com/docs/en/features-overview) · [Hooks](https://code.claude.com/docs/en/hooks) · [Skills](https://code.claude.com/docs/en/skills)

Now do the [lab](../lab/README.md), then read [4. Without a person](4-without-a-person.md)
