# Module 8 revision sheet

*Last checked 16 December 2026*

## Design

Goal → measurable target, agreed first → golden set → marking → release rule.

**Golden set:** common cases, past failures, hard cases, questions with no answer, odd input, attacks. Keep some back.

## Marking

| Use | For |
|---|---|
| Code | Facts, format, tool calls |
| Claude as a judge | Tone, relevance, fairness |
| People | Setting the standard |

**Good judge:** clear rules, pass or fail, reason first, all the material, a different model.

**Calibrate it:** what share of the bad replies does it catch? Agreement alone misleads.

## Comparing

- Change one thing. Same examples, same marking, several runs.
- Split by group. **An average can hide a failure.**
- Small sets show large changes only.
- Repeats measure steadiness, not coverage.

## Diagnosis

**Read the exact request and the raw response.**

| Request | Response | Fault |
|---|---|---|
| Wrong or incomplete | – | Code |
| Right | Right, but shown wrongly | Code |
| Right | Wrong | Model: prompt, effort or tier |

| Failure | First fix |
|---|---|
| Hallucination | Documents, citations, "not found" |
| Refusal | Context, or a fallback |
| Under-acting | Effort, define "finished" |
| Context loss | Check what was sent |
| Format drift | Structured outputs |
| Inconsistency | Rules and examples |

Every failure you fix becomes a test.
