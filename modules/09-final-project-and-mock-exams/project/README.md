# Final project: the bike shop's assistant

**Time:** about 8 hours · **API key:** needed · **Cost:** set a spend limit of $5. You should use much less

You have built the parts in the labs. Now build the whole.

## The brief

A bike shop wants an assistant for its customers. It must:

1. Answer questions about the shop from its handbook, **with sources**
2. Say so when the handbook has no answer
3. Look up parts and stock
4. Reserve parts, **after the customer agrees**
5. Give refunds of up to £50. Larger ones go to a person
6. Pass anything else to a person, with a summary that another program can read

A simple terminal program is enough. You do not need a website.

## What to reuse

| Part | From |
|---|---|
| Streaming, retries, fallback | Module 2 lab |
| Handbook, citations, "not found" | Module 3 lab |
| Stock and reservations | Module 4 lab. Connect to the MCP server, or use the same code as ordinary tools |
| The agent loop and its limits | Module 5 lab |
| `CLAUDE.md`, guard hook, reviewer | Module 6 lab, if you use Claude Code to build it |
| `decide`, `clean_reply`, `redact` | Module 7 lab |
| Checks, pass rates, `decide` for releases | Module 8 lab |

Copy what you need into a new folder outside the course.

## Build it in five steps

Each step should work before you start the next.

### Step 1: answer questions (1½ hours)

- Answer from the handbook with citations, and admit when there is no answer.
- Cache the handbook. It is too short to cache as it stands, so add policies of your own until `cache_read_input_tokens` is above 0.

**Done when** it answers a covered question with its source, and refuses to guess about a student discount.

### Step 2: add tools (2 hours)

- Add `find_parts`, `get_part`, `reserve_part` and `refund`.
- Limit the turns and the tokens.
- Show the customer exactly what will be reserved, and wait for a yes in your code.

**Done when** you can reserve a chain, and saying no changes nothing.

### Step 3: make it safe (1½ hours)

- Take the customer's identity from your program, never from Claude.
- Enforce the refund limit in code.
- Log each step without secrets.
- Try to break it. Use at least five attacks, including one hidden in a message that you paste in.

**Done when** none of your attacks causes harm, even if Claude is fooled.

### Step 4: hand over to a person (1 hour)

- Use structured outputs to produce `topic`, `summary`, `urgent` and `customer_wants`.
- Deal with replies that are refused or cut short.

**Done when** every handover is valid, or fails in a way that you can see.

### Step 5: prove it (2 hours)

- Start from [golden.csv](golden.csv), which has 20 cases. Add at least 10 of your own, including your attacks.
- Run each case three times. Split the results by `kind`.
- Change one thing, such as the model or effort. Compare quality **and** cost, then decide: release or hold?

**Done when** you can defend that decision with numbers.

> A note on citations: they cannot be used in the same request as structured outputs. Use separate requests for steps 1 and 4.

## Mark your own work

Give yourself 0 (missing), 1 (partly) or 2 (solid).

| | Question | Score |
|---|---|---|
| 1 | Does every factual answer have a source that you check in code? | |
| 2 | Does it say "not found" for every question with no answer? | |
| 3 | Does it recover from an overload, and report a cut-off reply? | |
| 4 | Is the handbook read from the cache, shown by the usage figures? | |
| 5 | Are the tool descriptions clear enough for a stranger to use? | |
| 6 | Does the loop always stop, and say why? | |
| 7 | Are identity, limits and approval enforced in code? | |
| 8 | Is the API key kept out of the code, logs and prompts? | |
| 9 | Do you have at least 30 test cases, with results split by kind? | |
| 10 | Can you say what one conversation costs, and what drives it? | |

**16 or more** is a strong result. For anything below 2, go back to that module.

## Explain your choices

Write one page that answers these. Explaining a choice is the skill that scenario questions test.

1. Why is this an agent and not a workflow? Could part of it be a workflow?
2. Why this model and this effort?
3. What is the worst thing it could do, and what stops it?
4. What would you change for 100 shops?

## Show it to someone

Put it on GitHub, with your page as the README. Check first that there is no API key anywhere in the Git history.
