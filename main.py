#!/usr/bin/env python3
"""Write an original Mahogany Teakwood-inspired candle recipe."""
import os

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle
Original inspired-by blend from public notes only (not proprietary): rich mahogany, black teakwood, dark oak, frosted lavender.
Yield: 220g candle for after-cooking air, 250ml heatproof jar 70mm wide, ECO 8 wick.
Weigh: 200g soy wax; fragrance oils 20g (10% of wax weight): mahogany 8g, black teakwood 6g, dark oak 4g, frosted lavender 2g. 8+6+4+2=20g; 200+20=220g pour. Woods lead; lavender adds a cool lift, not soapiness.
1. Stick wick to jar base centre; peg it straight across the rim.
2. Melt wax in a double boiler, never direct heat, to 75C/167F (use a thermometer).
3. Off heat at 60C/140F, add all 20g fragrance; stir slowly 2 minutes to bind evenly.
4. Pour at 55C/131F slowly down the side; tap out bubbles, re-centre wick.
5. Cool undisturbed 24h, lid, cure 14 days before lighting for full scent throw.
Safety: trim wick to 5mm before each burn, max 4h, never unattended; first burn until melt reaches edges, stop at 10mm wax left.
"""


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
