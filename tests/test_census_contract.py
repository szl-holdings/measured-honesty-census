"""Regression tests for the fail-closed packaged census. Requires the app's existing runtime."""
import asyncio
import json
import re
from pathlib import Path
import unittest

import app


async def request(path, method="GET", with_headers=False):
    messages = []
    scope = {"type":"http","asgi":{"version":"3.0"},"http_version":"1.1",
             "method":method,"scheme":"http","path":path,"raw_path":path.encode(),
             "query_string":b"","headers":[],"client":("127.0.0.1",12345),
             "server":("127.0.0.1",7860),"root_path":""}
    async def receive():
        return {"type":"http.request","body":b"","more_body":False}
    async def send(message):
        messages.append(message)
    await app.app(scope, receive, send)
    result = (messages[0]["status"], b"".join(m.get("body",b"") for m in messages[1:]))
    return (*result, dict(messages[0]["headers"])) if with_headers else result


class CensusContract(unittest.TestCase):
    def test_entry_point(self):
        status, body = asyncio.run(request("/"))
        self.assertEqual(status, 200)
        self.assertIn(b"UNKNOWN", body)
        self.assertIn(b"Historical page entries", body)
        self.assertIn(b"c32492fdb2cc5d97bce2e9150ffdbfab7e153617", body)
        self.assertEqual(re.findall(rb"<script[^>]*>", body), [b'<script src="./szl-space-hologram.js" defer data-szl-space-holo-v2="script">'])
        self.assertIn(b'href="./szl-space-hologram.css"', body)
        self.assertIn(b"non-clinical", body)
        self.assertNotIn(b"/resolve/main/", body)
        self.assertNotIn(b"<th>#</th>", body)
        self.assertNotIn(b"synthetic.example", body)
        self.assertEqual(body.decode(), (Path(app.__file__).parent/"index.html").read_text(encoding="utf-8"))

    def test_packaged_asset_closure(self):
        root = Path(app.__file__).parent
        self.assertIn("COPY szl-space-hologram.css szl-space-hologram.js ./static/", (root / "Dockerfile").read_text(encoding="utf-8"))
        for name in ("szl-space-hologram.css", "szl-space-hologram.js"):
            with self.subTest(asset=name):
                status, served, headers = asyncio.run(request("/" + name, with_headers=True))
                self.assertEqual(status, 200)
                self.assertEqual(served, (root / name).read_bytes())
                expected = b"text/css" if name.endswith(".css") else b"application/javascript"
                self.assertTrue(headers[b"content-type"].startswith(expected))

    def test_no_input_post(self):
        status, _body = asyncio.run(request("/api/census", method="POST"))
        self.assertEqual(status, 405)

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
