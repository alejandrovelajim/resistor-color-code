import sys

COLORS = ["black", "brown", "red", "orange", "yellow",
          "green", "blue", "violet", "grey", "white"]


def resistance(band1, band2, multiplier):
    """Return the value in ohms from the first three color bands."""
    d1, d2, m = (COLORS.index(c.lower()) for c in (band1, band2, multiplier))
    return (10 * d1 + d2) * 10 ** m


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("Usage: python resistor.py yellow violet red")
    try:
        print(f"{resistance(*sys.argv[1:])} ohms")
    except ValueError:
        sys.exit(f"Unknown color. Valid colors: {', '.join(COLORS)}")
