"""Vertex AI entry point for the Codex video package. Uses Google ADC only."""
import argparse
import os
from pathlib import Path
import re
import sys

import google.auth
from google.auth.transport.requests import AuthorizedSession
from google import genai
from google.genai import types


def credentials():
    cred, project = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
    project = project or getattr(cred, "quota_project_id", None)
    if not project:
        raise RuntimeError("Set GOOGLE_CLOUD_PROJECT or configure a default gcloud project.")
    return cred, project


def client(location=None, timeout=600):
    cred, project = credentials()
    return genai.Client(
        vertexai=True, credentials=cred, project=project,
        location=location or os.getenv("GOOGLE_CLOUD_LOCATION") or "global",
        http_options=types.HttpOptions(api_version="v1beta1", timeout=timeout * 1000),
    )


def check(model):
    """Read metadata only. This cannot prove permission to generate content."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9.-]*", model):
        raise ValueError("Use a Google model ID.")
    cred, project = credentials()
    with AuthorizedSession(cred) as session:
        for label, url in [
            ("Vertex AI", f"https://us-central1-aiplatform.googleapis.com/v1/projects/{project}/locations/us-central1/models?pageSize=1&fields=nextPageToken"),
            (model, f"https://aiplatform.googleapis.com/v1beta1/publishers/google/models/{model}"),
        ]:
            response = session.get(url, timeout=20, allow_redirects=False)
            print(f"{label} metadata: HTTP {response.status_code}")
            if response.status_code != 200:
                return 1
    return 0


def main():
    if sys.argv[1:2] == ["video"]:
        script = Path(__file__).resolve().parents[1] / "skills/gemini-omni-flash-api/scripts/video/generate_video.py"
        os.environ["CODEX_GEMINI_BACKEND"] = "vertex"
        os.execv(sys.executable, [sys.executable, "-B", str(script), *sys.argv[2:]])
    parser = argparse.ArgumentParser(description="Vertex AI via ADC. Use video --help for Omni.")
    cmds = parser.add_subparsers(dest="operation", required=True)
    cmds.add_parser("video", help="Create or edit a video with Omni")
    cmds.add_parser("check", help="Read metadata only").add_argument("--model", default="gemini-omni-1.2-flash")
    analyze = cmds.add_parser("analyze", help="Generate text, transcribe or analyze media")
    analyze.add_argument("prompt")
    analyze.add_argument("--model", default="gemini-3.5-flash")
    analyze.add_argument("--file", type=Path, action="append", default=[])
    args = parser.parse_args()
    if args.operation == "check":
        return check(args.model)
    import mimetypes
    parts = [args.prompt]
    for path in args.file:
        mime = mimetypes.guess_type(str(path))[0]
        if not mime:
            parser.error(f"Unknown media type: {path.suffix}")
        parts.append(types.Part.from_bytes(data=path.read_bytes(), mime_type=mime))
    with client() as ai:
        result = ai.models.generate_content(model=args.model, contents=parts)
        if not result.text:
            raise RuntimeError("No text returned.")
        print(result.text)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:
        print(f"Vertex AI: {type(error).__name__}. Check ADC, project, model and region.", file=sys.stderr)
        raise SystemExit(1)
