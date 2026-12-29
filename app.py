"""Streamlit Community Cloud entry point launching app/dashboard.py."""

from __future__ import annotations

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

runpy.run_path(str(ROOT / "app" / "dashboard.py"), run_name="__main__")
