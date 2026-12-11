from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BROWSERS_PATH = ROOT / ".playwright"

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_PATH)


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)
    if not args or args[0] != "install":
        print(
            "usage: python -m app_factory.browser_env install [--with-deps] [chromium]",
            file=sys.stderr,
        )
        return 2
    return subprocess.call([sys.executable, "-m", "playwright", *args])


if __name__ == "__main__":
    raise SystemExit(main())
