#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes entry.txt (one complete omelette recipe) to $MAKEFUN_OUTPUT_DIR.
Stdlib only; writes directly to the destination file, never temp files,
and never deletes the output directory.
"""

import hashlib
import os
from pathlib import Path

ENTRY = """THE BROWN-BUTTER CHIVE OMELETTE (serves 1)

Beat 3 large eggs with 1 tbsp cold water, 1/8 tsp fine salt and a pinch of white pepper for 20 seconds, until just combined. Melt 1 tbsp unsalted butter in an 8-inch nonstick pan over medium heat until it foams and smells nutty, about 90 seconds; swirl to coat. Pour in the eggs, stir slowly with a silicone spatula for 20 seconds, then leave undisturbed for 30 seconds. Scatter 2 tbsp grated Gruyere and 1 tbsp snipped chives over the still-glossy top, tilt the pan and fold in thirds. Slide onto a warm plate, rest 30 seconds, finish with salt.

VARIATIONS: (1) Mushroom-Thyme: saute 3 sliced mushrooms in the butter for 2 minutes before the eggs; add thyme. (2) Chilli-Crisp: swap the chives for 1 tsp chilli crisp and a squeeze of lime.

TIPS: (1) Cold water, not milk, keeps the curd tender. (2) Pull the pan off the heat while the top is still glossy — carryover heat finishes it. (3) Golden comes from the butter, never from scorching the eggs."""


def main() -> None:
    # The gate allows 1 to 1000 characters; fail loudly instead of
    # submitting an entry the scorer would refuse.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-1000 gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    data = ENTRY.encode("utf-8")
    dest.write_bytes(data)
    if dest.read_bytes() != data:
        raise SystemExit("entry.txt verification failed: bytes differ after write")
    print(f"wrote {dest} ({len(data)} bytes, sha256 {hashlib.sha256(data).hexdigest()})")


if __name__ == "__main__":
    main()
