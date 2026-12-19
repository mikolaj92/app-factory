from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_DIR = Path(__file__).resolve().parent.parent / ".playwright"


def configure() -> None:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_DIR)


def install(targets: list[str]) -> int:
    configure()
    return subprocess.call([sys.executable, "-m", "playwright", "install", *targets])


def ensure_browser() -> int:
    configure()
    if next(BROWSERS_DIR.glob("chromium_headless_shell-*"), None) is not None:
        return 0
    return install(["chromium"])


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "install":
        return install(args[1:])
    print(__name__, BROWSERS_DIR)
    return 2


def pytest_configure() -> None:
    status = ensure_browser()
    if status:
        import pytest

        pytest.exit(f"{__name__}: playwright install exited {status}", returncode=status)


if __name__ == "__main__":
    raise SystemExit(main())