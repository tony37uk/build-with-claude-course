# 6. Diagnosing agents

An agent has misbehaved, and you have the trace. Read it in this order.

## Four questions

1. **What was the goal?** Read the first message again.
2. **Where did it first go wrong?** Find the earliest bad step, not the final symptom.
3. **What did Claude know at that point?** Look at what was in the request. Was the fact, rule or error there?
4. **Whose fault was it: the code or the model?** If Claude was not told, the code is at fault. If it was told and ignored it, look at the prompt, the tools and the size of the context.

Question 3 settles most cases.

## Patterns to recognise

| In the trace | What is missing | Fix |
|---|---|---|
| The same call, over and over | A stop condition | Limits in code. Better error messages |
| "Done!", with no sign of the work | Proof | Check in a `Stop` hook or your own loop |
| Reports success after a tool failed | The error was swallowed | Return errors as errors |
| Good at first, then forgets early facts | Context management | Prune, compact, or use subagents |
| A subagent misses a key requirement | A full handover | Put the requirement in the task |
| The main agent is full of search results | Isolation | Move the searching to a subagent |
| Asks the same question every session | Memory | Keep notes in a file |
| Breaks a rule "now and then" | Enforcement | A hook or permission |
| Stops after one small step | Scope, or effort | Say what "finished" means. Raise the effort |
| Does much more than was asked | Scope | Say what is out of bounds |
| A 400 error after a tool call | A result for every call | Answer every `tool_use` |

## Bigger is not a diagnosis

"Use a better model" and "give it more context" are tempting. They rarely help when the problem is a missing limit, a hidden error or a thin handover. Name the cause first.

## Prove the fix

Keep the trace as a test case. Run the task several times after your fix, since agents vary. Then run your other cases, to check that nothing else has changed.

## Check yourself

An agent updates customer records. In the trace, a record update returns `{"ok": false, "reason": "locked"}`. Claude then says, "Record updated." The tool result was not marked as an error. What do you fix first?

<details><summary>Answer</summary>

The tool's result. The failure was there, but it looked like ordinary data and was easy to miss. Return it with `is_error: True` and a message such as "Not updated: the record is locked by another user. Try again in a minute or tell the user." Then add a check that reads the record back before reporting success.
</details>

**Official docs:** [How the agent loop works](https://code.claude.com/docs/en/agent-sdk/agent-loop)

Now do part 3 of the [lab](../lab/README.md), then take the [quiz](../quiz.md).
