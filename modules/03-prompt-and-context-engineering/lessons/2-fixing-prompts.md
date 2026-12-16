# 2. Fixing prompts

Most prompt work is repair. Something is wrong in one case out of ten, and you need to fix it without breaking the other nine.

## Work like a tester

1. **Collect real failures.** Save the input, the output and what you wanted.
2. **Find the pattern.** Are they all long messages? All refunds? All in French?
3. **Name the cause.** Use the table below.
4. **Change one thing.**
5. **Run every example again**, not only the failures. The fix may have broken something.
6. **Add the failure to your examples**, so that it cannot quietly come back.

Step 6 is what keeps a problem fixed.

## Match the fix to the cause

| What you see | Likely cause | Fix |
|---|---|---|
| Right content, wrong format | The format was described, not shown | Add an example, or use structured outputs |
| Different answers to similar cases | The rule leaves room for judgement | Say how to decide, and add borderline examples |
| A rule is followed only sometimes | It is buried, or another rule contradicts it | Find the conflict, and say which rule wins |
| A rule is applied too widely | It was written too strongly | Say when it applies, and when it does not |
| Guesses when information is missing | There is no acceptable way to say "I don't know" | Say what to do when the answer is missing |
| Copies wording from the examples | The examples are too alike | Vary them |
| Follows instructions in a customer's message | Data and instructions are mixed | Use tags and escaping, and put the rules in the system prompt |
| Good answers, but too long | No length was given | Give a number, and the reason |

## Do not shout

Older prompts are full of lines such as:

> CRITICAL: You MUST ALWAYS use the search tool!!!

Recent models follow the system prompt more closely, so this now tends to cause **too much** searching. Say when instead:

> Use the search tool when the question is about current prices or stock.

If you inherit an old prompt, try removing the capitals and the extra rules. Test the shorter version. It often does as well or better.

## When the prompt is not the problem

Some faults cannot be fixed with words:

| Problem | Where the fix belongs |
|---|---|
| The reply is cut off | `max_tokens` (module 2) |
| The fact was never in the request | Supply the document (lesson 4) |
| Sums are wrong | A tool that calculates |
| Something must never happen | Code or permissions (module 7) |
| Hard cases are answered carelessly | Effort, or a higher tier (module 1) |

**Ask this before you edit:** did Claude have everything it needed to get this right? If not, a better-worded prompt will not help.

## A worked example

A shop sorts messages into topics. 46 of 50 are correct. The 4 failures all mention both a return and a repair.

- **Not helpful:** "Be more careful when choosing the topic."
- **Helpful:** "If a message fits two topics, choose the one the customer needs help with first", plus one example of each kind.

Run all 50 again. If the score is now 49 and nothing that used to pass has failed, keep the change and add the 4 failures to the set.

## Check yourself

You add a rule to stop the assistant giving medical advice. It now refuses to say what is in the first-aid kit you sell. What went wrong?

<details><summary>Answer</summary>

The rule is too wide. Say where the line is, and why: "Do not recommend treatment, because we are not qualified. Describing what a product contains is fine." Add an example on each side, then run the whole set again.
</details>

**Official docs:** [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

Next: [3. Data your code can rely on](3-reliable-data.md)
