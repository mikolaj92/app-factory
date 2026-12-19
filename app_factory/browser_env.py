from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

BROWSERS_KEY = "PLAYWRIGHT_BROWSERS_PATH"
CHECKOUT = Path(__file__).resolve().parents[1]


def browsers_dir() -> Path:
    return CHECKOUT / ".playwright"


def configure() -> Path:
    directory = browsers_dir()
    os.environ[BROWSERS_KEY] = str(directory)
    return directory


def playwright_argv(flags: list[str]) -> list[str]:
    return [sys.executable, "-m", "playwright", "install", *flags]


def install(flags: list[str]) -> int:
    configure()
    return subprocess.call(playwright_argv(flags))


def pytest_configure(config: object) -> None:
    configure()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m app_factory.browser_env")
    commands = parser.add_subparsers(dest="command", required=True)
    parser_install = commands.add_parser("install")
    parser_install.add_argument("--with-deps", action="store_true")
    parser_install.add_argument("browsers", nargs="*")
    args = parser.parse_args(argv)
    flags = []
    if args.with_deps:
        flags.append("--with-deps")
    flags.extend(args.browsers)
    return install(flags)


if __name__ == "__main__":
    raise SystemExit(main())