import os
from pathlib import Path

LINE = (
    "You denied my three-day funeral leave for Dad as 'bad timing,' then "
    "called at 8:12 a.m. during the burial for Q3_final2.xlsx—congrats, "
    "even the gravedigger now knows your KPI voice."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
