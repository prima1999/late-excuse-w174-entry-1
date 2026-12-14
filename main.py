"""Write the chosen one-line excuse to the grader output file."""

import os  # permission pass for the output file and folder
import shutil  # removes stale entry folders inside the output dir
from pathlib import Path  # output paths without string joining

EXCUSE = (
    "Sorry I'm late — my toddler hid my left shoe in the fridge, "
    "so I drove here in one sneaker and one cold, heroic slipper."
)
OUTPUT_DIR = Path("/output")
ENTRY_FILE = OUTPUT_DIR / "entry.txt"


def clear_previous_entries() -> None:
    for child in OUTPUT_DIR.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    clear_previous_entries()
    ENTRY_FILE.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(OUTPUT_DIR, 0o755)
    os.chmod(ENTRY_FILE, 0o644)


if __name__ == "__main__":  # direct run, as the grader invokes it
    raise SystemExit(main())
