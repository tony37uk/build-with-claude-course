# 4. Subagents

A *subagent* is a separate agent that your main agent gives a task to. It has its own context, and its own instructions and tools. Only its final answer comes back.

## Why use one

| Reason | Example |
|---|---|
| **Keep clutter out** | Search 50 files and return three names |
| **Work in parallel** | Review security, style and speed at once |
| **Limit the tools** | A reviewer that can read but not edit |
| **Fresh eyes** | Check work without having seen how it was done |
| **A cheaper model** | Simple searching on Haiku |

The first reason is the most common. The main agent stays focused on the goal.

## When not to

- **The task is small.** Handing it over costs more than doing it.
- **The steps depend on each other.** Each subagent would need everything the last one learned.
- **Several would edit the same files.** They will overwrite each other.

More agents means more tokens. Use them when the work really does divide.

## The handover is everything

A subagent starts with a blank conversation. It does not see what the user said, what you have tried, or your main prompt. It knows only its own instructions and the task you give it. In the Agent SDK, it can also read the project's `CLAUDE.md` if that is loaded.

A good handover contains:

1. **The goal**, and what it is for
2. **What is already known**: file names, decisions, what has failed
3. **The limits**: what not to touch, when to stop
4. **The form of the answer**: "Return the three best, with one reason each, in under 150 words"

| Thin | Full |
|---|---|
| Find flights to Oslo on 3 May. | Find flights from London to Oslo on 3 May. The passenger uses a wheelchair, so rule out any flight without step-free boarding. Return up to three, with times, price and how boarding works. |

## Defining one

```python
from claude_agent_sdk import AgentDefinition, ClaudeAgentOptions

options = ClaudeAgentOptions(
    tools=["Read", "Grep", "Glob", "Edit", "Agent"],
    allowed_tools=["Read", "Grep", "Glob", "Edit", "Agent"],
    agents={
        "reviewer": AgentDefinition(
            description="Reviews code for bugs after a change. Use before finishing any edit.",
            prompt="You review Python code. Report real bugs only, with the file and line.",
            tools=["Read", "Grep", "Glob"],
            model="sonnet",
        ),
    },
)
```

Claude chooses a subagent by its **description**, just as it chooses a tool. `Agent` is the tool that starts one.

Set limits on subagents too. They can start subagents of their own, so one request can grow into many.

## When the answer comes back

Treat a subagent's report as information to check, not as fact. If it stopped early, the main agent must be told, or it will treat half an answer as a whole one.

## Check yourself

A main agent has a long discussion with a user about brand colours, then asks a subagent to "design the homepage". The result uses the wrong colours. What went wrong?

<details><summary>Answer</summary>

The colours were in the main conversation, which the subagent cannot see. The handover should have included them. If every subagent needs them, put them in the subagent's own instructions or in a file that it is told to read.
</details>

**Official docs:** [Subagents in the SDK](https://code.claude.com/docs/en/agent-sdk/subagents)

Now do part 2 of the [lab](../lab/README.md), then read [5. Where to run it](5-where-to-run.md)
