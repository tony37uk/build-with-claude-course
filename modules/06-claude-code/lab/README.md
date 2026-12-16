# Lab: set up a project for a team

**Time:** about 1½ hours · **Cost:** nothing · **API key:** not needed

The small project in `project/` works out sale prices. Its Claude Code setup has grown without a plan. `CLAUDE.md` is full of shouting, includes a password, and repeats a release checklist in every session. The settings allow everything. Sort it out.

## Set up

```bash
cd modules/06-claude-code/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **21 failed**. Work only inside `project/`. Start by reading `project/CLAUDE.md`, `project/.claude/settings.json` and `project/prices/discount.py`.

On a Mac, `.claude` is hidden in Finder. Press Command+Shift+. to show it, or use your code editor.

## Part 1: what Claude is told (tests 1 and 2)

Rewrite `CLAUDE.md` in 30 lines or fewer. Keep what Claude could not guess, such as how to run tests with unusual names. Add how money is stored. Remove the password.

> In real life, removing a password from a file is not enough, because Git keeps the old version. Change the password too.

## Part 2: what Claude may do (tests 3 to 8)

In `.claude/settings.json`:

- Deny reading `.env`.
- Remove the mode and the rule that allow everything. Let Claude run the tests without asking.
- Run a hook before every shell command.

Then write the hook, `.claude/hooks/guard.py`. It must block:

- pushing to `main`, and any forced push
- deleting folders with `rm`
- anything that mentions `.env`

It must allow ordinary commands, including pushing another branch. If it cannot understand its input, it must block.

<details><summary>Hint: what the hook receives</summary>

JSON on standard input, such as `{"tool_name": "Bash", "tool_input": {"command": "git status"}}`
</details>

<details><summary>Hint: registering the hook</summary>

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/guard.py"]
          }
        ]
      }
    ]
  }
}
```

On Windows, use `python` instead of `python3`.
</details>

## Part 3: the right place for the rest (tests 9 to 11)

| Move or create | Where |
|---|---|
| The advice about tests | `.claude/rules/tests.md`, for files in `tests/` only |
| The release checklist | `.claude/skills/release/SKILL.md`, which only a person can start |
| A reviewer that can read but not change anything | `.claude/agents/reviewer.md` |

## When you have finished

Compare your work with [solution/project](solution/project). To run the tests on it:

```bash
LAB=solution pytest                   # Mac or Linux
$env:LAB="solution"; pytest           # Windows PowerShell
```

**Try it for real (optional).** If you have Claude Code, copy `project` to a folder outside this course, run `git init` there, then start `claude`. Type `/context` to see what was loaded. Ask it to read `.env`, and watch what happens.

## Think it over

1. The guard blocks `rm -rf`. Name two other ways to delete a folder that it would miss.
2. `Read(./.env)` is denied, and the hook blocks commands that mention `.env`. Why have both?
3. Which of these files would you move into a plugin if ten other projects wanted the same setup?

<details><summary>Notes</summary>

1. `find prices -delete`, or a short Python script using `shutil.rmtree`. That is why a pattern is not a wall. A sandbox, Git and limited access cover what it misses.
2. They cover different routes. The deny rule covers Claude's own file tools, and the hook covers shell commands. Neither is complete, so it is better still to keep real secrets out of the project folder.
3. The guard, the reviewer and perhaps the release Skill. `CLAUDE.md` and the test rule describe this project, so they stay.
</details>
