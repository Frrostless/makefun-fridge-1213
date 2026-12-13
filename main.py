import os

# Fridge light entry: writes one line (160 chars or fewer) to entry.txt.
# Final version (v5, sleepwalking alibi): the fridge light dismantles
# the excuse with an action chain only a wide-awake person performs,
# ending on the cover-up detail that gives the witness its own voice.

ENTRY = (
    "Sleepwalkers don't whisper 'one bite' thirty times, wash the fork, "
    "and clear the microwave history."
)


def validate(entry):
    """Check the entry stays a single short line within the cap."""
    assert 1 <= len(entry) <= 160, len(entry)
    assert "\n" not in entry
    assert entry == entry.strip()
    return entry


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(validate(ENTRY))


if __name__ == "__main__":
    main()
