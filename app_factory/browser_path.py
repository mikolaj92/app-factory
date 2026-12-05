import importlib.util
import os
import subprocess
import sys
from pathlib import Path

_REQUIRED = ("chromium-", "chromium_headless_shell-")


def pytest_configure(config) -> None:
    browsers = Path(str(config.rootpath)) / ".playwright"
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(browsers)
    if importlib.util.find_spec("playwright") is None:
        return
    if not all(next(browsers.glob(f"{name}*"), None) for name in _REQUIRED):
        subprocess.run(
            [sys.executable, "-m", "playwright", "install", "chromium"], check=True,
        )
