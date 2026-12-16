# 6. Surfaces and boundaries

"It worked in Claude, but not in our app." Same model, same question, different result. The cause is nearly always what surrounds the question.

## What each surface adds

A *surface* is any place you use Claude.

| | Claude apps (web, desktop, mobile) | Claude Code | Claude API |
|---|---|---|---|
| Default instructions | Anthropic's own system prompt | Claude Code's own instructions | None. Only what you send |
| Conversation history | Kept for you | Kept in the session | You store it and resend it |
| Reads `CLAUDE.md` | No | Yes | No |
| Reads your files | Only those you add or connect | Files in the project, subject to permissions | Only what you send |
| Tools | Built in, or connectors you add | Files, terminal and more | Only those you define or switch on |

So when you move a prompt from the Claude app to the API, you lose the app's instructions, history and tools. Decide which of them your app needs, and add them yourself.

The Claude Agent SDK sits between the last two columns: it gives your code an agent that works like Claude Code. Do not assume it has loaded a project's settings files. Check your configuration. Module 5 covers it.

## What crosses the boundary

Draw a line around your app. For every request, be able to answer:

1. **What goes out?** Claude sees only what is in the request. It cannot see your database, your screen or the user's account type unless you include them.
2. **Should it go out?** Send the fields the task needs, not the whole customer record.
3. **What comes back, and do we trust it?** Treat Claude's output like input from a user. Check it before it reaches a database, a web page or a shell.
4. **Where is the key?** On your server. Never in a browser or mobile app, where anyone can copy it.

## Instructions are not controls

A system prompt saying "never reveal other customers' orders" is a request. It usually works, but a determined user may get round it. If the order is not in the request, it cannot leak.

> Use prompts to shape behaviour. Use code to enforce rules.

The exam guide's phrase for the second half is *deterministic guardrails*. Module 7 goes further.

## Managing a session

As the API has no memory, your app decides what a "session" is:

| Decision | A sensible default |
|---|---|
| Where to keep history | Your database, as the full list of content blocks, not just the text |
| How to change it | Only add to the end. Editing earlier turns loses the cache, and on recent models can make thinking blocks invalid |
| When it gets long | Summarise or trim old tool results (module 3) |
| When to start afresh | When the task changes |
| Whose session it is | Check on the server that this user owns this conversation |

## Schemas at the boundary

Your tool and output schemas are a contract between Claude and your code:

- **Use a fixed list** (`enum`) when only certain values are allowed.
- **Let a field be empty** if the answer may be missing. If it is required, Claude may fill it with a guess.
- **Describe each field.** Claude reads the descriptions.
- **Do not ask Claude for what you already know.** Your server has the user's ID. If Claude supplies it, it can be wrong or manipulated.

## Check yourself

A tool called `get_orders` takes a `customer_id`. The system prompt says to use only the ID of the signed-in customer. What would you change?

<details><summary>Answer</summary>

Remove `customer_id` from the schema. Let your server take it from the signed-in session when it runs the tool. Claude then has no way to ask for someone else's orders, whatever the user types.
</details>

**Official docs:** [Claude Code settings](https://code.claude.com/docs/en/settings)

Next: [7. Configuration and CI](7-configuration-and-ci.md)
