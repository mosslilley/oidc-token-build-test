import json
import sys
from pathlib import Path

directory = Path("/var/lib/render/oidc")
tokens = [directory / f"{provider}.jwt" for provider in ("aws", "anthropic", "openai", "gcp")]
config = directory / "gcp-credentials.json"


def main(mode):
    if mode == "mounted":
        for path in tokens:
            print(json.loads(path.read_text()))
            if not path.is_file() or path.stat().st_size == 0:
                sys.exit(f"Missing or empty file: {path.name}")
        source = json.loads(config.read_text())["credential_source"]["file"]
        print(json.loads(config.read_text()))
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
