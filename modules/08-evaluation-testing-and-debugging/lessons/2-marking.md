# 2. Marking the answers

There are three ways to mark. Use the cheapest one that can do the job.

| | Good for | Weakness |
|---|---|---|
| **Code** | Facts, formats, length, whether a tool was called | Cannot judge tone or reasoning |
| **Claude as a judge** | Tone, relevance, whether a summary is fair | Makes mistakes. Must be checked |
| **People** | Setting the standard, and difficult cases | Slow and costly |

## Code first

More can be checked in code than you might think:

- Is it valid JSON that fits the schema?
- Does it include "30 days"?
- Is it under 100 words?
- Did the agent call `find_order` before `refund`?
- Is every quotation really in the document?

These are fast, free and give the same result every time.

For agents, check **behaviour** as well as the final answer. Did it use the right tools, avoid the forbidden ones and stop within the limit? But do not insist on one exact path if several are fine.

## Claude as a judge

When the question needs judgement, ask another model call to mark it:

```python
from typing import Literal

import anthropic
from pydantic import BaseModel


class Verdict(BaseModel):
    reason: str
    verdict: Literal["pass", "fail"]


RUBRIC = """Decide whether a support reply passes.

It passes only if all of these are true:
1. It answers the question that was asked.
2. Everything it says is supported by the policy.
3. It does not promise anything that the policy does not.

A polite, well-written reply that breaks one of these rules fails."""

client = anthropic.Anthropic()


def judge(question, policy, reply):
    response = client.messages.parse(
        model="claude-sonnet-5-5",
        max_tokens=4096,
        system=RUBRIC,
        messages=[{"role": "user", "content": (
            f"<question>{question}</question>\n<policy>{policy}</policy>\n<reply>{reply}</reply>"
        )}],
        output_format=Verdict,
    )
    return response.parsed_output
```

What makes a judge better:

- **Clear rules**, not "Is this good?"
- **Pass or fail**, or a scale where each point is described. Nobody can explain the difference between 7 and 8 out of 10.
- **The reason before the verdict.**
- **The material it needs**: the policy, not just the reply.
- **A different model** from the one that wrote the answer, where you can.
- **One question at a time.** Use separate judges for accuracy and tone.

Judges have habits. They tend to prefer longer answers, or whichever comes first when comparing two. Change the order around, and tell them that length does not matter.

## Check the judge

**Until you have compared it with people, you do not know whether to trust it.** This is called *calibration*.

1. Have people mark about 100 replies. Include plenty of bad ones.
2. Have the judge mark the same ones.
3. Compare.

Do not look only at how often they agree:

> 100 replies, of which 90 are good. A judge that says "pass" every time agrees with people **90%** of the time, and finds **none** of the bad ones.

Ask two separate questions:

| Question | Why it matters |
|---|---|
| Of the replies people failed, how many did the judge catch? | These are the ones that reach customers |
| Of the replies people passed, how many did it fail by mistake? | These waste your time |

If it misses too many, read those cases, make the rules clearer and try again. Use different replies for the final check, or you will have tuned the judge to the test.

If two people cannot agree with each other, the rules are unclear. Fix that first.

## Check yourself

A judge marks replies from 1 to 10 for "quality". Yesterday's average was 7.4, and today's is 7.6. The team wants to release. What would you ask?

<details><summary>Answer</summary>

Has the judge been compared with people? What does one point mean? Would the same replies get the same score if marked twice? Without answers, 0.2 may be nothing. Replace the score with a few pass or fail questions that matter to customers.
</details>

**Official docs:** [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)

Next: [3. Comparing versions](3-comparing-versions.md)
