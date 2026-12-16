# Lab: from demo to dependable

**Time:** about 4 hours · **Cost:** nothing · **API key:** not needed

`agent.py` contains an agent that impressed everyone in the demo. In real use it crashes, runs for ever and says it has finished when it has not. Repair it.

The tests replace Claude with `scripted.py`, which plays back a set of replies. That lets you test awkward situations every time, for free.

## Set up

```bash
cd modules/05-agents-and-workflows/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **14 failed, 1 passed**. Run one test at a time with `pytest -k test_02`.

## Part 1: a loop that copes (tests 1 to 9)

Fix `run_agent`.

| Situation | What should happen |
|---|---|
| Claude writes text and asks for a tool | Run the tool. It has not finished |
| It asks for several tools | Send all the results in one message |
| A tool fails, or does not exist | Send an error result, and carry on |
| Too many turns | Stop, with the status `max_turns` |
| Too many tokens | Stop, with the status `over_budget`. Count input and output |
| Cut short | `cut_off` |
| Refused | `refused` |
| `pause_turn` | Carry on |

<details><summary>Hint for test 9</summary>

After a pause, Claude's unfinished turn should be the last message. You do not need to add anything.
</details>

## Part 2: rules and subagents (tests 10 to 13)

- `before_tool` may return a reason to block a call. The tool must then not run, and Claude should be told why.
- `before_finish` may return what is still missing. Claude should then carry on.
- Write `subagent_tool`. The subagent must not see the main conversation, and only its final answer may come back. If it stops early, the main agent must be told.

<details><summary>Hint for tests 12 and 13</summary>

A subagent is just another call to `run_agent`, with a new task. If you raise an exception in a tool, what does your loop from part 1 do with it?
</details>

## Part 3: diagnosis (test 14)

Read the five traces in [traces.md](traces.md). Record the cause of each in `diagnosis.py`.

## When you have finished

Compare your work with the [solution](solution/agent.py). To run the tests on it:

```bash
LAB=solution pytest                   # Mac or Linux
$env:LAB="solution"; pytest           # Windows PowerShell
```

## Think it over

1. `before_finish` can send Claude back again and again. What stops that going on for ever?
2. The solution runs tools one after another. When would running them at the same time be unsafe?
3. How would you change `run_agent` so that a person can approve a risky tool?

<details><summary>Notes</summary>

1. The turn and token limits. A separate, smaller limit on "not finished" messages would be clearer.
2. When one depends on another, or both change the same thing.
3. Call the person from `before_tool`, show the tool and its real inputs, and return a reason if they say no. For a web app, you would save the conversation, stop, and continue when the answer arrives.
</details>
