"""Your Fridge Light Saw Everything at 3 A.M..

One concrete scene, specific numbers, turn in the last clause,
per the winner patterns in the make.fun playbook.
"""
import os
from pathlib import Path

ENTRY = "I lit him at 3:07 a.m. eating his sister's last birthday cheesecake 'before it went bad' — by breakfast, the cat will have done it."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
