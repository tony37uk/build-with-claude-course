"""A stand-in for Claude that plays back a script. No API key, no cost.

Each step is one reply. Build steps with say(), use() and stop(). The client
keeps a copy of every request, so tests can check what the agent sent.
"""
import copy
from itertools import count
from types import SimpleNamespace

from anthropic.types import Message

_ids = count(1)


def _reply(blocks, stop_reason, tokens):
    return Message.model_validate({
        "id": "msg_test", "type": "message", "role": "assistant", "model": "claude-opus-5-5",
        "content": blocks, "stop_reason": stop_reason, "stop_sequence": None,
        "usage": {"input_tokens": tokens, "output_tokens": 0},
    })


def say(text, *, tokens=100):
    """Claude gives a final answer."""
    return _reply([{"type": "text", "text": text}], "end_turn", tokens)


def use(*calls, text="", tokens=100):
    """Claude asks for tools. Each call is (name, input)."""
    blocks = [{"type": "text", "text": text}] if text else []
    blocks += [
        {"type": "tool_use", "id": f"toolu_{next(_ids)}", "name": name, "input": value}
        for name, value in calls
    ]
    return _reply(blocks, "tool_use", tokens)


def stop(reason, text="", *, tokens=100):
    """Claude stops for another reason, such as max_tokens, refusal or pause_turn."""
    return _reply([{"type": "text", "text": text}] if text else [], reason, tokens)


class RunawayAgent(Exception):
    """Raised so that an endless loop fails a test instead of freezing it."""


class ScriptedClaude:
    """Use it in place of anthropic.Anthropic(). The last step repeats until you stop."""

    def __init__(self, *steps):
        self.steps = list(steps)
        self.requests = []
        self.messages = SimpleNamespace(create=self._create)

    def _create(self, **request):
        if len(self.requests) >= 50:
            raise RunawayAgent("still going after 50 requests: what should stop this loop?")
        self.requests.append(copy.deepcopy(request))
        return self.steps.pop(0) if len(self.steps) > 1 else self.steps[0]
