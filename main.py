#!/usr/bin/env python3
"""Write the keys' one-sentence excuse to entry.txt."""
import os
from pathlib import Path
SENTENCE = ("In our defense, we locked ourselves inside because you left us beside the " "spare key, and after years of being jangled in your pocket, we assumed it was his shift.")
def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE, encoding="utf-8")
if __name__ == "__main__":
    main()
