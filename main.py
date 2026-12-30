#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to entry.txt."""
import os
from pathlib import Path
SENTENCE = (
    "In our defense, you hung us beside the spare key on the kitchen hook, "
    "so we clocked out, locked ourselves inside, and left the shift to him—"
    "years in your pocket earned us the night off."
)
def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
if __name__ == "__main__":
    main()
