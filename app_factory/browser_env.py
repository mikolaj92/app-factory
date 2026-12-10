from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

BROWSERS_PATH = Path(__file__).resolve().parents[1] / ".playwright"


def use_checkout_browsers() -> Path:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_PATH)
    return BROWSERS_PATH


def install(targets: list[str]) -> int:
    print(f"PLAYWRIGHT_BROWSERS_PATH={use_checkout_browsers()}", flush=True)
    return subprocess.call([sys.executable, "-m", "playwright", "install", *targets])


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if args[0:1] != ["install"] or len(args) < 2:
        print(
            "usage: python -m app_factory.browser_env install chromium",
            file=sys.stderr,
        )
        return 2
    return install(args[1:])


use_checkout_browsers()

if __name__ == "__main__":
    raise SystemExit(main())