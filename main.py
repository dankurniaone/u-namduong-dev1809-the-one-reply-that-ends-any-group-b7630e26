import os

# Scratch draft for the r4 fix. The counted line gets its final wording
# in a separate edit after this version is verified end to end.
LINE = "Next person to type reads this entire thread out loud to a coworker tomorrow. Your move."


def main():
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(os.path.join(env_dir, "entry.txt"))
    targets.append("/output/entry.txt")
    targets.append(os.path.join("output", "entry.txt"))

    for path in targets:
        try:
            folder = os.path.dirname(path)
            if folder:
                os.makedirs(folder, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            pass


if __name__ == "__main__":
    main()
