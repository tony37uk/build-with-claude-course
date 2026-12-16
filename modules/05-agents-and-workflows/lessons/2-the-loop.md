# 2. The loop

Every agent has the same core:

```
send the conversation to Claude
    ├── it wants tools   → run them, add the results, go round again
    ├── it has finished  → check the work, then stop
    └── anything else    → deal with it
```

You wrote a small version in module 2. Here is what turns it into something you can rely on.

## Let the stop reason decide

`stop_reason` tells you what to do next. Do not decide by looking for text, because Claude often writes a sentence *and* asks for a tool in the same reply.

| Stop reason | In an agent |
|---|---|
| `tool_use` | Run **every** tool requested, and send all the results together |
| `end_turn` | Claude thinks it has finished. Check |
| `pause_turn` | A server tool needs longer. Send the conversation back |
| `max_tokens` | Cut off. Not finished |
| `refusal` | Stop, and say so |

## Every loop needs a limit in code

Claude usually stops when it should. Usually is not enough. Set at least two limits:

- **Turns**: how many times round
- **Tokens or money**: the most one task may spend
- **Time**: if someone is waiting
- **No progress**: the same call with the same inputs, three times

When a limit is reached, **say so**. A half-finished job that reports success is worse than a failure.

## Keep going when a tool fails

A tool error should not crash the agent. Catch it, send it back with `is_error: True`, and let Claude choose: try again, try another way, or tell the user.

The same goes for a tool that does not exist, or a call that your rules block. **Every tool call must get a result**, or the next request fails with a 400.

## "Done" needs proof

Claude may say "All tests pass" without having run them. Wherever you can, check in code before you accept that the work is finished:

| Task | Check |
|---|---|
| Fix a bug | The tests ran after the last edit, and passed |
| Write a report | Every section is there, and every figure has a source |
| Book a room | The booking exists in the system |

If the check fails, tell Claude what is missing and let it carry on. Limit how many times you do this.

## Keep a trace

Save each step: what Claude asked for, what came back, the stop reason, the tokens and the time. Without it, you cannot explain what an agent did or why it failed. Remove personal data and secrets first.

## Check yourself

An agent works well for weeks. Then a supplier's website goes down. By morning the agent has made 11,000 attempts to load it. Which protections were missing?

<details><summary>Answer</summary>

A limit on turns or spending, and a check for repeated calls without progress. A clearer error would help too: "The site is down. Do not retry. Carry on without it." But only the limit in code is certain to stop it.
</details>

**Official docs:** [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop)

Now do part 1 of the [lab](../lab/README.md), then read [3. The Agent SDK](3-agent-sdk.md)
