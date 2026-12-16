# Module 5 revision sheet

*Last checked 16 December 2026*

## Choose the simplest

One request → workflow → one agent → several agents.

| Workflow | Agent |
|---|---|
| Steps known | Steps unknown |
| Must be audited | Progress can be checked |
| Mistakes are serious | Mistakes can be undone |

**Workflow patterns:** chain, route, parallel, orchestrator, evaluate and improve.

## The loop

- Follow `stop_reason`, not the presence of text.
- Answer **every** tool call, all in one message.
- Limit turns **and** spending, in code.
- A failed tool is a result, not a crash.
- "Done" needs proof.

## Agent SDK

| Option | Meaning |
|---|---|
| `tools` | Which tools exist |
| `allowed_tools` | Which run without asking |
| `disallowed_tools` | Which are never allowed |
| `setting_sources=[]` | Load no settings files |
| `max_turns`, `max_budget_usd` | Your limits |

| Hook | Use |
|---|---|
| `PreToolUse` | Prevent |
| `PostToolUse` | Check or tidy afterwards |
| `Stop` | Require a step before finishing |

Order: hooks → deny → ask → mode → allow → your approval function. Deny always wins.

## Subagents

For: clutter, parallel work, fewer tools, fresh eyes. Not for: small, dependent or overlapping work.

Handover: goal, what is known, limits, form of the answer.

## Where to run

| Need | Choose |
|---|---|
| Full control, few tools | Your own loop |
| Files and code in your systems | Agent SDK |
| Long jobs, little to look after | Managed Agents |

Permissions limit what it may try. A sandbox limits the damage.

## Diagnosis

Find the **first** bad step. Ask what Claude knew at that point.
