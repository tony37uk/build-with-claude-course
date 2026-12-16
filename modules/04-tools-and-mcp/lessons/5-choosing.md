# 5. Choosing the right mechanism

There are four common ways to give Claude a new ability. They solve different problems.

| | What it gives Claude | Where it lives | Who maintains it |
|---|---|---|---|
| **Built-in tool** | A general ability, such as web search | With Anthropic, or in Claude Code | Anthropic |
| **Custom tool** | An action in your own app | In your app's code | Your app's team |
| **MCP server** | Actions and data for many apps | A separate program or service | Whoever owns the system |
| **Skill** | Know-how: instructions, reference files, scripts | A folder with a `SKILL.md` file | Whoever knows the process |

## The most useful distinction

> **Tools and MCP give Claude access. A Skill gives it know-how.**

An MCP server lets Claude query your database. A Skill tells it which tables matter, what "active customer" means in your company, and how the report should look. Many good setups use both.

## Four questions

1. **Does a built-in tool already do it?** Use that.
2. **Is it knowledge or access?** For knowledge, write a Skill.
3. **Will more than one application need it?** If so, build an MCP server. If not, a custom tool is simpler.
4. **Who should maintain it?** If another team owns the system, they should own the server too.

## How Claude finds them

| | What Claude sees at first | When it sees the rest |
|---|---|---|
| Custom tools | Every full definition, in every request | Straight away, unless you use tool search |
| MCP in Claude Code | The tools' names | When it needs one |
| Skills | The name and description | When the task matches, or a user types its name |

That is why a Skill suits a long procedure you need only sometimes. Twenty pages in the system prompt cost you on every request. The same pages in a Skill cost almost nothing until they are used.

It also means a Skill's **description** decides whether it is ever used. Write it as carefully as a tool's.

## Examples

| Need | Choose | Why |
|---|---|---|
| Today's news | Built-in web search | It exists |
| Add an item to this app's basket | Custom tool | Only this app uses it |
| Company calendar, for five internal apps | MCP server | Build once, share |
| How we write incident reports | Skill | It is know-how |
| Query the sales database and report our way | MCP server **and** Skill | Access and know-how |
| Stop anyone deleting the main branch | None of these: a permission or hook | It is a rule, not an ability |

## Check yourself

A team pastes the same two-page release checklist into Claude Code every Friday. Someone suggests building an MCP server for it. What would you suggest?

<details><summary>Answer</summary>

A Skill. The checklist is know-how, and needs no new access. They can share it through the project's repository and run it by name. If one step needed a system that Claude cannot reach, they could add an MCP server for that step.
</details>

**Official docs:** [Extend Claude Code](https://code.claude.com/docs/en/features-overview)

Now take the [quiz](../quiz.md).
