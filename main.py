"""The Friday Ship Lie-Off — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
the most convincing lie a developer tells themselves right before
shipping on a Friday.
"""
import os
from pathlib import Path

TEXT = (
    "It's Friday, the tests pass, and nothing in prod has exploded yet — "
    "what could possibly go wrong in the next ten minutes?"
)

MAX_CHARS = 140


def main() -> None:
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise SystemExit(f"entry must be 1-{MAX_CHARS} chars, got {len(TEXT)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(target.read_text(encoding="utf-8"))
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
