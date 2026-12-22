import os
from pathlib import Path


ENTRY = "3:07 a.m., by your brass bedside lamp: I bit your left ankle—bzz! Five stars, terrible tipper. Ha!"
MAX_ENTRY_CHARS = 100


def main():
    if len(ENTRY) > MAX_ENTRY_CHARS:
        raise ValueError(f"Entry exceeds {MAX_ENTRY_CHARS} characters")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(f"{ENTRY}\n".encode("utf-8"))


if __name__ == "__main__":
    main()
