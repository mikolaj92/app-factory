from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(
    Path(__file__).resolve().parents[1] / ".playwright"
)


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] != "install":
        print(
            "usage: python -m app_factory.browser_env install [PLAYWRIGHT INSTALL ARGS]",
            file=sys.stderr,
        )
        return 2
    return subprocess.call([sys.executable, "-m", "playwright", "install", *args[1:]])


if __name__ == "__main__":
    raise SystemExit(main())