# 3. Running tools

## Where does the work happen?

| | Runs on | You write | Examples |
|---|---|---|---|
| Your own tools | Your systems | The definition and the code | Look up an order, book a repair |
| Anthropic-defined client tools | Your systems | The code that carries it out | Bash, text editor, computer use |
| Server tools | Anthropic's systems | Nothing; you switch them on | Web search, web fetch, code execution |

This choice affects more than convenience:

- **Reach.** Only code on your systems can see your private network and data.
- **Control.** With your own tools, you can check, change or refuse every call.
- **Flow.** A server tool runs inside Anthropic's side of the request. Your code does not handle each call, but a long one can stop with `pause_turn`. Send the content back to let it continue.

Start with a built-in tool if one does the job. Build your own for your own systems and rules.

## Who approves?

Not all tools carry the same risk. Decide for each:

| Level | For | Example |
|---|---|---|
| Run it | Reading, with no side effects | Check stock |
| Run it, and log it | Small changes that can be undone | Add a note |
| Ask a person first | Costs money, contacts someone, hard to undo | Send a refund |
| Do not offer it | Never needed for this job | Delete a customer |

**Approval belongs in your code, not in the prompt.** When Claude asks for a risky tool, your code pauses, shows a person exactly what will happen, and runs it only if they agree.

Do not use an input such as `confirmed: true`. Claude fills in the inputs, so it would be approving itself.

Show the real values: "Refund £240 to J. Smith, order 5512", not "Allow refund tool?". And ask only when it matters. People who are asked every minute stop reading.

If the person says no, tell Claude so in the tool result, with the reason. Otherwise it may simply try again.

## Checking before you run

Treat the inputs as you would a web form filled in by a stranger:

1. Is this user allowed to do this, to this record?
2. Are the values in range?
3. Is the target on the allowed list: this folder, these addresses?

Module 7 builds these checks.

## Check yourself

A support agent has a `send_refund` tool. The prompt says "Always ask a manager before refunds over £100". Last week it refunded £300 without asking. What is the right fix?

<details><summary>Answer</summary>

Put the limit in code. When `send_refund` is called with more than £100, your code holds it and asks the manager. The prompt can still explain the rule, so that Claude tells the customer what to expect, but the code enforces it.
</details>

**Official docs:** [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)

Next: [4. MCP](4-mcp.md)
