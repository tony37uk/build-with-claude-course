# Module 1 quiz

12 questions. Choose one answer unless the question says otherwise. Allow 20 minutes, and aim for 10 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

Your invoice sorter on Opus 5.5 sometimes puts the same invoice in different categories. A teammate suggests setting `temperature` to 0. What is the best response?

- **A.** Do it, as temperature 0 gives the same answer every time
- **B.** Use `top_p: 0.1` instead, which has the same effect and still works on the newest models, so nothing else needs to change
- **C.** Accept it, as nothing can be done about random variation
- **D.** Give clear rules and examples for the borderline cases, and limit the answer to a fixed list of categories

<details><summary>Answer</summary>

**D** · *Generation Mechanics and Model Options*

- **A** is wrong. It never fully guaranteed that, and the request would now fail.
- **B** is wrong. Opus 5.5 rejects changes to this setting too.
- **C** is wrong. You cannot remove it, but you can reduce it a great deal.
- **D** is right. This deals with the real cause: cases where more than one answer looks reasonable.

</details>

## Question 2

After you move a chatbot to Opus 5.5, output costs rise, yet the replies customers see are no longer than before. Where do you look first?

- **A.** `usage.output_tokens_details.thinking_tokens`
- **B.** `cache_read_input_tokens`
- **C.** The length of the system prompt, which may have grown during the move
- **D.** The number of customers

<details><summary>Answer</summary>

**A** · *Generation Mechanics and Model Options*

- **A** is right. Thinking is billed as output even when its text is not returned.
- **B** is wrong. That is an input figure, so it cannot explain output costs.
- **C** is wrong. That is input too.
- **D** is wrong. More customers would raise input costs as well.

</details>

## Question 3

A team wants shorter, cheaper replies, so it cuts `max_tokens` from 4,000 to 500. What is the most likely result?

- **A.** Claude plans shorter answers that fit
- **B.** The API rejects the request
- **C.** Some replies stop mid-sentence or come back empty
- **D.** Replies stay whole, but Claude uses fewer tools

<details><summary>Answer</summary>

**C** · *Generation Mechanics and Model Options*

- **A** is wrong. Claude does not adapt its answer to this limit.
- **B** is wrong. 500 is an allowed value.
- **C** is right. It is a hard stop, and thinking uses up the same allowance.
- **D** is wrong. Lower effort might do that. This limit does not.

</details>

## Question 4

A research agent on Sonnet 5.5 was set to `low` effort to save money. It now answers after a single search and misses sources it used to find. What is the best first step?

- **A.** Raise `max_tokens`
- **B.** Raise the effort and compare the results on known examples
- **C.** Add more search tools
- **D.** Move to a model with a larger context window, so that more sources fit

<details><summary>Answer</summary>

**B** · *Generation Mechanics and Model Options*

- **A** is wrong. Nothing suggests that the replies were cut off.
- **B** is right. Low effort reduces tool calls as well as thinking.
- **C** is wrong. It is not using the one it has.
- **D** is wrong. The agent is doing too little, not running out of room.

</details>

## Question 5

You must sort 3 million short product reviews a day as positive, negative or mixed. Tests show that Haiku 5.5, Sonnet 5.5 and Opus 5.5 score 96%, 97% and 97%. The business needs 95%. Which do you choose?

- **A.** Opus 5.5, as it is the most capable
- **B.** Sonnet 5.5, as a middle choice
- **C.** Haiku 5.5, as it meets the target at the lowest cost
- **D.** Haiku first, then send every answer to Opus to check

<details><summary>Answer</summary>

**C** · *Model Tier Selection and Release Planning*

- **A** is wrong. It costs many times more for one point that the business does not need.
- **B** is wrong. The middle is not a reason. The cheaper model already meets the target.
- **C** is right. At this volume, the price per review decides it.
- **D** is wrong. You would pay for Opus on all 3 million anyway.

</details>

## Question 6

A team begins a difficult contract-analysis project with the cheapest model. Results are poor, and they cannot tell whether the prompt or the model is at fault. What should they have done?

- **A.** Started with a capable model to show that the task can be done, then stepped down
- **B.** Written a longer prompt
- **C.** Run the cheap model three times on each contract and taken the most common of the three answers
- **D.** Chosen the model with the largest context window

<details><summary>Answer</summary>

**A** · *Model Tier Selection and Release Planning*

- **A** is right. If a strong model also fails, the prompt or the task needs work.
- **B** is wrong. It might help, but would not show which was at fault.
- **C** is wrong. That hides the problem and triples the cost.
- **D** is wrong. Nothing suggests that the contracts did not fit.

</details>

