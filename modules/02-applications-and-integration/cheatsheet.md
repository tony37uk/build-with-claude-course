# Module 2 revision sheet

*Last checked 16 December 2026*

## Stop reasons

| Value | Do this |
|---|---|
| `end_turn` | Use it |
| `max_tokens` | Cut short: raise the limit or continue |
| `model_context_window_exceeded` | Cut short: shorten the history |
| `stop_sequence` | See which one fired |
| `tool_use` | Run the tool, return a `tool_result` |
| `pause_turn` | Send Claude's content back to continue |
| `refusal` | Read `stop_details`, use a fallback or explain |
| `None` after a stream | Not finished: treat as a failure |

## Errors

| Retry | Do not retry |
|---|---|
| 429 (obey `retry-after`), 500, 504, 529, lost connection | 400, 401, 403, 404, 413, and a 429 for a spend cap |

- 429 is your usage. 529 is everyone's.
- SDK default: 2 retries, so 3 attempts. Your own loop multiplies them.
- An error inside a stream has status 200. Check `error.type`.

## Choosing

| If | Then |
|---|---|
| Someone is waiting | Stream |
| It can wait up to 24 hours | Batch, at half price. Match on `custom_id` |
| The same long start is used often | Cache, with stable content first |
| The same file is used often | Files API **and** caching |
| You need JSON as the answer | `output_config.format` |
| You need valid tool inputs | `strict: True` |
| A rule must hold | Code, permissions or a hook, not a prompt |

## Numbers

| | |
|---|---|
| Cache write | 1.25× for 5 minutes, 2× for 1 hour |
| Cache read | 0.1× on most models, 0.05× on Opus 5.5 and Sonnet 5.5 |
| Cache markers | Up to 4 |
| Smallest prompt cached | 512 tokens on current models |
| Batch | 100,000 requests or 256 MB; results kept 29 days |
| Request size | 128 MB |
| File size | 500 MB |

## Order matters

- **Cache:** tools → system → messages
- **Claude Code settings, strongest first:** managed → command line → local → project → user. Permission rules combine.

## Traps

1. `content[0].text` fails when a thinking block comes first.
2. Thinking uses up `max_tokens`.
3. Opus 5.5 rejects disabled thinking, forced tool choice and prefilled replies.
4. The Files API saves uploads, not tokens.
5. A `file_id` is open to the whole workspace, so never trust one from a browser.
6. Valid JSON can still be wrong.
7. `claude-opus-5-5` is a fixed version, not "the latest".
