import os
from pathlib import Path

LINE = "Meet the Designated Dasher, Santa's backup reindeer: sober, insured, and sick of only being called after the eggnog."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
