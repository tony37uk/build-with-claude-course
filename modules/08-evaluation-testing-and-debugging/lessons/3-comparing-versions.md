# 3. Comparing versions

A *regression* is something that used to work and no longer does. Every change to a prompt, model, tool or document can cause one.

## A fair comparison

- **Change one thing.**
- **Use the same examples** for both versions.
- **Run each example several times**, as replies vary.
- **Mark them the same way.** If you change the judge, mark the old version again too.

## Look past the average

| | Old | New |
|---|---|---|
| Delivery | 82% | 97% |
| Opening hours | 87% | 100% |
| Repairs | 80% | 95% |
| **Refunds** | **99%** | **71%** |
| **All** | **86%** | **91%** |

The average says release. The refunds row says stop. Always split results by topic, language, customer type or whatever matters in your product.

Set two rules in advance:

1. The overall score must reach the target.
2. **No important group may fall** by more than an agreed amount.

Some failures should block a release by themselves, however good the score: leaking data, for example, or giving dangerous advice.

## Is the difference real?

With few examples, luck plays a large part. If 18 of 20 pass today and 17 of 20 tomorrow, that tells you nothing.

| Examples | A score of 90% really means about |
|---|---|
| 20 | 70% to 97% |
| 100 | 83% to 94% |
| 1,000 | 88% to 92% |

You do not need to calculate this each time. Remember the idea: **a small set can show large changes only.** If a result is close, add examples.

Running the same example five times is not the same as having five examples. It shows how steady the answer is, not how well you cover real questions.

## Unsteady cases

A case that passes three times out of five will sometimes reach a customer wrong. Make a list of these. They often show where a prompt is unclear.

## When to run what

| When | Run |
|---|---|
| Every code change | Ordinary tests with a fake API. Free and fast |
| Every change to a prompt, tool or model | The golden set, marked by code and a judge |
| Before a release | Everything, including the examples you kept back |
| After release | A sample of real conversations, every week |

The last row matters because real users ask things you did not think of. **Each new failure becomes a new example.** Over time, your golden set becomes the most valuable thing you have.

Batches (module 2) make large evaluations half the price.

## Check yourself

A new prompt passes 46 of 50, and the old one passed 44 of 50. Someone calls it "a clear improvement". Is it?

<details><summary>Answer</summary>

Not clear at all. Two more out of 50 could easily be luck. Look at which cases changed. Did it fix four and break two? Run each several times, add more examples like the ones that changed, and check that no group has become worse.
</details>

**Official docs:** [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

Now do the [lab](../lab/README.md), then read [4. Finding the cause](4-finding-the-cause.md)
