"""Optional: try your chat.py against the real API. Needs ANTHROPIC_API_KEY.

A short question costs a fraction of a penny or cent on these models.
"""
import sys

import anthropic

from chat import stream_reply

question = " ".join(sys.argv[1:]) or "In two sentences, what is a stop reason?"
client = anthropic.Anthropic(max_retries=0)  # chat.py does the retrying
reply = stream_reply(
    client,
    [{"role": "user", "content": question}],
    models=["claude-sonnet-5-5", "claude-haiku-5-5"],
    max_tokens=4096,  # thinking counts towards this too, so leave room
    on_text=lambda text: print(text, end="", flush=True),
    on_reset=lambda: print("\n[starting again]"),
)
print(f"\n\n[{reply.status}, {reply.stop_reason}, {reply.model}]")
