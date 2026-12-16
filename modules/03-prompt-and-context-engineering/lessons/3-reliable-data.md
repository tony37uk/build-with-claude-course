# 3. Data your code can rely on

When a person reads Claude's reply, small differences do not matter. When code reads it, one unexpected word can stop everything.

## First choice: structured outputs

Give Claude a schema and the API makes the reply fit it. Module 2 introduced this. Here is how to design one well:

```python
from typing import Literal, Optional

import anthropic
from pydantic import BaseModel, Field


class Ticket(BaseModel):
    reason: str = Field(description="One sentence on why this topic fits")
    topic: Literal["returns", "workshop", "other"]
    order_number: Optional[str] = Field(description="Null if the customer does not give one")


client = anthropic.Anthropic()
response = client.messages.parse(
    model="claude-opus-5-5",
    max_tokens=4096,
    messages=[{"role": "user", "content": "My new wheel is buckled. Can I send it back?"}],
    output_format=Ticket,
)
print(response.parsed_output)
```

Four choices here prevent common problems:

- **A fixed list** (`Literal`) means you never see a topic you did not plan for.
- **An "other" option** gives unusual cases somewhere to go.
- **Allowing null** means Claude need not invent an order number.
- **The reason comes first**, so it is written before the topic is chosen.

## What the schema does not check

| | Enforced by the API? |
|---|---|
| The right fields, and no others | Yes |
| The right types, and the fixed lists | Yes |
| Number ranges and text lengths | **No.** The Python SDK checks them after the reply arrives |
| Whether the facts are true | **No** |

Two details to know. Claude may change the capital letters in a fixed list, so compare without regard to case. And every object must set `additionalProperties` to false, which the SDK does for you.

## The trap in `parse()`

A reply that was cut short or refused may not fit your schema. It seems sensible to check `stop_reason` first. But `parse()` reads the JSON *before* it gives you the response, so it can raise an error and you never see the stop reason. We tested this on SDK 2.22.0:

| What happened | What `parse()` did |
|---|---|
| Finished normally | Returned the data |
| Cut short by `max_tokens` | Raised `ValidationError` |
| Refused, with some text | Raised `ValidationError` |
| Refused, with no text | Returned `None` as the data |

So handle both:

```python
from pydantic import ValidationError

try:
    response = client.messages.parse(
        model="claude-opus-5-5",
        max_tokens=4096,
        messages=[{"role": "user", "content": "My new wheel is buckled."}],
        output_format=Ticket,
    )
    ticket = response.parsed_output      # can still be None
except ValidationError:
    ticket = None                        # cut short, refused or out of range
```

If you need to know which it was, use `messages.create` with `output_config.format`. Check `stop_reason`, then read the JSON yourself.

## When you cannot use a schema

Sometimes you have only free text: an older prompt, a reply with citations, or another system's output. Then assume the worst. You may receive:

- JSON inside a Markdown code block
- a friendly sentence before or after it
- half an object
- valid JSON with a field missing
- `"false"` as text, which Python treats as true
- an apology, with no JSON at all

**Defensive parsing** means three steps, in this order:

1. **Find** the data. Use a real JSON parser, not a search pattern, because braces can appear inside text.
2. **Check** every field: is it there, is it the right type, is it an allowed value?
3. **Fail safely.** Return "no result" and let the calling code decide. Never pass on half a record or fill gaps with guesses.

## After a failure

| Cause | Next step |
|---|---|
| Cut short | Try again with a higher `max_tokens` |
| Did not fit the rules | Try once more, and tell Claude what was wrong |
| Refused | Do not repeat it. Use a fallback, or pass it to a person |
| Failed twice | Pass it to a person |

Count your failures. If they rise from 1% to 5%, something has changed.

## Check yourself

A form needs a customer's phone number, so the schema makes `phone` required text. You find "555-0100" in many records where the customer gave no number. Why?

<details><summary>Answer</summary>

The schema left no honest option. Claude had to supply some text, so it made up a number. Allow null, and say in the description to use null when no number is given. Then check the old records.
</details>

**Official docs:** [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

Next: [4. Answers from documents](4-answers-from-documents.md)
