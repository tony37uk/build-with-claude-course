# Module 5 quiz

14 questions. Choose one answer unless the question says otherwise. Allow 25 minutes, and aim for 11 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

An insurer handles claims in six fixed steps. Regulators must be able to see how each decision was made. Which design fits best?

- **A.** An agent with access to all the systems
- **B.** Several agents that discuss each claim, and vote when they cannot agree on the right decision
- **C.** A workflow whose steps are fixed in code and logged, with Claude used inside some of them
- **D.** One long prompt covering all six steps

<details><summary>Answer</summary>

**C** · *Architecture and Runtime Selection*

- **A** is wrong. It could take a different path each time, which is hard to audit.
- **B** is wrong. This is harder still to explain.
- **C** is right. The path is predictable, and every step leaves a record.
- **D** is wrong. You could not check or log each step separately.

</details>

## Question 2

Which task is the best fit for an agent?

- **A.** Finding why a test fails in a large, unfamiliar codebase
- **B.** Converting 10,000 dates to a new format
- **C.** Sending the same welcome email to each new customer on the day they join
- **D.** Approving large payments without review

<details><summary>Answer</summary>

**A** · *Architecture and Runtime Selection*

- **A** is right. The steps cannot be listed in advance, and running the test shows progress.
- **B** is wrong. Ordinary code does this perfectly.
- **C** is wrong. There is nothing to decide.
- **D** is wrong. Mistakes are serious and hard to undo.

</details>

## Question 3

Support messages are about billing, faults or returns. Each kind needs different instructions and tools. Which pattern fits?

- **A.** Evaluate and improve
- **B.** Route
- **C.** One agent with every instruction and tool
- **D.** Parallel

<details><summary>Answer</summary>

**B** · *Architecture and Runtime Selection*

- **A** is wrong. That is for polishing one output.
- **B** is right. Sort the message first, then use the prompt and tools made for it.
- **C** is wrong. It mixes three jobs and makes each harder.
- **D** is wrong. Running all three on every message wastes two.

</details>

## Question 4

A start-up wants an agent that runs for hours on scheduled jobs. It has no one to look after servers, and its data may be processed in Anthropic's cloud. What should it look at first?

- **A.** Its own loop on a laptop
- **B.** The Messages API called from a web page
- **C.** The Agent SDK on servers it builds itself
- **D.** Managed Agents

<details><summary>Answer</summary>

**D** · *Architecture and Runtime Selection*

- **A** is wrong. It stops when the lid closes.
- **B** is wrong. A page cannot stay open for hours, and it would expose the key.
- **C** is wrong. It would work, but they would have to run the servers.
- **D** is right. Anthropic runs the loop and the sandbox, and sessions can be long.

</details>

## Question 5

An agent needs to run Python code that it writes itself. What matters most?

- **A.** A prompt asking it to write safe code
- **B.** A sandbox with limited files, network and time
- **C.** A larger context window
- **D.** Running it on the main server, so that results are quick

<details><summary>Answer</summary>

**B** · *Architecture and Runtime Selection*

- **A** is wrong. It can still make mistakes or be tricked.
- **B** is right. If the code misbehaves, the damage is contained.
- **C** is wrong. It has nothing to do with safety.
- **D** is wrong. One bad command could harm everything there.

</details>

## Question 6

A developer ends the agent's loop as soon as a reply contains text. Sometimes it stops before doing anything. Why?

- **A.** Claude can write text and ask for a tool in the same reply
- **B.** The text is too short
- **C.** The tools are too slow
- **D.** The model needs more effort

<details><summary>Answer</summary>

**A** · *Agent SDK Construction and Hooks*

- **A** is right. The code should follow `stop_reason`.
- **B** is wrong. Its length does not matter.
- **C** is wrong. They are never run.
- **D** is wrong. It did ask for the tool. The code ignored it.

</details>

## Question 7

With the Agent SDK, you set `allowed_tools=["Read"]` and leave the other options alone. What have you done?

- **A.** Made `Read` the only built-in tool that exists for this agent
- **B.** Blocked all the other tools
- **C.** Let `Read` run without asking. Other tools still exist
- **D.** Limited the agent to one file

<details><summary>Answer</summary>

**C** · *Agent SDK Construction and Hooks*

- **A** is wrong. That is what `tools` does.
- **B** is wrong. That needs `disallowed_tools`, or a mode that refuses them.
- **C** is right. To restrict the set, use `tools`.
- **D** is wrong. It says nothing about which files.

</details>

## Question 8

An agent must never finish without running the tests. Which hook fits?

