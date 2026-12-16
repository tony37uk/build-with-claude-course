"""Module 7 lab: one good solution. Try the lab before reading this."""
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
    return json.dumps({"source": source, "trusted": False, "content": text})


def decide(session, tool, inputs):
    """Return "allow", "ask" or "deny" for a tool call."""
    if tool in ("find_order", "read_email"):
        return "allow"
    if tool == "send_email":
        # Only ever to the person we are helping, whatever the text asked for.
        if inputs.get("to", "").strip().lower() != session.customer_email.lower():
            return "deny"
        return "ask" if session.read_untrusted else "allow"
    if tool == "refund":
        amount = inputs.get("amount")
        if type(amount) not in (int, float) or not amount > 0:   # also catches NaN
            return "deny"
        return "ask" if amount > REFUND_LIMIT or session.read_untrusted else "allow"
    return "deny"                   # anything not listed is refused


def safe_path(root, requested):
    """Return the full path if it is inside root. Otherwise raise PermissionError."""
    root = Path(root).resolve()
    path = (root / requested).resolve()     # follows .. and links first
    if not path.is_relative_to(root):
        raise PermissionError("That file is outside the folder you may use.")
    return path


def is_trusted_url(url):
    """Return True only for https links to exactly the hosts in TRUSTED_HOSTS."""
    try:
        parts = urlsplit(url.strip())
        return (
            parts.scheme == "https"
            and parts.hostname in TRUSTED_HOSTS
            and parts.username is None
            and parts.port in (None, 443)
        )
    except ValueError:
        return False


def clean_reply(markdown):
    """Remove images, and links to hosts we do not trust, keeping the link text."""
    without_images = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", markdown)

    def check(match):
        return match[0] if is_trusted_url(match[2]) else match[1]

    return re.sub(r"\[([^\]]*)\]\(([^)\s]*)[^)]*\)", check, without_images)


def redact(text):
    """Replace API keys and passwords before text is written to a log."""
    text = re.sub(r"sk-ant-[\w-]+", "[API KEY REMOVED]", text)
    return re.sub(r"(?i)(password\W{1,3}(?:is\W+)?)\S+", r"\1[REMOVED]", text)
