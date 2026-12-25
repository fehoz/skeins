#!/usr/bin/env python3
"""skeins: balls of yarn for a knitted blanket."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: width_cm, length_cm, metres_per_ball."""
    return ceil(a*b*0.032*10/c/1)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: skeins.py width_cm length_cm metres_per_ball")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "balls")
