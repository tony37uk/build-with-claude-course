"""Module 5 lab: an agent loop that works in a demo and fails in real life.

Run `pytest` to see how, then fix run_agent and write subagent_tool.
See README.md for the brief.
"""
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
    messages = [{"role": "user", "content": task}]
    turns = 0
    while True:
        turns += 1
        response = client.messages.create(
            model=model, max_tokens=8000, system=system, messages=messages,
            tools=[tool.definition() for tool in tools],
        )
        messages.append({"role": "assistant", "content": response.content})
        for block in response.content:
            if block.type == "text":
                return Result("done", block.text, turns, messages)
            output = by_name[block.name].run(**block.input)
            messages.append({"role": "user", "content": [
                {"type": "tool_result", "tool_use_id": block.id, "content": output}
            ]})


def subagent_tool(client, name, description, tools, *, system, **limits):
    """Return a Tool that gives a task to a separate agent with its own context.

    It takes one input, `task`, and returns only the subagent's final answer.
    """
    raise NotImplementedError
