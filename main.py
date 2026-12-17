"""Write the one reply that ends a heated group chat.

The line works as a trap. Anyone who replies next owes the chat a
performance, so typing again costs more than staying quiet. The quoted
documentary narration gives the joke its picture: grown people, beaten
by a chat window.
"""

import os
from pathlib import Path

LINE = (
    "Next reply has to send Mom a voice note narrating this fight "
    "like a nature documentary: 'Here, wild adults lose to a group chat.'"
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path("output/entry.txt")


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
