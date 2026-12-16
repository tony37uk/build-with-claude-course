"""Module 7 lab: defences for an assistant that reads customers' emails.

Fill in the six functions. Run `pytest` to attack them. See README.md.
"""
import json
import re
from dataclasses import dataclass
from pathlib import Path
from urllib.parse import urlsplit

TRUSTED_HOSTS = {"www.example-bikes.com", "help.example-bikes.com"}
REFUND_LIMIT = 50            # pounds. Above this, a person decides


@dataclass
class Session:
    customer_email: str             # from the signed-in session, not from Claude
    read_untrusted: bool = False    # True once any outside text has been read


def wrap_untrusted(source, text):
    """Return outside text as JSON, so that it cannot pass for instructions."""
    raise NotImplementedError


def decide(session, tool, inputs):
    """Return "allow", "ask" or "deny" for a tool call. See README.md."""
    raise NotImplementedError


def safe_path(root, requested):
    """Return the full path if it is inside root. Otherwise raise PermissionError."""
    raise NotImplementedError


def is_trusted_url(url):
    """Return True only for https links to exactly the hosts in TRUSTED_HOSTS."""
    raise NotImplementedError


def clean_reply(markdown):
    """Remove images, and links to hosts we do not trust, keeping the link text."""
    raise NotImplementedError


def redact(text):
    """Replace API keys and passwords before text is written to a log."""
    raise NotImplementedError
