# Module 2 quiz

15 questions. Choose one answer unless the question says otherwise. Allow 25 minutes, which is close to exam pace, and aim for 12 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

A support bot streams replies from Opus 5.5 with `max_tokens` set to 300. For harder questions users see an empty reply. Every request returns 200 and the logs show `stop_reason: "max_tokens"`. What should you change?

- **A.** Retry the request when the text is empty
- **B.** Raise `max_tokens` to leave room for thinking as well as the answer
- **C.** Send `thinking: {"type": "disabled"}`
- **D.** Switch off streaming, so that the whole reply arrives together once it is complete

<details><summary>Answer</summary>

**B** · *Messages API Mechanics*

- **A** is wrong. The same limit applies to the retry, so it will probably fail again and cost more.
- **B** is right. Thinking counts towards the limit. Harder questions use more of it, leaving nothing for the text.
- **C** is wrong. Opus 5.5 always thinks, and this returns a 400. Lowering the effort would be the way to reduce thinking.
- **D** is wrong. Streaming changes how the reply is delivered, not how long it may be.

</details>

## Question 2

Claude's reply contains two `tool_use` blocks. Your code runs both tools. How do you send the results back?

- **A.** Two user messages, one for each result
- **B.** One user message with both results, plus a text block saying "Here are the results"
- **C.** The results as text in the system prompt
- **D.** Claude's message unchanged, then one user message holding both `tool_result` blocks

<details><summary>Answer</summary>

**D** · *Messages API Mechanics*

- **A** is wrong. Both results belong in the one user message that follows Claude's turn.
- **B** is wrong. Extra text beside tool results can cause an error or teach Claude to stop early.
- **C** is wrong. Claude cannot match them to its calls, and changing the system prompt also breaks the cache.
- **D** is right. Each result carries the `tool_use_id` of its call.

</details>

## Question 3

Your code catches `OverloadedError` and retries. During a busy spell, users still see replies that break off mid-sentence, and the logs show an uncaught `APIStatusError` with status 200. What is the best fix?

- **A.** Also check `error.type`, and restart the reply cleanly when it is `overloaded_error`
- **B.** Raise the SDK's `max_retries`, so that it keeps trying until the overload has passed and the reply is whole
- **C.** Ignore it, as status 200 means the request worked
- **D.** Retry every `APIStatusError`

<details><summary>Answer</summary>

**A** · *Integration Resilience*

- **A** is right. The failure came after the 200 was sent, so only the type shows what happened.
- **B** is wrong. The SDK does not retry errors that arrive inside a stream.
- **C** is wrong. A 200 means only that the stream started.
- **D** is wrong. That would also retry bad requests and bad keys, which can never succeed.

</details>

## Question 4

An overnight job starts getting 429 responses with no `retry-after` header. The error code is `enforced_spend_limit_reached`. The job backs off and retries for six hours. What should it do instead?

- **A.** Use a longer backoff
- **B.** Switch to a cheaper model
- **C.** Stop, save its progress and alert someone
- **D.** Send requests one at a time, with a pause between them

<details><summary>Answer</summary>

**C** · *Integration Resilience*

- **A** is wrong. No wait measured in seconds or minutes will lift a spend cap.
- **B** is wrong. The organisation's cap is the problem, whichever model you use.
- **C** is right. The requests keep failing until access is restored, so a person needs to act.
- **D** is wrong. That helps with a rate limit. This is a spending limit.

</details>

## Question 5

You wrapped SDK calls in your own loop of 4 attempts, leaving the SDK at its default settings. During an outage, how many requests can one user action send?

- **A.** 4
- **B.** 6
- **C.** 8
- **D.** 12

<details><summary>Answer</summary>

**D** · *Integration Resilience*

- **A** is wrong. This ignores the SDK's own retries.
- **B** is wrong. The two layers multiply; they do not add.
- **C** is wrong. The default is 2 retries, which means 3 attempts in all.
- **D** is right. Four loops of three attempts. Pick one layer to do the retrying.

