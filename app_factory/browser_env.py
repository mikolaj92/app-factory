from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path
from typing import Sequence

BROWSERS_DIR = Path(__file__).resolve().parents[1] / ".playwright"


def configure(browsers_dir: Path | str = BROWSERS_DIR) -> str:
    value = str(browsers_dir)
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = value
    return value


configure()


def main(argv: Sequence[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] != "install":
        print(
            "usage: python -m app_factory.browser_env install [chromium ...]",
            file=sys.stderr,
        )
        return 2
    configure()
    return subprocess.call([sys.executable, "-m", "playwright", *args])


if __name__ == "__main__":
    raise SystemExit(main())
