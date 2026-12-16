"""Stops shell commands that this project never allows.

Claude Code sends the tool call as JSON on standard input.
Exit 0: no objection. Exit 2: block it, and show Claude the reason.
"""
import json
import re
import sys

RULES = [
    (r"\bgit\s+push\b.*\b(main|master)\b", "Do not push to main. Push a branch and open a pull request."),
    (r"\bgit\s+push\b.*(\s-f\b|--force)", "Do not force-push. It can erase other people's work."),
    (r"\brm\s+(-\w*[rR]\w*|--recursive)", "Do not delete folders. Say what should go, and a person will do it."),
    (r"\.env\b", "The .env file holds secrets. Work without it."),
]


def block(reason):
    print(reason, file=sys.stderr)
    sys.exit(2)


try:
    command = json.load(sys.stdin)["tool_input"]["command"]
except (ValueError, KeyError, TypeError):
    block("The guard could not read this command, so it was blocked to be safe.")

for pattern, reason in RULES:
    if re.search(pattern, command):
        block(reason)
