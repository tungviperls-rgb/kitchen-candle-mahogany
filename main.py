import os

ENTRY = """Kitchen Mahogany Teakwood - original inspired-by, not the proprietary formula
One 220g candle, 250ml/70mm heatproof jar, ECO 8 wick (65-75mm soy; ECO 10 only if it tunnels).
Weigh 200g GW464 soy wax + 20g candle fragrance (10% of wax, 9.1% total; check oils' max load): rich mahogany 7g, black teakwood 6g, dark oak 4g, frosted lavender 3g. Mahogany: warm polished wood; teakwood: dry darkness; oak: deep shadow; lavender: cool clean lift cutting onion/garlic smells.
1) Stick wick dead-center, warm jar. Tare jug, thermometer in; melt wax in double boiler to 75C, never direct heat. 2) Off heat at 60C add fragrance, stir slowly 2 min. 3) At 55C pour slowly, holding back 20g; tap out bubbles, top up in 10 min. Cool undisturbed 24h, lid on, cure 14 days; label date.
Light after cooking. First burn 2-3h till melt pool nears edge; mushroom/soot: trim to 5mm or drop to ECO 6.
Safety: heatproof tray away from stove/curtains, never unattended/in draft, max 4h, stop at 10mm wax left."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    chars = len(ENTRY)
    nbytes = len(ENTRY.encode("utf-8"))
    assert 1 <= chars <= 1000, chars
    assert ENTRY.strip(), "empty entry"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"\n[chars={chars} bytes={nbytes} gate=1000 path={path}]")

if __name__ == "__main__":
    main()
