# 6. Finding the cost

When a bill is too high, it is tempting to switch to a cheaper model at once. First find out what you are paying for. The right fix depends on it.

## The formula

Every response includes a `usage` section. The cost of a request is:

```
  input_tokens                 × input price
+ cache_creation_input_tokens  × cache write price
+ cache_read_input_tokens      × cache read price
+ output_tokens                × output price
```

Two details cause most mistakes:

- **`input_tokens` is only the part that was not cached.** For the full size of the prompt, add all three input figures.
- **`output_tokens` already includes thinking.** Do not add `thinking_tokens` again.

## Multiply before you judge

The largest number of tokens is not always the largest cost. One request on Opus 5.5:

| | Tokens | Price per million | Cost |
|---|---|---|---|
| Input | 10,000 | $4 | $0.04 |
| Output | 3,000 | $20 | **$0.06** |

There is over three times as much input, but output costs more.

## Ask four questions, in this order

1. **Which workload** costs most? Split the bill by feature. Separate API keys or your own logs make this possible.
2. **Which part** of it: input, cache writes, cache reads or output?
3. **Why is that part large?** Many requests, large requests, or an expensive model?
4. **What fix matches?**

| You find | The cause | The matching fix |
|---|---|---|
| Large input, the same each time, no cache reads | Repeated content at full price | Caching |
| Cache writes on most requests, few reads | The cached part changes, or the gaps are too long | Move the changing part, or use the 1-hour lifetime |
| Input grows with every turn | The whole history is sent again | Rolling cache marker, then trimming |
| High output, mostly `thinking_tokens` | Too much thinking for the task | Lower effort |
| High output, mostly visible text | Long answers | Ask for shorter ones, or set a format |
| Huge number of small, simple requests | Too high a tier | A cheaper model, after testing |
| Work nobody is waiting for, at full price | Wrong way of sending it | Batch |
| More requests than users' actions explain | Retries, or an agent going round in circles | Fix the bug |

**A fix aimed at the wrong part does almost nothing.** If output is 90% of the cost, perfect caching can save 10% at most.

## Check yourself

A report generator uses 5,000 input tokens and 9,000 output tokens each time, on Opus 5.5. A colleague plans to cache the 4,000-token template. What is the most that could save?

<details><summary>Answer</summary>

Input costs $0.02 and output $0.18, so $0.20 in all. The template accounts for $0.016 of it. Reading it from the cache costs $0.0008, so the saving is about $0.015, or 8%. Look at the output first: how much is thinking, and does the report need to be so long?
</details>

**Official docs:** [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)

Next: [7. Cutting the cost](7-cutting-the-cost.md)
