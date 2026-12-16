# 2. Why answers vary

Ask the same question twice and you may get two different answers. This is normal, not a fault.

## Sampling

For each token, the model works out how likely every possible next token is, then picks one. This picking is called *sampling*. Suppose it has written "The bike is":

| Next token | Likelihood |
|---|---|
| ready | 60% |
| blue | 25% |
| stolen | 15% |

It usually picks "ready", but not always. One different choice early on can lead the rest of the answer somewhere else.

## Temperature: know it, but do not rely on it

You will meet three settings in older code and in general AI reading:

| Setting | What it does |
|---|---|
| `temperature` | Lower favours the likeliest tokens; higher spreads the choice |
| `top_p` | Picks only from the likeliest tokens that add up to this share |
| `top_k` | Picks only from this many of the likeliest tokens |

**Current Claude models do not let you change them.** From Opus 4.7 onwards, a value other than the default returns a 400 error. With API version `2026-10-21` or later, sending any value fails on every model. The Python SDK we tested (2.22.0) uses that version, and has no `temperature` option.

So "set the temperature to 0" is now the wrong answer to "how do I make this consistent?" It was never a full answer: even at 0, identical results were not guaranteed.

## What to do instead

Decide what has to be the same.

| You need | Use |
|---|---|
| The same **shape** every time | Structured outputs (module 2, lesson 4) |
| The same **choice** for the same case | Clear rules and a few examples; a fixed list of allowed values |
| The same **tone** | A system prompt that describes it, with examples |
| The **identical** answer to a repeated question | Save the first answer and reuse it |
| The same **calculation** | Ordinary code, or a tool that runs it |

That last row is worth remembering. If a task has one correct answer that code can work out, let code do it.

## What this means for testing

One good answer proves little. If a prompt works 90% of the time, a single test will usually pass.

- Run each test case **several times**.
- Report a **rate**, such as "47 out of 50 correct".
- Check what must be true, not the exact words.

## Check yourself

A colleague tests a new prompt once, gets a better answer than before, and wants to release it. What do you say?

<details><summary>Answer</summary>

One result may be luck. Run the old and new prompts on the same set of examples, several times each, and compare the rates.
</details>

**Official docs:** [Thinking, including sampling limits](https://platform.claude.com/docs/en/build-with-claude/thinking)

Next: [3. Thinking and effort](3-thinking-and-effort.md)
