# Lab: a chat client that survives a bad day

**Time:** about 2½ hours · **Cost:** nothing · **API key:** not needed

`chat.py` streams a reply from Claude. It works when everything goes well. Your job is to make it cope when things do not.

The tests use `mock_api.py`, a small fake of the API on your own machine. It can be overloaded, rate limited or cut off on demand, which the real API cannot.

## Set up

```bash
cd modules/02-applications-and-integration/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **1 passed, 10 failed**. That is the starting point.

## The brief

Edit `classify` and `stream_reply` in `chat.py` until every test passes. You may add helper functions. Do not change the tests.

| Situation | What should happen | Tests |
|---|---|---|
| Rate limited | Wait as long as `retry-after` says, then try again | 2 |
| Spend cap reached, or a bad request | Raise the error at once | 3, 4 |
| Overloaded | Back off, longer each time. After 3 tries, use the next model | 5, 11 |
| Fails part-way, or just stops | Call `on_reset`, then try again | 6, 7 |
| Reply cut short | Return it with the status `"truncated"` | 8 |
| Refused | Try the next model once. If all refuse, return the status `"refused"` | 9, 10 |
| Nothing works | Raise `GaveUp` | 11 |

## Suggested order

Run one test at a time with `pytest -k test_02`.

1. Write `classify`, then do tests 2 to 4.
2. Add the loop over models for tests 5 and 11.
3. Handle the stop reasons for tests 8 to 10.
4. Finish with tests 6 and 7, the hardest.

<details><summary>Hint for test 3</summary>

A spend cap is a kind of rate limit error. Which do you check for first?
</details>

<details><summary>Hint for test 6</summary>

Print `type(error)`, `error.status_code` and `error.type`. The status code is not what you might expect.
</details>

<details><summary>Hint for test 7</summary>

Nothing is raised. What is `message.stop_reason`?
</details>

## When you have finished

Compare your version with [solution/chat.py](solution/chat.py). To run the tests on it:

```bash
LAB=solution pytest                   # Mac or Linux
$env:LAB="solution"; pytest           # Windows PowerShell
```

With an API key, you can also try your client for real: `python run_live.py "Why is the sky blue?"`

## Think it over

1. The solution turns off the SDK's own retries. What would happen if it did not?
2. Suppose the reply contained a tool call that sends an email. Which of these retries would still be safe?
3. Your fallback model is cheaper but weaker. How would you find out if customers were getting it too often?

<details><summary>Notes</summary>

1. Attempts would multiply. Three tries here, each with three inside the SDK, is up to nine per model.
2. All of them, as long as you run tools only after the whole message has arrived. The danger is acting on a partial stream and then retrying.
3. Log `reply.model` every time, and set an alert on the share answered by the fallback.
</details>
