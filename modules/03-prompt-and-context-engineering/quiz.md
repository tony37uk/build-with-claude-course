# Module 3 quiz

14 questions. Choose one answer unless the question says otherwise. Allow 25 minutes, and aim for 11 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

A prompt sorts emails by urgency. Tests show that it is wrong mainly on emails that are politely worded but describe a serious problem. What is the best change?

- **A.** Add "Be very careful with urgency"
- **B.** Say that urgency depends on the problem and not the tone, and add examples of polite but serious emails
- **C.** Raise `max_tokens`
- **D.** Add ten examples of angry emails, so that Claude can see more clearly what an urgent message usually looks like

<details><summary>Answer</summary>

**B** · *Prompt Revision*

- **A** is wrong. It does not say what to do differently.
- **B** is right. It names the rule Claude was missing and shows it on the cases that fail.
- **C** is wrong. The replies are not being cut off.
- **D** is wrong. Those already work, and could strengthen the link with tone.

</details>

## Question 2

After moving to a recent model, an assistant searches the web for almost every question, even simple sums. The system prompt says "IMPORTANT: You MUST ALWAYS search if in doubt!" What should you do first?

- **A.** Remove the search tool
- **B.** Add "NEVER search for simple questions!" on the next line
- **C.** Ask Claude to explain each search
- **D.** Replace it with a calm statement of when to search

<details><summary>Answer</summary>

**D** · *Prompt Revision*

- **A** is wrong. Some questions do need it.
- **B** is wrong. Two shouted rules now pull against each other.
- **C** is wrong. It adds output, and the searches continue.
- **D** is right. Recent models follow the system prompt closely, so strong wording is taken at its word.

</details>

## Question 3

Where should you put "Never quote a price without checking the price list" in a customer chat app?

- **A.** In the system prompt
- **B.** In the first user message
- **C.** In each of Claude's earlier replies
- **D.** In the title of a document

<details><summary>Answer</summary>

**A** · *Prompt Revision*

- **A** is right. It is a lasting rule for every turn, and comes from you rather than the user.
- **B** is wrong. It would mix your rule with the customer's words.
- **C** is wrong. That rewrites the history and breaks the cache.
- **D** is wrong. It is not an instruction there, and is easy to miss.

</details>

## Question 4

You fixed a prompt that failed on refund questions. What makes it most likely that the fix will last?

- **A.** A note in the team chat
- **B.** Writing the rule three times in the prompt, at the start, the middle and the end
- **C.** Adding the failed cases to the tests that run on every prompt change
- **D.** Testing the refund questions once more

<details><summary>Answer</summary>

**C** · *Prompt Revision*

- **A** is wrong. Nobody will read it before the next change.
- **B** is wrong. Repeating it does not protect it from later edits.
- **C** is right. If a later edit brings the problem back, you will see it at once.
- **D** is wrong. It shows that the fix works today, not next month.

</details>

## Question 5

A schema has a required text field called `delivery_date`. Some customers give no date, yet every record has one. What is the best fix?

- **A.** Ask Claude to be accurate
- **B.** Delete records with dates that look wrong
- **C.** Use free text instead of a schema
- **D.** Allow null, and describe when to use it

<details><summary>Answer</summary>

**D** · *Structured Output and Defensive Parsing*

- **A** is wrong. It still has to put something in the field.
- **B** is wrong. You cannot tell an invented date from a real one.
- **C** is wrong. You would lose the guarantees and could still get invented dates.
- **D** is right. Claude then has an honest option.

</details>

## Question 6

Your code calls `client.messages.parse()`, then checks `response.stop_reason`. In production it sometimes crashes with `ValidationError` before the check. What is the most likely cause?

- **A.** A reply was cut short, so its JSON is incomplete
- **B.** The API key has expired
- **C.** The schema has too many fields
- **D.** Streaming is switched off

<details><summary>Answer</summary>

**A** · *Structured Output and Defensive Parsing*

- **A** is right. The SDK reads the JSON before it returns the response, so your check never runs.
- **B** is wrong. That raises an authentication error.
- **C** is wrong. The API would reject the request itself.
- **D** is wrong. It makes no difference here.

</details>

## Question 7

You must read JSON from an older system that returns free text. Sometimes there is a sentence before the JSON, and sometimes a field is missing. Which **two** steps belong in your code?

- **A.** Take everything between the first `{` and the last `}`, and trust it
- **B.** Use a JSON parser to find the object, wherever it starts
- **C.** Fill any missing field with a likely value
- **D.** Check each field, and return "no result" if one is missing or wrong

<details><summary>Answer</summary>

**B and D** · *Structured Output and Defensive Parsing*

- **A** is wrong. Braces can appear in the text, and nothing has been checked.
- **B** is right. It copes with text on either side and with braces inside strings.
- **C** is wrong. That hides the failure and puts invented data in your system.
- **D** is right. The calling code can then decide what to do.

</details>

