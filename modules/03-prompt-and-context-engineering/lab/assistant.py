"""Module 3 lab: an assistant that answers from documents, or says it cannot.

Fill in the four functions. Run `pytest` to check them. See README.md.
"""
import json
from dataclasses import dataclass

NOT_FOUND = "NOT_FOUND"
CLEARED = "[Old result removed to save space. Call the tool again if you need it.]"


@dataclass(frozen=True)
class Answer:
    status: str               # "found", "not_found", "unverified" or "incomplete"
    text: str = ""
    sources: tuple = ()       # titles of the documents cited, each listed once


@dataclass(frozen=True)
class Ticket:
    topic: str                # one of TOPICS
    urgent: bool


TOPICS = ("returns", "workshop", "other")


def build_request(question, documents):
    """Return the `system` and `messages` arguments for client.messages.create.

    documents is {title: text}, as in handbook.py.
    """
    raise NotImplementedError


def read_answer(response, documents):
    """Turn Claude's response into an Answer, checking every citation."""
    raise NotImplementedError


def parse_ticket(text):
    """Find a Ticket in free text, or return None. Never raise an exception."""
    raise NotImplementedError


def prune_tool_results(messages, keep=2):
    """Return a copy of messages with all but the newest tool results cleared."""
    raise NotImplementedError
