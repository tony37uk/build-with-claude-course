# Mock exam 1: answers

Mark your paper, then fill in the table at the end. Read the explanation for every question you got wrong, **and** for any that you guessed.

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| 1: **C** | 2: **D** | 3: **CD** | 4: **C** | 5: **AD** | 6: **A** | 7: **D** | 8: **C** | 9: **C** | 10: **A** |
| 11: **B** | 12: **C** | 13: **C** | 14: **C** | 15: **A** | 16: **D** | 17: **B** | 18: **B** | 19: **D** | 20: **D** |
| 21: **A** | 22: **B** | 23: **C** | 24: **D** | 25: **B** | 26: **A** | 27: **B** | 28: **A** | 29: **A** | 30: **D** |
| 31: **B** | 32: **A** | 33: **C** | 34: **B** | 35: **D** | 36: **D** | 37: **B** | 38: **A** | 39: **C** | 40: **C** |
| 41: **D** | 42: **A** | 43: **D** | 44: **B** | 45: **D** | 46: **C** | 47: **D** | 48: **B** | 49: **CD** | 50: **B** |
| 51: **CD** | 52: **B** | 53: **D** | 54: **A** | 55: **A** | 56: **AB** | 57: **A** | 58: **A** | 59: **C** | 60: **B** |
| 61: **B** | 62: **A** | 63: **C** | 64: **D** | 65: **CD** | 66: **C** | 67: **D** | 68: **BD** | 69: **C** | 70: **B** |

## Explanations

**1. C** · *Prompt and Context Engineering*

It says who the reader is and what to do. The others still leave Claude to guess what "technical" means.

**2. D** · *Model Selection and Optimization*

Changing the effort for a request can break the saved prefix. Keep it steady within a conversation.

**3. C and D** · *Prompt and Context Engineering*

A limit and a missing fact lie outside the wording. Tone and unclear rules are what prompts are for.

**4. C** · *Claude Code*

Things said only in the chat can be lost in the summary. The project's `CLAUDE.md` is loaded again afterwards.

**5. A and D** · *Model Selection and Optimization*

More tokens for the same text, or more thinking, raise the bill. A larger window costs nothing unless you fill it.

**6. A** · *Tools and MCP*

"None" is a valid answer. An error suggests that something broke, and may lead Claude to try again.

**7. D** · *Applications and Integration*

New event types may be added at any time, so unknown ones should be skipped.

**8. C** · *Tools and MCP*

What your server already knows should not come from the model, which can be wrong or manipulated.

**9. C** · *Model Selection and Optimization*

Current models need at least 512 tokens. Shorter blocks are ignored without any error.

**10. A** · *Applications and Integration*

The API gives Claude only what is in the request. Files and tools that the app supplied must be added.

**11. B** · *Prompt and Context Engineering*

Claude copies patterns in examples, including ones you did not intend. More of the same makes it stronger.

**12. C** · *Applications and Integration*

The API has no memory, so the app stores and resends the history. It must also check who owns each conversation.

**13. C** · *Eval, Testing, and Debugging*

The reply was cut short, and the app covered it up by showing the source text. Handle the stop reason and raise the limit.

**14. C** · *Eval, Testing, and Debugging*

Wording varies, so check what must be true. Current models do not let you set the temperature.

**15. A** · *Prompt and Context Engineering*

The passage lost its context when it was cut out. Titles and headings put it back.

**16. D** · *Eval, Testing, and Debugging*

A small set of real cases is far better than none. A public benchmark does not measure your task.

**17. B** · *Tools and MCP*

Prompts are chosen by the user, tools by the model, and resources by the application.

**18. B** · *Applications and Integration*

The window is full, so the reply is unfinished. The same request, or a higher limit, meets the same wall.

**19. D** · *Agents and Workflows*

`end_turn` means only that Claude thinks it has finished. A check in code gives proof, and tells it what to do next.

**20. D** · *Claude Code*

`stream-json` sends events as they happen. `json` gives one object at the end, and `text` gives only the answer.

**21. A** · *Eval, Testing, and Debugging*

Without a trace, you can see the symptom but not the first bad step. Log tool calls, results and stop reasons.

**22. B** · *Tools and MCP*

Claude cannot know what the codes mean. Clear values cost little and leave nothing to guess.

