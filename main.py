"""Write a deterministic one-sentence Bitcoin and AI prediction."""

import os
from pathlib import Path


def main():
    text = (
        "Next week, AI agents will launch a $1 billion Bitcoin hedge fund "
        "whose only human employee is the fall guy."
    )
    assert 1 <= len(text) <= 280
    assert text.strip()
    assert "\n" not in text and "\r" not in text

    output_dir = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / "entry.txt").open("w", encoding="utf-8", newline='') as output:
        output.write(text)


if __name__ == "__main__":
    main()
