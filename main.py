"""Entry: the pillow's alibi, one funny line.

One line in English, up to 160 characters, spoken by the
pillow in its own defense, written to entry.txt. Bureaucratic
tone, absurd inspection, verdict saved for the end.
"""
import os

# Revised: pillow speaks like an inspector; 104 chars.
TEXT = (
    "I did not trap your head; I was running a routine gravity "
    "inspection, and your skull passed with honors."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 160, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
