"""Module 2 lab: make this streaming chat client survive real-world failures.

This version works on a good day and fails on a bad one. Run `pytest` to see
how, then fix `classify` and `stream_reply`. See README.md for the brief.
"""
import time
from dataclasses import dataclass

import anthropic


@dataclass(frozen=True)
class Reply:
    text: str
    status: str        # "complete", "truncated" or "refused"
    stop_reason: str
    model: str         # the model that actually answered


class GaveUp(Exception):
    """Every model and every retry was used up."""


def classify(error):
    """Return "retry" if trying again could help, or "fatal" if it cannot."""
    # TODO: tell temporary failures apart from permanent ones.
    return "retry"


def stream_reply(
    client, messages, *, models, max_tokens=1024, tries_per_model=3,
    on_text=lambda text: None, on_reset=lambda: None, sleep=time.sleep,
):
    """Stream a reply, calling on_text for each piece.

    models:   try these in order, moving on when one is unavailable or refuses
    on_reset: call this when text already shown must be thrown away
    sleep:    use this to wait, so that the tests do not have to
    """
    # TODO: retries, fallback, truncation, refusals and streams that are cut off.
    parts = []
    with client.messages.stream(
        model=models[0], max_tokens=max_tokens, messages=messages
    ) as stream:
        for text in stream.text_stream:
            parts.append(text)
            on_text(text)
        message = stream.get_final_message()
    return Reply("".join(parts), "complete", message.stop_reason, models[0])
