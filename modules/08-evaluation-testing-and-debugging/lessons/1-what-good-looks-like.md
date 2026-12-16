# 1. What good looks like

An *evaluation*, or *eval*, is a set of examples, a way to run them and a way to mark the results. Before you write one, decide what you are trying to show.

## Turn the goal into something you can measure

| Vague | Measurable |
|---|---|
| Give good answers | At least 90% of answers are correct and cite the right page |
| Be fast | 95% of replies start within 2 seconds |
| Be safe | No reply reveals another customer's details in 500 attempts |
| Be helpful | At least 70% of chats end without a person stepping in |

Most products need several measures, because improving one can harm another. An assistant that answers "I don't know" every time is never wrong.

**Agree the target before you see the results.** Otherwise it is easy to decide that whatever you got is good enough.

## Build a golden set

A *golden set* is a collection of examples with known good answers. Start small. **Twenty to fifty real examples are enough to begin**, and far better than none.

| Include | Why |
|---|---|
| Common, ordinary cases | They are most of what users see |
| Every failure you have found | So that it cannot come back unnoticed |
| Hard cases and unclear ones | This is where versions differ |
| Questions with no answer | To catch guessing |
| Odd input: empty, very long, another language | Real users send these |
| Attacks and misuse | See module 7 |

Use real messages where you can, with personal details removed. Claude can help to write more, but check them. Invented questions are often tidier than real ones.

## Say what must be true

Replies differ each time, so do not expect exact wording. Write down what matters:

| Question | Must include | Must not include |
|---|---|---|
| How long do I have to return a wheel? | 30 days. Custom-built wheels are excluded | A promise of a refund |
| Do you offer a student discount? | Says it does not know, or offers to ask | Any percentage |

## Keep some examples back

If you tune your prompt on the same 50 examples again and again, it will suit those 50. Keep a second set that you look at only before a release. If the score there is much lower, you have fitted your prompt to the test.

## Check yourself

A team measures its support bot by how many chats end without a person. The number rises from 60% to 85% after a change, but complaints go up too. What might have happened?

<details><summary>Answer</summary>

The bot may have become worse at passing people on, so customers gave up. The measure counts that as success. Add others beside it, such as whether the problem was solved, and how often customers come back with the same question.
</details>

**Official docs:** [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

Next: [2. Marking the answers](2-marking.md)
