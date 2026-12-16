# Module 4 quiz

12 questions. Choose one answer unless the question says otherwise. Allow 20 minutes, and aim for 10 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

Claude often calls `get_user` when it should call `get_account`. Both descriptions say "Gets user information". What is the best fix?

- **A.** Force the right tool with `tool_choice`
- **B.** Write descriptions that say what each returns and when to use it
- **C.** Put `get_account` first in the list
- **D.** Move to a larger model, which is better at telling similar tools apart

<details><summary>Answer</summary>

**B** · *Tool Design and Response Shaping*

- **A** is wrong. Your code would have to know the answer already, and current models reject it.
- **B** is right. Claude chooses from the descriptions, and these two are the same.
- **C** is wrong. Order does not explain the difference.
- **D** is wrong. No model can tell two identical descriptions apart.

</details>

## Question 2

A `search_orders` tool returns every match in full. One customer has 900 orders, and replies have become slow and costly. What should the tool return?

- **A.** All 900, but with short field names
- **B.** The first 10, with no comment
- **C.** An error saying there are too many, so that the customer has to be asked
- **D.** The most relevant few, the total, and how to narrow the search

<details><summary>Answer</summary>

**D** · *Tool Design and Response Shaping*

- **A** is wrong. It saves little and makes the result harder to read.
- **B** is wrong. Claude would think there are only 10.
- **C** is wrong. It gives Claude nothing to work with.
- **D** is right. Claude can answer, or ask for exactly what it needs.

</details>

## Question 3

Which error message helps Claude most?

- **A.** "No booking has the reference B-77. Ask the customer to check it, or use find_bookings with their email."
- **B.** "Error: NoneType has no attribute 'id'"
- **C.** "Something went wrong"
- **D.** An empty result, with no error

<details><summary>Answer</summary>

**A** · *Tool Design and Response Shaping*

- **A** is right. It says what is wrong and gives two ways forward.
- **B** is wrong. It means nothing to Claude, and reveals your code.
- **C** is wrong. Claude can only guess whether to try again.
- **D** is wrong. Claude may tell the customer something that is not true.

</details>

## Question 4

A payment tool sometimes runs twice when the network is slow. What should you add?

- **A.** A line in the prompt: "Never pay twice, even if the first payment seems to have failed"
- **B.** A longer wait between calls
- **C.** A unique request ID, so that a repeat returns the first result
- **D.** A second tool that cancels payments

<details><summary>Answer</summary>

**C** · *Tool Design and Response Shaping*

- **A** is wrong. The repeat may come from the network, not from Claude.
- **B** is wrong. It makes doubles rarer, not impossible.
- **C** is right. A repeat then does no harm, whoever caused it.
- **D** is wrong. It tidies up after the damage.

</details>

## Question 5

An agent can delete files. You want a person to approve each deletion. Where should that happen?

- **A.** In an input called `approved`, which Claude sets
- **B.** In the system prompt: "Always ask the user, and wait for a yes, before you delete anything"
- **C.** In the tool's description
- **D.** In your code, which pauses the call and shows a person what will be deleted

<details><summary>Answer</summary>

**D** · *Tool Design and Response Shaping*

- **A** is wrong. Claude would be approving itself.
- **B** is wrong. It may be forgotten or talked round.
- **C** is wrong. It is also only guidance.
- **D** is right. The tool cannot run until a person agrees.

</details>

## Question 6

Your request gives Claude 80 tools, mostly unused. Costs are high and it sometimes picks badly. Which **two** changes help?

- **A.** Use tool search, so that definitions load when needed
- **B.** Combine closely related tools that carry the same risk
- **C.** Repeat the most important tools at the end of the list
- **D.** Shorten every description to three words

<details><summary>Answer</summary>

**A and B** · *Tool Design and Response Shaping*

- **A** is right. It cuts the tokens in each request and shortens the list.
- **B** is right. There are fewer definitions and clearer choices.
- **C** is wrong. It adds tokens, and duplicates confuse.
- **D** is wrong. Claude then cannot tell what the tools are for.

</details>

## Question 7

