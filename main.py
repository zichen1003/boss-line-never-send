"""One line to your boss you'd never send.

Writes a single line to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Pure stdlib, deterministic.
"""

import os

LINE = (
    "The promotion that went to your nephew? He still asks me how to do "
    "his job, and I still answer - because unlike him, I actually know "
    "how to do it."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
