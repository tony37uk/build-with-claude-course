# Mock exam 2: answers

Mark your paper, then fill in the table at the end. Read the explanation for every question you got wrong, **and** for any that you guessed.

| | | | | | | | | | |
|---|---|---|---|---|---|---|---|---|---|
| 1: **D** | 2: **C** | 3: **D** | 4: **AD** | 5: **B** | 6: **C** | 7: **D** | 8: **AD** | 9: **C** | 10: **A** |
| 11: **C** | 12: **C** | 13: **A** | 14: **A** | 15: **BD** | 16: **D** | 17: **C** | 18: **C** | 19: **A** | 20: **A** |
| 21: **C** | 22: **A** | 23: **D** | 24: **A** | 25: **BC** | 26: **A** | 27: **A** | 28: **D** | 29: **C** | 30: **A** |
| 31: **B** | 32: **B** | 33: **D** | 34: **D** | 35: **A** | 36: **BD** | 37: **B** | 38: **A** | 39: **C** | 40: **CD** |
| 41: **B** | 42: **B** | 43: **B** | 44: **C** | 45: **D** | 46: **C** | 47: **A** | 48: **C** | 49: **A** | 50: **AB** |
| 51: **D** | 52: **B** | 53: **A** | 54: **C** | 55: **B** | 56: **D** | 57: **D** | 58: **B** | 59: **B** | 60: **D** |
| 61: **C** | 62: **BD** | 63: **D** | 64: **C** | 65: **B** | 66: **A** | 67: **B** | 68: **D** | 69: **B** | 70: **B** |

## Explanations

**1. D** · *Model Selection and Optimization*

One write (1.25) plus 19 reads (0.95) is 2.2, compared with 20 without caching.

**2. C** · *Applications and Integration*

You choose the strings, and the response tells you which one was reached. Refusals and limits have their own values.

**3. D** · *Prompt and Context Engineering*

Every tool call must still have its result. Clearing the contents saves the space safely.

**4. A and D** · *Applications and Integration*

A 400 and a 401 need a correction first. A 404 means that something, such as a model name, was not found.

**5. B** · *Prompt and Context Engineering*

An unfinished reply is not valid JSON, so the SDK cannot read it. Check `stop_reason` by making the request with `create`.

**6. C** · *Agents and Workflows*

Stopping early must be reported, or half an answer looks whole. A bigger limit only makes this rarer.

**7. D** · *Applications and Integration*

This 429 lasts until someone restores access. The Python SDK raises a separate exception for it.

**8. A and D** · *Security and Safety*

An image may load without a click. Remove images, and allow links only to hosts you know.

**9. C** · *Agents and Workflows*

`dontAsk` refuses without waiting for an answer. `bypassPermissions` does the opposite and allows everything.

**10. A** · *Security and Safety*

The narrowest tool removes the risk. Descriptions do not enforce, and block lists miss things.

**11. C** · *Claude Code*

A stranger's code can contain instructions. If the job cannot reach the key, it cannot leak it.

**12. C** · *Security and Safety*

Once outside text is in the context, actions that leave a mark deserve a check. A log helps only afterwards.

**13. A** · *Eval, Testing, and Debugging*

The date is right but its form has changed. Enforce the form instead of asking for it again.

**14. A** · *Prompt and Context Engineering*

Claude cannot follow both. Decide which wins, and when.

**15. B and D** · *Agents and Workflows*

Both stop a runaway agent. A minimum makes it do needless work, and a fixed order would make it a workflow.

**16. D** · *Prompt and Context Engineering*

Turn citations on for every document in a request, or for none.

**17. C** · *Applications and Integration*

The other three return a 400 error on this model. Structured outputs replace them.

**18. C** · *Tools and MCP*

If it can recognise a repeat, it can return the first booking. Longer timeouts only make doubles rarer.

**19. A** · *Security and Safety*

It swaps a short-lived token, so there is no lasting key to steal. A personal key stops when that person leaves.

**20. A** · *Model Selection and Optimization*

