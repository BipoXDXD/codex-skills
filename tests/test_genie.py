"""Check the Python integration without accessing a real keychain or a live session."""
import base64
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "marketplaces/jogos/plugins/games/skills/genie-4-live-world/scripts"
sys.path.insert(0, str(SCRIPTS))
try:
    from google import genai
except ImportError:
    genai = None
else:
    import genie_client


@unittest.skipIf(genai is None, "Requires google-genai")
@patch.object(sys, "platform", "darwin")
class GenieTest(unittest.TestCase):
    def test_keychain_client(self):
        with patch.object(subprocess, "run") as command, patch.object(genai, "Client") as client:
            before = os.environ.copy()
            command.return_value.stdout = b"go-keyring-base64:" + base64.b64encode(b"example") + b"\n"
            genie_client.create_client()
            params = client.call_args.kwargs
            self.assertEqual(params["api_key"], "example")
            self.assertFalse(params["vertexai"])
            self.assertEqual(params["http_options"]["base_url"], "https://generativelanguage.googleapis.com/")
            self.assertEqual(os.environ.copy(), before)

    def test_missing_key_stops_before_sdk(self):
        with patch.object(subprocess, "run", side_effect=subprocess.TimeoutExpired("test", 30)), \
             patch.object(genai, "Client") as client:
            with self.assertRaisesRegex(RuntimeError, "Keychain"):
                genie_client.create_client()
            client.assert_not_called()

    def test_check_only_reads_metadata(self):
        with patch.object(genie_client, "create_client") as create:
            client = create.return_value.__enter__.return_value
            model = client.models.get.return_value
            model.name, model.version = "models/genie-4", "001"
            genie_client.check()
            client.models.get.assert_called_once_with(model="genie-4")
            client.aio.interactions.create.assert_not_called()
            client.aio.interactions.connect.assert_not_called()
