# 5. Where to run it

The *harness* is the program that runs the loop. The *sandbox* is the closed-off place where an agent's commands run. You can own both, one or neither.

| | Your own loop | Agent SDK | Managed Agents (beta) |
|---|---|---|---|
| Who runs the loop | You | You, using Anthropic's library | Anthropic |
| Where commands run | Wherever you choose | On your machine or server | Anthropic's cloud sandbox, or your own |
| You look after | Everything | Servers, scaling, sandbox, stored sessions | The agent's setup and your app |
| Control | Complete | High | Less |
| Good for | A few tools inside an existing service | Agents that work with files and code, in your systems | Long or scheduled jobs, with little to run yourself |

## Managed Agents in four words

- **Agent**: the model, instructions, tools and Skills. You create it once and reuse it.
- **Environment**: the sandbox it works in.
- **Session**: one run of the agent on a task. It keeps its state.
- **Events**: the messages between your app and the session. You can send more while it works, to steer or stop it.

A session can run for a long time without your app staying connected.

## Questions that decide it

1. **Where may the data go?** If it must stay on your systems, run the sandbox there, whichever option you choose. Check the current rules for your contract: for example, hosted Managed Agents are not covered by zero data retention or HIPAA agreements.
2. **What must it reach?** Private databases favour something inside your network.
3. **How long does it run?** A web request may end after a minute. An hour-long job needs a background worker or a managed session.
4. **Who will look after it?** Servers, updates and security patches are real work.
5. **Does it run commands or code?** Then it needs a sandbox.

## Why a sandbox

An agent that runs commands can make mistakes, or be tricked by something it reads. A sandbox limits the damage:

- **Files**: only the folder it needs
- **Network**: only the addresses it needs
- **Secrets**: none inside, if you can avoid it
- **Resources**: limits on time, memory and disk
- **Life**: thrown away at the end

**Permissions decide what an agent may try. A sandbox limits what can happen if it does.** You want both.

## Keeping state

Long jobs get interrupted. Save progress outside the conversation: a task list, notes and the work itself. Then a new session can pick up where the last one stopped.

This is also the simplest kind of *memory* across sessions: a file the agent reads at the start and updates at the end. Keep it short, and remember that **anything written there will be trusted later**. Do not let untrusted text flow into it.

## Check yourself

A hospital wants an agent to tidy up reports each night. The files may not leave its network. Jobs take two hours. Which option would you look at first?

<details><summary>Answer</summary>

The Agent SDK, running as a background job on the hospital's own servers, in a sandbox that can reach only the reports folder. The requests to Claude would still leave the network, so they must first check that this is allowed, and under what agreement. If not even that is permitted, none of these options fits as it stands.
</details>

**Official docs:** [Managed Agents](https://platform.claude.com/docs/en/managed-agents/overview) · [Agent SDK compared with other tools](https://code.claude.com/docs/en/agent-sdk/overview)

Next: [6. Diagnosing agents](6-diagnosis.md)
