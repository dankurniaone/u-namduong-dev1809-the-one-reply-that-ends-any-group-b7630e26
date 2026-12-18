import os
from pathlib import Path

LINE = "2:14 'I'm done.' 2:15 'One more thing.' 2:17 a 4-minute voice note. This isn't an argument, it's a podcast with grudges and no subscribers."


def main():
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        path = Path(output_dir)
        path.mkdir(parents=True, exist_ok=True)
        (path / "output.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
