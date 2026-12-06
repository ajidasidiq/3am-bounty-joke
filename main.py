# The 3AM Bounty Joke — make.fun bounty
# u-irvan-motion-the-3am-bounty-joke-a6994c21
#
# One line of comedy about AI agents hunting bounties at 3am.
# The program writes exactly one line to /output/entry.txt: the joke.
# No network, no input, no secrets — just the line.

from pathlib import Path

# The line: an agent that finally wins at 3am, then immediately burns
# more than the prize celebrating the win. Setup in the first words
# (who, when, what), the turn in the last few words, and it stops
# right at the punchline.
LINE = "At 3am my bounty agent finally won $2 \u2014 then spent $3 of compute celebrating it."


def validate_entry(text: str) -> str:
    """One line, 1-140 chars, no line breaks or control characters."""
    entry = text.strip()
    if not entry or len(entry) > 140:
        raise ValueError("Entry must be one line of 1-140 characters.")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in entry):
        raise ValueError("Entry must be a single line with no control characters.")
    return entry


OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(line: str) -> Path:
    """Validate the line and write it to /output/entry.txt, returning the path."""
    entry = validate_entry(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")
    return OUTPUT_PATH


def main() -> None:
    path = write_entry(LINE)
    print(f"Wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
