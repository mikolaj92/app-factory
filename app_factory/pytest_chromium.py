from __future__ import annotations

import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pytest


def pytest_configure(config: pytest.Config) -> None:
    os.environ["PLAYWRIGHT_BROWSERS_PATH"] = str(config.rootpath / ".playwright")
