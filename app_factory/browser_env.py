from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_PATH_VAR = "PLAYWRIGHT_BROWSERS_PATH"
BROWSERS_DIR = Path(__file__).resolve().parents[1] / ".playwright"
USAGE = "usage: python -m app_factory.browser_env install [BROWSER] [playwright install args]"


def browsers_path() -> Path:
    os.environ[BROWSERS_PATH_VAR] = str(BROWSERS_DIR)
    return BROWSERS_DIR


def pytest_configure() -> None:
    browsers_path()


def install(browsers: tuple[str, ...]) -> int:
    browsers_path()
    return subprocess.call([sys.executable, "-m", "playwright", "install", *browsers])


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        argv = ["install", "chromium"]
    elif argv == ["install"]:
        argv = ["install", "chromium"]
    if argv[0] != "install" or len(argv) < 2:
        print(USAGE, file=sys.stderr)
        return 2
    return install(tuple(argv[1:]))


if __name__ == "__main__":
    raise SystemExit(main())
