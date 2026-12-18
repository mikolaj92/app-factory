from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_DIR = Path(__file__).resolve().parents[1] / ".playwright"

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_DIR)


def main(argv: list[str]) -> int:
    BROWSERS_DIR.mkdir(parents=True, exist_ok=True)
    return subprocess.call([sys.executable, "-m", "playwright", *argv])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
