# Module 8 quiz

12 questions. Choose one answer unless the question says otherwise. Allow 20 minutes, and aim for 10 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

A team wants its summaries to be "better". What should it do first?

- **A.** Try a larger model
- **B.** Write a longer prompt
- **C.** Ask Claude to rate its own summaries from 1 to 10, and aim for an average above 8
- **D.** Agree what a good summary must do, and set a target that can be measured

<details><summary>Answer</summary>

**D** · *Evaluation Design*

- **A** is wrong. It would not know whether that had helped.
- **B** is wrong. It has the same problem.
- **C** is wrong. Nobody has said what the rating should mean.
- **D** is right. Without that, nobody can tell whether a change works.

</details>

## Question 2

You need to check that replies are valid JSON, contain an order number and are under 50 words. What should mark them?

- **A.** Code
- **B.** Claude as a judge
- **C.** A panel of experts
- **D.** The customers

<details><summary>Answer</summary>

**A** · *Evaluation Design*

- **A** is right. All three are facts that code checks perfectly, for free.
- **B** is wrong. It would cost more and could make mistakes.
- **C** is wrong. This is a waste of their time.
- **D** is wrong. They should not have to find these faults.

</details>

## Question 3

A judge agrees with people on 92% of 200 replies. People failed 16 of those replies, and the judge passed all 16. What does this tell you?

- **A.** The judge is ready, as 92% is higher than most people would reach
- **B.** People marked too harshly
- **C.** The judge is not finding the failures you need it for
- **D.** You need a faster model

<details><summary>Answer</summary>

**C** · *Evaluation Design*

- **A** is wrong. It found none of the bad replies.
- **B** is wrong. Nothing suggests this.
- **C** is right. High agreement here only means that most replies were good.
- **D** is wrong. Speed is not the problem.

</details>

## Question 4

A new prompt scores 93% overall, and the old one 89%. For Spanish speakers, the score fell from 90% to 68%. What should you do?

- **A.** Release, as the average is better
- **B.** Hold the release, or keep Spanish on the old prompt, while you find the cause
- **C.** Remove the Spanish examples from the set, as they make the two versions hard to compare
- **D.** Average the two prompts' scores

<details><summary>Answer</summary>

**B** · *Evaluation Design*

- **A** is wrong. Spanish speakers would be badly served.
- **B** is right. The average hides a serious loss for one group.
- **C** is wrong. That hides the problem from you, not from customers.
- **D** is wrong. This has no meaning.

</details>

## Question 5

Which **two** changes make a Claude judge more reliable?

- **A.** Giving it clear rules and asking for pass or fail
- **B.** Asking for a score out of 100
- **C.** Hiding the source document, so that it is not influenced
- **D.** Asking for the reason before the verdict

<details><summary>Answer</summary>

**A and D** · *Evaluation Design*

- **A** is right. It knows what to look for, and the result is easy to check.
- **B** is wrong. A finer scale looks precise but means little.
- **C** is wrong. It then cannot tell what is true.
- **D** is right. It considers the evidence before it decides.

</details>

## Question 6

You have tuned a prompt for two weeks on the same 40 examples, and it now passes all of them. Customers still report problems. What is the most likely reason?

- **A.** The customers are wrong
- **B.** 40 out of 40 is impossible
- **C.** The prompt now suits those 40 examples more than real questions
- **D.** The API gives customers worse answers than it gives to developers, as they use it at busier times

<details><summary>Answer</summary>

**C** · *Evaluation Design*

- **A** is wrong. They are seeing cases that you did not test.
- **B** is wrong. It is possible, and it can mislead.
- **C** is right. Use examples kept back, and add real failures.
- **D** is wrong. The difference is in the questions.

</details>

## Question 7

What is the best test for an agent that books meeting rooms?

- **A.** Its final message says "Booked"
- **B.** It followed exactly the same steps, in the same order, as it did the last time it worked
- **C.** It used few tokens
- **D.** The right booking exists in the system, and no forbidden tool was used

<details><summary>Answer</summary>

**D** · *Evaluation Design*

- **A** is wrong. It may say so without having done it.
- **B** is wrong. Several paths may be fine.
- **C** is wrong. This is worth watching, but says nothing about the booking.
- **D** is right. It checks the result and the behaviour.

</details>

## Question 8

A chatbot tells a customer that a product has a five-year guarantee. The product page in the request says two years. What kind of fault is this?

- **A.** A fault in the code: the page was missing
- **B.** A wrong answer from the model, though it had the right information
- **C.** Context loss, as the model must have forgotten the page by the time it replied
- **D.** A refusal

<details><summary>Answer</summary>

**B** · *Failure-Mode Diagnosis*

- **A** is wrong. The page was there.
- **B** is right. Ask it to quote the source, and check the citation.
- **C** is wrong. The fact was in the request.
- **D** is wrong. It gave an answer.

</details>

## Question 9

In long chats, the assistant forgets the customer's name. The log shows that your app sends only the last 10 messages. What should you fix?

- **A.** Your app, so that key facts are kept when old messages are dropped
- **B.** The prompt: "Always remember the name"
- **C.** The model, with a larger context window
- **D.** The effort level

<details><summary>Answer</summary>

**A** · *Failure-Mode Diagnosis*

- **A** is right. Claude cannot use what it was not sent.
- **B** is wrong. The name is not there to remember.
- **C** is wrong. The app would still send only 10 messages.
- **D** is wrong. More thinking will not bring the name back.

</details>

## Question 10

A research assistant used to check five sources. Since the effort was lowered, it checks one and stops. It is polite and the format is right. What is this?

- **A.** Hallucination
- **B.** Format drift
- **C.** Under-acting
- **D.** Refusal

<details><summary>Answer</summary>

**C** · *Failure-Mode Diagnosis*

- **A** is wrong. It has not made anything up.
- **B** is wrong. The format is right.
- **C** is right. It does less than the task needs. Raise the effort, or say how many sources to check.
- **D** is wrong. It is willing, but does too little.

</details>

## Question 11

A reply is reported as wrong. You send the exact same request 10 times, and 3 replies are wrong. What do you know?

- **A.** The fault must be in the network
- **B.** The problem is fixed, as most are right
- **C.** The report was a one-off, as a customer is unlikely to see the same fault again in practice
- **D.** It comes from the request and the model, and it happens often enough to measure

<details><summary>Answer</summary>

**D** · *Failure-Mode Diagnosis*

- **A** is wrong. The replies arrived. Some were wrong.
- **B** is wrong. Three in ten is a serious rate.
- **C** is wrong. It happens about a third of the time.
- **D** is right. You can now change one thing and see whether the rate falls.

</details>

## Question 12

Claude's raw response is complete and correct. The user sees only the first half. Where do you look?

- **A.** The prompt
- **B.** The code that handles and displays the response
- **C.** The model tier
- **D.** The golden set

<details><summary>Answer</summary>

**B** · *Failure-Mode Diagnosis*

- **A** is wrong. The response was correct.
- **B** is right. The fault comes after Claude finished.
- **C** is wrong. A better model would give another good response, also cut in half.
- **D** is wrong. It would help to catch this, but it is not the cause.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 1, 6 | [Lesson 1](lessons/1-what-good-looks-like.md) |
| 2, 3, 5, 7 | [Lesson 2](lessons/2-marking.md) |
| 4 | [Lesson 3](lessons/3-comparing-versions.md) |
| 8, 9, 10, 11, 12 | [Lesson 4](lessons/4-finding-the-cause.md) |