## Question 8

A policy assistant sounds confident about topics its documents do not cover. Which change helps most?

- **A.** Ask for longer answers, with more explanation
- **B.** Lower the effort
- **C.** Tell it to reply `NOT_FOUND` when the documents have no answer, and test with such questions
- **D.** Add more examples of good answers, so that Claude sees the standard that you expect from every reply

<details><summary>Answer</summary>

**C** · *Grounding and Source Citation*

- **A** is wrong. It gives more room for invention.
- **B** is wrong. It does not give Claude another option.
- **C** is right. It gives an acceptable way out, and proves that it is used.
- **D** is wrong. If every example has an answer, they teach Claude always to give one.

</details>

## Question 9

A request turns on citations for its documents and also sets `output_config.format`. What happens?

- **A.** The citations appear inside the JSON
- **B.** The API returns a 400 error
- **C.** The citations are silently ignored
- **D.** It works, but costs twice as much

<details><summary>Answer</summary>

**B** · *Grounding and Source Citation*

- **A** is wrong. The two features do not combine.
- **B** is right. They cannot be used in the same request.
- **C** is wrong. The request fails; it does not carry on without them.
- **D** is wrong. It does not run at all.

</details>

## Question 10

A team has 60 pages of product guides that change about once a month. Customers ask hundreds of questions an hour. What should they try first?

- **A.** Put all the guides in every request, with prompt caching
- **B.** Build a search index and send three passages for each question
- **C.** Rely on what Claude already knows
- **D.** Put all the guides in every request, without caching

<details><summary>Answer</summary>

**A** · *Grounding and Source Citation*

- **A** is right. They fit, rarely change, and are used often enough to keep the cache warm.
- **B** is wrong. It may be useful later, but adds work and can miss the right page.
- **C** is wrong. It does not know these guides.
- **D** is wrong. It works, but pays full price for the same pages every time.

</details>

## Question 11

A retrieval system gives a wrong answer about warranties. The correct page exists, but your log shows that it was not among the passages sent to Claude. What should you change?

- **A.** The wording of the system prompt, to tell Claude to look harder for warranties
- **B.** The model, to a higher tier
- **C.** The search: how pages are split, matched or how many are sent
- **D.** `max_tokens`

<details><summary>Answer</summary>

**C** · *Grounding and Source Citation*

- **A** is wrong. Claude cannot use a page it never received.
- **B** is wrong. A stronger model would not have the page either.
- **C** is right. This is the step that failed.
- **D** is wrong. The answer was wrong, not cut off.

</details>

## Question 12

An agent has read 80 files. Old file contents fill most of its context, and costs are rising. It still has a clear idea of its goal. What is the best first step?

- **A.** Start a fresh session
- **B.** Clear the old tool results, and keep the recent ones
- **C.** Delete the messages that contain the old results
- **D.** Move to a model with a higher price

<details><summary>Answer</summary>

**B** · *Context Management for Long-Running Sessions*

- **A** is wrong. It would throw away useful progress when only the file contents are in the way.
- **B** is right. This removes the bulk and leaves the conversation as it is.
- **C** is wrong. Each tool call needs its result, so the request would fail.
- **D** is wrong. It does not reduce the context.

</details>

## Question 13

A support chat was about a broken gear. The customer now asks about a job at the company. The history is long and full of gear details. What should the app do?

- **A.** Compact the conversation
- **B.** Carry on, as more context is always better
- **C.** Ask Claude to forget about gears
- **D.** Start a fresh session for the new topic

<details><summary>Answer</summary>

**D** · *Context Management for Long-Running Sessions*

- **A** is wrong. The summary would still be about gears.
- **B** is wrong. Old details cost money and can distract.
- **C** is wrong. The text would still be sent with every request.
- **D** is right. Nothing in the old conversation helps with the new one.

</details>

## Question 14

To save money, a developer removes one old tool result from the history on every turn. Input costs go up. Why?

- **A.** Each change breaks the cache from that point, so it must be written again
- **B.** Claude thinks harder when results are missing
- **C.** The placeholder text is longer than the results
- **D.** Pruned requests are charged at a higher rate

<details><summary>Answer</summary>

**A** · *Context Management for Long-Running Sessions*

- **A** is right. It is cheaper to clear a large amount, less often.
- **B** is wrong. That would show in the output costs.
- **C** is wrong. Tool results are usually far longer.
- **D** is wrong. There is no such charge.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 3 | [Lesson 1](lessons/1-clear-prompts.md) |
| 1, 2, 4 | [Lesson 2](lessons/2-fixing-prompts.md) |
| 5, 6, 7 | [Lesson 3](lessons/3-reliable-data.md) |
| 8, 9 | [Lesson 4](lessons/4-answers-from-documents.md) |
| 10, 11 | [Lesson 5](lessons/5-all-or-some.md) |
| 12, 13, 14 | [Lesson 6](lessons/6-long-sessions.md) |
