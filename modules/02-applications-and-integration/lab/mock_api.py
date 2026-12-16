"""A tiny fake of the Claude Messages API, for practising failure handling.

It runs on your own machine, needs no API key and costs nothing. Queue up one
scenario per expected request; the server plays them back in order.
"""
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def _sse(event, **data):
    return f"event: {event}\ndata: {json.dumps({'type': event, **data})}\n\n".encode()


def _open(model):
    message = {
        "id": "msg_test", "type": "message", "role": "assistant", "model": model,
        "content": [], "stop_reason": None, "stop_sequence": None,
        "usage": {"input_tokens": 10, "output_tokens": 1},
    }
    return _sse("message_start", message=message) + _sse(
        "content_block_start", index=0, content_block={"type": "text", "text": ""}
    )


def _text(text):
    return _sse("content_block_delta", index=0, delta={"type": "text_delta", "text": text})


def _close(stop_reason, details=None):
    return (
        _sse("content_block_stop", index=0)
        + _sse(
            "message_delta",
            delta={"stop_reason": stop_reason, "stop_sequence": None, "stop_details": details},
            usage={"output_tokens": 5},
        )
        + _sse("message_stop")
    )


# --- Scenarios: each returns (status, headers, body_builder) -----------------

def ok(*chunks, stop_reason="end_turn"):
    """A normal streamed reply, with a ping and an unknown event mixed in."""
    def body(model):
        noise = _sse("ping") + _sse("some_future_event", hello="world")
        return _open(model) + noise + b"".join(map(_text, chunks)) + _close(stop_reason)
    return 200, {}, body


def refusal(partial=""):
    """HTTP 200, but Claude declined. Not an error as far as HTTP knows."""
    def body(model):
        details = {"type": "refusal", "category": "cyber", "explanation": None}
        return _open(model) + (_text(partial) if partial else b"") + _close("refusal", details)
    return 200, {}, body


def overloaded_mid_stream(partial):
    """Starts with a 200, sends some text, then fails."""
    def body(model):
        error = {"type": "overloaded_error", "message": "Overloaded"}
        return _open(model) + _text(partial) + _sse("error", error=error)
    return 200, {}, body


def cut_off(partial):
    """The stream just ends. No error event, no message_stop."""
    return 200, {}, lambda model: _open(model) + _text(partial)


def http_error(status, type_, *, error_code=None, retry_after=None):
    error = {"type": type_, "message": f"Simulated {type_}"}
    if error_code:
        error["details"] = {"error_code": error_code}
    headers = {"retry-after": str(retry_after)} if retry_after is not None else {}
    payload = json.dumps({"type": "error", "error": error, "request_id": "req_test"})
    return status, headers, lambda model: payload.encode()


class MockAPI:
    """Use as a context manager: `with MockAPI(ok("Hi")) as api: ...`"""

    def __init__(self, *scenarios):
        self.scenarios = list(scenarios)
        self.models_called = []

    def __enter__(self):
        api = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def do_POST(self):
                request = json.loads(self.rfile.read(int(self.headers["content-length"])))
                api.models_called.append(request["model"])
                if api.scenarios:
                    status, headers, body = api.scenarios.pop(0)
                else:
                    status, headers, body = http_error(400, "invalid_request_error")
                self.send_response(status)
                self.send_header(
                    "content-type", "text/event-stream" if status == 200 else "application/json"
                )
                self.send_header("request-id", "req_test")
                self.send_header("connection", "close")
                for name, value in headers.items():
                    self.send_header(name, value)
                self.end_headers()
                self.wfile.write(body(request["model"]))

        self._server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self._server.server_port}"
        threading.Thread(target=self._server.serve_forever, args=(0.02,), daemon=True).start()
        return self

    def __exit__(self, *exc):
        self._server.shutdown()
        self._server.server_close()
