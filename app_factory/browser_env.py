from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_PATH = Path(__file__).resolve().parents[1] / ".playwright"
BROWSERS_PATH_VAR = "PLAYWRIGHT_BROWSERS_PATH"


def route() -> None:
    os.environ[BROWSERS_PATH_VAR] = str(BROWSERS_PATH)


def pytest_configure(config: object) -> None:
    route()


def main(argv: list[str] | None = None) -> int:
    route()
    command = [sys.executable, "-m", "playwright", *(argv or ["install", "chromium"])]
    return subprocess.call(command)


if __name__ == "__main__":
    raise SystemExit(main())
