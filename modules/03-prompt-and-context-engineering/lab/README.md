# Lab: an assistant that knows what it does not know

**Time:** about 2½ hours · **Cost:** nothing · **API key:** not needed

Staff at a bike shop want to ask questions about the shop's handbook. The last assistant they tried made up a student discount, and they gave it to 30 people. Build one that shows its sources, and says so when the handbook has no answer.

The tests check **your code**, using replies shaped like the real API's. If you have an API key, you can then try it with Claude itself.

## Set up

```bash
cd modules/03-prompt-and-context-engineering/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **14 failed**. That is the starting point. All your work goes in `assistant.py`.

## Part 1: `build_request` (tests 1 to 4)

Build the `system` and `messages` for a request.

- Send each document as its own block, with its title, and with citations on.
- Put the documents first and the question last, inside `<question>` tags.
- Cache the documents, but not the question.
- Tell Claude what to do when the answer is missing.
- Make sure a question cannot close its own tag.

## Part 2: `read_answer` (tests 5 to 9)

| Situation | Status |
|---|---|
| The reply did not finish normally | `incomplete` |
| Claude replied `NOT_FOUND` | `not_found` |
| There are no citations, or one does not match the document | `unverified` |
| Every citation matches | `found`, with the titles of the sources |

<details><summary>Hint for test 8</summary>

A citation gives you `document_index`, `start_char_index` and `end_char_index`. Cut that piece out of your own copy of the document. Is it the same as `cited_text`?
</details>

## Part 3: `parse_ticket` (tests 10 and 11)

Find a ticket in untidy text. Return `None` if you cannot trust it.

<details><summary>Hint for test 10</summary>

`json.JSONDecoder().raw_decode(text, start)` reads one JSON value and ignores what follows. Where might one start?
</details>

## Part 4: `prune_tool_results` (tests 12 to 14)

Clear all but the newest tool results. Keep the blocks and their IDs, and do not change the original list.

## When you have finished

Compare your version with [solution/assistant.py](solution/assistant.py). To run the tests on it:

```bash
LAB=solution pytest                   # Mac or Linux
$env:LAB="solution"; pytest           # Windows PowerShell
```

With an API key, run `python run_live.py`. It asks six questions, three of which have no answer in the handbook. It should cost a few US cents at most.

## Think it over

1. `run_live.py` asks three questions with no answer. Why do these matter more than the other three?
2. The handbook is very short. Does the cache marker do anything?
3. Citations can be perfect while the answer is wrong. How?

<details><summary>Notes</summary>

1. They test for guessing, which is what went wrong last time. An assistant that never says "not found" can still score well on questions that all have answers.
2. Not here. The prompt is under the 512-token minimum, so nothing is cached, and you are not told. It would start to help with a full-length handbook.
3. Claude could quote the right passage and draw the wrong conclusion, or the handbook could be out of date. Showing the source lets staff notice.
</details>