**23. C** · *Prompt and Context Engineering*

It is far larger than any context window, so you must retrieve. One page could not hold precise answers.

**24. D** · *Prompt and Context Engineering*

The old work will not help the new task. Compacting would carry it forward for no benefit.

**25. B** · *Claude Code*

Claude chooses a subagent by its description. The prompt and tools matter only after it has been chosen.

**26. A** · *Agents and Workflows*

The files must stay put, so the tools have to run on the company's own systems. The cloud sandbox and server-side execution both run elsewhere.

**27. B** · *Applications and Integration*

A 429 is about your own usage, and the header says when to return. A queue stops it happening again.

**28. A** · *Security and Safety*

`https://yourshop.com.evil.test` contains your domain and starts with `https`. Only an exact comparison of the host catches it.

**29. A** · *Claude Code*

Plan mode reads and proposes but changes nothing. The other modes allow edits, and that hook runs after a tool has finished.

**30. D** · *Applications and Integration*

Without a stop reason, the reply is not known to be finished. Storing it as complete would mislead whoever reads it next.

**31. B** · *Applications and Integration*

The turn is paused, not finished. Returning the content lets it continue. You do not run server tools yourself.

**32. A** · *Applications and Integration*

Each request in a batch succeeds or fails alone. Match results by `custom_id` and deal only with the failures.

**33. C** · *Claude Code*

Managed settings outrank all the others. `CLAUDE.md` only guides, and developers can change the rest.

**34. B** · *Agents and Workflows*

An agent suits work whose steps cannot be listed in advance and which can be checked as it goes. Speed and size alone do not call for an agent.

**35. D** · *Applications and Integration*

A 529 means the service is busy, so a tested fallback is the quickest help. Faster retries add load, and neither the key nor the prompt is at fault.

**36. D** · *Applications and Integration*

Content is a list of blocks of different types. Pick out blocks by `type`, never by position.

**37. B** · *Prompt and Context Engineering*

With long documents, putting the question last tends to give better answers. A separate request would not include the report.

**38. A** · *Agents and Workflows*

`tools` decides which built-in tools exist. `allowed_tools` only lets the listed ones run without asking, and leaves the others in place.

**39. C** · *Agents and Workflows*

A hook runs every time, without Claude deciding. The other three depend on Claude remembering.

**40. C** · *Eval, Testing, and Debugging*

One measure can be met in a useless way. Pair it with another that pulls in the opposite direction, such as questions answered.

**41. D** · *Agents and Workflows*

The steps are known and depend on each other, so a chain is simplest and lets you check between steps. Parallel work fails because each step needs the one before.

**42. A** · *Prompt and Context Engineering*

With citations, the quoted text is taken from your document. Quotations written by the model can be slightly wrong.

**43. D** · *Agents and Workflows*

Each session starts empty, so what must last has to be stored outside the conversation and sent in again.

**44. B** · *Model Selection and Optimization*

10,000 × $4 ÷ 1,000,000 = $0.04, and 500 × $20 ÷ 1,000,000 = $0.01. The higher price does not make up for far fewer tokens.

**45. D** · *Security and Safety*

Both keys work during the change, so nothing stops. If the old key had leaked, you would delete it first.

**46. C** · *Model Selection and Optimization*

You pay for the thinking that takes place, whether or not it is shown.

**47. D** · *Tools and MCP*

stdio runs locally for one user. The connector works only with servers that have a public address.

**48. B** · *Applications and Integration*

Excel files are not read directly. The fault is in the format, so waiting or splitting will not help.

**49. C and D** · *Eval, Testing, and Debugging*

Unanswerable questions catch guessing, and past failures stop old faults returning. Easy or unchecked cases prove little.

**50. B** · *Agents and Workflows*

The checks do not depend on each other, so running them together saves time. All six are required, so nothing should be left to choice.

**51. C and D** · *Security and Safety*

The ownership check and the wait for a person are enforced in code. The others rely on the model that has just been fooled.

**52. B** · *Model Selection and Optimization*

Deprecated models still run, which gives you time to test a replacement. Requests fail only after retirement.

**53. D** · *Prompt and Context Engineering*

The shape is enforced, but number ranges are not. The Python library checks them after the reply arrives.

**54. A** · *Eval, Testing, and Debugging*

