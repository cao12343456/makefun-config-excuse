"""Write the one-line excuse entry to /output/entry.txt."""

import os

ENTRY = "The config file isn't 400 lines — it's 12 lines of config and 388 lines of apologies to the last person who touched it."


def output_dir():
    """Prefer the grader's /output, fall back to a local output/ folder."""
    for candidate in ("/output", "output"):
        try:
            os.makedirs(candidate, exist_ok=True)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
