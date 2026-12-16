# 4. Answers from documents

Claude does not know your returns policy. Asked about it, it may give one that sounds right. *Grounding* means giving Claude the documents and having it answer only from them.

A grounded assistant does three things:

1. Answers from what you supplied
2. Shows where each fact came from
3. Says so when the answer is not there

## Show the source: citations

Switch on citations for each document, and the API links each statement to the passage it came from:

```python
import anthropic

client = anthropic.Anthropic()

policy = "Customers may return unused items within 30 days of delivery."

response = client.messages.create(
    model="claude-opus-5-5",
    max_tokens=2048,
    messages=[{
        "role": "user",
        "content": [
            {
                "type": "document",
                "source": {"type": "text", "media_type": "text/plain", "data": policy},
                "title": "Returns policy",
                "citations": {"enabled": True},
            },
            {"type": "text", "text": "How long do I have to return something?"},
        ],
    }],
)

for block in response.content:
    if block.type == "text":
        print(block.text)
        for citation in block.citations or []:
            print("   from:", citation.document_title, "|", citation.cited_text)
```

The answer arrives as several text blocks. Join them to get the full reply.

| Source | The citation points to |
|---|---|
| Plain text | Character positions, counted from 0 |
| PDF | Page numbers, counted from 1 |
| Your own chunks | Chunk numbers, counted from 0 |

In each case the end is *exclusive*: a citation from page 5 to page 6 means page 5 only.

**Rules that catch people out**

- Switch citations on for **all** the documents in a request, or none.
- **Citations and structured outputs cannot be used together.** The request returns a 400. If you need both, ask for one `field: value` line for each field and read those.
- A scanned PDF with no text in it cannot be cited.

Why not just ask Claude to name its sources in the reply? It can get a quote slightly wrong. With this feature, `cited_text` is taken from your document, and it is not charged as output.

## Make "not found" an acceptable answer

Without permission to say "I don't know", a helpful model tries to help. Give it a clear way out:

> If the documents do not contain the answer, reply with exactly NOT_FOUND and nothing else. Staff then ask a manager, which is better than acting on a guess.

This works because it:

- gives **exact words** that your code can look for
- explains **why** that is a good result
- leaves no room for "I'm not sure, but usually..."

Then **test with questions that have no answer**. Many teams test only questions they know are covered, and never discover the guessing.

## Check in code

Treat an answer as reliable only if the reply finished and has at least one citation. If it states facts without a source, mark it as unverified, and do not show it as certain.

A citation shows where a statement came from. It does not prove that Claude understood the passage, or that the document is right. For important decisions, let people see the source.

## Check yourself

A legal team wants answers as JSON, with a citation for each. Their request turns on both features and returns a 400. What are their options?

<details><summary>Answer</summary>

They cannot use both in one request. They could keep citations and ask for simple `field: value` lines. Or they could make two requests: the first answers with citations, and the second turns that answer into JSON. With two, their code should carry the citations across itself, so that the second step cannot alter them.
</details>

**Official docs:** [Citations](https://platform.claude.com/docs/en/build-with-claude/citations)

Next: [5. All the documents, or some?](5-all-or-some.md)
