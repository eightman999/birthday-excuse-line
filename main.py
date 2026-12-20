import os
from pathlib import Path

LINE = (
    "I didn't forget your birthday — I strategically delayed my "
    "celebration so yours would be the only party happening this week."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
