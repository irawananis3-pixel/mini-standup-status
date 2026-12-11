import os
from pathlib import Path

ENTRY = (
    "Yesterday: shipped in 4 min, zero tests. Today: rollback. "
    "Blocker: past-me burned 128k context and left one comment: "
    "'trust me, it works.' It did not."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