## Question 7

You plan to move from an older model to Opus 5.5. At the same time, a colleague wants to rewrite the system prompt. What do you advise?

- **A.** Do both together, to save a round of testing
- **B.** Rewrite the prompt after release, when real users can show the problems
- **C.** Skip the tests, as newer models are always better
- **D.** Change the model first with the same prompt, compare on the golden set, then tune the prompt

<details><summary>Answer</summary>

**D** · *Model Tier Selection and Release Planning*

- **A** is wrong. If results change, you cannot tell which caused it.
- **B** is wrong. Customers would be doing your testing.
- **C** is wrong. A better model overall can still be worse at your task.
- **D** is right. One change at a time shows what each one did.

</details>

## Question 8

Overnight, every request from one old service begins to fail with a 404 `not_found_error`. Nothing was released. The other services, on newer models, are fine. What is the most likely cause?

- **A.** The API key has expired, and needs to be replaced
- **B.** The model it uses has been retired
- **C.** The service is overloaded
- **D.** It has reached its spend cap

<details><summary>Answer</summary>

**B** · *Model Tier Selection and Release Planning*

- **A** is wrong. That gives a 401.
- **B** is right. Requests to a retired model return a 404.
- **C** is wrong. That gives a 529.
- **D** is wrong. That gives a 400 or 429, not a 404.

</details>

## Question 9

On Opus 5.5 ($4 in, $20 out per million tokens), a feature uses 20,000 input and 1,000 output tokens per request. 18,000 of the input tokens are the same each time. Requests arrive every few seconds. Which change saves most?

- **A.** Ask for replies half as long
- **B.** Set effort to `low`
- **C.** Cache the 18,000 tokens
- **D.** Remove 1,000 tokens from the part that changes

<details><summary>Answer</summary>

**C** · *Cost Diagnosis and Optimization*

- **A** is wrong. Output costs $0.02, so this saves about $0.01 a request.
- **B** is wrong. It can only reduce the $0.02 of output.
- **C** is right. They cost $0.072 of the $0.10 request. From the cache they cost about $0.004.
- **D** is wrong. This saves $0.004 a request.

</details>

## Question 10

Every request sends company rules (the same for everyone), then a customer's file, then the chat. There is one cache marker, after the customer's file. Chats are short, and customers change constantly. What would cut the cost most?

- **A.** Put the customer's file before the rules
- **B.** Add another marker straight after the rules
- **C.** Move the marker to the end of the chat
- **D.** Remove the marker, as it is not helping

<details><summary>Answer</summary>

**B** · *Cost Diagnosis and Optimization*

- **A** is wrong. Then the rules would never match for a new customer.
- **B** is right. The rules can then be reused for every customer, even when the file changes.
- **C** is wrong. That part changes most of all.
- **D** is wrong. You would lose the saving within each chat, and gain nothing.

</details>

## Question 11

A cached prompt is used about once every 15 minutes. `cache_creation_input_tokens` is high on every request, and there are no reads. The prompt never changes. What should you do?

- **A.** Use the 1-hour cache lifetime
- **B.** Shorten the prompt to below 512 tokens
- **C.** Add three more markers
- **D.** Send each request twice

<details><summary>Answer</summary>

**A** · *Cost Diagnosis and Optimization*

- **A** is right. The gaps are longer than 5 minutes but well within an hour. Each read restarts the timer.
- **B** is wrong. Then it could not be cached at all.
- **C** is wrong. They would all expire after 5 minutes too.
- **D** is wrong. The second would be a read, but you would pay for twice as many replies.

</details>

## Question 12

Which **two** changes cut costs without altering what Claude is asked to do, so carry the least risk to quality?

- **A.** Moving to a cheaper model
- **B.** Caching the system prompt
- **C.** Lowering the effort
- **D.** Sending overnight work through the Batches API

<details><summary>Answer</summary>

**B and D** · *Cost Diagnosis and Optimization*

- **A** is wrong. A different model gives different answers.
- **B** is right. Claude receives the same content. Only the price changes.
- **C** is wrong. Claude does less work, which may affect the answer.
- **D** is right. The requests are the same, at half the price.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 1 | [Lesson 2](lessons/2-why-answers-vary.md) |
| 2, 3, 4 | [Lesson 3](lessons/3-thinking-and-effort.md) |
| 5, 6 | [Lesson 4](lessons/4-choosing-a-model.md) |
| 7, 8 | [Lesson 5](lessons/5-changing-models.md) |
| 9 | [Lesson 6](lessons/6-finding-the-cost.md) |
| 10, 11, 12 | [Lesson 7](lessons/7-cutting-the-cost.md) |
