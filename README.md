# skeins

Clock page CLK2612251700A, published 2026-12-25 17:00 UTC.

skeins is one small Python file that works out the balls of yarn for a knitted blanket. It needs Python 3 and nothing else.

## Quick start

```sh
python3 skeins.py 100 150 100
```

Output:

```
48 balls
```

The arguments, in order, are width_cm, length_cm, metres_per_ball. All of them are plain numbers.

## Terminal session

The same calls as typed in a terminal:

```console
$ python3 skeins.py 60 90 100
18 balls
$ python3 skeins.py 60 120 100
24 balls
$ python3 skeins.py 60 150 100
29 balls
$ python3 skeins.py 60 180 100
35 balls
$ python3 skeins.py 60 200 100
39 balls
$ python3 skeins.py 80 90 100
24 balls
$ python3 skeins.py 80 120 100
31 balls
$ python3 skeins.py 80 150 100
39 balls
$ python3 skeins.py 80 180 100
47 balls
$ python3 skeins.py 80 200 100
52 balls
$ python3 skeins.py 100 90 100
29 balls
$ python3 skeins.py 100 120 100
39 balls
$ python3 skeins.py 100 150 100
48 balls
$ python3 skeins.py 100 180 100
58 balls
$ python3 skeins.py 100 200 100
64 balls
$ python3 skeins.py 120 90 100
35 balls
$ python3 skeins.py 120 120 100
47 balls
$ python3 skeins.py 120 150 100
58 balls
$ python3 skeins.py 120 180 100
70 balls
$ python3 skeins.py 120 200 100
77 balls
$ python3 skeins.py 150 90 100
44 balls
$ python3 skeins.py 150 120 100
58 balls
$ python3 skeins.py 150 150 100
72 balls
$ python3 skeins.py 150 180 100
87 balls
$ python3 skeins.py 150 200 100
96 balls
$ python3 skeins.py 180 90 100
52 balls
$ python3 skeins.py 180 120 100
70 balls
$ python3 skeins.py 180 150 100
87 balls
$ python3 skeins.py 180 180 100
104 balls
$ python3 skeins.py 180 200 100
116 balls
```

## The whole file

```python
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
```
## Assumptions

The use rate of yarn per square centimetre suits a medium weight in plain stitch. Cables use noticeably more.

## Errors

The script takes positional arguments only and prints a single line. It reads no files, opens no network connection and writes nothing to disk. With the wrong number of arguments it prints a usage line and exits with an error, and text that is not a number stops it with a Python ValueError.

## From Python

```python
>>> from skeins import calc
>>> calc(100, 150, 100)
'48'
```

## Table

Every row below was printed by the script itself, with metres_per_ball fixed at 100.

| width_cm | length_cm | result |
|---|---|---|
| 60 | 90 | 18 balls |
| 60 | 120 | 24 balls |
| 60 | 150 | 29 balls |
| 60 | 180 | 35 balls |
| 60 | 200 | 39 balls |
| 80 | 90 | 24 balls |
| 80 | 120 | 31 balls |
| 80 | 150 | 39 balls |
| 80 | 180 | 47 balls |
| 80 | 200 | 52 balls |
| 100 | 90 | 29 balls |
| 100 | 120 | 39 balls |
| 100 | 150 | 48 balls |
| 100 | 180 | 58 balls |
| 100 | 200 | 64 balls |
| 120 | 90 | 35 balls |
| 120 | 120 | 47 balls |
| 120 | 150 | 58 balls |
| 120 | 180 | 70 balls |
| 120 | 200 | 77 balls |
| 150 | 90 | 44 balls |
| 150 | 120 | 58 balls |
| 150 | 150 | 72 balls |
| 150 | 180 | 87 balls |
| 150 | 200 | 96 balls |
| 180 | 90 | 52 balls |
| 180 | 120 | 70 balls |
| 180 | 150 | 87 balls |
| 180 | 180 | 104 balls |
| 180 | 200 | 116 balls |

