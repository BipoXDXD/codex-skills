"""Python backend for Genie 4. Running this file only checks model metadata."""
import base64
import subprocess
import sys

from google import genai


def create_client():
    """Use the macOS Gemini API CLI login in memory, never in a child environment."""
    options = {"api_version": "v1beta", "base_url": "https://generativelanguage.googleapis.com/"}
    if sys.platform != "darwin":
        return genai.Client(vertexai=False, http_options=options)

    # gemini-api 0.7 uses zalando/go-keyring v0.2.6 with this service/account.
    try:
        item = subprocess.run(
            ["/usr/bin/security", "find-generic-password", "-s", "gemini-api",
             "-a", "api-key", "-w"],
            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            timeout=30, check=True,
        ).stdout.rstrip(b"\r\n")
        if item.startswith(b"go-keyring-base64:"):
            item = base64.b64decode(item.split(b":", 1)[1], validate=True)
        elif item.startswith(b"go-keyring-encoded:"):
            item = bytes.fromhex(item.split(b":", 1)[1].decode("ascii"))
        if not item or not item.isascii() or not all(32 < c < 127 for c in item):
            raise ValueError
        return genai.Client(vertexai=False, api_key=item.decode("ascii"), http_options=options)
    except (OSError, subprocess.SubprocessError, ValueError):
        raise RuntimeError("Check the macOS Keychain login with gemini-api whoami.") from None


def check():
    with create_client() as client:
        model = client.models.get(model="genie-4")
        if model.name != "models/genie-4" or not callable(client.aio.interactions.connect):
            raise RuntimeError("Model or Live Interactions unavailable.")
        print(f"Genie 4 · {model.version} · metadata OK · Live SDK available")


if __name__ == "__main__":
    try:
        check()
    except Exception as error:
        print(f"Genie 4 check failed ({type(error).__name__}). Check the CLI login and SDK.", file=sys.stderr)
        raise SystemExit(1)
