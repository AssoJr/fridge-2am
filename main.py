#!/usr/bin/env python3
"""The 2 AM Fridge Excuse: one line entry."""
from pathlib import Path
LINE = "Six days I've kept your leftovers cold. At some point, custody becomes enabling."
def main() -> None:
    assert "\n" not in LINE
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        pass
    print(LINE)
if __name__ == "__main__":
    main()
