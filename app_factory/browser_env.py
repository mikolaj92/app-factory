import os
import subprocess
import sys
from pathlib import Path

CHECKOUT_ROOT = Path(__file__).resolve().parent.parent
BROWSERS_PATH = CHECKOUT_ROOT / ".playwright"
USAGE = "usage: python -m app_factory.browser_env install [playwright install args]"


def browsers_path() -> Path:
    return BROWSERS_PATH


def configure() -> Path:
    target = browsers_path()
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(target)
    return target


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if not args or args[0] != "install":
        print(USAGE)
        return 2
    target = configure()
    print(f"PLAYWRIGHT_BROWSERS_PATH={target}")
    return subprocess.call(
        [sys.executable, "-m", "playwright", "install", *args[1:]], cwd=CHECKOUT_ROOT
    )


configure()

if __name__ == "__main__":
    raise SystemExit(main())