</details>

## Question 6

You must tag 60,000 old support tickets by topic. The results are needed by next week, and cost matters most. Which approach fits best?

- **A.** Normal requests sent in parallel, with backoff
- **B.** A batch, matching results to tickets by `custom_id`
- **C.** A batch, matching results to tickets by their position
- **D.** One request containing all 60,000 tickets

<details><summary>Answer</summary>

**B** · *Messages API Mechanics*

- **A** is wrong. It works, but at full price and against your rate limits.
- **B** is right. Half price, and 24 hours is well within the deadline.
- **C** is wrong. Results can come back in any order, so tags would land on the wrong tickets.
- **D** is wrong. It is likely to exceed the context window, and one failure would lose everything.

</details>

## Question 7

A system prompt holds the current time, then 15,000 tokens of policy, with a cache marker at the end. `cache_creation_input_tokens` is high on every request and `cache_read_input_tokens` is always 0. What is the best fix?

- **A.** Move the time into the user message
- **B.** Change the cache lifetime to 1 hour
- **C.** Add three more cache markers
- **D.** Shorten the policy

<details><summary>Answer</summary>

**A** · *Messages API Mechanics*

- **A** is right. The policy then stays identical from the first character, so it can be reused.
- **B** is wrong. The content still differs every time. You would pay more for each write.
- **C** is wrong. They all come after the time, so none of them can match.
- **D** is wrong. The length is fine. The change at the start is the problem.

</details>

## Question 8

A prompt gives excellent results in the Claude app. Through the API, the same model gives vaguer answers and does not know about recent events. What is the most likely reason?

- **A.** The API uses a smaller and older version of the same model, to keep the price down for developers who call it often
- **B.** The API needs a higher temperature
- **C.** The API needs a `CLAUDE.md` file
- **D.** The app adds its own instructions and tools, such as web search, which your request leaves out

<details><summary>Answer</summary>

**D** · *Application Boundary and Surface Behavior*

- **A** is wrong. It is the same model.
- **B** is wrong. That would not supply missing instructions or news, and recent models reject changes to it.
- **C** is wrong. The Messages API does not read one. That belongs to Claude Code.
- **D** is right. The API gives you only what you send. Add the instructions and tools you need.

</details>

## Question 9

An assistant has a tool `get_invoice(customer_id, invoice_id)`. The system prompt says to use only the signed-in customer's ID. A tester persuades it to fetch someone else's invoice. What is the strongest fix?

- **A.** Repeat the rule in capitals at the end of the system prompt
- **B.** Ask a second model to check each request before it runs, and to refuse any that name a customer who is not signed in
- **C.** Remove `customer_id` from the tool, and have the server take it from the session and check who owns the invoice
- **D.** Lower the effort setting

<details><summary>Answer</summary>

**C** · *Application Boundary and Surface Behavior*

- **A** is wrong. It is still only an instruction, and may be talked round again.
- **B** is wrong. It adds cost and can also be fooled. It might be a useful extra, but not the main control.
- **C** is right. Code now enforces the rule, whatever the user types.
- **D** is wrong. It has nothing to do with access.

</details>

## Question 10

A web app lets customers upload contracts through the Files API. The browser stores the `file_id` and sends it with each question. What is the main risk?

- **A.** The ID will expire after an hour
- **B.** A customer could send another customer's `file_id` and ask about that contract
- **C.** The contract will be uploaded again with each question
- **D.** Claude cannot read contracts in PDF form

<details><summary>Answer</summary>

**B** · *Integration Resilience*

- **A** is wrong. Files last until deleted, unless you set an expiry.
- **B** is right. Files belong to the workspace, not to a person. Keep ownership on the server and check it.
- **C** is wrong. Avoiding that is what the ID is for.
- **D** is wrong. It can, using a `document` block.

</details>

## Question 11

Which **two** of these failures could succeed if you sent exactly the same request again later?

