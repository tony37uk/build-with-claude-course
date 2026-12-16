# 5. All the documents, or some?

You have 300 pages of manuals. For each question you can send Claude everything, or find the relevant pages first and send only those. The second is called *retrieval*, or *RAG* (retrieval-augmented generation).

| | Send everything | Retrieve |
|---|---|---|
| How it works | All documents in every request, cached | Search first, then send the best matches |
| Main strength | Nothing is missed. Simple to build | Handles any amount. Cheaper for large collections |
| Main weakness | Must fit, and you pay for all of it | If the search misses a page, Claude never sees it |

## Four things decide it

**1. Size.** Does it fit in the context window, with room for the conversation and the answer? If not, you must retrieve.

**2. Cost and traffic.** Take 200,000 tokens of documents on Opus 5.5, checked December 2026:

| Method | Input cost for each question |
|---|---|
| Everything, no cache | $0.80 |
| Everything, read from the cache | $0.04 |
| Retrieve 5,000 tokens | $0.02 |

With a steady flow of questions, caching makes the simple method reasonable. With one question every few hours, the cache expires and you pay to write it again each time ($1.00 or more). Then retrieval is far cheaper.

**3. Freshness.** If documents change every few minutes, each change breaks the cache from that point on. A search index can update one page at a time. If they change monthly, either method works.

**4. Who may see what.** If users have different permissions, filter **before** Claude sees anything. That points to retrieval, or a separate set for each group.

## A sensible order

1. If it fits and is fairly stable, **start by sending everything, with caching**. It is quick to build, and shows you the best quality to expect.
2. Move to retrieval when size, cost, freshness or permissions force you to.
3. Compare the two on the same questions, so that you know what you lose.

You can also combine them: keep a short core set in every request and search for the rest.

## When retrieval goes wrong

If the answer is wrong, find out which half failed. **Look at what was sent to Claude.**

| The right passage was | The problem is | Fix |
|---|---|---|
| Not sent | The search | Better search, better chunks, or send more of them |
| Sent, but ignored | The prompt | Clearer instructions, less clutter |
| Sent without its context | The chunks | Add the title and section to each chunk |

The third is common. A chunk reading "It must be replaced every 12 months" is useless if nobody knows what "it" is.

Changing the prompt cannot fix a passage that Claude never received.

## Check yourself

A company has 40 pages of staff policy, updated twice a year. Staff ask about 200 questions an hour. A developer proposes a vector database. What do you suggest?

<details><summary>Answer</summary>

Start without it. Forty pages fit easily, they rarely change, and with 200 questions an hour the cache stays warm. Sending everything is simpler and cannot miss a page. Keep retrieval in mind if the collection grows, or if some policies are confidential.
</details>

**Official docs:** [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) · [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching)

Next: [6. Long sessions](6-long-sessions.md)
