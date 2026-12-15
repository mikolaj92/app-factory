from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

BROWSERS_DIR = Path(__file__).resolve().parents[1] / ".playwright"


def configure() -> Path:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(BROWSERS_DIR)
    return BROWSERS_DIR


configure()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m app_factory.browser_env")
    commands = parser.add_subparsers(dest="command", required=True)
    install = commands.add_parser("install")
    install.add_argument("targets", nargs="*", default=["chromium"])
    install.add_argument("--with-deps", action="store_true")
    args = parser.parse_args(argv)
    BROWSERS_DIR.mkdir(parents=True, exist_ok=True)
    command = [sys.executable, "-m", "playwright", "install", *args.targets]
    if args.with_deps:
        command.append("--with-deps")
    return subprocess.run(command, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
