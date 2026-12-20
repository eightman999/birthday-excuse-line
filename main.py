import os
from pathlib import Path

LINE = (
    "I didn't forget your birthday; I was saving my wish so it would not "
    "have to compete with everyone else's on the day."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
