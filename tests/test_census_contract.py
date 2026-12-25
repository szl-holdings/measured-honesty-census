"""Regression tests for the fail-closed packaged census. Requires the app's existing runtime."""
import asyncio
import json
from pathlib import Path
import unittest

import app


async def request(path):
    messages = []
    scope = {"type":"http","asgi":{"version":"3.0"},"http_version":"1.1",
             "method":"GET","scheme":"http","path":path,"raw_path":path.encode(),
             "query_string":b"","headers":[],"client":("127.0.0.1",12345),
             "server":("127.0.0.1",7860),"root_path":""}
    async def receive():
        return {"type":"http.request","body":b"","more_body":False}
    async def send(message):
        messages.append(message)
    await app.app(scope, receive, send)
    return messages[0]["status"], b"".join(m.get("body",b"") for m in messages[1:])


class CensusContract(unittest.TestCase):
    def test_entry_point(self):
        status, body = asyncio.run(request("/"))
        self.assertEqual(status, 200)
        self.assertIn(b"UNKNOWN", body)
        self.assertIn(b"Historical page entries", body)
        self.assertIn(b"c32492fdb2cc5d97bce2e9150ffdbfab7e153617", body)
        self.assertNotIn(b"<script", body)
        self.assertNotIn(b"/resolve/main/", body)
        self.assertNotIn(b"<th>#</th>", body)
        self.assertNotIn(b"synthetic.example", body)
        self.assertEqual(body.decode(), (Path(app.__file__).parent/"index.html").read_text(encoding="utf-8"))

    def test_unknown_api(self):
        status, body = asyncio.run(request("/api/census"))
        self.assertEqual(status, 200)
        d = json.loads(body)
        self.assertEqual(d["state"], "UNKNOWN")
        self.assertIsNone(d["dataset_revision"])
        self.assertEqual(d["observations"], [])
        self.assertIs(d["provider_read_attempted"], False)
        self.assertIs(d["ranking_available"], False)

    def test_health_is_not_readiness(self):
        status, body = asyncio.run(request("/healthz"))
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"ok": True, "scope": "PROCESS_LIVENESS", "receipt_state": "UNKNOWN"})


if __name__ == "__main__":
    unittest.main()
