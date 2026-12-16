# Lab: a server Claude can use well

**Time:** about 2½ hours · **Cost:** nothing · **API key:** not needed

A bike shop has an MCP server for its stock system. It works, but Claude keeps guessing part numbers, staff have seen supplier prices in replies, and last week one customer's chain was reserved twice. Put it right.

The tests connect a real MCP client to your server in memory.

## Set up

```bash
cd modules/04-tools-and-mcp/lab
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

You should see **1 passed, 11 failed**. All your work goes in `server.py`.

## The brief

**Part 1: tools Claude can choose and use (tests 1 to 4)**

- Name the tools `find_parts`, `get_part` and `reserve_part`.
- Write descriptions that say what each does, when to use it and its limits.
- Describe every input.
- Mark the tools that only read.

| Tool | Inputs |
|---|---|
| `find_parts` | `query`, and `limit`, which is 3 unless given |
| `get_part` | `part_id` |
| `reserve_part` | `part_id`, `quantity`, `request_id` |

**Part 2: results worth reading (tests 5 and 6)**

- Return only what Claude needs.
- `find_parts` returns `parts` and `total_matches`, plus a `note` if some were left out.

**Part 3: errors that help (tests 7 to 10)**

- An unknown part: say how to find a valid one, and reveal nothing about the system.
- Not enough stock: say how many there are, and change nothing.
- Quantities must be from 1 to 10.
- A repeat with the same `request_id` must not reserve again.

**Part 4: more than tools (tests 11 and 12)**

- Add a resource, `shop://opening-hours`: Tuesday to Saturday, 9:00 to 17:30, and Thursday until 20:00.
- Add a prompt, `stock_check`, with the input `part_name`.

<details><summary>Hint for tests 3 and 9</summary>

`Annotated[int, Field(ge=1, le=10, description="...")]` describes an input and limits it. `Field` comes from `pydantic`.
</details>

<details><summary>Hint for test 4</summary>

`@server.tool(annotations=ToolAnnotations(read_only_hint=True))`. `ToolAnnotations` comes from `mcp.types`.
</details>

<details><summary>Hint for test 7</summary>

Catch the `KeyError`, and raise a `ToolError` with a message written for Claude.
</details>

## When you have finished

Compare your version with [solution/server.py](solution/server.py). To run the tests on it:

```bash
LAB=solution pytest                   # Mac or Linux
$env:LAB="solution"; pytest           # Windows PowerShell
```

**Try it for real (optional).** If you have Claude Code, run this in the lab folder, with the virtual environment active:

```bash
claude mcp add bike-shop -- python server.py
```

Then start `claude` and ask, "Do you have any 10-speed chains? If not, what is closest?"

## Think it over

1. `read_only_hint` is only a hint. What should a client not use it for?
2. Who would approve a reservation, and where would that check go?
3. The server runs over stdio. What would have to change before 50 shops could share it?

<details><summary>Notes</summary>

1. Security. A badly written or hostile server could mark anything as read-only. A client can use the hint to decide how to display a tool, but should not trust it from a server it does not trust.
2. The customer or a member of staff, through the client application. It sees the request before the server does, and can show the real values. An input such as `confirmed` would let Claude approve itself.
3. Run it over HTTP with authentication, work out which shop each caller belongs to, and keep stock and request IDs in a database instead of in memory.
</details>
