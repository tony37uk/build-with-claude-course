"""Loads your costs.py, or the solution when LAB=solution. Do not edit."""
import importlib.util
import os
from pathlib import Path

_folder = Path(__file__).parent / ("solution" if os.getenv("LAB") == "solution" else "")
_spec = importlib.util.spec_from_file_location("costs_under_test", _folder / "costs.py")
costs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(costs)