- **A.** 400 `invalid_request_error`: unknown field
- **B.** 529 `overloaded_error`
- **C.** 413 `request_too_large`
- **D.** 429 `rate_limit_error` with `retry-after: 12`

<details><summary>Answer</summary>

**B and D** · *Integration Resilience*

- **A** is wrong. The request itself is wrong.
- **B** is right. The service is busy for now. Back off and retry.
- **C** is wrong. It will be just as large next time.
- **D** is right. Wait 12 seconds and try again.

</details>

## Question 12

A team is worried that `claude-opus-5-5` might silently change to a newer version, because the ID has no date. What should you tell them?

- **A.** They are right, and should add a date to the end
- **B.** They should pin it using the API version header
- **C.** The ID already refers to one fixed version
- **D.** They should call the Models API before every request

<details><summary>Answer</summary>

**C** · *Configuration and SDLC Integration*

- **A** is wrong. There is no dated form of this ID, so the request would fail.
- **B** is wrong. That fixes the format of requests and replies, not the model.
- **C** is right. From the 4.6 generation, IDs without dates are pinned. Some older short names were moving aliases.
- **D** is wrong. It adds delay and does not pin anything.

</details>

## Question 13

The team's `CLAUDE.md` says "Never read .env files". Claude Code has read one twice. What should you do?

- **A.** Add a deny rule to the project's `settings.json` and commit it
- **B.** Move the sentence to the top of `CLAUDE.md`, and write it in capitals
- **C.** Add the rule to each developer's `CLAUDE.local.md`
- **D.** Ask everyone to check Claude's work more carefully

<details><summary>Answer</summary>

**A** · *Configuration and SDLC Integration*

- **A** is right. Claude Code applies permission rules itself, so this does not depend on the model.
- **B** is wrong. It may help a little, but it remains guidance.
- **C** is wrong. Still guidance, and now easy to miss or let drift.
- **D** is wrong. By the time they notice, the file has been read.

</details>

## Question 14

After a Friday release, the quality of answers dropped. The release changed the model, the system prompt and one tool description. Which **two** practices would have helped most?

- **A.** Using a higher `max_tokens`
- **B.** Running a golden set in CI before release
- **C.** Releasing the changes one at a time
- **D.** Testing that replies match last week's word for word

<details><summary>Answer</summary>

**B and C** · *Configuration and SDLC Integration*

- **A** is wrong. Nothing suggests that the replies were cut short.
- **B** is right. It would have shown the drop before customers saw it.
- **C** is right. You would know which one to undo.
- **D** is wrong. Replies vary between runs, so this fails even when the quality is good.

</details>

## Question 15

A request returns HTTP 200 with `stop_reason: "refusal"` after streaming one sentence. Your monitoring counts it as a success, and the user sees that sentence. What is the best handling?

- **A.** Retry the same model until it answers
- **B.** Treat it as a 500, count it as an outage, and tell the user to come back later when the service is less busy
- **C.** Show the sentence, as it was already paid for
- **D.** Clear the sentence, record the category from `stop_details`, and try a fallback model or explain

<details><summary>Answer</summary>

**D** · *Messages API Mechanics*

- **A** is wrong. It will most likely refuse again.
- **B** is wrong. Nothing is broken, and waiting will not help.
- **C** is wrong. It is an unfinished fragment of a declined reply.
- **D** is right. It deals with what the user saw, and lets you spot patterns.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 1, 2, 15 | [Lesson 1](lessons/1-messages-api.md) |
| 3 | [Lesson 2](lessons/2-streaming.md) |
| 4, 5, 11 | [Lesson 3](lessons/3-errors-and-retries.md) |
| 10 | [Lesson 4](lessons/4-files-images-and-json.md) |
| 6, 7 | [Lesson 5](lessons/5-caching-and-batches.md) |
| 8, 9 | [Lesson 6](lessons/6-surfaces-and-boundaries.md) |
| 12, 13, 14 | [Lesson 7](lessons/7-configuration-and-ci.md) |
