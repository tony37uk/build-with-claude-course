# Lab: release or hold?

**Time:** about 2 hours · **Cost:** nothing · **API key:** not needed

A help desk assistant has a new prompt. The developer says it is better, and the average agrees. You have the results for 60 golden cases, each run 5 times on both versions. You also have 100 replies marked by a person and by a Claude judge. Decide whether to release.

The results are invented.

## Set up

```bash
cd modules/08-evaluation-testing-and-debugging/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **12 failed**. All your work goes in `evaluate.py`. Look at `results.csv` and `judge.csv` first.

## Part 1: checks and rates (tests 1 to 5)

| Function | What it does |
|---|---|
| `check_reply` | Lists every problem with one reply. Ignore capital letters |
| `pass_rate` | The share that passed. With no results, raise a `ValueError` |
| `unsteady_cases` | Cases that passed on some runs and failed on others |

## Part 2: can we trust the judge? (tests 6 to 8)

Write `judge_report`. It returns three shares:

| Name | Question |
|---|---|
| `agrees` | How often did the judge and the person agree? |
| `catches` | Of the replies that the person failed, how many did the judge fail? |
| `wrongly_fails` | Of the replies that the person passed, how many did the judge fail? |

## Part 3: should we release? (tests 9 to 12)

- `compare` gives the change for each topic, and for `ALL`.
- `decide` says `hold` if the new version is below the target overall, or if any topic falls by more than `worst_drop`. Give a reason for each, and name the topic.

<details><summary>Hint for test 9</summary>

Work out the rate for `ALL` from every row. Do not average the topics' rates, as some topics have more cases.
</details>

Then run `python report.py` to see the whole picture.

## When you have finished

Compare your version with [solution/evaluate.py](solution/evaluate.py). To run the tests or the report on it:

```bash
LAB=solution python report.py              # Mac or Linux
$env:LAB="solution"; python report.py      # Windows PowerShell
```

## Think it over

1. The judge agrees with people 79% of the time. Would you use it to decide on releases?
2. The new version is far better on three topics out of four. What could you do other than wait?
3. Why is it wrong to say that this evaluation has 300 examples for each version?

<details><summary>Notes</summary>

1. No. It catches only 40% of the bad replies. Read the ones it missed, make the rules clearer, and compare again with new replies.
2. Send refund questions to the old prompt, and the rest to the new one. Or find what changed for refunds, and fix that.
3. There are 60 examples, each run 5 times. Repeats show how steady the answers are. They do not cover more kinds of question.
</details>
