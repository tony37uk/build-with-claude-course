# 1. Workflow or agent?

Both use Claude for several steps. The difference is who decides what happens next.

| | Workflow | Agent |
|---|---|---|
| Who chooses the next step | Your code | Claude |
| Path | Known in advance | Worked out along the way |
| Cost and time | Predictable | Vary |
| Testing and audit | Easier: the same steps each time | Harder: each run can differ |
| Good for | Processing invoices, weekly reports | Finding a bug, open-ended research |

**Start with the simplest thing that works**, and move down this list only when you must:

1. One request, with a good prompt
2. A workflow
3. One agent
4. Several agents

## Workflow patterns

| Pattern | How it works | Example |
|---|---|---|
| **Chain** | Each step feeds the next, with checks between | Extract → check → summarise |
| **Route** | Sort the input, then send it to the right step | Refunds to one prompt, repairs to another |
| **Parallel** | Run independent steps together, then combine | Check a contract for five risks at once |
| **Orchestrator** | One call divides up the work, others do the parts | Change an unknown number of files |
| **Evaluate and improve** | One call writes, another reviews, and repeat | Polishing a translation |

The orchestrator is close to being an agent, as Claude decides how to split the work. But your code still controls the stages.

## When an agent is right

All of these should be true:

- **You cannot list the steps in advance.**
- **It can check its own progress**, for example by running tests.
- **Mistakes can be caught or undone.**
- **The result is worth the extra cost and time.**

If a mistake is expensive and hard to undo, use a workflow, or have a person approve the risky step.

## Rules about audit

Some work must show exactly what was done and why: lending decisions, medical records, payments. That points to a workflow, where each step is fixed and logged. You can still use Claude for a judgement inside one step.

Often the best answer is a mix: **a workflow with one agent step**, where only the open-ended part is left open.

## Check yourself

A bank wants to automate loan applications: collect documents, check them, calculate affordability and write to the customer. A supplier proposes an autonomous agent. What do you think?

<details><summary>Answer</summary>

The steps are known, mistakes are serious, and the bank must explain each decision. Use a workflow. Claude can read the documents and draft the letter. Ordinary code should calculate affordability, and a person should review refusals and unusual cases.
</details>

**Read more:** [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)

Next: [2. The loop](2-the-loop.md)
