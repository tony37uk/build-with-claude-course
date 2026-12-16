# 5. Changing models safely

Models are replaced. Changing is part of looking after an AI feature, so plan for it.

## The life of a model

| Stage | What it means |
|---|---|
| Active | Supported and recommended |
| Legacy | Works, but gets no updates |
| Deprecated | Works, but has a planned retirement date |
| Retired | Gone. Requests fail with a 404 |

Anthropic gives at least 60 days' notice before it retires a public model, and emails customers who are using it. It is safer to check the [deprecations page](https://platform.claude.com/docs/en/about-claude/model-deprecations) on a schedule than to rely on an email. Amazon, Google and Microsoft may use different dates.

## A new model can break things in two ways

**It rejects your request.** This is the easy kind, because you get an error. Moving to Opus 5.5, for example, these return a 400:

- `temperature`, `top_p` or `top_k` set to anything but the default
- `budget_tokens`, or thinking set to `disabled`
- forcing a tool with `tool_choice`
- ending the messages with a half-written assistant reply

**It behaves differently.** This is the dangerous kind, because nothing fails. Answers may be longer or shorter. Instructions may be followed more literally. Tools may be used more or less. The number of tokens changes too.

Only testing finds the second kind.

## A safe way to change

1. **Read the migration guide** for the new model, and fix what would return an error.
2. **Change only the model.** Keep the prompt the same, so that you can see what the model changed.
3. **Run your golden set** on both, several times each. These are examples with known good answers. Running them to catch things that got worse is called a *regression evaluation*.
4. **Compare more than quality:** cost per task, speed, refusals, length and format errors.
5. **Look at the failures by type.** An average can hide a serious drop in one group of customers.
6. **Tune the prompt and effort** for the new model, and test again. Instructions added to work around an old model's habits may now do harm.
7. **Release gradually**: 5% of traffic, then 25%, then everyone.
8. **Keep the way back open.** The model name should be a setting you can change without a release.

## What to do when results are mixed

| Result | Sensible decision |
|---|---|
| Better everywhere | Release gradually |
| Better on average, worse in one important area | Fix that area first, or keep the old model for it |
| Same quality, lower cost | Release gradually |
| Worse, and the old model retires next month | Work on the prompt, or test another model. Staying is not an option |

## Check yourself

Your golden set scores 91% on the old model and 94% on the new one. Refund questions fell from 98% to 80%. Do you release?

<details><summary>Answer</summary>

Not yet. Wrong refund answers cost money and trust, and the average hides them. Look at the refund failures, adjust the prompt and test again. Or send refund questions to the old model for now, if it is not about to be retired.
</details>

**Official docs:** [Model deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations) · [Migration guide](https://platform.claude.com/docs/en/about-claude/models/migration-guide)

Next: [6. Finding the cost](6-finding-the-cost.md)