If people cannot agree, the standard is unclear, and a judge would have nothing sound to learn from.

**55. A** · *Agents and Workflows*

A subagent cannot see the main conversation, so limits must be part of its task. For something this important, also block the file in code.

**56. A and B** · *Agents and Workflows*

Subagents keep clutter out and can have fewer tools. They suit neither tightly linked steps nor tiny tasks, where the handover costs more than it saves.

**57. A** · *Applications and Integration*

Batches cost half as much and fit the deadline. Streaming and sending one at a time are full price, and the Files API does not reduce token costs.

**58. A** · *Claude Code*

A rule with `paths` loads only when it is relevant. `CLAUDE.md` would load it every time.

**59. C** · *Agents and Workflows*

The limit exists but is far too high to notice a lack of progress. More turns or tools would only lengthen the search.

**60. B** · *Agents and Workflows*

A rule with no way out can trap an agent. Limit the attempts, then stop and report the failure honestly.

**61. B** · *Prompt and Context Engineering*

Null is an honest answer. A required field invites an invented number, and leaving the field out loses real ones.

**62. A** · *Model Selection and Optimization*

Speed and volume decide this, and the task is simple. Larger models are slower and cost more, and a batch can take up to 24 hours.

**63. C** · *Model Selection and Optimization*

`output_tokens` already includes thinking: 2,000 × $20 ÷ 1,000,000 = $0.04. Adding the 1,600 again gives $0.072, which is the common mistake.

**64. D** · *Security and Safety*

Admin keys manage the organisation and cannot call Claude. That power is why they never belong in an application.

**65. C and D** · *Applications and Integration*

The project files are shared through Git. The local file and the one in your home folder are personal.

**66. C** · *Applications and Integration*

Prompts change behaviour, so treat them like code. A backup lets you restore one, but does not show or test the change.

**67. D** · *Tools and MCP*

Use a built-in tool if it does the job. A Skill gives know-how, not access to today's news.

**68. B and D** · *Tools and MCP*

Good descriptions cover when to use a tool, when not to, and the form of each input. Vague names and hidden limits cause mistakes.

**69. C** · *Security and Safety*

Assume that anything in a prompt can get out. The server can use the password without Claude seeing it. Change the password too.

**70. B** · *Security and Safety*

Outside text and private data are both present, but the third ingredient is missing. Keep it that way if you add features.

## Your score by domain

| Domain | Exam weight | Questions | Out of | Your score | Module |
|---|---|---|---|---|---|
| Agents and Workflows | 17% | 19, 26, 34, 38, 39, 41, 43, 50, 55, 56, 59, 60 | 12 | __ | [5](../05-agents-and-workflows/README.md) |
| Applications and Integration | 20% | 7, 10, 12, 18, 27, 30, 31, 32, 35, 36, 48, 57, 65, 66 | 14 | __ | [2](../02-applications-and-integration/README.md) |
| Claude Code | 8% | 4, 20, 25, 29, 33, 58 | 6 | __ | [6](../06-claude-code/README.md) |
| Eval, Testing, and Debugging | 10% | 13, 14, 16, 21, 40, 49, 54 | 7 | __ | [8](../08-evaluation-testing-and-debugging/README.md) |
| Model Selection and Optimization | 12% | 2, 5, 9, 44, 46, 52, 62, 63 | 8 | __ | [1](../01-model-selection-and-optimisation/README.md) |
| Prompt and Context Engineering | 15% | 1, 3, 11, 15, 23, 24, 37, 42, 53, 61 | 10 | __ | [3](../03-prompt-and-context-engineering/README.md) |
| Security and Safety | 8% | 28, 45, 51, 64, 69, 70 | 6 | __ | [7](../07-security-and-safety/README.md) |
| Tools and MCP | 10% | 6, 8, 17, 22, 47, 67, 68 | 7 | __ | [4](../04-tools-and-mcp/README.md) |
| **Total** | | | **70** | __ | |

| Your total | What it suggests |
|---|---|
| 60 or more | You are in good shape. Work on your weakest domain |
| 49 to 59 | Nearly there. Redo the quizzes for your two weakest domains |
| Below 49 | Go back to the lessons and labs before another mock |

These bands are a guide made for this course. The real exam uses a scaled score, so your mark here does not predict it.
