# 4. Without a person

Claude Code can run inside a script or a CI pipeline, with nobody at the keyboard. This is called *headless* mode. The option is `-p`, for print:

```bash
git diff main | claude -p "List any bugs in this diff. Reply 'none' if there are none." \
  --allowedTools "Read,Grep" \
  --permission-mode dontAsk \
  --max-budget-usd 1 \
  --output-format json
```

## Three ways to get the answer

| `--output-format` | You get | Use it for |
|---|---|---|
| `text` | Just the answer | A quick script |
| `json` | One object at the end, with the answer, the cost and the session ID | CI, logging |
| `stream-json` | One JSON event per line, as it works | Showing progress live |

## What changes with nobody there

**Nobody can approve.** Decide beforehand. List the tools it may use and choose `dontAsk`, so that anything else is refused. `bypassPermissions` belongs only in a throwaway container with limited access.

**Nobody can answer questions.** Give it everything: the goal, the limits and the form of the answer.

**Nobody is watching the bill.** Set `--max-budget-usd`, and a time limit on the job.

**It may read hostile text.** A pull request from a stranger can contain instructions aimed at Claude. Do not give that job secrets or permission to write. Module 7 explains why.

**It starts with no memory of the last run.** Pass in what it needs. To continue a session, keep its ID and use `--resume`.

## Check the result in your script

Look at the exit code and read the JSON. Do not let a failed run count as "no bugs found".

Use Claude for judgement, and ordinary tools for facts. Let the test runner decide whether the tests pass. Let Claude explain why they failed.

## Check yourself

A nightly job runs `claude -p "Update the dependencies and fix anything that breaks"`. It worked on your laptop, where you approved each step. In CI it ends without changing anything. Why?

<details><summary>Answer</summary>

It needed permission to edit and run commands, and nobody was there to give it. Allow exactly the tools it needs. Run it on a branch in a container, limit the turns, and have it open a pull request for a person to review.
</details>

**Official docs:** [Run Claude Code from scripts](https://code.claude.com/docs/en/headless)

Now take the [quiz](../quiz.md).
