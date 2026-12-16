# 6. Long sessions

A chat or agent that starts well can become slow, costly and confused after an hour. There are two different causes.

| | Bloat | Drift |
|---|---|---|
| What it is | Too much in the context | The wrong things in the context |
| Signs | Rising cost, slower replies, nearing the limit | Forgets the goal, repeats work, acts on old facts |
| Typical cause | Large tool results that are never removed | Dead ends, abandoned plans, changes of subject |

They often come together, but the fixes differ. Look at what fills the context before you choose.

## Four techniques

### 1. Prune old tool results

For agents, this is usually the first thing to try. A file read 30 steps ago has done its job. Replace its contents with a short note, and keep the rest of the conversation.

You can do it in your own code, as in the lab, or let the API do it (*context editing*, in beta). By default the API starts at 100,000 input tokens and keeps the 3 newest results.

**Keep the block, and change only its contents.** Every tool call must still have its result, or the request returns a 400.

### 2. Compact

*Compaction* replaces the earlier conversation with a summary. It suits long conversations that must continue:

```python
import anthropic

client = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me plan a bike shop website."}]

response = client.beta.messages.create(
    model="claude-opus-5-5",
    max_tokens=4096,
    betas=["compact-2026-01-12"],
    messages=messages,
    context_management={"edits": [{
        "type": "compact_20260112",
        "trigger": {"type": "input_tokens", "value": 100000},
    }]},
)
messages.append({"role": "assistant", "content": response.content})
```

Send the whole of `response.content` back, including any compaction block. The default trigger is 150,000 tokens and the lowest is 50,000. This feature is also in beta.

**A summary loses detail.** Exact figures, decisions and reasons may go. Keep anything that must survive in a file or your database. You can supply your own `instructions`, but they *replace* the standard ones, so list everything that must be kept.

### 3. Use subagents

Give a messy job, such as searching 50 files, to a separate agent with its own context. It returns only a short answer, so the clutter never reaches the main conversation.

This suits jobs with a clear question and a small answer. It suits work that needs the full story less well, as the subagent knows only what you tell it. Module 5 covers this.

### 4. Start afresh

Sometimes the best fix is a new session. Do it when:

- the task has changed
- the context is full of failed attempts
- you have corrected the same mistake twice and it has come back
- a piece of work is finished

Before you stop, write a short handover: the goal, what is done, what is left, the decisions made, and what did not work. Start the new session by reading it.

## Choosing

| Situation | Use |
|---|---|
| Old tool results take up most of the space | Pruning |
| A long conversation that must go on | Compaction |
| A side job that would add clutter | Subagent |
| New task, or a history full of mistakes | Fresh session |

## The price of tidying

Changing earlier content breaks the cache from that point. Removing one small result on every turn can cost **more** than leaving it, because you pay to write the cache again each time. Tidy rarely, and remove a lot at once.

## Keep important things out of the chat

Do not rely on the conversation as your only record. For long work, keep:

- a **task list** with the state of each item, in a structured file
- **notes** on decisions, in plain text
- the **work itself**, saved as you go, for example in Git

Any session can then be lost or restarted without losing the work.

## Check yourself

A coding agent has tried three wrong fixes for a bug. You explain the real cause, but it keeps returning to its first idea. The context is only 30% full. Would compaction help?

<details><summary>Answer</summary>

Probably not much. This is drift, not bloat, and a summary may carry the wrong ideas forward. Start a fresh session with a short note: the bug, the real cause, and the three fixes that failed and why.
</details>

**Official docs:** [Context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing) · [Compaction](https://platform.claude.com/docs/en/build-with-claude/compaction)

Now do the [lab](../lab/README.md).
