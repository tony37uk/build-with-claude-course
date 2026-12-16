"""Module 2 lab: one good solution. Try the lab before reading this."""
import random
import time
from dataclasses import dataclass

import anthropic

TEMPORARY = {"rate_limit_error", "overloaded_error", "api_error", "timeout_error"}


@dataclass(frozen=True)
class Reply:
    text: str
    status: str        # "complete", "truncated" or "refused"
    stop_reason: str
    model: str         # the model that actually answered


class GaveUp(Exception):
    """Every model and every retry was used up."""


class CutOff(Exception):
    """The stream ended without saying why the model stopped."""


def classify(error):
    """Return "retry" if trying again could help, or "fatal" if it cannot."""
    # A spend cap is also a 429, but waiting a few seconds will not lift it.
    # Check it first: it is a subclass of RateLimitError.
    if isinstance(error, anthropic.EnforcedSpendLimitReachedError):
        return "fatal"
    if isinstance(error, (CutOff, anthropic.APIConnectionError)):
        return "retry"
    if isinstance(error, anthropic.APIStatusError):
        if error.response.headers.get("x-should-retry") == "false":
            return "fatal"
        # Look at the error type as well as the status. A failure part-way
        # through a stream arrives with status 200.
        if error.type in TEMPORARY:
            return "retry"
        if error.status_code in (408, 409, 429) or error.status_code >= 500:
            return "retry"
    return "fatal"


def wait_for(error, attempt):
    """Seconds to wait: what the server asked for, or exponential backoff."""
    if isinstance(error, anthropic.APIStatusError):
        retry_after = error.response.headers.get("retry-after")
        if retry_after:
            return float(retry_after)
    return min(8.0, 0.5 * 2**attempt) * random.uniform(0.75, 1.0)


def _one_attempt(client, model, messages, max_tokens, on_text):
    with client.messages.stream(
        model=model, max_tokens=max_tokens, messages=messages
    ) as stream:
        for text in stream.text_stream:
            on_text(text)
        message = stream.get_final_message()
    if message.stop_reason is None:
        raise CutOff("stream ended before message_delta")
    return message


def stream_reply(
    client, messages, *, models, max_tokens=1024, tries_per_model=3,
    on_text=lambda text: None, on_reset=lambda: None, sleep=time.sleep,
):
    """Stream a reply, calling on_text for each piece.

    models:   try these in order, moving on when one is unavailable or refuses
    on_reset: call this when text already shown must be thrown away
    sleep:    use this to wait, so that the tests do not have to
    """
    last_error = None
    refused = None

    for model in models:
        for attempt in range(tries_per_model):
            shown = []

            def show(text):
                shown.append(text)
                on_text(text)

            try:
                message = _one_attempt(client, model, messages, max_tokens, show)
            except (CutOff, anthropic.APIError) as error:
                if shown:
                    on_reset()
                if classify(error) == "fatal":
                    raise
                last_error = error
                if attempt + 1 < tries_per_model:
                    sleep(wait_for(error, attempt))
                continue

            if message.stop_reason == "refusal":
                if shown:
                    on_reset()
                # The same model will most likely refuse again: try the next.
                refused = Reply("", "refused", "refusal", model)
                break

            truncated = message.stop_reason in (
                "max_tokens", "model_context_window_exceeded"
            )
            status = "truncated" if truncated else "complete"
            return Reply("".join(shown), status, message.stop_reason, model)

    if refused:
        return refused
    raise GaveUp(f"no reply from {', '.join(models)}") from last_error
