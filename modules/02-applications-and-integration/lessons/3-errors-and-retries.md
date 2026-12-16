# 3. Errors, retries and fallbacks

When a request fails, ask one question: **could the same request work if I sent it again?** If not, retrying wastes time and hides the real problem.

| Status | Type | Try again? | What to do |
|---|---|---|---|
| 400 | `invalid_request_error` | No | Fix the request. Also returned when a spend limit you set is reached |
| 401 | `authentication_error` | No | Fix the key |
| 403 | `permission_error` | No | Fix the access |
| 404 | `not_found_error` | No | Fix the model name, path or ID |
| 413 | `request_too_large` | No | Send less |
| 429 | `rate_limit_error` | Usually | Wait for the time in `retry-after` |
| 500 | `api_error` | Yes | Back off and retry |
| 504 | `timeout_error` | Yes | Retry, and use streaming for long replies |
| 529 | `overloaded_error` | Yes | Back off, then fall back to another model |

**429 and 529 are not the same.** A 429 is about *your* usage, so sending less helps. A 529 means the service is busy for many customers, and slowing down only your app may not help.

## The 429 you should not retry

Reaching your monthly spend cap also returns 429. It has no `retry-after` header and keeps failing until access is restored. The Python SDK gives it its own exception:

```python
try:
    response = client.messages.create(
        model="claude-opus-5-5", max_tokens=1024,
        messages=[{"role": "user", "content": "Hello"}],
    )
except anthropic.EnforcedSpendLimitReachedError:
    alert_the_team()          # retrying will not help
except anthropic.RateLimitError:
    slow_down()               # this one will pass
```

The order matters. The first is a subclass of the second, so the other way round it would never be reached.

## Good retry manners

1. **Do what `retry-after` says** when it is there.
2. **Otherwise back off**: wait about 0.5, 1, 2, then 4 seconds, up to a limit.
3. **Add some randomness** (*jitter*), so that a thousand clients do not all return at once.
4. **Limit the attempts**, then fall back or tell the user.

## Know what the SDK already does

The official SDK retries connection errors, 408, 409, 429 and 5xx twice by default, and obeys `retry-after`. For many apps that is enough. Two warnings:

- **Retries multiply.** Your own loop of 3 around the SDK's 3 attempts makes 9 requests. Choose one layer, and set `max_retries=0` if it is yours.
- **It does not cover failures inside a stream.** Those are yours to handle.

## Falling back to another model

Use a second model when the first stays overloaded. The main choices:

| Situation | Fall back? |
|---|---|
| Overloaded after several tries | Yes |
| `refusal` stop reason | Usually yes; `stop_details` names the category |
| Refusal with category `reasoning_extraction` | No. Change the prompt, which asks Claude to reveal its reasoning |
| 400 | No. Fix the request |
| 401 | No. The same key fails everywhere |

Before relying on a fallback, test your prompts on that model. Features differ too: a setting one model accepts may be a 400 on another. Record which model answered, or a drop in quality will be hard to explain.

## Log the request ID

Every response carries one: `error.request_id` on errors, `message._request_id` on success. Anthropic support will ask for it.

## Check yourself

During a busy hour your app gets a burst of 429s. A teammate suggests raising `max_retries` from 2 to 10. Good idea?

<details><summary>Answer</summary>

Not as the main fix. You are sending more than your limit allows, and more retries add traffic. Queue or spread out the requests, move non-urgent work to batches, cut tokens per request, or ask for a higher limit.
</details>

**Official docs:** [Errors](https://platform.claude.com/docs/en/api/errors)

Now do the [lab](../lab/README.md), then continue to [4. Files, images and JSON](4-files-images-and-json.md)
