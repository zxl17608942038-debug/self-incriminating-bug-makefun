"""One self-incriminating bug-report subject line."""
import os
from pathlib import Path

TEXT = "[Bug] App rejects my password every time I type it wrong - please fix whichever of us is the problem."
LIMIT = 200


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
