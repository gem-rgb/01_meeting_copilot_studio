from __future__ import annotations

import json
import sys
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit

from .corpus import corpus_payload
from .summary import build_meeting_insights, build_meeting_overview, demo_session


def _json_response(handler: BaseHTTPRequestHandler, status: int, payload: object) -> None:
    body = json.dumps(payload, indent=2).encode("utf-8")
    handler.send_response(status)
    handler.send_header("Content-Type", "application/json; charset=utf-8")
    handler.send_header("Content-Length", str(len(body)))
    handler.end_headers()
    handler.wfile.write(body)


class MeetingAPIHandler(BaseHTTPRequestHandler):
    server_version = "MeetingCopilotAPI/0.2"

    def log_message(self, format: str, *args: object) -> None:  # pragma: no cover - quiet in tests
        return

    def do_GET(self) -> None:  # noqa: N802 - stdlib handler signature
        path = urlsplit(self.path).path
        if path == "/health":
            _json_response(self, 200, {"status": "ok"})
            return
        if path == "/api/meeting":
            _json_response(self, 200, build_meeting_overview(demo_session()))
            return
        if path == "/api/insights":
            _json_response(self, 200, asdict(build_meeting_insights(demo_session())))
            return
        if path == "/api/corpus":
            _json_response(self, 200, corpus_payload())
            return
        if path == "/api/transcript":
            _json_response(self, 200, build_meeting_overview(demo_session())["transcript"])
            return

        _json_response(self, 404, {"error": "not found"})


def make_server(host: str = "127.0.0.1", port: int = 8000) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), MeetingAPIHandler)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    port = int(args[0]) if args else 8000
    server = make_server(port=port)
    print(f"Serving Meeting Copilot API on http://127.0.0.1:{server.server_address[1]}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()
    finally:
        server.server_close()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
