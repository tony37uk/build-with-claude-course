# 4. Files, images and JSON

## Getting content in

A message's `content` can be a list that mixes text with images and documents. There are three ways to supply a file:

| Method | Best for |
|---|---|
| Base64 inside the request | Small files used once |
| A public URL | Files already on the web |
| The **Files API** | Files used more than once, or large ones |

With the Files API you upload once, then refer to the file by ID:

```python
import anthropic

client = anthropic.Anthropic()

with open("manual.pdf", "rb") as f:
    uploaded = client.files.upload(file=("manual.pdf", f, "application/pdf"))

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=2048,
    messages=[{
        "role": "user",
        "content": [
            {"type": "document", "source": {"type": "file", "file_id": uploaded.id}},
            {"type": "text", "text": "How do I adjust the rear brake?"},
        ],
    }],
)
```

## The block must match the file

| File | Block |
|---|---|
| PDF, plain text | `document` |
| JPEG, PNG, GIF, WebP | `image` |
| Data for the code execution tool | `container_upload` |
| Word or Excel | Not read directly. Convert to text, or to PDF if pictures matter |

The wrong block type returns a 400. CSV and Markdown work as documents if you upload them as `text/plain`.

## Files API facts worth remembering

- The limit is 500 MB a file. The Messages API limit is 128 MB a request.
- Uploading is free, but the content is **billed as input tokens each time** you use it. Uploading saves bandwidth, not tokens. To save tokens, use caching.
- Files stay until you delete them, unless you set `expires_in_seconds` when uploading.
- **Files belong to a workspace, not to a user.** Any key for that workspace can read them.

That last point is a security trap. If your app accepts a `file_id` from the browser, one customer could read another's document. Keep the list of who owns what on your server. For strict separation, use one workspace per customer.

## Getting reliable JSON out

Asking for "JSON only" in the prompt works most of the time. *Structured outputs* enforce the shape instead:

```python
from pydantic import BaseModel


class Ticket(BaseModel):
    product: str
    problem: str
    urgent: bool


response = client.messages.parse(
    model="claude-opus-5-5",
    max_tokens=2048,
    messages=[{"role": "user", "content": "My brakes failed on a hill today!"}],
    output_format=Ticket,
)

ticket = response.parsed_output
```

The SDK sends this as `output_config.format`. To get the same guarantee on the inputs to your tools, set `"strict": True` on the tool.

| You want | Use |
|---|---|
| Claude's **answer** in a set shape | `output_config.format` |
| Claude's **tool inputs** in a set shape | `strict: True` |

**The right shape does not mean the right facts.** Claude can return perfectly valid JSON with the wrong product in it, so still check values that matter.

**Be ready for it to fail.** If a reply is refused or cut short, its JSON may be incomplete. `parse()` then raises a `ValidationError`, before you can look at `stop_reason`. [Module 3, lesson 3](../../03-prompt-and-context-engineering/lessons/3-reliable-data.md) shows how to handle it.

## Check yourself

Your app sends the same 80-page PDF with every question. You move it to the Files API, and the bill does not change. Why?

<details><summary>Answer</summary>

You stopped re-uploading the file, but Claude still reads all 80 pages each time, and you pay for those input tokens. Add prompt caching, covered in the next lesson.
</details>

**Official docs:** [Files API](https://platform.claude.com/docs/en/build-with-claude/files) · [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)

Next: [5. Caching and batches](5-caching-and-batches.md)
