# 4. MCP

You have built a good stock tool for your chat app. Now the team wants it in Claude Code, and someone else wants it in their own agent. The **Model Context Protocol (MCP)** means you build it once. It is an open standard for connecting AI applications to tools and data.

- An **MCP server** offers capabilities, such as your stock system.
- An **MCP client** uses them. Claude Code, the Claude apps and many other products are clients.

## Three things a server can offer

| | What it is | Who decides to use it | Example |
|---|---|---|---|
| **Tool** | An action | The model | `reserve_part` |
| **Resource** | Data to read, with an address | The application | `shop://opening-hours` |
| **Prompt** | A ready-made request | The user | "Check stock" in a menu |

The middle column is the key to choosing. Most servers start with tools.

## A small server

```python
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

server = MCPServer("bike-shop")
STOCK = {"chain-9": 4}


@server.tool()
def get_stock(part_id: str) -> str:
    """Check how many of a part are in stock. Use when a customer asks if we have it."""
    if part_id not in STOCK:
        raise ToolError(f"There is no part {part_id!r}. Known parts: {', '.join(STOCK)}")
    return f"{STOCK[part_id]} in stock"


@server.resource("shop://opening-hours")
def opening_hours() -> str:
    """When the shop is open."""
    return "Tuesday to Saturday, 9:00 to 17:30"


if __name__ == "__main__":
    server.run()
```

The docstring becomes the description, and the type hints become the schema.

**Errors.** Raise `ToolError` for a problem you expected, and Claude sees your message. Any other exception is hidden: Claude sees only "Error executing tool get_stock", and the detail goes to the server's log. That protects you, but does not help Claude, so use `ToolError` for anything it could put right.

**Older examples will not run.** Version 2 of the Python library, released in 2026, renamed `FastMCP` to `MCPServer`. If an import of `mcp.server.fastmcp` fails, that is why.

## How they connect: transports

| | stdio | Streamable HTTP |
|---|---|---|
| Runs | On the user's computer, started by the client | On a server, with a web address |
| Serves | One user | Many |
| Good for | Local files, development, personal tools | Shared company systems, hosted products |
| Access | The user's own account on that computer | Needs authentication |

With stdio, the two sides talk through standard output. **Never `print()` in a stdio server**, as it corrupts the messages. Write logs to standard error.

You may also see SSE, an older web transport. Use Streamable HTTP for new work. From the July 2026 version of the standard, each request stands alone, so several copies of your server can share the load.

## Connecting a server

In Claude Code:

```bash
claude mcp add bike-shop -- python server.py
claude mcp add --transport http bike-shop https://mcp.example.com/mcp
```

Add `--scope project` to share it with your team in a `.mcp.json` file. Keep secrets out of that file: use environment variables.

From the Messages API, the *MCP connector* (in beta) lets Anthropic's side call a remote server for you. It works with servers that have a public web address, and only with their tools. For a local server, or for resources and prompts, run an MCP client in your own code.

## Keeping it safe

- **Authenticate remote servers.** The standard uses OAuth, so each user signs in as themselves.
- **Check permissions for each user.** Do not use one powerful account for everyone.
- **Do not pass a user's token on** to other services. Get a separate one for each.
- **Trust carefully.** Someone else's server can see what Claude sends it, and its results can contain hidden instructions. Install only those you have reason to trust.

## Testing

The library can connect a client straight to your server in memory. You can test it like any other code, with no network and no Claude. The lab works this way.

## Check yourself

A company wants 300 staff to ask Claude about holiday balances in the HR system. Should the server use stdio or HTTP, and what else does it need?

<details><summary>Answer</summary>

HTTP: one shared server, close to the HR system, which IT can update in one place. With stdio, every laptop would need a copy and its own access to HR data. Staff should sign in with OAuth, and the server must check that each person sees only what they are allowed to.
</details>

**Official docs:** [MCP Python library](https://py.sdk.modelcontextprotocol.io/) · [Connect Claude Code to MCP](https://code.claude.com/docs/en/mcp)

Now do the [lab](../lab/README.md), then read [5. Choosing the right mechanism](5-choosing.md)
