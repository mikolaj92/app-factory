import os
import subprocess
import sys
from pathlib import Path

BROWSERS_PATH = Path(__file__).resolve().parent.parent / ".playwright"


def configure() -> None:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_PATH)


def pytest_configure(config) -> None:
    configure()


def main(argv: list[str]) -> int:
    configure()
    return subprocess.call([sys.executable, "-m", "playwright", *argv])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
