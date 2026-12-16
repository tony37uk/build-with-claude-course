# 1. Designing tools

A tool is described to Claude in three parts: a name, a description and a schema for its inputs. Claude never sees your code. **Those words are the whole user guide.**

## The description matters most

Anthropic's advice is to write at least three or four sentences. Cover:

- what the tool does
- when to use it, and when not to
- what each input means
- what it does not return, and any limits

| Weak | Strong |
|---|---|
| Gets orders. | Look up a customer's recent orders by email address. Use this when a customer asks about an order but has no order number. If they have one, use `get_order` instead. Returns the 10 newest orders, without payment details. |

If Claude often picks the wrong tool, read the descriptions side by side. If you cannot tell them apart, Claude cannot either.

## Names

Use a verb and an object: `find_parts`, `reserve_part`. If your tools cover several services, start with the service: `github_list_issues`, `slack_send_message`.

## Inputs

```python
tool = {
    "name": "reserve_part",
    "description": "Reserve a part for a customer. Use only after the customer has "
                   "asked to reserve a specific part and quantity. Does not take payment.",
    "strict": True,
    "input_schema": {
        "type": "object",
        "properties": {
            "part_id": {"type": "string", "description": "From find_parts, such as chain-9"},
            "quantity": {"type": "integer", "description": "How many to reserve, from 1 to 10"},
            "delivery": {"type": "string", "enum": ["collect", "post"]},
        },
        "required": ["part_id", "quantity", "delivery"],
        "additionalProperties": False,
    },
}
```

- **`strict: True`** makes Claude's inputs fit the schema. It does not check that the values make sense, so your code still must.
- **Use fixed lists** (`enum`) where only some values are allowed.
- **Say where a value comes from**: "From find_parts".
- **Leave out what your server knows**, such as the user's ID. Claude could get it wrong, or be talked into changing it.
- For complicated inputs, you can add `input_examples`.

## How many tools?

Each tool's definition is sent with every request, so it costs tokens. Too many similar tools also make the choice harder.

- **Combine close relatives.** One tool with an `action` input can replace `create_review`, `update_review` and `close_review`.
- **Do not combine things with different risks.** Keep "read" and "delete" apart, so that you can allow one and block the other.
- **Design for the task, not for your API.** If Claude always calls three endpoints in a row, offer one tool that does all three.
- **For large sets**, use *tool search*. Claude then loads a definition only when it needs it.

## Getting Claude to use a tool

`tool_choice` is `auto` by default, so Claude decides. On current Opus, Sonnet and Fable models, forcing a tool with `any` or `tool` returns a 400 error. Instead, say in the prompt when the tool applies. If you only wanted JSON in a fixed shape, use structured outputs.

## Check yourself

An assistant has `search_docs` ("Search documents") and `search_kb` ("Search the knowledge base"). It picks the wrong one about half the time. What are your options?

<details><summary>Answer</summary>

Say in each description what it contains and when to use it, such as "Company policies for staff" and "Help articles for customers". Or combine them into one tool with an input for the source. If users do not care about the difference, search both every time.
</details>

**Official docs:** [Define tools](https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools)

Next: [2. Results and errors](2-results-and-errors.md)
