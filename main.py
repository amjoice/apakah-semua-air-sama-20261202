"""Entry for make.fun bounty: Apakah semua air sama?

Writes one line of text (1-140 characters) to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (the grader mounts it at /output).
Standard library only; deterministic; no network.
"""

import os
from pathlib import Path

ENTRY = "Sama: segalon Rp20 ribu, sebotol Rp5 ribu — airnya identik, yang dijual gengsinya."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
