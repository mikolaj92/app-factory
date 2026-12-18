from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_DIR = Path(__file__).resolve().parent.parent / ".playwright"

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_DIR)


def _downloaded() -> bool:
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return True
    with sync_playwright() as playwright:
        return Path(playwright.chromium.executable_path).exists()


def ensure_browser() -> None:
    if _downloaded():
        return
    try:
        subprocess.run(
            [sys.executable, "-m", "app_factory.browser_env", "install", "chromium"],
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return


def pytest_configure(config) -> None:
    if config.getoption("--collect-only", default=False):
        return
    ensure_browser()


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] == "install":
        from playwright.__main__ import main as playwright_main

        sys.argv = ["playwright"] + args
        playwright_main()
        return 0
    raise SystemExit("usage: python -m app_factory.browser_env install <browser> [...]")


if __name__ == "__main__":
    main()