Effort controls how hard Claude works. Raising it only where needed keeps the cost down.

**21. C** · *Eval, Testing, and Debugging*

One case could easily be luck. Add examples, and look at which cases changed.

**22. A** · *Security and Safety*

There is no verdict, so take the cautious path. A refusal may mean that the text really is harmful.

**23. D** · *Security and Safety*

Separate workspaces keep mistakes in testing away from customers, and make costs clear.

**24. A** · *Applications and Integration*

The order from strongest is managed, command line, local, project, user.

**25. B and C** · *Prompt and Context Engineering*

It needs an honest way out and a link to evidence. The other two make guessing more likely.

**26. A** · *Eval, Testing, and Debugging*

This is a known habit of judges. Three scores from the same judge share the same fault.

**27. A** · *Tools and MCP*

It has access and lacks know-how, which is what a Skill provides.

**28. D** · *Model Selection and Optimization*

Batches cost half as much for both input and output.

**29. C** · *Prompt and Context Engineering*

Escaping stops the text from closing the tag. It is one layer, so keep limits in code as well.

**30. A** · *Applications and Integration*

Each request stands alone. The app must send the history every time.

**31. B** · *Tools and MCP*

Close relatives with the same risk combine well. Keep risky actions separate, so that you can control them.

**32. B** · *Prompt and Context Engineering*

Never fill a gap with a guess. Fail in a way that the rest of your program can see.

**33. D** · *Applications and Integration*

Your code knows which model it called. Claude may not answer that question correctly.

**34. D** · *Applications and Integration*

Any key in the workspace can use any of its files, so ownership is for your app to check.

**35. A** · *Eval, Testing, and Debugging*

The request looks risky without its background. Context often settles it, and a fallback model is another option.

**36. B and D** · *Eval, Testing, and Debugging*

Behaviour is what the agent did on the way. The other two judge only the text at the end.

**37. B** · *Model Selection and Optimization*

Every rate for that request is five times higher above the line. Falling to 94,000 saves far more than 10% of the cost.

**38. A** · *Agents and Workflows*

They overwrite each other. Work that touches the same file is not independent, so do not run it side by side.

**39. C** · *Applications and Integration*

Treat Claude's output like input from a stranger. Check or clean it before it reaches a page, database or shell.

**40. C and D** · *Tools and MCP*

Both are hard to undo. Asking about harmless lookups teaches people to click "yes" without reading.

**41. B** · *Tools and MCP*

The connector supports tools only. For resources and prompts, use an MCP client in your own code.

**42. B** · *Applications and Integration*

Five retries means 6 attempts, and 3 × 6 = 18. Use one layer of retries, not two.

**43. B** · *Agents and Workflows*

Each tool call needs its own result in the same message, even when it failed. Leaving one out causes a 400.

**44. C** · *Applications and Integration*

Run ordinary tests each time, and the golden set when behaviour could change. A random half makes results hard to compare.

**45. D** · *Claude Code*

A Skill can be started by name and holds a procedure. A hook runs at fixed moments, not on request.

**46. C** · *Model Selection and Optimization*

Quality is the fixed need, and at low volume a cheaper model saves little.

**47. A** · *Eval, Testing, and Debugging*

It can be measured, and leaves no doubt about whether it was met.

**48. C** · *Prompt and Context Engineering*

It fits, changes rarely and stays in the cache. Search adds work, and can miss the right page.

**49. A** · *Claude Code*

Long files are followed less well. Imported files are loaded too, so splitting alone saves nothing.

**50. A and B** · *Claude Code*

A plugin packages extensions for reuse. Hooks and servers do run code, so install only those you trust.

**51. D** · *Tools and MCP*

Claude needs the format, and cannot know the current date unless you say. A clear error helps too.

**52. B** · *Agents and Workflows*

Deny rules win, whatever a hook says. So a mistake in a hook cannot open what a rule has closed.

**53. A** · *Agents and Workflows*

The main context has filled with raw pages. Subagents keep the bulk out and return only what matters.

