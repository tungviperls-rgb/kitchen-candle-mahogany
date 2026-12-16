"""Mahogany Teakwood-inspired kitchen candle recipe (make.fun entry v4).

Writes the entry text only to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt. Never
writes next to the script or in the current directory (the grader
runs read-only). Validates the 1-1000 character / <=1000 byte gate.
"""

import os

ENTRY = """Mahogany Teakwood-inspired candle (original; public notes only)
One 220g candle, 300ml/75mm jar, ECO 8 wick.
Weigh (0.1g scale): 200g GW464 soy + 20g fragrance (10% of wax) = 220g: rich mahogany 7g warm polished-wood body; black teakwood 6g dry smoky depth; dark oak 4g tannic base; frosted lavender 3g cool clean lift (7+6+4+3=20g).
1 Premix oils, rest 24h. Stick wick dead-center; warm jar at 50C for 10min, oven off.
2 Melt wax in a bain-marie to 75C, never boil. Cool to 62C, add oils, stir 2min, scraping sides.
3 Pour at 55C slowly to 12mm below rim, holding back 25g. Center wick with chopsticks; cool undisturbed 24h.
4 Poke 3 relief holes by the wick, remelt reserve to 60C, top up level (fills sinkholes). Lid, label, cure 14 days.
Test burn: trim wick to 5mm, burn 3h; pool should just reach glass, <12mm deep. Tunnel = ECO 10 next pour; sooty mushroom = ECO 6.
Safety: heatproof surface away from drafts, children and pets; never unattended, max 4h, stop with 12mm wax left."""


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main():
    chars = len(ENTRY)
    size = len(ENTRY.encode("utf-8"))
    assert 1 <= chars <= 1000, f"entry is {chars} chars, gate is 1-1000"
    assert size <= 1000, f"entry is {size} bytes, gate is <=1000"

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(ENTRY)
    print(f"\n[{chars} chars, {size} bytes] written to {path}")


if __name__ == "__main__":
    main()
