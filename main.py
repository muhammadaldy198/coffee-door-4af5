# SPDX-License-Identifier: MIT
"""Emit the single late-excuse line the judge will read."""

from pathlib import Path

LINE = "Sorry I'm late — the turnstile let my coffee in first, held me for arriving unaccompanied"


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
