#!/usr/bin/env python3
"""OneReply entry: print the line and write it to entry.txt.

Primary output directory comes from MAKEFUN_OUTPUT_DIR. /output is
tried as a fallback (and as a secondary copy when writable), so the
entry lands wherever the grader looks for it. The line is always
printed to stdout as well.
"""

import os
import sys
from pathlib import Path

LINE = (
    "I'm screenshotting this for the wedding slideshow, so make your "
    "next message the one you want projected behind the cake."
)


def candidate_dirs():
    """Yield output directories in priority order, without duplicates."""
    seen = set()
    # Tolerate a quoted value, as some runners pass the path quoted.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip().strip("\"'")
    for raw in (env_dir, "/output"):
        if not raw:
            continue
        path = Path(raw).expanduser()
        key = str(path)
        if key in seen:
            continue
        seen.add(key)
        yield path


def write_entry(directory):
    """Write entry.txt into directory; return the file path."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    tmp = directory / ".entry.txt.tmp"
    tmp.write_text(LINE + "\n", encoding="utf-8")
    tmp.replace(target)
    return target


def main():
    written = []
    errors = []
    for directory in candidate_dirs():
        try:
            written.append(write_entry(directory))
        except OSError as exc:
            errors.append(f"{directory}: {exc}")

    # Always print the line, whatever happened with the filesystem.
    print(LINE)
    sys.stdout.flush()

    if written:
        return 0
    # Nothing could be written; surface why on stderr but keep the
    # printed line as the entry of last resort.
    for error in errors:
        print(f"warning: could not write entry.txt to {error}", file=sys.stderr)
    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
