"""One-Liner Laughs — a single original joke, one line.

The program writes one joke to /output/entry.txt. The joke is fixed
text: determinism matters more than variety here, since the grader
runs the program twice and compares the two outputs.
"""

import os
from pathlib import Path

JOKE = (
    "My password manager forgot my password, "
    "so now we both just stand there guessing."
)

OUTPUT_PATH = Path(os.environ.get("ONE_LINER_OUTPUT", "/output/entry.txt"))


def main() -> None:
    # Guard the gate locally: one line, 1-200 characters, never blank.
    # Failing here is better than shipping an entry the scorer rejects.
    line = JOKE.strip()
    if not line or len(line) > 200 or "\n" in line:
        raise ValueError("joke must be a single non-empty line of at most 200 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
