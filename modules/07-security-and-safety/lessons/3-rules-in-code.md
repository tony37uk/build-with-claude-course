# 3. Rules in code

A *deterministic guardrail* gives the same answer every time, whatever Claude decides and whatever an attacker writes. That means code, permissions and settings, not prompts.

## Least privilege

Give an agent only what this job needs, for as long as it needs it.

| Instead of | Give |
|---|---|
| Full access to the database | Read access to one view |
| A tool that runs any SQL | `find_order(order_number)` |
| `send_email(to, body)` | `reply_to_customer(body)`, where your code fills in the address |
| Every file | One folder |
| The whole internet | A short list of sites |

**The narrowest tool is the best guardrail.** An agent cannot misuse an ability it does not have.

## Allow lists beat block lists

| Block list | Allow list |
|---|---|
| Refuse what you know is bad | Accept what you know is good |
| Misses anything you did not think of | Refuses anything you did not think of |

Use an allow list for tools, recipients, websites and folders. The final rule should be: **if it is not listed, refuse.**

## Compare like with like

Attackers rely on careless checks:

| Check | Beaten by |
|---|---|
| The address contains `example.com` | `https://example.com.evil.test` |
| The path starts with `/data/files` | `/data/files/../secrets` |
| The command contains `rm -rf` | `rm -r -f`, or a short script |

Let a proper library take the value apart. Work out the real host or the final path, then compare that exactly.

## Three answers, not two

For each action, your code can answer:

- **Allow**: safe and expected
- **Ask**: a person decides, after seeing the real values
- **Deny**: never

The answer can depend on what has happened so far. A good rule: **once an agent has read outside text, ask before it does anything that leaves a mark.** You keep the speed for safe work, and take more care when there is a risk.

## Put the check in the right place

| Place | Good for |
|---|---|
| Inside the tool itself | Rules that always hold, whoever calls it |
| Your agent loop, or a `PreToolUse` hook | Rules for this agent |
| Permission rules | Simple "never" and "always" |
| The sandbox | Files, network and time |
| The system behind it | What this user may see or change |

The last row matters most. If the order system itself checks who is asking, a mistake higher up cannot expose another customer's data.

## If the check itself fails

**Fail closed.** If your guard crashes, cannot read the input or cannot reach its list, refuse the action. Remember from module 6 that a hook must exit with 2 to block.

## Check yourself

An agent deletes old backups. A guard blocks any command that contains the word "production". One night, a production backup is deleted through a folder link called `current`. What would be a better design?

<details><summary>Answer</summary>

Turn it round. Give the agent one tool, `delete_backup(backup_id)`, which looks the backup up and works only on a list of backups that may be deleted. It should use the real path, not a name or link. Keep production backups in an account that the agent cannot reach at all.
</details>

**Official docs:** [Hooks](https://code.claude.com/docs/en/hooks) · [Agent SDK permissions](https://code.claude.com/docs/en/agent-sdk/permissions)

Now do the [lab](../lab/README.md), then read [4. Keys](4-keys.md)
