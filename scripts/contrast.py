"""Check opaque sRGB pairs, or list all pairings in the bundled catalog."""
import argparse
from itertools import combinations
from pathlib import Path
import re


def luminance(value):
    if not re.fullmatch(r"#?[0-9a-fA-F]{6}", value):
        raise ValueError(f"Expected six hex digits, got {value!r}")
    rgb = bytes.fromhex(value.lstrip("#"))
    channels = [v / 255 for v in rgb]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4
              for v in channels]
    return sum(x * y for x, y in zip(linear, (.2126, .7152, .0722)))


def report(colors):
    for a, b in combinations(colors, 2):
        lo, hi = sorted(map(luminance, (a, b)))
        ratio = (hi + .05) / (lo + .05)
        use = "body" if ratio >= 4.5 else "large/UI only" if ratio >= 3 else "low"
        print(f"{a}/{b} {ratio:.3f}:1 {use}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("colors", nargs="*")
    args = parser.parse_args()
    if not args.colors:
        path = Path(__file__).resolve().parents[1] / "references/palettes.md"
        for row in path.read_text(encoding="utf8").splitlines():
            if row.startswith(("| P", "| T")):
                print(row.split("|")[1].strip(), end=" ")
                report(re.findall(r"#[A-F0-9]{6}", row))
    elif len(args.colors) < 2:
        parser.error("Supply at least two colors")
    else:
        try:
            report(args.colors)
        except ValueError as exc:
            parser.error(str(exc))
