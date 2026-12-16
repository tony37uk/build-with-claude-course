# 7. Configuration and CI

An AI feature can change behaviour without a line of code changing: a new model, an edited prompt, an updated plugin. Treat all three like code.

## Pin the model

Each Claude model ID refers to one fixed version. From the 4.6 generation onwards the IDs have no date, so `claude-opus-5-5` *looks* like "the latest Opus 5.5", but it is a fixed version and does not move.

The exception is older models. A short name such as `claude-haiku-4-5` is an *alias* that points to the newest dated version. For those, use the full ID, such as `claude-haiku-4-5-20251001`.

Keep the ID in one place, such as a settings file, rather than scattered through the code. And plan for change: models are eventually retired, and requests to a retired model fail.

## Version your prompts

- Store prompts in the repository, not in a database that anyone can edit without review.
- Change them through pull requests.
- Log the prompt version, model ID and request ID with each reply, so you can trace a bad answer.
- Change **one thing at a time**. If you change the prompt and the model together, you cannot tell which caused the difference.

## Test changes in CI

| Run | What | Why |
|---|---|---|
| On every change | Ordinary tests with a fake API, as in this module's lab | Fast, free, same result every time |
| When a prompt, model or tool changes | A small set of real examples with known good answers (a *golden set*) | Catches worse answers |
| Before a release | The full set | Final check |

Replies vary, so do not test for exact wording. Test what must be true: valid JSON, the right category, a source given. Module 8 covers this fully.

You can also run Claude Code in a pipeline. The `-p` option runs one prompt without a conversation:

```bash
git diff main | claude -p "Review this diff for missing error handling" \
  --output-format json \
  --allowedTools "Read,Grep"
```

Nobody is there to approve actions, so allow only the tools the job needs. Keep the API key in your CI system's secrets.

## Configuring Claude Code for a team

Two kinds of file, with different jobs:

| | `CLAUDE.md` | `settings.json` |
|---|---|---|
| Contains | Guidance in plain English | Settings, permissions, hooks |
| Example | "Use pnpm, not npm" | Block reading `.env` |
| Effect | Claude reads it and usually follows it | Claude Code applies it |

If something **must** happen, it belongs in settings or a hook, not in `CLAUDE.md`.

When the same setting appears twice, the higher one wins:

1. **Managed**: set by your organisation; nothing overrides it
2. **Command line**: this session only
3. **Local**: `.claude/settings.local.json`, just you, not committed
4. **Project**: `.claude/settings.json`, shared through Git
5. **User**: `~/.claude/settings.json`, you, in every project

Permission rules are different: they **combine** across levels rather than replace each other.

An example project file, committed so that everyone gets the same setup:

```json
{
  "model": "claude-opus-5-5",
  "permissions": {
    "deny": ["Read(./.env)"]
  },
  "enabledPlugins": {
    "team-tools@acme": true
  }
}
```

A plugin can add commands, hooks and MCP servers, so it is a dependency. Review it, share it through project settings, and test updates before the team gets them.

## Check yourself

A developer says Claude Code uses a different model from the rest of the team, though the project's `settings.json` names one. Where do you look?

<details><summary>Answer</summary>

At the levels above the project file: their `.claude/settings.local.json`, then any command-line option, then managed settings. Their user settings cannot be the cause, because the project file outranks them.
</details>

**Official docs:** [Model IDs and versioning](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions) · [Claude Code settings](https://code.claude.com/docs/en/settings)

Now take the [quiz](../quiz.md).
