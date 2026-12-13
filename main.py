"""Write the inspired-by perfume recipe to /output/entry.txt."""

import os

ENTRY = (
    "Sicilian Morning, Paris Coat — my original inspired-by blend, not "
    "the commercial formula. Makes 30ml, ~15% eau de parfum, ~$8/bottle "
    "(oils shared). Need amber 30ml spray bottle, pipettes, perfumer's "
    "alcohol. Build bottom-up, citrus last: "
    "1) Base 39%: patchouli 18 drops, vetiver 8, vanilla "
    "fragrance oil 14, white musk oil 20. 2) Heart 33%: May rose oil 22, "
    "jasmine oil 16, lychee oil 14 — lychee is the juicy bridge, not "
    "candy. 3) Top 28%, last: Sicilian orange 24, bergamot FCF 20 "
    "(156 drops, ~4.7ml oils). 4) Fill to 30ml with alcohol, cap, roll "
    "gently. Rest dark 48h, roll daily; wear day 2, best at a week. "
    "Patch-test 24h; avoid broken skin, sun on sprayed "
    "skin and flames; stop if irritated. Two sprays: citrus sparkle over "
    "rose-jasmine-lychee, drying to patchouli-vetiver-vanilla musk."
)


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
