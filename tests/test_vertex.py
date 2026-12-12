"""Offline tests. Intercept the real SDK transport before any network access."""
import base64
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

VIDEO = Path(__file__).resolve().parents[1] / "marketplaces/video/plugins/video"
sys.path.insert(0, str(VIDEO / "skills/gemini-omni-flash-api/scripts/video"))
try:
    from google import genai
except ImportError:
    omni = None
else:
    try:
        import httpx
    except ImportError:
        import httpx2 as httpx
    from google.oauth2.credentials import Credentials
    import generate_video as omni


@unittest.skipIf(omni is None, "Requires google-genai")
class VertexTest(unittest.TestCase):
    def test_analysis(self):
        def fake_send(request, **kwargs):
            self.assertEqual(request.url.host, "aiplatform.googleapis.com")
            self.assertTrue(request.url.path.endswith("/gemini-3.5-flash:generateContent"))
            self.assertNotIn("x-goog-api-key", request.headers)
            return httpx.Response(200, request=request, json={
                "candidates":[{"content":{"role":"model","parts":[{"text":"example"}]}}]})
        with patch.dict(os.environ, {}, clear=True), \
             patch.object(omni.codex_vertex,"credentials",return_value=(Credentials("test"),"example-project")), \
             patch.object(sys, "argv", ["codex_vertex.py", "analyze", "test"]), \
             patch.object(httpx.Client, "send", side_effect=fake_send) as send:
            self.assertEqual(omni.codex_vertex.main(), 0)
            self.assertEqual(send.call_count, 1)

    def test_omni(self):
        with tempfile.TemporaryDirectory() as d, patch.dict(os.environ, {}, clear=True):
            f = Path(d) / "frame.png"
            f.write_bytes(b"test-input")
            out = Path(d) / "video.mp4"
            def fake_send(request, **kwargs):
                self.assertEqual(request.url.host, "aiplatform.googleapis.com")
                self.assertEqual(request.url.path, "/v1beta1/projects/example-project/locations/global/interactions")
                self.assertNotIn("x-goog-api-key", request.headers)
                body = json.loads(request.content)
                self.assertIs(body["store"], False)
                self.assertEqual(body["response_format"][0]["delivery"], "inline")
                self.assertEqual(base64.b64decode(body["input"][0]["content"][0]["data"]), f.read_bytes())
                self.assertNotIn("uri",body["input"][0]["content"][0])
                return httpx.Response(200, request=request, json={
                    "id":"example", "status":"completed", "model":omni.DEFAULT_MODEL,
                    "steps":[{"type":"model_output","content":[{"type":"video","mime_type":"video/mp4",
                        "data":base64.b64encode(b"test-output").decode()}]}]})
            with patch.object(omni.codex_vertex, "credentials", return_value=(Credentials("test"), "example-project")), \
                 patch.object(httpx.Client,"send",side_effect=fake_send) as send:
                omni.generate_video("test", first_frame=str(f), duration=5, output_path=str(out))
                self.assertEqual(out.read_bytes(), b"test-output")
                self.assertEqual(send.call_count, 1)

    def test_provider_separation(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                omni.resolve_or_upload_asset("files/123","image/png")
            uri = "gs://example/clip.mp4"
            self.assertEqual(omni.resolve_or_upload_asset(uri,"video/mp4"),(uri,"video/mp4"))
            with self.assertRaises(ValueError):
                omni.generate_video("test",previous_interaction_id="example")
            os.environ["CODEX_GEMINI_BACKEND"] = "developer"
            with self.assertRaisesRegex(RuntimeError, "GEMINI_API_KEY"):
                omni.generate_video("test")
