# Module 7 revision sheet

*Last checked 16 December 2026*

## Two attacks

**Jailbreak:** the user attacks. **Indirect injection:** someone hides instructions in what Claude reads.

## The three ingredients

Untrusted text + private data + a way out. **Remove one.**

## Layers

1. Mark outside text as data: tool results, JSON, the source, a policy in the system prompt
2. Screen what comes in
3. **Limit what it can do**
4. Check what goes out, including links and images
5. Log, watch and attack it yourself

Layer 3 still works when the others fail.

## Rules in code

- The narrowest tool is the best guardrail.
- Allow lists, with "not listed means refuse".
- Work out the real host or path, then compare exactly.
- Allow, ask or deny.
- Fail closed.

## Keys

| Need | Use |
|---|---|
| Own development | Personal key |
| Shared service | Service account key |
| Cloud or CI | Workload Identity Federation |
| Managing the organisation | Admin key, never in an app |

**Rotate:** create → use → check → delete.
**Leak:** **delete first**, then replace, check the usage, find the cause.

## Traps

1. A rule in a prompt is not a guardrail.
2. Images in a reply can leak data without a click.
3. Deleting a commit does not remove a key.
4. Hiding a key in an app does not work.
5. A filter catches many attacks, not all.
6. Anything in a system prompt can get out.
