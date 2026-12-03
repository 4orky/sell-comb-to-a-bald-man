"""One-line pitch writer for the make.fun bald-man comb bounty.

The pitch itself is hand-written copy, frozen word for word. This script
only carries it to /output/entry.txt, checking its length on the way so a
stray edit can never slip a too-long line past the gate."""

from pathlib import Path

PITCH_PIECES = (
    "Scuba set, $89 \u2014 desert-tested, "
    "camel-approved, tank included. "
    "Water sold separately."
)

OUT_DIR = Path("/output")
OUT_FILE = OUT_DIR / "entry.txt"
MAX_CHARS = 199


def check_pitch(text):
    size = len(text)
    if size < 1 or size > MAX_CHARS:
        raise SystemExit(f"pitch is {size} chars, must be 1-{MAX_CHARS}")
    if text.strip() != text:
        raise SystemExit("pitch has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("pitch must stay on one line")
    return text


def emit_pitch():
    line = "".join(PITCH_PIECES)
    checked = check_pitch(line)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(checked, encoding="utf-8")
    print(f"wrote {len(checked)} chars to {OUT_FILE}")


if __name__ == "__main__": emit_pitch()
