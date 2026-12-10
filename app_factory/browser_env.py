from __future__ import annotations

import os
import sys
from pathlib import Path

BROWSERS_DIR = Path(__file__).resolve().parent.parent / ".playwright"

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_DIR)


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