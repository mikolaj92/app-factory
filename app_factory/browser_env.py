from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSER_DIR = Path(__file__).resolve().parents[1] / ".playwright"


def pytest_configure(config) -> None:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSER_DIR)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] != "install":
        print("usage: python -m app_factory.browser_env install [ARGS]", file=sys.stderr)
        return 2
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSER_DIR)
    return subprocess.call([sys.executable, "-m", "playwright", *args])


if __name__ == "__main__":
    raise SystemExit(main())
