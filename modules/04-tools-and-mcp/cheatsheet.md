# Module 4 revision sheet

*Last checked 16 December 2026*

## Designing a tool

- **Description:** what, when, when not, inputs, limits. Three or four sentences at least.
- **Name:** verb and object, with the service first if there are several.
- **Inputs:** fixed lists, `strict: True`, and nothing the server already knows.
- **Set:** combine close relatives, but keep different risks apart.

## Results

| Do | Do not |
|---|---|
| Choose fields to include | Return the whole row |
| Say when a result was cut | Cut it silently |
| Write errors that say what to do next | Send raw error text |
| Make repeats harmless | Charge twice on a retry |

## Approval

Read: run it. Small and undoable: log it. Costly or hard to undo: ask a person, **in code**. Never needed: do not offer it.

## MCP

| Offers | Chosen by |
|---|---|
| Tool | The model |
| Resource | The application |
| Prompt | The user |

| stdio | Streamable HTTP |
|---|---|
| Local, one user | Shared, many users |
| No `print()` | Needs authentication |

## Choosing

| Need | Use |
|---|---|
| General ability that exists | Built-in tool |
| Action in one app | Custom tool |
| Access for many apps | MCP server |
| Know-how | Skill |
| A rule that must hold | Permission or hook |

## Traps

1. Forcing a tool with `tool_choice` returns a 400 on current Opus, Sonnet and Fable models.
2. `strict` checks the shape, not the sense.
3. A `confirmed` input lets Claude approve itself.
4. An empty result is not an error.
5. `FastMCP` is now `MCPServer`.
6. Only `ToolError` messages reach Claude. Other exceptions are hidden.
7. The MCP connector in the Messages API handles tools only, on remote servers.
