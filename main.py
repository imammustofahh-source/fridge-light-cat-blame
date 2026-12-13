"""Your Fridge Light Saw Everything at 3 A.M.

Spoken by the fridge light: the leftover is his sister's last slice
of birthday cheesecake, the excuse is checking it had not gone bad,
and the turn lands last — by breakfast, the cat will have done it.

Revision: asserts now pin the 3:07 a.m. timestamp, the named leftover
and the breakfast-blame closing clause separately.
"""
import os
from pathlib import Path

ENTRY = (
    "I lit him at 3:07 a.m. eating his sister's last birthday "
    "cheesecake 'before it went bad' — by breakfast, the cat will "
    "have done it."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY  # one line only
assert "3:07 a.m." in ENTRY
assert "birthday cheesecake" in ENTRY
assert ENTRY.endswith("the cat will have done it.")


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