An MCP server offers a list of office addresses that the application shows to Claude at the start of each session. Claude does not decide when to load it. Which type fits best?

- **A.** A tool
- **B.** A resource
- **C.** A prompt
- **D.** A Skill

<details><summary>Answer</summary>

**B** · *MCP Server Development and Integration*

- **A** is wrong. The model decides when to call a tool.
- **B** is right. It is data that the application chooses to load.
- **C** is wrong. That is a ready-made request chosen by the user.
- **D** is wrong. That is not something an MCP server offers.

</details>

## Question 8

A developer adds `print("starting")` to a stdio MCP server. The client can no longer connect. Why?

- **A.** `print` is too slow
- **B.** The server now needs authentication, because it has started to send text to the client
- **C.** Standard output carries the protocol's messages, so the extra text corrupts them
- **D.** stdio servers cannot start other functions

<details><summary>Answer</summary>

**C** · *MCP Server Development and Integration*

- **A** is wrong. Speed is not the problem.
- **B** is wrong. Printing does not change access.
- **C** is right. Logs should go to standard error.
- **D** is wrong. They can run any code.

</details>

## Question 9

Your MCP tool raises a plain `ValueError("Date must be in the future")`. Claude keeps trying past dates. What is happening, with version 2 of the Python library?

- **A.** Claude sees only a general failure, as the message is hidden. Raise a `ToolError` instead
- **B.** Claude ignores all error messages
- **C.** The client has cached the first error
- **D.** The tool needs `strict: True`

<details><summary>Answer</summary>

**A** · *MCP Server Development and Integration*

- **A** is right. Only the text of a `ToolError` reaches the model.
- **B** is wrong. It reads them, when it is given them.
- **C** is wrong. Nothing suggests caching.
- **D** is wrong. It checks the shape of a date, not whether it is in the future.

</details>

## Question 10

A company wants one MCP server for its finance system, used by 200 staff with different access rights. Which design is best?

- **A.** stdio on each laptop, with a shared finance password
- **B.** HTTP with no sign-in, as it is on the company network
- **C.** HTTP with one service account that can see everything, so that no request is refused
- **D.** HTTP with OAuth, checking each user's rights on every request

<details><summary>Answer</summary>

**D** · *MCP Server Development and Integration*

- **A** is wrong. Every laptop would hold a powerful password.
- **B** is wrong. Anyone on the network could read everything.
- **C** is wrong. The server could not tell who should see what.
- **D** is right. Staff sign in as themselves and see only what they should.

</details>

## Question 11

A team wants Claude Code to follow its 15-page style guide when writing customer emails. They do this a few times a week. What fits best?

- **A.** A Skill
- **B.** An MCP server
- **C.** All 15 pages in `CLAUDE.md`
- **D.** A custom tool called `write_email`

<details><summary>Answer</summary>

**A** · *Capability Mechanism Selection*

- **A** is right. It is know-how, needed only sometimes, so it loads when it is used.
- **B** is wrong. No new access is needed.
- **C** is wrong. It would be loaded in every session, used or not.
- **D** is wrong. Claude can already write. It needs to know how you want it done.

</details>

## Question 12

Four internal applications, built by different teams, all need to read the same booking system. What should the booking team provide?

- **A.** A code sample for each team to copy
- **B.** An MCP server that they maintain
- **C.** A Skill describing the system
- **D.** A long system prompt

<details><summary>Answer</summary>

**B** · *Capability Mechanism Selection*

- **A** is wrong. There would be four versions to keep up to date.
- **B** is right. They build it once, each application connects to it, and the owners stay in charge.
- **C** is wrong. It gives knowledge, but no access.
- **D** is wrong. It cannot reach the booking system.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 1, 6 | [Lesson 1](lessons/1-designing-tools.md) |
| 2, 3, 4 | [Lesson 2](lessons/2-results-and-errors.md) |
| 5 | [Lesson 3](lessons/3-running-tools.md) |
| 7, 8, 9, 10 | [Lesson 4](lessons/4-mcp.md) |
| 11, 12 | [Lesson 5](lessons/5-choosing.md) |
