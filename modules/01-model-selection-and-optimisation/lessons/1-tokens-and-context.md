# 1. Tokens and context

## Tokens

Claude reads and writes in *tokens*: pieces of text that may be a whole word, part of a word or a punctuation mark. Images and documents are turned into tokens too. Tokens decide three things:

- **what you pay**: input and output are priced per million tokens
- **what fits**: the context window is measured in tokens
- **how long it takes**: output is produced one token at a time, so long answers are slow

**Output costs more than input.** On the current Opus, Sonnet and Haiku models, an output token costs five times as much as an input token.

## Count, do not guess

Rules of thumb such as "four characters to a token" go out of date. Models from Claude 4.7 onwards split text differently, and produce **about 30% more tokens** for the same text than earlier ones.

Counting is free:

```python
import anthropic

client = anthropic.Anthropic()

count = client.messages.count_tokens(
    model="claude-opus-5-5",
    system="You are a support agent for a bike shop.",
    messages=[{"role": "user", "content": "My chain keeps slipping."}],
)
print(count.input_tokens)
```

Two cautions:

- **Count with the model you will use.** A number from another model may be wrong.
- **It is a close estimate.** The exact figure is in `usage` on the real response.

## The context window

The *context window* is everything Claude can take into account for one reply: system prompt, tools, conversation, files, thinking and the answer itself. Current models have a window of 1 million tokens and can write up to 128,000 in one reply.

Think of it as a desk, not a memory. What is on the desk can be used. What is not there does not exist for Claude.

A large window does not mean you should fill it:

- You pay for everything on the desk, **on every request**.
- More text means a slower start.
- Important details are easier to miss among irrelevant ones.

## Why long chats get expensive

The API has no memory, so each turn sends the whole conversation again. Suppose each turn adds 1,000 tokens:

| Turn | Input sent this turn | Total input so far |
|---|---|---|
| 1 | 1,000 | 1,000 |
| 10 | 10,000 | 55,000 |
| 50 | 50,000 | 1,275,000 |

Five times as many turns costs about 23 times as much input. Caching (lesson 7) and trimming (module 3) deal with this.

## Check yourself

You move an app from Sonnet 4.6 to Sonnet 5.5. The price per token falls by a third, but the bill falls by much less. Why might that be?

<details><summary>Answer</summary>

The newer model splits the same text into about 30% more tokens. A third off the price with 30% more tokens comes to about 87% of the old input cost. A different default for thinking can also change the number of output tokens. Compare the cost of finished tasks, not the price per token.
</details>

**Official docs:** [Token counting](https://platform.claude.com/docs/en/build-with-claude/token-counting) · [Models](https://platform.claude.com/docs/en/models/overview)

Next: [2. Why answers vary](2-why-answers-vary.md)
