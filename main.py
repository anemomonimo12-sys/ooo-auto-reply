"""Writes one out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "I'm out of office until Monday. For urgent matters, contact my "
    "manager \u2014 they'll ignore you too, but with enough authority "
    "to call it a strategy."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Local run without a writable /output: fall back beside this file.
        fallback_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback_dir, exist_ok=True)
        with open(os.path.join(fallback_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
