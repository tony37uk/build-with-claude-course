# 1. Clear prompts

Claude knows a great deal about the world and nothing about your situation. A good prompt fills that gap.

**A quick test:** show your prompt to a colleague who knows nothing about the task. If they would have to ask you a question, so would Claude. The difference is that Claude will usually guess instead.

## Say what you want

| Vague | Clear |
|---|---|
| Summarise this review. | Summarise this review in two sentences for our product team. Cover what broke and how soon. |
| Keep it short. | Use no more than 50 words. |
| Don't use jargon. | Write for a customer who has never repaired a bike. |

The last row matters. **Saying what to do works better than saying what to avoid**, which still leaves many wrong options open.

## Give the reason

> Never use abbreviations.

> Never use abbreviations, because a screen reader will read this aloud.

The second is better. Claude can now work out cases you did not mention, such as symbols and tables.

## Show examples

Examples are often the quickest way to fix format and tone.

| Number | Called | Use when |
|---|---|---|
| None | Zero-shot | The task is common and the instructions are clear |
| One | Single-shot | You only need to show a format |
| 3 to 5 | Multi-shot | There are judgement calls or difficult cases |

Claude copies what it sees, so choose with care:

- **Vary them.** If every example is a complaint, Claude may treat everything as a complaint.
- **Include the hard cases**, not just the easy ones.
- **Check that they follow your own rules.** If an example breaks a rule, Claude may follow the example.

## Label the parts

Simple tags show Claude where one thing ends and the next begins:

```xml
<instructions>
Sort the message into one topic: returns, workshop or other.
If it fits two, choose the one the customer needs help with first.
</instructions>

<examples>
<example>
<message>My new wheel is buckled. Can I send it back?</message>
<topic>returns</topic>
</example>
<example>
<message>You serviced my bike last week and the gears still slip.</message>
<topic>workshop</topic>
</example>
</examples>

<message>
{customer_message}
</message>
```

No tag names are special. Choose ones that describe the content, and use them consistently.

## Where to put things

| In the system prompt | In the user message |
|---|---|
| Role, tone, lasting rules | This request |
| What to do when unsure | This customer's details |
| Anything the user must not override | Documents for this question |

**With long documents, put the documents first and the question last.** Anthropic reports better answers this way on long, complex inputs. It also helps caching, as the part that changes comes at the end.

## Treat user text as data

If you paste a customer's message straight into your prompt, anything in it can look like your own instructions. Three habits help:

1. Put it inside its own tags, and say that the contents are data.
2. Escape `<` and `>` in it, so that it cannot close the tag early.
3. Limit its length.

These lower the risk but do not remove it. Module 7 covers the stronger protections.

## Check yourself

Your prompt says "Reply in plain text, with no Markdown". The prompt itself is full of headings, bold text and bullet points, and so are the replies. What would you change?

<details><summary>Answer</summary>

Write the prompt in plain paragraphs, as its style affects the reply. Then say what you want instead of what you do not: "Write in short paragraphs. This will be sent as a text message, which cannot show formatting."
</details>

**Official docs:** [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

Next: [2. Fixing prompts](2-fixing-prompts.md)