**54. C** · *Agents and Workflows*

Use the simplest design that meets the need. Extra agents add cost and more ways to fail.

**55. B** · *Claude Code*

It is a new task, so start afresh. `/compact` would keep a summary that you do not need.

**56. D** · *Tools and MCP*

Let staff sign in as themselves, for example with OAuth, and check each person's rights.

**57. D** · *Applications and Integration*

A 413 means that the request itself is too big to accept, so the same request always fails.

**58. B** · *Agents and Workflows*

Sorting first keeps each prompt focused. Trying all four, or joining them, costs more and confuses.

**59. B** · *Claude Code*

Only exit code 2 blocks. Make a guard catch its own errors and exit with 2.

**60. D** · *Applications and Integration*

The Files API saves uploads but not tokens. Caching cuts the cost of reading the same content again.

**61. C** · *Applications and Integration*

The error came after the 200 was sent, so only its type shows what happened. Joining two attempts would give muddled text.

**62. B and D** · *Model Selection and Optimization*

Rules of thumb depend on the model and the text. Counting is free but optional.

**63. D** · *Agents and Workflows*

The hosted service, in beta, is not covered by HIPAA agreements. The other three are typical uses. Always check the current terms.

**64. C** · *Model Selection and Optimization*

Tests do not cover everything. A gradual release limits the harm, and lets you go back.

**65. B** · *Prompt and Context Engineering*

It gives the limit, the reason and an example of what is allowed.

**66. A** · *Prompt and Context Engineering*

Summaries lose detail. Anything that must survive belongs outside the conversation.

**67. B** · *Model Selection and Optimization*

Language models choose among likely tokens, so wording varies. The cache stores input, not answers.

**68. D** · *Agents and Workflows*

The block would have prevented it, and the trace would explain it. Better prompts and models only lower the odds.

**69. B** · *Agents and Workflows*

A `Stop` hook, or a check in your loop, makes the step certain. The others make it only more likely.

**70. B** · *Eval, Testing, and Debugging*

Test sets are copied and kept, so protect people's privacy first. Changing the wording would make them less real.

## Your score by domain

| Domain | Exam weight | Questions | Out of | Your score | Module |
|---|---|---|---|---|---|
| Agents and Workflows | 17% | 6, 9, 15, 38, 43, 52, 53, 54, 58, 63, 68, 69 | 12 | __ | [5](../05-agents-and-workflows/README.md) |
| Applications and Integration | 20% | 2, 4, 7, 17, 24, 30, 33, 34, 39, 42, 44, 57, 60, 61 | 14 | __ | [2](../02-applications-and-integration/README.md) |
| Claude Code | 8% | 11, 45, 49, 50, 55, 59 | 6 | __ | [6](../06-claude-code/README.md) |
| Eval, Testing, and Debugging | 10% | 13, 21, 26, 35, 36, 47, 70 | 7 | __ | [8](../08-evaluation-testing-and-debugging/README.md) |
| Model Selection and Optimization | 12% | 1, 20, 28, 37, 46, 62, 64, 67 | 8 | __ | [1](../01-model-selection-and-optimisation/README.md) |
| Prompt and Context Engineering | 15% | 3, 5, 14, 16, 25, 29, 32, 48, 65, 66 | 10 | __ | [3](../03-prompt-and-context-engineering/README.md) |
| Security and Safety | 8% | 8, 10, 12, 19, 22, 23 | 6 | __ | [7](../07-security-and-safety/README.md) |
| Tools and MCP | 10% | 18, 27, 31, 40, 41, 51, 56 | 7 | __ | [4](../04-tools-and-mcp/README.md) |
| **Total** | | | **70** | __ | |

| Your total | What it suggests |
|---|---|
| 60 or more | You are in good shape. Work on your weakest domain |
| 49 to 59 | Nearly there. Redo the quizzes for your two weakest domains |
| Below 49 | Go back to the lessons and labs before another mock |

These bands are a guide made for this course. The real exam uses a scaled score, so your mark here does not predict it.
