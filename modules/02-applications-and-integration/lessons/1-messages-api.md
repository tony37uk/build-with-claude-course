# 1. The Messages API

Nearly everything you build on Claude goes through one endpoint. You send a list of messages, and you get one message back.

```python
import anthropic

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=2048,
    system="You are a support agent for a bike shop.",
    messages=[{"role": "user", "content": "My chain keeps slipping."}],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
```

## Three things to know about the request

**The API has no memory.** Every request stands alone. To continue a conversation, you send the whole history again, including Claude's earlier replies. If Claude "forgets" something, first check what your code sent.

**`max_tokens` is a hard stop, not a target.** Claude does not plan its answer to fit. Thinking counts towards the limit as well as visible text, so a low limit can leave you with no text at all.

**`system` is separate from `messages`.** Put lasting instructions there: role, rules and tone. Put the changing request in a user message.

## Read blocks by type, never by position

`response.content` is a list of blocks. Many older tutorials use `response.content[0].text`. That breaks on current models, because a `thinking` block often comes first. Loop through the blocks and check `type`, as above.

## Thinking and effort

On recent models Claude decides how much to think (*adaptive thinking*). You steer it with effort:

```python
response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=8000,
    output_config={"effort": "low"},  # low, medium, high, xhigh or max
    messages=[{"role": "user", "content": "Sort these three names: Cy, Al, Bo"}],
)
```

The defaults differ: Opus 5.5 uses `medium` and Sonnet 5.5 uses `high`. Set effort yourself so that changing model does not quietly change your costs.

## Stop reasons: the most useful field in the response

`stop_reason` tells you why Claude stopped. Check it before you use the content.

| Value | What happened | What your code should do |
|---|---|---|
| `end_turn` | Claude finished | Use the reply |
| `max_tokens` | Hit your limit | Treat as cut short: raise the limit or continue |
| `model_context_window_exceeded` | The context window is full | Treat as cut short: shorten the history |
| `stop_sequence` | Hit one of your stop strings | Read `response.stop_sequence` to see which |
| `tool_use` | Claude wants your code to run a tool | Run it and send back the result |
| `pause_turn` | A tool run by Anthropic needs more time | Send Claude's content back unchanged to continue |
| `refusal` | Claude declined | Read `stop_details`, then try a fallback model or tell the user |

All seven arrive with HTTP 200. **A successful request is not the same as a finished answer.**

## A tool call is a round trip

Claude never runs your function. It asks, you run it, and you report back.

```python
def run_tool(name, args):
    if name == "get_stock":
        return f"{args['part']}: 4 in stock"
    raise ValueError(f"unknown tool {name}")


tools = [{
    "name": "get_stock",
    "description": "Look up how many of a bike part are in stock.",
    "input_schema": {
        "type": "object",
        "properties": {"part": {"type": "string"}},
        "required": ["part"],
    },
}]
messages = [{"role": "user", "content": "Do you have any 9-speed chains?"}]

for _ in range(10):  # always cap the loop
    response = client.messages.create(
        model="claude-opus-5-5", max_tokens=4096, tools=tools, messages=messages
    )
    if response.stop_reason != "tool_use":
        break
    results = []
    for block in response.content:
        if block.type == "tool_use":
            try:
                results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": run_tool(block.name, block.input),
                })
            except Exception as error:
                results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": str(error),
                    "is_error": True,
                })
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": results})
```

Four rules cause most of the 400 errors here:

1. Send Claude's content back **unchanged**, thinking blocks included.
2. Return **one result for every** `tool_use` block, all in the same user message.
3. Match each result to its call with `tool_use_id`.
4. Send only results in that message. Extra text beside them can cause an error, or teach Claude to stop early.

If a tool fails, return the error with `is_error: True`. Claude can often recover by trying something else.

## Out-of-date habits to unlearn

These worked on older models and now return a 400 error on Opus 5.5:

| Old habit | Do this instead |
|---|---|
| `thinking: {"type": "disabled"}`, or a `budget_tokens` value | Lower the effort |
| `tool_choice` of `any` or `tool`, to force a tool | Use `auto`, and say in the prompt when the tool applies |
| Ending `messages` with a half-written assistant reply (*prefill*) | Use structured outputs ([lesson 4](4-files-images-and-json.md)) |

Sonnet 5.5 differs slightly: its lowest thinking setting is `{"type": "between_tools"}`.

## Check yourself

Your app shows an empty reply. The request returned 200 and the log shows `stop_reason: max_tokens`. What happened?

<details><summary>Answer</summary>

Claude probably spent the whole allowance on thinking, so it never reached the visible text. Raise `max_tokens`, or lower the effort if the task is simple. Retrying the same request would probably fail in the same way.
</details>

**Official docs:** [Stop reasons](https://platform.claude.com/docs/en/api/handling-stop-reasons) · [What's new in Opus 5.5](https://platform.claude.com/docs/en/models/opus-5-5/whats-new-opus-5-5)

Next: [2. Streaming](2-streaming.md)
