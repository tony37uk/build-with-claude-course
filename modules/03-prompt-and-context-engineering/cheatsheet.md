# Module 3 revision sheet

*Last checked 16 December 2026*

## Writing prompts

- Say what to do, not only what to avoid.
- Give the reason.
- Show 3 to 5 varied examples when there are judgement calls.
- Put parts in tags. Long documents first, question last.
- Lasting rules go in the system prompt, and this request in the user message.

## Fixing prompts

Collect failures → find the pattern → name the cause → change one thing → test everything → keep the failure as a test.

| Symptom | Fix |
|---|---|
| Wrong format | Example or schema |
| Inconsistent | Say how to decide |
| Rule applied too widely | Say when it applies |
| Guessing | Give a way to say "not found" |
| Cut off | `max_tokens`, not the prompt |
| Must never happen | Code, not the prompt |

## Data

| | |
|---|---|
| First choice | Schema, fixed lists, nulls allowed, an "other" option |
| Not enforced | Number ranges, text lengths, truth |
| `parse()` | Raises an error on cut-off replies. Catch `ValidationError` |
| Free text | Find → check → fail safely |

## Documents

| Send everything, cached | Retrieve |
|---|---|
| It fits | Too big |
| Changes rarely | Changes often |
| Steady traffic | Occasional questions |
| Everyone may see all of it | Permissions differ |

Wrong answer? Check whether the right passage was sent.

## Long sessions

| Problem | Technique |
|---|---|
| Old tool results | Prune (keep the block) |
| Long conversation | Compact |
| Messy side job | Subagent |
| New task or bad history | Fresh session, with a handover note |

## Traps

1. Citations and structured outputs together return a 400.
2. Citations must be on for all documents or none.
3. A required field with no answer invites an invented one.
4. `"false"` as text counts as true in Python.
5. Deleting a tool result breaks the request. Clear its contents instead.
6. Tidying on every turn keeps breaking the cache.
7. Your own compaction instructions replace the standard ones.
8. Capital letters and "MUST" can make recent models overdo it.
