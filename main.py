"""Your Cat's One-Line Review of Your Life Choices - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "He earns my salmon money by staring at a glowing rectangle until his spine folds, "
    "then eats his own dinner standing at the sink. The staff is dedicated. The staff is not well."
)


MAX_CHARS = 199  # the competition gate: entry.txt must be 1..199 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line violates the gate: must be 1..199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
