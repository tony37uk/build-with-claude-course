# Module 6 quiz

10 questions. Choose one answer unless the question says otherwise. Allow 17 minutes, and aim for 8 or more.

These questions were written for this course. They are not real exam questions.

## Question 1

A company's managed `CLAUDE.md` says "Write comments in English". A project's `CLAUDE.md` says "Write comments in French". What happens?

- **A.** The managed file wins, as it ranks highest and cannot be changed
- **B.** The project file replaces the managed one
- **C.** Both are loaded, and Claude may follow either
- **D.** Claude Code refuses to start

<details><summary>Answer</summary>

**C** · *Claude Code Operation*

- **A** is wrong. That is how settings work, not `CLAUDE.md`.
- **B** is wrong. Neither replaces the other.
- **C** is right. The files add up, so the conflict needs to be resolved.
- **D** is wrong. It does not check for conflicts.

</details>

## Question 2

You have spent an hour on one long task and there is more to do. Claude is slowing down, and the context is nearly full. What should you use?

- **A.** `/compact`
- **B.** `/clear`
- **C.** `/memory`
- **D.** A new permission mode

<details><summary>Answer</summary>

**A** · *Claude Code Operation*

- **A** is right. It keeps a summary, so the same task can go on.
- **B** is wrong. You would lose everything about a task that is not finished.
- **C** is wrong. It edits instruction files. It does not free up space.
- **D** is wrong. It has no effect on the context.

</details>

## Question 3

A deny rule blocks `Read(./.env)`. A developer starts Claude Code in `bypassPermissions` mode. Can it read the file with its Read tool?

- **A.** Yes, that mode skips every rule
- **B.** Only if the developer is an administrator
- **C.** Yes, but it is logged
- **D.** No, deny rules apply in every mode

<details><summary>Answer</summary>

**D** · *Claude Code Operation*

- **A** is wrong. It skips the questions, not the deny rules.
- **B** is wrong. The rule applies to everyone.
- **C** is wrong. It is blocked, not logged.
- **D** is right. This is why you use them for things that must never happen.

</details>

## Question 4

A CI job runs `claude -p` to review pull requests from the public. Which setup is safest?

- **A.** `bypassPermissions`, so that it never gets stuck
- **B.** Read-only tools, `dontAsk`, a limit on turns, and no secrets in the job
- **C.** `acceptEdits`, with the deployment key available in case a fix has to be released
- **D.** `default` mode

<details><summary>Answer</summary>

**B** · *Claude Code Operation*

- **A** is wrong. Text in a pull request could then make it run anything.
- **B** is right. If it is tricked, there is little it can do.
- **C** is wrong. It could change files and reach production.
- **D** is wrong. Nobody is there to answer, so anything that needs approval cannot go ahead.

</details>

## Question 5

A change works in your terminal. In a web session, Claude says that a file does not exist. What is the most likely reason?

- **A.** The web version uses a weaker model
- **B.** Web sessions cannot read files
- **C.** You have not committed and pushed the file
- **D.** The file name is too long

<details><summary>Answer</summary>

**C** · *Claude Code Operation*

- **A** is wrong. That would not hide a file.
- **B** is wrong. They can.
- **C** is right. The web session works from the repository, not from your computer.
- **D** is wrong. Nothing suggests this.

</details>

## Question 6

A hook is meant to stop edits to `migrations/`. It prints "Not allowed" and exits with code 1. Edits still go through. Why?

- **A.** Only exit code 2 blocks. Any other failure lets the action go ahead
- **B.** Hooks cannot stop edits
- **C.** The message should be in capitals
- **D.** `CLAUDE.md` overrides it, because the project's instructions come before any hook

<details><summary>Answer</summary>

**A** · *Claude Code Customization and Extension*

- **A** is right. Change it to 2, and write the reason to standard error.
- **B** is wrong. A `PreToolUse` hook can.
- **C** is wrong. The wording does not matter.
- **D** is wrong. It cannot override a hook.

</details>

## Question 7

Your API style guide is 600 lines long. Claude needs it only when someone adds an endpoint. It is in `CLAUDE.md`. What is the best change?

- **A.** Delete it
- **B.** Split it into ten files, all imported by `CLAUDE.md`
- **C.** Repeat the main points at the end, so that Claude reads them last and remembers them
- **D.** Make it a Skill, with a description that mentions adding endpoints

<details><summary>Answer</summary>

**D** · *Claude Code Customization and Extension*

- **A** is wrong. Claude does need it sometimes.
- **B** is wrong. Imported files are loaded too, so it would cost just as much.
- **C** is wrong. The file gets longer still.
- **D** is right. It then loads only when it is needed.

</details>

## Question 8

A `/deploy` Skill releases to customers. Last week Claude ran it by itself while tidying up. What should you add?

- **A.** "Please be careful with this" as the first line of the Skill
- **B.** `disable-model-invocation: true`
- **C.** A longer description
- **D.** `context: fork`

<details><summary>Answer</summary>

**B** · *Claude Code Customization and Extension*

- **A** is wrong. It is only advice.
- **B** is right. Then only a person can start it.
- **C** is wrong. It may make Claude choose it more often.
- **D** is wrong. It runs the Skill in a separate context, but Claude can still start it.

</details>

## Question 9

You have built two Skills, a hook and a subagent for one project. Six other teams want them, and want updates when you improve them. What should you do?

- **A.** Package them as a plugin
- **B.** Email the files
- **C.** Put them all in your own `~/.claude` folder
- **D.** Paste them into each team's `CLAUDE.md`

<details><summary>Answer</summary>

**A** · *Claude Code Customization and Extension*

- **A** is right. It bundles them, and teams can install and update it.
- **B** is wrong. Nobody would get the updates.
- **C** is wrong. Only you would have them.
- **D** is wrong. Hooks and subagents do not work there.

</details>

## Question 10

Which **two** belong in a hook rather than in `CLAUDE.md`?

- **A.** "We store money in pence"
- **B.** "The tests are in `tests/`"
- **C.** Running the formatter after every edit
- **D.** Blocking a push to `main`

<details><summary>Answer</summary>

**C and D** · *Claude Code Customization and Extension*

- **A** is wrong. It is knowledge. Claude needs to understand it.
- **B** is wrong. It is a fact about the project.
- **C** is right. It must happen every time, and needs no judgement.
- **D** is right. The rule must hold, whatever Claude decides.

</details>

## What to reread

| If you missed | Go back to |
|---|---|
| 2, 5 | [Lesson 1](lessons/1-using-claude-code.md) |
| 1, 3 | [Lesson 2](lessons/2-instructions-and-permissions.md) |
| 6, 7, 8, 9, 10 | [Lesson 3](lessons/3-extending.md) |
| 4 | [Lesson 4](lessons/4-without-a-person.md) |
