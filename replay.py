"""Regenerate the four response columns of Table 6 (PMC12155539) with NumPy and compare every cell.

One program, seeded once, draws 26 normal values per response in the order the table prints the
columns. The published cells (starch-film-responses.csv) are compared as printed text with the
generated value rounded to the same number of decimals. Writes compare.csv; exits non-zero if
any claimed cell differs.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# ---- the generating recipe -----------------------------------------------------------
np.random.seed(42)
ts = np.random.normal(10.3, 0.5, 26)    # stream positions 0-25
eab = np.random.normal(47.5, 2, 26)     # positions 26-51
wvp = np.random.normal(270, 12, 26)     # positions 52-77
tr = np.random.normal(73, 2.5, 26)      # positions 78-103
nxt = np.random.normal(10.3, 0.5, 1)    # position 104: the next draw of the stream

# Rows 1-26 of each column, as stream positions. Elongation, WVP and Transparency take their
# 26 draws in order. Tensile Strength takes positions 0-10, skips 11, takes 12-24, repeats 24,
# then 25 (positions 10 and 11 both print as 10.07, so row 11 is either one of them).
TS_POS = list(range(0, 11)) + list(range(12, 25)) + [24, 25]
COLS = [  # (column name, decimals printed, draws, first stream position, row -> index)
    ('Tensile Strength (MPa)', 2, ts, 0, TS_POS),
    ('Elongation at Break (%)', 1, eab, 26, list(range(26))),
    ('WVP (g/m2/day)', 1, wvp, 52, list(range(26))),
    ('Transparency (%)', 1, tr, 78, list(range(26))),
]
MAPS = {'Tensile Strength (MPa)': (10.3, 0.5), 'Elongation at Break (%)': (47.5, 2),
        'WVP (g/m2/day)': (270, 12), 'Transparency (%)': (73, 2.5)}

table = list(csv.DictReader(open(HERE / 'starch-film-responses.csv', encoding='utf-8')))


def diff(pub, gen):
    d = float(pub) - gen
    return '0' if d == 0 else f'{d:.2e}'


out, ok, n = [], 0, 0
per_col = {c[0]: [0, 0] for c in COLS}
for r, row in enumerate(table):
    rec = {'Run Order': row['Run Order'], 'Std Order': row['Std Order']}
    trip = {}
    for name, dec, draws, start, idx in COLS:
        pub = row[name]
        if r < 26:
            k = idx[r]
            gen = float(draws[k])
            rec[f'{name}_position'] = start + k
            good = f'{gen:.{dec}f}' == pub
            ok += good
            n += 1
            per_col[name][0] += good
            per_col[name][1] += 1
            trip[name] = (pub, repr(gen), diff(pub, gen))
        elif name == 'Tensile Strength (MPa)':   # row 27: next stream position, not counted
            gen = float(nxt[0])
            rec[f'{name}_position'] = 104
            trip[name] = (pub, repr(gen), diff(pub, gen))
        else:
            rec[f'{name}_position'] = ''
            trip[name] = (pub, '', '')
    for name, (p, g, d) in trip.items():
        rec[f'{name}_published'], rec[f'{name}_generated'], rec[f'{name}_diff'] = p, g, d
    out.append(rec)

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for name, (k, m) in per_col.items():
    print(f'{name}: {k} of {m} cells in rows 1-26 reproduced')

# ---- row 27 ----------------------------------------------------------------------------
r27 = table[26]
print(f"\nRow 27, Tensile Strength {r27['Tensile Strength (MPa)']}: the next draw (position 104) "
      f"gives {float(nxt[0]):.6f} -> {float(nxt[0]):.2f} (not counted below)")
rs = np.random.RandomState(42)
z = rs.standard_normal(200)
for name, dec, *_ in COLS[1:]:
    a, b = MAPS[name]
    hits = [k for k in range(200) if f'{a + b * z[k]:.{dec}f}' == r27[name]]
    print(f"Row 27, {name} {r27[name]}: positions 0-199 under {a} + {b} * z that print it: "
          f"{hits if hits else 'none'}")

print(f'\n{ok} of {n} cells in rows 1-26 reproduced at the printed precision.')
sys.exit(0 if ok == n else 1)
