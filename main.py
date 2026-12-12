"""Write a one-sentence error message for a very modern mishap."""

import os
from pathlib import Path

CODE = "ERR_SCROLLBACK"
MISHAP = "you liked your own message from March 2019"
WITNESS = "and Maya, who left the group chat in 2021, has just rejoined to ask why"

ENTRY = f"{CODE}: {MISHAP}, {WITNESS}."


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not configured:
        return Path("/output/entry.txt")
    target = Path(configured)
    if target.suffix == ".txt":
        return target
    return target / "entry.txt"


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
