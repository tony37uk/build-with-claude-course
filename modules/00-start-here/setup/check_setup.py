"""Checks that your computer is ready for the course. Costs nothing."""
import importlib.util
import os
import shutil
import sys

checks = [
    ("Python 3.10 or later", sys.version_info >= (3, 10), "install a newer Python from python.org"),
    ("Virtual environment", sys.prefix != sys.base_prefix, "activate it, as shown in lesson 1"),
    ("Git", shutil.which("git") is not None, "install it from git-scm.com"),
    ("anthropic package", importlib.util.find_spec("anthropic") is not None, "pip install anthropic"),
    ("pytest package", importlib.util.find_spec("pytest") is not None, "pip install pytest"),
]

for name, ready, fix in checks:
    print(f"[ok]      {name}" if ready else f"[missing] {name}: {fix}")

if os.getenv("ANTHROPIC_API_KEY"):
    print("[ok]      API key is set (not tested)")
else:
    print("[later]   No API key. You do not need one for the labs in modules 1 to 3")

ready = all(ok for _, ok, _ in checks)
print("\nYou are ready to start." if ready else "\nFix the missing items, then run this again.")
sys.exit(0 if ready else 1)
