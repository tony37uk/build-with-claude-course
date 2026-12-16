"""Run `pytest` to test your chat.py, or `LAB=solution pytest` for the answer."""
import importlib.util
import os
from pathlib import Path

import anthropic
import pytest

from mock_api import MockAPI, cut_off, http_error, ok, overloaded_mid_stream, refusal

_folder = Path(__file__).parent / ("solution" if os.getenv("LAB") == "solution" else "")
_spec = importlib.util.spec_from_file_location("lab_chat", _folder / "chat.py")
chat = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chat)

MAIN, BACKUP = "claude-opus-5-5", "claude-sonnet-5-5"
OVERLOADED = http_error(529, "overloaded_error")


class Run:
    """Calls stream_reply and records what the user saw and how long we waited."""

    def __init__(self, api, **options):
        self.screen, self.waits = "", []
        # max_retries=0: the lab code does the retrying, not the SDK.
        # trust_env=False: ignore any proxy, as the fake API is on this machine.
        client = anthropic.Anthropic(
            api_key="not-a-real-key", base_url=api.url, max_retries=0,
            http_client=anthropic.DefaultHttpxClient(trust_env=False),
        )
        self.reply = None
        self.error = None
        try:
            self.reply = chat.stream_reply(
                client, [{"role": "user", "content": "Hello"}], models=[MAIN, BACKUP],
                on_text=self._show, on_reset=self._clear, sleep=self.waits.append, **options,
            )
        except Exception as error:
            self.error = error

    def _show(self, text):
        self.screen += text

    def _clear(self):
        self.screen = ""


def test_01_normal_reply():
    with MockAPI(ok("Hello ", "there")) as api:
        run = Run(api)
    assert run.error is None
    assert (run.reply.text, run.reply.status) == ("Hello there", "complete")
    assert run.waits == []


def test_02_rate_limit_waits_as_long_as_asked():
    with MockAPI(http_error(429, "rate_limit_error", retry_after=7), ok("Hi")) as api:
        run = Run(api)
    assert run.error is None, "a rate limit is temporary"
    assert run.reply.text == "Hi"
    assert run.waits == [7]


def test_03_spend_cap_is_not_retried():
    cap = http_error(429, "rate_limit_error", error_code="enforced_spend_limit_reached")
    with MockAPI(cap, ok("should never be reached")) as api:
        run = Run(api)
    assert isinstance(run.error, anthropic.RateLimitError)
    assert len(api.models_called) == 1
    assert chat.classify(run.error) == "fatal"


def test_04_bad_request_is_not_retried():
    with MockAPI(http_error(400, "invalid_request_error"), ok("should never be reached")) as api:
        run = Run(api)
    assert isinstance(run.error, anthropic.BadRequestError)
    assert len(api.models_called) == 1
    assert chat.classify(run.error) == "fatal"


def test_05_overload_backs_off_then_falls_back():
    with MockAPI(OVERLOADED, OVERLOADED, OVERLOADED, ok("From the backup")) as api:
        run = Run(api)
    assert run.error is None
    assert api.models_called == [MAIN, MAIN, MAIN, BACKUP]
    assert run.reply.model == BACKUP
    assert len(run.waits) == 2 and run.waits[0] < run.waits[1], "each wait should be longer"


def test_06_error_part_way_through_a_stream():
    with MockAPI(overloaded_mid_stream("Hel"), ok("Hello")) as api:
        run = Run(api)
    assert run.error is None, "this error has status 200, so check its type"
    assert run.reply.text == "Hello"
    assert run.screen == "Hello", "the half-finished text must be cleared"


def test_07_stream_that_just_stops():
    with MockAPI(cut_off("Hel"), ok("Hello")) as api:
        run = Run(api)
    assert run.error is None
    assert run.reply.text == "Hello", "no stop reason means the reply is not finished"
    assert run.screen == "Hello"


def test_08_truncated_reply_is_flagged():
    with MockAPI(ok("Once upon a", stop_reason="max_tokens")) as api:
        run = Run(api)
    assert run.error is None
    assert (run.reply.text, run.reply.status) == ("Once upon a", "truncated")


def test_09_refusal_tries_the_next_model_once():
    with MockAPI(refusal("I was going to"), ok("Here you go")) as api:
        run = Run(api)
    assert run.error is None
    assert api.models_called == [MAIN, BACKUP]
    assert run.reply.text == run.screen == "Here you go"


def test_10_refused_everywhere():
    with MockAPI(refusal(), refusal()) as api:
        run = Run(api)
    assert run.error is None, "a refusal is an answer to report, not a crash"
    assert (run.reply.status, run.reply.text) == ("refused", "")


def test_11_gives_up_eventually():
    with MockAPI(*[OVERLOADED] * 20) as api:
        run = Run(api)
    assert isinstance(run.error, chat.GaveUp)
    assert len(api.models_called) == 6
