from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_PATH = Path(__file__).resolve().parents[1] / ".playwright"
USAGE = "usage: python -m app_factory.browser_env install [target ...]"


def configure() -> Path:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_PATH)
    return BROWSERS_PATH


def install(targets: list[str]) -> int:
    configure()
    return subprocess.call([sys.executable, "-m", "playwright", "install", *targets])


def pytest_configure(config) -> None:
    configure()


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[:1] != ["install"]:
        print(USAGE, file=sys.stderr)
        return 2
    return install(args[1:])


configure()

if __name__ == "__main__":
    raise SystemExit(main())
