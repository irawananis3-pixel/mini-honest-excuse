import os
from pathlib import Path

ENTRY = (
    "Sorry it's late: for two days I polished the 90% I understood, "
    "hoping the confusing 10% would get embarrassed and explain "
    "itself; when I finally asked, it took 20 minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
