# 2. Streaming

Streaming sends the reply piece by piece. Use it when a person is waiting, or when the reply may be long. Without it, a long request can hit a timeout before anything arrives.

```python
import anthropic

client = anthropic.Anthropic()

with client.messages.stream(
    model="claude-opus-5-5",
    max_tokens=8000,
    messages=[{"role": "user", "content": "Write a short story about a lighthouse."}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    message = stream.get_final_message()

print(message.stop_reason)
```

If you want the safety of streaming but not the pieces, skip the loop and call `get_final_message()`.

## The order of events

```
message_start              the empty message; stop_reason is null
  content_block_start      a block opens (thinking, text or tool_use)
  content_block_delta      a piece of that block; repeats
  content_block_stop       the block closes
  ...                      more blocks
message_delta              the real stop_reason, and token usage
message_stop               the end
```

`ping` events can appear anywhere, and new event types may be added. If you parse events yourself, ignore any you do not recognise.

Two points the exam guide calls *terminal-event semantics*:

- **`stop_reason` arrives only in `message_delta`.** Until then you do not know whether the reply is complete, cut short or refused.
- **`content_block_stop` ends a block, not the message.** A tool call's input arrives as fragments of JSON. Do not parse it until its block has closed.

## Streams fail in ways normal requests do not

Once the server sends status 200, it cannot change its mind. So a failure part-way through looks different.

**An error event.** In the Python SDK this raises an exception, but a generic one. We tested it on SDK 2.22.0:

| When the overload happens | Exception raised | `status_code` | `error.type` |
|---|---|---|---|
| Before the stream starts | `OverloadedError` | 529 | `overloaded_error` |
| Part-way through | `APIStatusError` | **200** | `overloaded_error` |

Code that catches only `OverloadedError`, or checks only for 529, misses the second case. **Check `error.type`.**

**A stream that just ends.** A proxy or server can close the connection cleanly, with no error. In our test the SDK raised nothing, and `stop_reason` was `None`. If you have no stop reason, you do not have a finished reply.

The SDK does not retry either of these for you.

## What to do with half a reply

You have three choices, and all can be right:

- **Start again** and clear what the user saw. Simple and safe for short replies.
- **Keep it and say so**, with a "Continue" button. Good for long text.
- **Throw it away.** Always do this for tool calls, as half a tool call is not safe to run.

What you must not do is add a second attempt on the end of the first, or save half a reply as if it were whole.

## Check yourself

A colleague's code saves a reply to the database on every `content_block_stop`. What can go wrong?

<details><summary>Answer</summary>

It can save partial replies. A message may have several blocks, and after the first one closes the reply could still be cut short, refused or lost to an error. Save once the message has ended and you have checked `stop_reason`.
</details>

**Official docs:** [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming)

Next: [3. Errors, retries and fallbacks](3-errors-and-retries.md)
