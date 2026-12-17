#!/usr/bin/env python3
"""Kitchen Candle: an original Mahogany Teakwood-inspired DIY recipe.

Built only from the public fragrance notes (rich mahogany, black
teakwood, dark oak, frosted lavender). This is an original inspired-by
blend, not a proprietary formula. Running this script writes the entry
text to entry.txt in $MAKEFUN_OUTPUT_DIR (fallback: /output).
"""

import os
import stat
import sys

ENTRY = (
    "Mahogany Teakwood-inspired kitchen candle (original; public notes only) / "
    "220g candle, 300ml/75mm jar, ECO 8 wick. Weigh (0.1g): 200g GW464 soy + 20g "
    "fragrance (10% of wax) = 220g: rich mahogany 7g polished wood; black teakwood "
    "5g dry depth; dark oak 4g firm base; frosted lavender 4g cool lift "
    "(7+5+4+4=20g). 1 Premix oils, rest 24h. Center wick; warm jar 50C/10min. "
    "2 Bain-marie melt wax to 75C, never boil. Cool to 62C, add oils, stir 2min "
    "scraping sides/base. 3 Pour at 55C to 12mm below rim, reserve 25g. Cool "
    "undisturbed 24h. 4 Poke 3 holes by wick, remelt reserve to 60C, top level. "
    "Lid, cure 14 days. Kitchen: ventilate after cooking, burn 45-60min to clear "
    "lingering food smells; snuff "
    "before cooking so scent never fights food. Test: trim 5mm, burn 3h; pool just "
    "reaches glass, <12mm deep. Tunnel=ECO 10 next pour; sooty mushroom=ECO 6. "
    "Safety: heatproof tray away from stove, drafts, children/pets; never "
    "unattended, max 4h, stop at 12mm wax; never mask gas/smoke with scent."
)

MAX_CHARS = 1000
MAX_BYTES = 1000


def validate(entry: str) -> tuple[int, int]:
    """Return (chars, bytes) and fail loudly if either exceeds the gate."""
    chars = len(entry)
    size = len(entry.encode("utf-8"))
    if chars > MAX_CHARS:
        raise ValueError(f"entry is {chars} chars, over the {MAX_CHARS} gate")
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, over the {MAX_BYTES} gate")
    return chars, size


def main() -> int:
    chars, size = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(
        output_path,
        stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH,
    )
    print(ENTRY)
    print(f"chars={chars} bytes={size}")
    print(f"wrote {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
