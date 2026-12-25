import os
from pathlib import Path

LINE = (
    "Gerald, your sourdough starter, has a name, a feeding chart, and a "
    "birthday; I get frozen slices at 6 a.m. and 'hurry up,' so I cremated "
    "his firstborn."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
