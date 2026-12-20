"""Writes one out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "Out of office until Monday. For urgent matters, contact my "
    "manager \u2014 they'll ignore you too, but with enough authority "
    "to call it strategic silence."
)

# Competition gate: the entry must be a single line of 1-200 characters.
assert "\n" not in LINE
assert 1 <= len(LINE) <= 200, len(LINE)


def write_entry(directory: str) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return path


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        write_entry(output_dir)
    except OSError:
        # Local run without a writable /output: fall back beside this file.
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        write_entry(fallback_dir)
    print(LINE)


if __name__ == "__main__":
    main()
