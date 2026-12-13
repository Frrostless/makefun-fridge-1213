"""Entry for the make.fun fridge-light bounty.

Angle: instead of merely reporting that the light watched a midnight
snack, the line makes the light a witness who keeps a ledger.  The
load-bearing detail is arithmetic the reader can check at a glance:
nine dumplings eaten out of twelve that were supposedly saved for
Dad's lunch.  That gap between the stated excuse and the counted
remainder is the joke, so no extra punchline is needed.

The turn is the witness refusing to testify.  By staying dark at
breakfast, the light neither covers for the eater nor accuses them;
it simply leaves the three remaining dumplings to speak, and lets
Dad do his own math.  A named victim, a countable loss, and a
witness with a rule of its own give the one line a small story:
excuse, evidence, and a verdict delivered by silence.
"""

import os
import sys
from pathlib import Path

ENTRY = "You said the dumplings were 'for Dad's lunch,' then ate nine of twelve; at breakfast I'll be dark, and Dad can do his own math."
EXPECTED_CHARS = 127

MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def validate_entry(text: str) -> str:
    """Return the entry unchanged after checking the brief's limits."""
    cleaned = text.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned, "entry must stay on one line"
    assert len(cleaned) <= MAX_CHARS, (
        f"entry is {len(cleaned)} chars, over the {MAX_CHARS} limit"
    )
    assert len(cleaned) == EXPECTED_CHARS, "entry text drifted from final"
    assert "nine of twelve" in cleaned, "counting anchor must stay"
    return cleaned


def output_path() -> Path:
    """Resolve where the platform expects the entry file."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return out_dir / OUTPUT_NAME


def write_entry(text: str, destination: Path) -> Path:
    """Write the validated entry, creating the output folder first."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    return destination


def main() -> int:
    entry = validate_entry(ENTRY)
    destination = write_entry(entry, output_path())
    print(f"wrote {len(entry)} chars to {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
