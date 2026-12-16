# 2. Results and errors

What a tool sends back goes into Claude's context, and is sent again on every later turn. A bloated result costs you money and hides the part that matters.

## Return what helps the next step

| Instead of | Return |
|---|---|
| The whole database row | The fields Claude needs |
| `"status": 3` | `"status": "shipped"` |
| An internal reference that means nothing | An ID that another tool accepts |
| 500 matches | The best few, the total, and how to get more |
| `"ok"` | What changed: "Reserved 2. 2 left in stock." |

**Choose the fields to include, rather than the ones to remove.** If someone later adds a private column, it then stays private.

When you cut a long result, say so. Otherwise Claude will think it has seen everything:

```json
{"parts": ["..."], "total_matches": 41, "note": "More parts match. Use a more specific query."}
```

## Errors are instructions

When a tool fails, Claude reads the message and decides what to do. Write it for that reader.

| Unhelpful | Helpful |
|---|---|
| `Error 500` | The stock system is not responding. Do not retry. Tell the customer to phone the shop. |
| `KeyError: 'chain-99'` | There is no part with the ID 'chain-99'. Use find_parts to get a valid part_id. |
| `Invalid date` | The date must be in the future, as YYYY-MM-DD. Today is 2026-12-16. |

In the Messages API, send the result with `"is_error": True`.

**Do not send raw error text.** It can contain table names, file paths or keys. Put the detail in your own log.

**An empty result is not an error.** "No orders found for this email" is a useful answer. If you return an error instead, Claude may keep trying.

## Safe to repeat

Claude, your code or the network may call a tool twice. For reading, that does no harm. For tools that change something, make a repeat harmless:

- Ask for a **unique request ID**, and if you have seen it before, return the first result again.
- Or describe the end state ("set the quantity to 2") instead of a change ("add 2").

This is called being *idempotent*. It matters most for anything that sends, charges or books.

## Several calls at once

Claude can ask for several tools in one turn. You can run them at the same time if they do not depend on each other. Return **all** the results in one message, even if some failed.

## Check yourself

A `get_weather` tool returns 40 fields of raw sensor data. The assistant's answers are slow, and sometimes it reports the wrong temperature. What would you change?

<details><summary>Answer</summary>

Return only what a person would ask about: the temperature with its unit, the conditions and the time of the reading. That costs less, and leaves no similar-looking numbers to confuse.
</details>

**Official docs:** [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)

Next: [3. Running tools](3-running-tools.md)
