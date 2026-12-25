# hyperf

Clock page CLK2612252330A, published 2026-12-25 23:30 UTC.

Landscape photographers once read this from scales engraved on the lens barrel.

A pocket calculator for the hyperfocal distance of a camera lens, kept in a single file called `hyperf.py`.

## About the numbers

Focus at this distance and things from half of it to the horizon look acceptably sharp. The circle of confusion depends on sensor size.

## Source

`hyperf.py` is short enough to show here:

```python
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
```
## Examples

These figures came out of `hyperf.py` itself, holding coc_mm at 0.02.

| focal_mm | f_number | hyperf says |
|---|---|---|
| 18 | 2.8 | 5.8 metres hyperfocal |
| 18 | 4 | 4.07 metres hyperfocal |
| 18 | 5.6 | 2.91 metres hyperfocal |
| 18 | 8 | 2.04 metres hyperfocal |
| 18 | 11 | 1.49 metres hyperfocal |
| 24 | 2.8 | 10.31 metres hyperfocal |
| 24 | 4 | 7.22 metres hyperfocal |
| 24 | 5.6 | 5.17 metres hyperfocal |
| 24 | 8 | 3.62 metres hyperfocal |
| 24 | 11 | 2.64 metres hyperfocal |
| 35 | 2.8 | 21.91 metres hyperfocal |
| 35 | 4 | 15.35 metres hyperfocal |
| 35 | 5.6 | 10.97 metres hyperfocal |
| 35 | 8 | 7.69 metres hyperfocal |
| 35 | 11 | 5.6 metres hyperfocal |
| 50 | 2.8 | 44.69 metres hyperfocal |
| 50 | 4 | 31.3 metres hyperfocal |
| 50 | 5.6 | 22.37 metres hyperfocal |
| 50 | 8 | 15.68 metres hyperfocal |
| 50 | 11 | 11.41 metres hyperfocal |
| 85 | 2.8 | 129.1 metres hyperfocal |
| 85 | 4 | 90.4 metres hyperfocal |
| 85 | 5.6 | 64.59 metres hyperfocal |
| 85 | 8 | 45.24 metres hyperfocal |
| 85 | 11 | 32.93 metres hyperfocal |

## Session transcript

Here is `hyperf` at a shell prompt, one call per grid row.

```console
$ python3 hyperf.py 18 2.8 0.02
5.8 metres hyperfocal
$ python3 hyperf.py 18 4 0.02
4.07 metres hyperfocal
$ python3 hyperf.py 18 5.6 0.02
2.91 metres hyperfocal
$ python3 hyperf.py 18 8 0.02
2.04 metres hyperfocal
$ python3 hyperf.py 18 11 0.02
1.49 metres hyperfocal
$ python3 hyperf.py 24 2.8 0.02
10.31 metres hyperfocal
$ python3 hyperf.py 24 4 0.02
7.22 metres hyperfocal
$ python3 hyperf.py 24 5.6 0.02
5.17 metres hyperfocal
$ python3 hyperf.py 24 8 0.02
3.62 metres hyperfocal
$ python3 hyperf.py 24 11 0.02
2.64 metres hyperfocal
$ python3 hyperf.py 35 2.8 0.02
21.91 metres hyperfocal
$ python3 hyperf.py 35 4 0.02
15.35 metres hyperfocal
$ python3 hyperf.py 35 5.6 0.02
10.97 metres hyperfocal
$ python3 hyperf.py 35 8 0.02
7.69 metres hyperfocal
$ python3 hyperf.py 35 11 0.02
5.6 metres hyperfocal
$ python3 hyperf.py 50 2.8 0.02
44.69 metres hyperfocal
$ python3 hyperf.py 50 4 0.02
31.3 metres hyperfocal
$ python3 hyperf.py 50 5.6 0.02
22.37 metres hyperfocal
$ python3 hyperf.py 50 8 0.02
15.68 metres hyperfocal
$ python3 hyperf.py 50 11 0.02
11.41 metres hyperfocal
$ python3 hyperf.py 85 2.8 0.02
129.1 metres hyperfocal
$ python3 hyperf.py 85 4 0.02
90.4 metres hyperfocal
$ python3 hyperf.py 85 5.6 0.02
64.59 metres hyperfocal
$ python3 hyperf.py 85 8 0.02
45.24 metres hyperfocal
$ python3 hyperf.py 85 11 0.02
32.93 metres hyperfocal
```

## As a module

The function behind `hyperf` can be called directly:

```python
>>> from hyperf import calc
>>> calc(35.0, 5.6, 0.02)
10.97
```

## Run it

One call of `hyperf` looks like this:

```sh
python3 hyperf.py 35 5.6 0.02
```

What `hyperf` writes back:

```
10.97 metres hyperfocal
```

Pass focal_mm, f_number, coc_mm, in that sequence, each as a number.

## What it does not do

`hyperf` reads its arguments, prints one line and stops. Nothing is saved and no connection is made. A wrong argument count shows the usage text; a word where a number belongs raises ValueError.

