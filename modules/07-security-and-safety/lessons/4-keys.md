# 4. Keys

Anyone who has your API key can spend your money and may be able to read your files. Treat it like a bank card.

## Where keys belong

**On your server. Never in a browser, mobile app or desktop program.** Hiding a key in an app does not work, because anyone can take the app apart.

```
browser or app  →  your server  →  Claude API
 (user signs in)   (holds the key)
```

Your server does more than hide the key. It can check who the user is, limit how much they use, log requests and reject what it does not like.

| Do | Do not |
|---|---|
| Keep keys in a secrets manager or environment variable | Put them in code, even "just for now" |
| Add `.env` to `.gitignore` | Commit a key and delete it later. Git remembers |
| Give each service its own | Share one key between everything |
| Let Claude use a tool that holds the key | Put a key in a prompt |

## Kinds of credential

| Credential | For |
|---|---|
| **Personal key** | Your own development. It stops working if you leave |
| **Service account key** | A shared service, with its own identity |
| **Workload Identity Federation** | Services and CI in the cloud. They swap a short-lived token from your cloud provider, so there is no key to steal |
| **Admin API key** | Managing the organisation: members, keys and usage. It cannot call Claude |

For production in the cloud, prefer Workload Identity Federation. An older kind, tied to a workspace and not to a person or service, still works but is being phased out.

**Never use an Admin key in an application.** It can change the whole organisation. Keep it for a few trusted people and tools.

## Keep things apart

A *workspace* separates projects inside your organisation. Use different ones for development, testing and production. Then:

- a mistake in testing cannot touch production data
- each can have its own spending and rate limits
- you can see what each costs
- files and caches are not shared between them

## Changing keys

Change them on a schedule, and whenever someone with access leaves. To *rotate* a key without any downtime:

1. Create a new key
2. Put it into use everywhere
3. Check that nothing still uses the old one
4. Delete the old key

When you create a key, you can also give it an expiry date. Put the date in your calendar, or your service will stop without warning.

## If a key leaks

**Delete it first, then investigate.** Order matters, as every minute counts.

1. Delete the key in the Console
2. Create a new one and put it into use
3. Check the usage for anything you do not recognise
4. Find out how it leaked, and fix that
5. Tell whoever needs to know

Deleting the message or the commit is not enough. Assume that someone has already copied it.

## Watch how they are used

Check for sudden jumps in use, unexpected models and activity at odd times. Set spending limits, so that a leaked key can do only so much damage.

## Check yourself

A developer commits a production key to a public repository. Two minutes later they notice, delete the file and commit again. They ask if that is all right. What do you say?

<details><summary>Answer</summary>

No. The key is still in the Git history, and automated tools search public code for keys within minutes. Delete the key in the Console now and create a new one. Then check the usage, and add a scan that stops secrets from being committed.
</details>

**Official docs:** [Authentication](https://platform.claude.com/docs/en/manage-claude/authentication) · [API keys](https://platform.claude.com/docs/en/manage-claude/api-keys)

Now take the [quiz](../quiz.md).
