from __future__ import annotations

import http.client
import json
import threading
import time
import unittest

from app.server import make_server


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = make_server(port=0)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        for _ in range(50):
            try:
                connection = http.client.HTTPConnection("127.0.0.1", cls.port, timeout=1)
                connection.request("GET", "/health")
                response = connection.getresponse()
                response.read()
                connection.close()
                if response.status == 200:
                    return
            except OSError:
                time.sleep(0.05)
        raise RuntimeError("Meeting API server did not start in time")

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()

    def request_json(self, path: str) -> tuple[int, object]:
        connection = http.client.HTTPConnection("127.0.0.1", self.port, timeout=5)
        connection.request("GET", path)
        response = connection.getresponse()
        body = response.read().decode("utf-8")
        connection.close()
        return response.status, json.loads(body)

    def test_health_endpoint_returns_ok(self) -> None:
        status, payload = self.request_json("/health")
        self.assertEqual(status, 200)
        self.assertEqual(payload, {"status": "ok"})

    def test_meeting_endpoint_returns_summary_payload(self) -> None:
        status, payload = self.request_json("/api/meeting")
        self.assertEqual(status, 200)
        self.assertEqual(payload["title"], "Launch readiness review")
        self.assertGreaterEqual(len(payload["action_items"]), 1)
        self.assertIn("speaker_stats", payload)
        self.assertIn("meeting_score", payload)
        self.assertEqual(len(payload["transcript"]), 4)

    def test_insights_endpoint_returns_analytics(self) -> None:
        status, payload = self.request_json("/api/insights")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(payload["meeting_score"], 75)
        self.assertEqual(len(payload["speaker_stats"]), 3)

    def test_corpus_endpoint_reports_archive_metadata(self) -> None:
        status, payload = self.request_json("/api/corpus")
        self.assertEqual(status, 200)
        self.assertEqual(payload["name"], "meeting_corpus.bin")
        self.assertGreater(payload["size_bytes"], 300 * 1024 * 1024)
        self.assertEqual(len(payload["fingerprint"]), 16)


if __name__ == "__main__":
    unittest.main()
