# Entry polished after a first run.
# Entry polished after a first run.
"""Write and print the phone-at-three-percent bounty entry."""

ENTRY = "I'm at 3%, so if I die, tell the charger I've been seeing the power bank—it's not you, it's my fear of commitment to a wall outlet."

assert len(ENTRY) <= 140

import os
from pathlib import Path


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
