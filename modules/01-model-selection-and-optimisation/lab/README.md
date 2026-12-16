# Lab: halve the bill

**Time:** about 2 hours · **Cost:** nothing · **API key:** not needed

A company spends about $41 a day on three Claude features. You have one day of its usage log, `usage.csv`. Find out where the money goes, then work out how to cut the bill by more than half.

The company and its log are invented. The prices are real, as of 16 December 2026.

| Workload | What it does |
|---|---|
| `helpdesk` | Answers customers all day. Every request starts with the same 12,000-token policy document |
| `tagging` | Sorts yesterday's 2,000 tickets overnight. Results are needed by 9 a.m. the next day |
| `reports` | Writes 40 management summaries at `high` effort |

## Set up

```bash
cd modules/01-model-selection-and-optimisation/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **11 failed**. That is the starting point.

## Part 1: measure

In `costs.py`, write `cost` and `biggest_driver`. Tests 1 to 3 check them.

**Before going on, write down your answer to this:** for each workload, which part costs most, and which fix matches? Lesson 6 has the table.

## Part 2: estimate

Write the other three functions:

| Function | Models this change | Tests |
|---|---|---|
| `with_caching` | The shared start of each prompt is cached | 4 to 8 |
| `with_batching` | Requests go through the Batches API | 9 |
| `with_less_thinking` | Lower effort cuts the thinking by a given share | 10 |

`dataclasses.replace(request, batch=True)` gives you a copy of a request with one field changed.

<details><summary>Hint for test 5</summary>

Each read restarts the 5 minutes. Measure the gap from the last request, not from the first.
</details>

<details><summary>Hint for test 7</summary>

What does the API do when a prompt is too short to cache? Does it tell you?
</details>

## Part 3: see the result

```bash
pytest                  # test 11 checks the whole plan
python report.py        # the bill before and after
```

Compare your version with [solution/costs.py](solution/costs.py). To run the tests or the report on it:

```bash
LAB=solution python report.py              # Mac or Linux
$env:LAB="solution"; python report.py      # Windows PowerShell
```

## Think it over

1. Which of the three changes could you make today without testing the quality of the answers?
2. `with_less_thinking` assumes that lower effort halves the thinking. How would you find out what really happens?
3. Could the reports be batched as well?
4. Tagging also looks like a job for a cheaper model. What would you need before switching?

<details><summary>Notes</summary>

1. Caching and batching, as neither changes what Claude is asked. Lower effort can change the answers.
2. Run a sample of real reports at `medium` and compare both `thinking_tokens` and quality. The 50% here is an assumption, not a promise.
3. Only if nobody is waiting for them. The log shows them running at 6 a.m., so ask when they are read. A batch can take up to 24 hours.
4. A golden set of tickets with the correct tags, and an agreed pass mark. Then test the cheaper models against it.
</details>
