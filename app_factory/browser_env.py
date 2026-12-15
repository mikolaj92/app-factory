import os
from pathlib import Path

CHECKOUT = Path(__file__).resolve().parent.parent


def pytest_configure(config):
    os.environ.setdefault(
        "PLAYWRIGHT_BROWSERS_PATH", str(CHECKOUT / ".playwright")
    )
