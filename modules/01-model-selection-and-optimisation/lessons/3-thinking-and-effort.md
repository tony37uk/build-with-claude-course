# 3. Thinking and effort

Current Claude models can reason before they answer. You pay for that reasoning, so it helps to know how to steer it.

## Adaptive thinking

With *adaptive thinking*, Claude decides whether to think, and for how long. On the current models it is on unless you turn it off, and not all of them let you:

| Model | If you send nothing | Can you turn it off? |
|---|---|---|
| Fable 5.2 | Adaptive | No |
| Opus 5.5 | Adaptive | No |
| Sonnet 5.5 | Adaptive | Partly: `between_tools` stops the thinking up front, at `high` effort or below |
| Haiku 5.5 | Adaptive | Yes: `disabled`, at `high` effort or below |

The older method, a fixed `budget_tokens`, returns a 400 error on all four.

## Effort

`effort` tells Claude how much work to put in:

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=16000,
    output_config={"effort": "high"},
    messages=[{"role": "user", "content": "Find the flaw in this rota plan: ..."}],
)
print(response.usage.output_tokens_details)
```

| Level | Good for |
|---|---|
| `low` | Simple, quick jobs, and helpers working for another agent |
| `medium` | Everyday work that balances speed, cost and quality |
| `high` | Hard reasoning, difficult code |
| `xhigh` | Long coding or agent work, over about 30 minutes |
| `max` | The hardest problems, when cost does not matter |

The default is `medium` on Opus 5.5 and Haiku 5.5, and `high` on Sonnet 5.5 and Fable 5.2.

**Effort affects all output, not only thinking.** At lower effort Claude also writes shorter answers and makes fewer tool calls. So if an agent stops too early or skips checks, low effort may be the cause.

## Effort is not a limit

| | `effort` | `max_tokens` |
|---|---|---|
| Kind of control | Guidance | Hard stop |
| Claude adapts to it | Yes | No: the reply is simply cut off |
| Use it to | Balance quality against cost | Prevent a runaway reply |

**To spend less, lower the effort.** Lowering `max_tokens` just cuts replies short, and you still pay for the part you got.

## Three things people miss

1. **You pay for thinking you cannot see.** Current models return thinking blocks with no text in them by default. The tokens are still billed as output. Look at `usage.output_tokens_details.thinking_tokens`.
2. **Hiding the thinking saves time, not money.**
3. **Changing the effort can break the cache.** Keep it the same within a conversation.

## Reading the symptoms

| You see | Likely cause | Try |
|---|---|---|
| Empty or cut-off reply, `max_tokens` | Thinking used the allowance | Raise `max_tokens` |
| High output cost, short answers | Lots of thinking on easy work | Lower the effort |
| Careless answers to hard questions | Effort too low | Raise it, then test |
| An agent makes too few tool calls | Effort too low | Raise it, or ask for the checks in the prompt |

## Check yourself

A classifier returns one word, yet each reply is billed for about 400 output tokens. What is going on, and what would you try?

<details><summary>Answer</summary>

Almost all of it is thinking. Confirm it with `thinking_tokens`, then try `low` effort, or Haiku 5.5 with thinking disabled. Check the accuracy on known examples before you switch.
</details>

**Official docs:** [Effort](https://platform.claude.com/docs/en/build-with-claude/effort) · [Thinking](https://platform.claude.com/docs/en/build-with-claude/thinking)

Next: [4. Choosing a model](4-choosing-a-model.md)
