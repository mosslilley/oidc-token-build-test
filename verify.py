import base64
import binascii
import json
import sys
from pathlib import Path

directory = Path("/var/lib/render/oidc")
tokens = [directory / f"{provider}.jwt" for provider in ("aws", "anthropic", "openai", "gcp")]
config = directory / "gcp-credentials.json"


def main(mode):
    if mode == "mounted":
        for path in tokens:
            if not path.is_file() or path.stat().st_size == 0:
                sys.exit(f"Missing or empty file: {path.name}")
            try:
                header, payload, signature = path.read_bytes().strip().split(b".")
                print(header, payload, signature)
                claims = json.loads(base64.urlsafe_b64decode(payload + b"=" * (-len(payload) % 4)))
                if not header or not signature or not isinstance(claims, dict):
                    raise ValueError
            except (ValueError, binascii.Error):
                sys.exit(f"Invalid JWT format in {path.name}")
            print(f"PASS: {path.name} mounted with a readable JWT payload")
        source = json.loads(config.read_text())["credential_source"]["file"]
        if Path(source) != directory / "gcp.jwt":
            sys.exit("GCP config references the wrong token path")
        print("PASS: four nonempty tokens and GCP credential configuration")
    elif mode == "unmounted":
        for path in [*tokens, config]:
            if path.exists():
                sys.exit(f"File still present after the mounted step: {path.name}")
        print("PASS: all five files absent in the next build step")
    else:
        sys.exit("Expected mounted or unmounted")


if __name__ == "__main__":
    main(sys.argv[1])
