"""Module 5 lab: one good solution. Try the lab before reading this."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Tool:
    name: str
    description: str
    input_schema: dict
    run: callable             # called with the inputs; returns a string

    def definition(self):
        return {
            "name": self.name, "description": self.description, "input_schema": self.input_schema,
        }


@dataclass
class Result:
    status: str               # "done", "cut_off", "refused", "max_turns" or "over_budget"
    text: str = ""
    turns: int = 0
    messages: list = field(default_factory=list)


def _call(block, by_name, before_tool):
    """Run one tool call, and always return a tool_result."""
    def result(text, error=False):
        return {"type": "tool_result", "tool_use_id": block.id, "content": text, "is_error": error}

    if block.name not in by_name:
        return result(f"There is no tool {block.name!r}. Use: {', '.join(by_name)}.", True)
    reason = before_tool(block.name, block.input)
    if reason:
        return result(f"Blocked: {reason}", True)
    try:
        return result(by_name[block.name].run(**block.input))
    except Exception as error:          # one broken tool must not stop the agent
        return result(f"{block.name} failed: {error}", True)


def run_agent(
    client, task, tools, *, system="", model="claude-opus-5-5",
    max_turns=20, token_budget=200_000,
    before_tool=lambda name, inputs: None,
    before_finish=lambda messages: None,
):
    """Run Claude in a loop with tools until it finishes or reaches a limit.

    before_tool(name, inputs): return a reason to block the call, or None
    before_finish(messages):   return what is still missing, or None
    """
    by_name = {tool.name: tool for tool in tools}
    definitions = [tool.definition() for tool in tools]
    messages = [{"role": "user", "content": task}]
    spent = 0

    for turn in range(1, max_turns + 1):
        response = client.messages.create(
            model=model, max_tokens=8000, system=system, messages=messages, tools=definitions,
        )
        spent += response.usage.input_tokens + response.usage.output_tokens
        messages.append({"role": "assistant", "content": response.content})
        text = "".join(block.text for block in response.content if block.type == "text")

        # The stop reason says what happened. Text alone does not mean "finished".
        if response.stop_reason == "tool_use":
            messages.append({"role": "user", "content": [
                _call(block, by_name, before_tool)
                for block in response.content if block.type == "tool_use"
            ]})
        elif response.stop_reason == "end_turn":
            missing = before_finish(messages)
            if not missing:
                return Result("done", text, turn, messages)
            messages.append({"role": "user", "content": f"Not finished yet: {missing}"})
        elif response.stop_reason == "refusal":
            return Result("refused", text, turn, messages)
        elif response.stop_reason != "pause_turn":      # after a pause, just go round again
            return Result("cut_off", text, turn, messages)

        if spent >= token_budget:
            return Result("over_budget", text, turn, messages)

    return Result("max_turns", "", max_turns, messages)


def subagent_tool(client, name, description, tools, *, system, **limits):
    """Return a Tool that gives a task to a separate agent with its own context."""
    def run(task):
        result = run_agent(client, task, tools, system=system, **limits)
        if result.status != "done":
            raise RuntimeError(f"the subagent stopped early ({result.status})")
        return result.text

    schema = {
        "type": "object",
        "properties": {"task": {
            "type": "string",
            "description": "Everything the subagent needs. It cannot see this conversation",
        }},
        "required": ["task"],
    }
    return Tool(name, description, schema, run)
