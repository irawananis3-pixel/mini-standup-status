import os
from pathlib import Path

ENTRY = (
    "Yesterday I shipped the deploy in 4 minutes. Today: explaining it. "
    "Blocker: past-me spent 128k context tokens and left only: "
    "'trust me, it works.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
