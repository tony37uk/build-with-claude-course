# Module 1 revision sheet

*Last checked 16 December 2026*

## Choosing

| Task | Start with |
|---|---|
| Most work | Opus 5.5 |
| The hardest reasoning, or Opus falls short in tests | Fable 5.2 |
| Speed and quality in balance | Sonnet 5.5 |
| Huge volume, simple, must be quick | Haiku 5.5 |

Set the bar → prove it can be done → step down → write down why.

## Controls

| Control | Kind | Changes |
|---|---|---|
| `effort` | Guidance | Thinking, answer length and tool calls |
| `max_tokens` | Hard stop | Cuts the reply off |
| Task budget (beta) | Advice | A whole agent task |
| `temperature` | Not available on current models | – |

Default effort: `medium` on Opus 5.5 and Haiku 5.5, `high` on Sonnet 5.5 and Fable 5.2.

## Match the fix to the cost

| Cost | Fix |
|---|---|
| Same input every time | Cache |
| Growing conversation | Rolling cache marker, then trim |
| Thinking | Lower effort |
| Long answers | Ask for less |
| Nobody waiting | Batch: half price |
| Many simple requests | Cheaper tier, after testing |

## Cache markers

| Pattern | Use when |
|---|---|
| Single | One shared block |
| Layered | Parts change at different speeds; slowest first |
| Rolling | Conversations and agents |

The 5-minute cache pays from the 2nd use, the 1-hour cache from the 3rd.

## Changing models

Read the guide → change only the model → run the golden set on both → look at each group → tune → release gradually → keep a way back.

Retired models return a 404. Notice is at least 60 days.

## Traps

1. Temperature 0 is no longer the answer to consistency.
2. `input_tokens` leaves out cached tokens.
3. `output_tokens` already includes thinking.
4. You pay for thinking even when it is hidden.
5. Lower `max_tokens` cuts replies short; it does not make Claude brief.
6. Newer models count about 30% more tokens for the same text than those before Claude 4.7.
7. Haiku 5.5 costs five times as much for prompts over 100,000 tokens.
8. A better average can hide a worse result where it matters.
