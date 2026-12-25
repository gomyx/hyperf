#!/usr/bin/env python3
"""hyperf: hyperfocal distance of a camera lens."""
import sys


def calc(focal_mm, f_number, coc_mm):
    """hyperf takes focal_mm, f_number, coc_mm."""
    return round((focal_mm**2/(f_number*coc_mm)+focal_mm)/1000, 2)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: hyperf.py focal_mm f_number coc_mm")
    hyperf_in = [float(x) for x in sys.argv[1:]]
    print(calc(*hyperf_in), "metres hyperfocal")
