# SPDX-License-Identifier: MIT
"""Write the late-excuse entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "Sorry I'm late — the turnstile let my coffee in first, held me for arriving unaccompanied"


def main() -> None:
    # ponytail: fixed single-line output; no config or generation needed.
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    # Pivot stays final: the reveal ends on "unaccompanied" with nothing after it.
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
