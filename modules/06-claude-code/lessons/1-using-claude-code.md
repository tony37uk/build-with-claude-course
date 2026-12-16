# 1. Using Claude Code

## Where you can use it

| Surface | Good for |
|---|---|
| **Terminal** | Everything, including scripts and automation |
| **Code editor** (VS Code, JetBrains) | Seeing changes beside your code |
| **Desktop app** | Several tasks at once, without a terminal |
| **Web and mobile** | Starting or checking work away from your computer |

On the web, sessions run on a cloud computer that fetches your project from GitHub. Anything that exists only on your own machine is not there: files you have not committed, your personal settings, or a local database. If it works at your desk and not on the web, look there first.

## A good way to work

1. **Explore.** Ask it to read the code and explain how something works.
2. **Plan.** Use plan mode for anything larger than a small fix. It reads and proposes, but changes nothing.
3. **Do it.** Agree the plan, then let it work.
4. **Check.** Give it a way to test itself, and read the changes before you commit.

The fourth step makes the biggest difference. "Make it work" is hard to check. "Make `check_discount.py` pass" is not.

## Looking after a session

A session holds everything said and read so far. Old material slows it down and distracts it.

| Command | What it does | Use it when |
|---|---|---|
| `/clear` | Starts afresh | You change task |
| `/compact` | Replaces the history with a summary | The task goes on, but the session is long |
| `/context` | Shows what is filling the context | Things feel slow or confused |
| `/rewind` | Goes back to an earlier point | It went down the wrong path |
| `/memory` | Shows and edits instruction files | It ignores an instruction |

From the terminal, `claude --continue` picks up the last session in this folder, and `claude --resume` lets you choose one.

**After `/compact`**, the project's main `CLAUDE.md` is loaded again. Something you said only in the chat may be lost. If it matters every time, put it in the file.

`/rewind` can undo the edits Claude made with its own tools. It is not a substitute for Git: it does not reverse everything a shell command did. Commit often.

## Giving good instructions

| Vague | Better |
|---|---|
| Fix the discount bug | A 33% discount on £9.99 gives the wrong price. Find out why, write a test that shows it, then fix it |
| Add tests | Test `sale_price` with 0%, 100% and a negative discount |
| Make it like the rest | Follow the pattern in `prices/discount.py` |

## Check yourself

After two hours on a login problem, you ask for a change to the invoice layout. Claude keeps mentioning login code. What should you do?

<details><summary>Answer</summary>

Use `/clear`, then ask for the invoice change. It is a new task, and none of the old conversation helps. Compacting would keep a summary about login, which you do not need.
</details>

**Official docs:** [Claude Code overview](https://code.claude.com/docs/en/overview)

Next: [2. Instructions and permissions](2-instructions-and-permissions.md)
