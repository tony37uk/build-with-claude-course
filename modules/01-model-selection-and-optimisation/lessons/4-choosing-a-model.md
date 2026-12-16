# 4. Choosing a model

Claude models come in *tiers*. A higher tier is more capable, and costs more.

| Model | Best for | Input | Output | Speed |
|---|---|---|---|---|
| Fable 5.2 | The hardest reasoning and very long agent work | $8 | $40 | Moderate |
| Opus 5.5 | Agentic coding and knowledge work | $4 | $20 | Moderate |
| Sonnet 5.5 | A balance of speed and intelligence | $2 | $10 | Fast |
| Haiku 5.5 | High-volume, quick jobs: sorting, extracting, routing | $0.10 | $0.50 | Fastest |

*US dollars per million tokens, checked 16 December 2026. See [current prices](https://platform.claude.com/docs/en/about-claude/pricing).*

Prices change, so do not memorise them. The lasting skill is to **match a tier to what the task needs, and say why**.

## Start with the constraint that cannot move

Most tasks have one requirement that decides the matter. Find it first.

| The fixed requirement | Where to start |
|---|---|
| "Wrong answers are very costly" | Opus, or Fable if tests show Opus falls short |
| "It must feel instant" | Haiku, or Sonnet at lower effort |
| "We have a million of these a day" | Haiku |
| "Nothing special" | Opus 5.5, which Anthropic suggests for most workloads |

Then work in this order:

1. **Set the bar.** For example: "95% of tickets sorted correctly, within 2 seconds."
2. **Show that it can be done**, using a capable model.
3. **Step down.** Try lower effort, then a cheaper tier, while the results stay above the bar.
4. **Write down why.** "Haiku scored 96% against our 95% bar, at a fraction of the cost."

Starting at the top tells you whether the task is possible. If you start with the cheapest and it fails, you cannot tell whether the model or the prompt is to blame.

## Compare the cost of success, not the price per token

A cheaper model can cost more if it fails more often:

| | Model A | Model B |
|---|---|---|
| Cost per attempt | $0.02 | $0.01 |
| Success rate | 95% | 40% |
| Cost per success, if you retry | **$0.021** | **$0.025** |

That is before counting the time of whoever deals with the failures.

## You can use more than one

- **Route**: a small model sorts requests, and sends only the hard ones to a larger model.
- **Plan and do**: a larger model plans, and cheaper ones carry out the steps.
- **Escalate**: try the cheaper model, check the result, and move up if it fails.

Each adds complexity, so use them when the volume justifies it.

## The Haiku price step

Haiku 5.5 charges by the length of the prompt. Over **100,000 input tokens**, every rate for that request is **five times higher**, and it applies to the whole request:

| Prompt | Rate | Input cost |
|---|---|---|
| 100,000 tokens | $0.10 | $0.01 |
| 100,001 tokens | $0.50 | $0.05 |

Cached tokens count towards the 100,000. If your prompts are just above the line, trimming them saves a lot. The other three models have no such step.

## Check yourself

A hospital wants to summarise long, complex case notes for doctors, about 50 a day. Someone suggests Haiku, "because it is the cheapest". What do you think?

<details><summary>Answer</summary>

Accuracy is the fixed requirement here, and 50 a day is a small number, so the saving would be tiny. Start with a higher tier, measure it against summaries checked by doctors, and move down only if the quality holds. Privacy rules for patient data need checking too, whichever model you use.
</details>

**Official docs:** [Models](https://platform.claude.com/docs/en/models/overview) · [Pricing](https://platform.claude.com/docs/en/about-claude/pricing)

Next: [5. Changing models safely](5-changing-models.md)
