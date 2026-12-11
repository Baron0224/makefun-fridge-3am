#!/usr/bin/env python3
"""The Fridge at 3 A.M. — one image, no words needed.

While the house sleeps, the eggs, broccoli and carrot clock off by
soaking in a steaming soup-pot spa inside the dark fridge, and the
milk carton waits its turn, towel in hand — a whole night-shift
leisure economy behind one closed door. This program simply copies
the finished artwork (entry.png, beside this file) to
/output/entry.png, byte for byte, so what the judge sees is exactly
the image that was made.
"""

import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    artwork = here / "entry.png"
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    destination = out_dir / "entry.png"
    shutil.copyfile(artwork, destination)
    os.chmod(out_dir, 0o755)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    main()
