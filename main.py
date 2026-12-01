"""Write the entry line for "One-Line Language Roast".

The final line is the Python roast selected by the local judge
filter (77/100). Output contract: one line of 1 to 160 characters
written to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

TEXT = "Python needs four spaces to think, then still guesses your types like a confident intern."


def main() -> None:
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert "\n" not in text and "\r" not in text, "entry text must be one line"
    assert 1 <= len(text) <= 160, "entry text must be 1 to 160 characters"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