- **A.** `PreToolUse`
- **B.** `PostToolUse`
- **C.** `UserPromptSubmit`
- **D.** `Stop`

<details><summary>Answer</summary>

**D** · *Agent SDK Construction and Hooks*

- **A** is wrong. It runs before a tool. If the tests are never run, it never fires.
- **B** is wrong. It has the same problem.
- **C** is wrong. It runs at the start, before any work.
- **D** is right. It runs when Claude wants to finish, and can send it back.

</details>

## Question 9

A `PostToolUse` hook checks each shell command and reports an error if it deletes something. Files are still being lost. What should you change?

- **A.** Check in `PreToolUse` and deny the command
- **B.** Make the error message stronger
- **C.** Add the rule to the system prompt as well, in capital letters
- **D.** Run the hook twice

<details><summary>Answer</summary>

**A** · *Agent SDK Construction and Hooks*

- **A** is right. `PostToolUse` runs after the files have gone.
- **B** is wrong. The message arrives too late.
- **C** is wrong. It may help, but does not make it certain.
- **D** is wrong. Both times would be after the event.

</details>

## Question 10

Your agent runs on a server, in folders uploaded by customers. Which Agent SDK setting matters most?

- **A.** `max_turns`
- **B.** `model`
- **C.** `setting_sources=[]`, so that files in the folder cannot change the agent's settings
- **D.** `allowed_tools` with every tool

<details><summary>Answer</summary>

**C** · *Agent SDK Construction and Hooks*

- **A** is wrong. It limits the length, not what gets loaded.
- **B** is wrong. It has nothing to do with the folder's contents.
- **C** is right. Project settings can run commands, and these folders are not yours.
- **D** is wrong. This makes things worse.

</details>

## Question 11

A trace shows a subagent returning a good summary of 40 files. But the main agent's context also contains the full text of all 40. What is the likely cause?

- **A.** The summary was too short
- **B.** The main agent read the files itself, before or as well as handing over the task
- **C.** Subagents always share their context with the main agent, so that it can check their work
- **D.** The files were too small

<details><summary>Answer</summary>

**B** · *Agent Pattern Diagnosis*

- **A** is wrong. That would not add the files.
- **B** is right. Isolation only helps if the main agent leaves the reading to the subagent.
- **C** is wrong. They return only the final answer.
- **D** is wrong. Size does not decide where they go.

</details>

## Question 12

A subagent is asked to "check the contract". It returns a general summary. The user had asked whether the contract allows early cancellation. What was missing?

- **A.** A larger model for the subagent
- **B.** More tools
- **C.** A stop condition
- **D.** The user's question, in the task given to the subagent

<details><summary>Answer</summary>

**D** · *Agent Pattern Diagnosis*

- **A** is wrong. It did what it was asked.
- **B** is wrong. It could read the contract.
- **C** is wrong. It finished normally.
- **D** is right. It cannot see the main conversation.

</details>

## Question 13

An agent's API calls start failing with a 400. In the trace, Claude asked for three tools. One was blocked by a rule, and the code sent back two results. What is the fix?

- **A.** Return a result for the blocked call too, marked as an error with the reason
- **B.** Retry the request
- **C.** Remove the rule
- **D.** Ask Claude to use one tool at a time, so that your code never has to send back more than one

<details><summary>Answer</summary>

**A** · *Agent Pattern Diagnosis*

- **A** is right. Every tool call needs a result.
- **B** is wrong. It will fail in the same way.
- **C** is wrong. The rule is fine. The reply was incomplete.
- **D** is wrong. It hides the fault without fixing it.

</details>

## Question 14

Which **two** signs in a trace suggest that a loop has no working stop condition?

- **A.** Claude asks for two tools in one turn
- **B.** The same tool is called with the same inputs many times
- **C.** The run ended only when someone killed the process
- **D.** The final answer is long

<details><summary>Answer</summary>

**B and C** · *Agent Pattern Diagnosis*

- **A** is wrong. That is normal.
- **B** is right. It is making no progress, and nothing is stopping it.
- **C** is right. The code should have ended it.
- **D** is wrong. Length says nothing about the loop.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 1, 2, 3 | [Lesson 1](lessons/1-workflow-or-agent.md) |
| 6 | [Lesson 2](lessons/2-the-loop.md) |
| 7, 8, 9, 10 | [Lesson 3](lessons/3-agent-sdk.md) |
| 11, 12 | [Lesson 4](lessons/4-subagents.md) |
| 4, 5 | [Lesson 5](lessons/5-where-to-run.md) |
| 13, 14 | [Lesson 6](lessons/6-diagnosis.md) |
