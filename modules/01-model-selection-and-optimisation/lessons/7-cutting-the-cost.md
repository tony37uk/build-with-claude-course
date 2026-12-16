# 7. Cutting the cost

You know what drives the cost. Now choose the fix, and work out what it will save **before** you build it.

Module 2 lesson 5 explains how caching and batches work. Here the question is where to use them.

## Caching: where to put the marker

### One marker

Use this when every request shares one block, such as a long system prompt. Put the marker at the end of the last part that never changes.

### Layered markers

Use these when parts change at different speeds. Order them from slowest to fastest, with a marker after each:

```python
import anthropic

client = anthropic.Anthropic()
company_policy = open("policy.txt").read()
customer_file = open("customer.txt").read()

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=4096,
    system=[
        {   # the same for everyone
            "type": "text",
            "text": company_policy,
            "cache_control": {"type": "ephemeral", "ttl": "1h"},
        },
        {   # the same for one customer's conversation
            "type": "text",
            "text": customer_file,
            "cache_control": {"type": "ephemeral"},
        },
    ],
    messages=[{"role": "user", "content": "Can I change my delivery address?"}],
)
```

When the next customer arrives, the second layer misses but the first still hits. With a single marker at the end, you would pay to write the whole thing again. Where lifetimes differ, the longer one must come first.

### A rolling marker

Use this for conversations and agents, where the end keeps moving. Put `cache_control` at the top level of the request and it moves forward for you. Each turn reads the earlier ones from the cache and adds only what is new.

**For agents that add many blocks in one turn:** each marker looks back through at most 20 positions to find earlier saved content. If one turn adds more than that, set an extra marker part-way.

### Does it pay?

Compare with paying the normal price each time. Reads on Opus 5.5 cost 0.05×.

| Uses of the same content | No cache | 5-minute cache | 1-hour cache |
|---|---|---|---|
| 1 | 1.00 | 1.25 | 2.00 |
| 2 | 2.00 | **1.30** | 2.05 |
| 3 | 3.00 | **1.35** | **2.10** |
| 10 | 10.00 | **1.70** | **2.45** |

The 5-minute cache pays from the second use, and the 1-hour cache from the third, as long as each use falls within the lifetime. Choose the 1-hour lifetime when gaps between requests are often longer than 5 minutes.

## Batching: can it wait?

If nobody is waiting, sending work as a batch halves the price of everything, input and output. Ask one question: **would anyone mind if this took up to 24 hours?**

## Token budgets

Three controls, for three different problems:

| Control | What it limits | What happens at the limit |
|---|---|---|
| `effort` | How hard Claude works at each step | Nothing is cut off; it is guidance |
| `max_tokens` | One reply | The reply is cut off |
| Task budget (beta) | A whole agent task, over many steps | Claude sees a countdown and tries to wrap up; it is advice, not a hard stop |

Task budgets are in beta on certain models only. Check the [documentation](https://platform.claude.com/docs/en/build-with-claude/task-budgets) before you plan to use one. For a firm limit on an agent, count tokens in your own code and stop the loop.

## Estimate before you build

Write it in one line:

> **Saving = the cost of the part you are fixing × the share the fix removes**

**Example.** A help desk handles 300 requests a day on Opus 5.5. Each sends the same 12,000 tokens of policy.

- Now: 300 × 12,000 × $4 per million = **$14.40 a day**
- Cached, with nearly every request a read: 300 × 12,000 × $0.20 per million = **about $0.72**
- Saving: **about $13.70 a day**, less a few cents for writes

Then check the real result with `cache_read_input_tokens`. An estimate is a reason to try something, not proof that it worked.

## Which to do first

1. Fix bugs and waste. They cost nothing to remove.
2. Caching and batching. They do not change the answers.
3. Lower effort, or a cheaper model. These can change the answers, so test them.

Savings also multiply rather than add. Two changes that each halve the **same** cost leave a quarter of it, not zero.

## Check yourself

Requests that share a 10,000-token prompt arrive about every 20 minutes, all day. You switch on the 5-minute cache, and the cost goes **up**. Why, and what now?

<details><summary>Answer</summary>

The cache expires between requests, so each one is a write, at 1.25× the normal price. Use the 1-hour lifetime: each read restarts the hour, so nearly every request after the first becomes a cheap read.
</details>

**Official docs:** [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) · [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing)

Now do the [lab](../lab/README.md).
