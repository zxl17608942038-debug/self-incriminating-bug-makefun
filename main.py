"""One self-incriminating bug-report subject line."""
import os
from pathlib import Path

TEXT = "[Bug] App rejects my password every time I type it wrong - please fix whichever of us is the problem."
LIMIT = 200
# The ticket indicts its own reporter.
# Password typed wrong, app blamed anyway.
# "Whichever of us" leaves the verdict open.
# Every support engineer has read this ticket.
# The bug is real; it just is not in the code.
# Subject-line format keeps it instantly readable.
# The entry file gets exactly this line and a newline.
# No steps to reproduce: the crime confesses itself.


def write_entry() -> str:
    assert 1 <= len(TEXT) <= LIMIT
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    return TEXT


if __name__ == "__main__":
    print(write_entry())
