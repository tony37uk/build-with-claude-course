# 5. Caching and batches

Two features cut costs without changing the model. Module 1 covers choosing between them; here you learn how they work.

## Prompt caching: pay less for repeated input

If many requests start with the same content, Claude can reuse its work on that part. You mark where the repeated part ends:

```python
import anthropic

client = anthropic.Anthropic()
handbook = open("handbook.txt").read()

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=2048,
    system=[{
        "type": "text",
        "text": handbook,
        "cache_control": {"type": "ephemeral"},
    }],
    messages=[{"role": "user", "content": "How much holiday do I get?"}],
)

print(response.usage.cache_creation_input_tokens, response.usage.cache_read_input_tokens)
```

For a growing chat, put one `cache_control` at the top level of the request. The marker then moves forward for you.

### What it saves

| | Cost compared with normal input |
|---|---|
| Writing, kept for 5 minutes | 1.25× |
| Writing, kept for 1 hour | 2× |
| Reading | 0.1× on most models, 0.05× on Opus 5.5 and Sonnet 5.5 |

**Worked example.** A 20,000-token handbook on Opus 5.5, at $4 per million input tokens, asked about 10 times within a few minutes:

- Without caching: 10 × $0.08 = **$0.80**
- With caching: one write at $0.10, plus nine reads at $0.004 = **$0.136**

That is 83% less for the handbook. If you ask only once, caching costs 25% more.

### Why a cache misses

The match must be exact, from the very start, in this order: **tools → system → messages**. A change in one part breaks that part and everything after it. So put stable content first and changing content last.

When both cache numbers in `usage` are 0, check these:

1. **Something early changes every time**, such as a date or user name at the top of the system prompt.
2. **The prompt is too short.** The minimum is 512 tokens on current models and more on some older ones. You get no error.
3. **The tools changed**, or appear in a different order.

If you see writes but never reads, the marker is probably on a block that changes, or the gaps between requests are longer than the cache lifetime. Each read resets the 5-minute timer.

You can set up to 4 markers, which helps when parts change at different rates.

## Batches: half price if you can wait

The Message Batches API takes up to 100,000 requests at once, at 50% of the normal price. Most finish within an hour, but the promise is **24 hours**.

| | Normal request | Batch |
|---|---|---|
| Someone is waiting | Yes | No |
| Price | Full | Half |
| Streaming | Yes | No |
| Good for | Chat, live agents | Overnight reports, evals, bulk tagging |

The rules that catch people out:

- **Results come back in any order.** Match them by `custom_id`, never by position.
- **Each request succeeds or fails alone.** Check each result: `succeeded`, `errored`, `canceled` or `expired`. You pay only for those that succeeded.
- **Mistakes show up late.** Requests are checked after you submit, and errors appear when the batch ends. Send one as a normal request first.
- **Results last 29 days** from when the batch was created.

A batch can also use caching. As it may take longer than 5 minutes, consider the 1-hour lifetime.

## Check yourself

Your system prompt begins "Today is 16 December 2026, 14:32:07", followed by 10,000 tokens of policy with a cache marker at the end. How many cache reads will you get?

<details><summary>Answer</summary>

Almost none. The time changes every second, so the start of the prompt never matches. Move it into the user message, after the marker.
</details>

**Official docs:** [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

Next: [6. Surfaces and boundaries](6-surfaces-and-boundaries.md)
