# 3. The Agent SDK

You do not have to write the loop yourself. The **Claude Agent SDK** gives you the one inside Claude Code as a library for Python and TypeScript. It includes tools for files, commands and the web, along with permissions, sessions, subagents and automatic tidying of long conversations.

```python
import asyncio

from claude_agent_sdk import ClaudeAgentOptions, HookMatcher, ResultMessage, query


async def protect_secrets(data, tool_use_id, context):
    if ".env" in str(data["tool_input"]):
        return {"hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": "This file holds secrets. Work without it.",
        }}
    return {}


options = ClaudeAgentOptions(
    system_prompt="You fix bugs in Python projects.",
    tools=["Read", "Grep", "Edit", "Bash"],
    allowed_tools=["Read", "Grep", "Edit", "Bash(pytest *)"],
    permission_mode="dontAsk",
    max_turns=30,
    max_budget_usd=2.00,
    setting_sources=[],
    hooks={"PreToolUse": [HookMatcher(matcher="Read|Grep|Edit|Bash", hooks=[protect_secrets])]},
)


async def main():
    async for message in query(prompt="Fix the failing test in prices.py", options=options):
        if isinstance(message, ResultMessage):
            print(message.subtype, message.total_cost_usd, message.result)


asyncio.run(main())
```

It needs an API key and is billed for its use. Install it with `pip install claude-agent-sdk`.

`query()` runs one task. For a conversation that goes back and forth, use `ClaudeSDKClient`.

## The options people get wrong

**`tools` and `allowed_tools` are different.**

| Option | Meaning |
|---|---|
| `tools` | Which built-in tools exist for this agent |
| `allowed_tools` | Which run **without asking** |
| `disallowed_tools` | Which are never allowed |

Listing only `Read` in `allowed_tools` does not stop the agent from trying `Bash`. It only means `Bash` is not approved in advance. What happens next depends on the permission mode. With `dontAsk`, anything not approved is refused, which suits a program with nobody watching.

**`setting_sources` decides which settings files are loaded.** Left out, the SDK loads the same user, project and local settings as Claude Code, including `CLAUDE.md`. That is handy on your own computer, and a risk on a server or in a folder you do not trust, as project settings can run commands. Use `[]` to load none.

**Set both limits.** `max_turns` and `max_budget_usd` have no useful default for you. A budget also covers the agent's subagents.

## Hooks make rules certain

A *hook* is your code, run at a fixed point. Claude does not decide whether it runs.

| Hook | Runs | Use it to |
|---|---|---|
| `PreToolUse` | Before a tool runs | Block or check a call |
| `PostToolUse` | After a tool has run | Format, log or check the result |
| `Stop` | When Claude wants to finish | Send it back if something is missing |
| `SubagentStop` | When a subagent wants to finish | The same, for a subagent |
| `UserPromptSubmit` | When a prompt arrives | Add context, or refuse |

Choose the point with care. **Only a hook that runs before an action can prevent it.** `PostToolUse` is too late to stop a deletion.

To **require** a step, use `Stop`: if the tests have not run, refuse to finish and say why. Include a way out, such as a limit on attempts, or it may never end.

## The order of decisions

When Claude asks for a tool, the checks run in this order: hooks, deny rules, ask rules, the permission mode, allow rules, then your own approval function. **A deny rule wins** even if a hook said yes, and even in `bypassPermissions` mode.

## Your own loop, or the SDK?

| Write your own loop | Use the Agent SDK |
|---|---|
| A few tools of your own | Files, commands and code |
| You need full control of every request | You want sessions, hooks and subagents ready-made |
| It must fit inside a small service | You can run a larger process |

## Check yourself

A team sets `allowed_tools=["Read"]` to make a read-only agent. It then edits a file. How is that possible, and what should they change?

<details><summary>Answer</summary>

`allowed_tools` only approves tools in advance. Their permission mode, or a settings file that was loaded, allowed the edit. They should set `tools=["Read", "Grep", "Glob"]` so that no editing tool exists, and use `dontAsk`.
</details>

**Official docs:** [Agent SDK overview](https://code.claude.com/docs/en/agent-sdk/overview) · [Permissions](https://code.claude.com/docs/en/agent-sdk/permissions)

Next: [4. Subagents](4-subagents.md)
