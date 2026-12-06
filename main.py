"""Entry for One Line to Your Past Self Before That Trade."""

import os


MAX_CHARS = 280


def build_entry() -> str:
    """Make the warning specific, visual, and harder to rationalize away."""
    return (
        "Past me: that 'dip' is the chart falling downstairs; sell now, "
        "before your stop-loss becomes a family heirloom."
    )


def main() -> None:
    entry = build_entry().strip()
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
