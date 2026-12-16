# 4. Finding the cause

Something is wrong. Before you change the prompt, find out what kind of problem it is.

## First question: the code or the model?

Look at the **exact request** that was sent, and the **raw response** that came back. Not what you think was sent.

| If | The fault is in |
|---|---|
| The request was missing something, or had the wrong thing in it | **Your code** |
| The response was good, but the user saw something else | **Your code** |
| The request was right, and the response was wrong | **The model**, so look at the prompt, effort or tier |

A surprising number of "Claude got it wrong" reports are faults in the code around it: old documents, a lost message, a cut-off reply shown as whole, or an error that nobody reported.

**A quick test:** copy the exact request and send it again by itself. If it now works, look at your code. If it fails in the same way, look at the prompt. If it fails only sometimes, run it ten times and count.

## Know the failure

| Failure | What you see | Common causes | Fix |
|---|---|---|---|
| **Hallucination** | A confident statement with no support | The fact was not in the request. No way to say "not found" | Supply documents, ask for citations, allow "not found" |
| **Refusal** | `stop_reason: refusal`, or a polite no | A harmless request that looks harmful | Give the context and purpose. Use a fallback model |
| **Under-acting** | Stops early, asks needless questions, makes few tool calls | Low effort. A vague idea of "finished" | Raise the effort. Define "finished" |
| **Context loss** | Forgets what was agreed | The history was not sent, was cut, or was summarised | Check the request. Keep key facts in a file |
| **Format drift** | Right at first, wrong later | The format was only described | Structured outputs |
| **Inconsistency** | Different answers to the same question | Unclear rules | Say how to decide, with examples |

Two that are easy to confuse:

- **Context loss** or **hallucination**? If the fact was in an earlier message that your code dropped, it is context loss, and the fix is in your code.
- **Refusal** or **under-acting**? A refusal is a decision not to help. Under-acting is doing too little of something it was willing to do.

## A method

1. **Reproduce it.** If you cannot, collect more detail before you guess.
2. **Make it smaller.** Take things away until it stops failing. The last thing you removed is a clue.
3. **Ask: code or model?**
4. **Name the failure.**
5. **Change one thing**, and run it several times.
6. **Add it to the golden set.**

## Keep what you will need

You cannot look into what you did not record. For each request, log the request ID, the model, the prompt version, the stop reason, the tokens and the tool calls. Keep the content too if your privacy rules allow it, with personal details and secrets removed.

## Check yourself

Users say that the assistant "ignores the uploaded file". In the log, the request has the question and the system prompt, but no document block. The reply says, "I don't see a file." What kind of failure is this?

<details><summary>Answer</summary>

It is a fault in your code. Claude told the truth: no file was sent. Find out why the upload was lost, perhaps because it had not finished. Changing the prompt would do nothing. Add a test that checks the request contains a document whenever the user has attached one.
</details>

**Official docs:** [Stop reasons](https://platform.claude.com/docs/en/api/handling-stop-reasons)

Now take the [quiz](../quiz.md).
