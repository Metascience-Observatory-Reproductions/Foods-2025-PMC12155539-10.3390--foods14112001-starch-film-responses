"""Consistency checks on Table 6 of PMC12155539 that need no random-number generator.

Reads starch-film-responses.csv (Table 6 as published) and recomputes what the paper reports
from it: the transparency regression (Eq. 5), its p-value for A^2, the grid-search optimum,
and the coded-to-actual conversions of Table 7.
"""

import csv
import itertools
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'starch-film-responses.csv', encoding='utf-8')))
X = np.array([[float(r[c]) for c in ('A (%)', 'B (min)', 'C (%)', 'D (%)')] for r in rows])
RESP = ['Tensile Strength (MPa)', 'Elongation at Break (%)', 'WVP (g/m2/day)', 'Transparency (%)']
Y = {c: np.array([float(r[c]) for r in rows]) for c in RESP}
TERMS = ['1', 'A', 'B', 'C', 'D', 'A^2', 'B^2', 'C^2', 'D^2', 'AB', 'AC', 'AD', 'BC', 'BD', 'CD']


def design(x):
    A, B, C, D = x.T
    return np.column_stack([np.ones(len(x)), A, B, C, D, A * A, B * B, C * C, D * D,
                            A * B, A * C, A * D, B * C, B * D, C * D])


def fit(m, y):
    beta = np.linalg.lstsq(m, y, rcond=None)[0]
    e = y - m @ beta
    dfe = len(y) - m.shape[1]
    s2 = e @ e / dfe
    se = np.sqrt(np.diag(s2 * np.linalg.inv(m.T @ m)))
    p = 2 * stats.t.sf(np.abs(beta / se), dfe)
    sst = ((y - y.mean()) ** 2).sum()
    r2 = 1 - (e @ e) / sst
    f = ((sst - e @ e) / (m.shape[1] - 1)) / s2
    pf = stats.f.sf(f, m.shape[1] - 1, dfe)
    return beta, p, r2, pf


M = design(X)
# Eq. 5 as printed in Section 3.6 (the 'B V' term is read as BC)
EQ5 = [73.97, 0.350, -0.342, -0.242, 0.117, -1.779, -0.467, -0.867, -0.429,
       -0.85, 0.52, -0.88, 0.60, 0.02, -1.05]
EQ5_DEC = [2, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2]

print('1. Eq. 5 (transparency model) refitted by least squares on all 27 rows of Table 6:')
beta, p, r2, pf = fit(M, Y['Transparency (%)'])
same = ties = 0
for t, b, e, d in zip(TERMS, beta, EQ5, EQ5_DEC):
    miss = abs(b - e)
    tie = abs(miss - 0.5 * 10 ** -d) < 1e-9          # refit lies exactly half a printed unit away
    agree = miss < 0.5 * 10 ** -d + 1e-9
    same += agree
    ties += tie
    print(f'   {t:>4}: refit {b:+.4f}  paper {e:+.{d}f}  {"same" if agree else "DIFFERENT"}'
          + ('  (a rounding tie; printed half-to-even)' if tie else ''))
print(f'   {same} of {len(EQ5)} coefficients equal the printed Eq. 5 at its printed precision '
      f'({ties} of them rounding ties, all printed with round-half-to-even).')
print(f'   p-value of A^2 in the refit: {p[5]:.3f} (paper: "p = 0.100").')
print(f'   linear terms p = {", ".join(f"{v:.3f}" for v in p[1:5])} (paper: "p > 0.05").')

print('\n2. The same model on rows 1-26 only (the rows the generator reproduces):')
b26, p26, *_ = fit(M[:26], Y['Transparency (%)'][:26])
print('   ' + ', '.join(f'{t} {b:+.3f}' for t, b in zip(TERMS, b26)))
print('   -> differs from Eq. 5, so Eq. 5 was fitted with row 27 included.')

print('\n3. Grid search with Eq. 5 over 21 levels per factor (-1.0, -0.9, ..., +1.0):')
g = np.round(np.linspace(-1, 1, 21), 1)
G = np.array(list(itertools.product(g, g, g, g)))
pred = design(G) @ np.array(EQ5)
i = int(pred.argmax())
print(f'   {len(G)} grid points (paper: "194,481 simulated conditions").')
print(f'   maximum of Eq. 5: {pred[i]:.2f} at A={G[i][0]:+.1f}, B={G[i][1]:+.1f}, '
      f'C={G[i][2]:+.1f}, D={G[i][3]:+.1f}')
po = np.array([[1.0, -0.1, -0.2, -0.1]])
print(f'   Eq. 5 at the paper\'s optimum (A=+1.0, B=-0.1, C=-0.2, D=-0.1): '
      f'{(design(po) @ np.array(EQ5))[0]:.2f} (paper: "optimal transparency (77.5%)")')

print('\n4. Coded to actual levels (Table 5: A 1/3/5 %, B 20/30/40 min, C 1/3/5 %, D 0.5/1.5/2.5 %):')
for name, coded, centre, step, paper in [('A starch %', 1.0, 3.0, 2.0, '5.0%'),
                                         ('B time min', -0.1, 30.0, 10.0, '28.2 min'),
                                         ('C glycerol %', -0.2, 3.0, 2.0, '2.8% (Table 7), 2.6% and 2.8% (text)'),
                                         ('D chitosan %', -0.1, 1.5, 1.0, '1.4%')]:
    print(f'   {name}: coded {coded:+.1f} -> {centre + step * coded:.1f}  (paper: {paper})')

print('\n5. Largest transparency in Table 6: '
      f'{Y["Transparency (%)"].max():.1f} (validation run: "77.64%", "higher than the maximum '
      'value observed in all initial experimental groups").')

print('\n6. Full quadratic model fitted to each response (all 27 rows), overall F-test:')
for c in RESP:
    _, _, r2c, pfc = fit(M, Y[c])
    print(f'   {c}: R^2 = {r2c:.3f}, model p = {pfc:.3f}')

print('\n7. Centre-point replicates (rows 12, 14, 16; all factors at 0) against the whole column:')
centre = [i for i, r in enumerate(rows) if all(float(r[k]) == 0 for k in ('A (%)', 'B (min)', 'C (%)', 'D (%)'))]
for c in RESP:
    v = Y[c]
    print(f'   {c}: centre rows {[i + 1 for i in centre]} = {v[centre].tolist()}, '
          f'SD {v[centre].std(ddof=1):.2f}; all 27 rows SD {v.std(ddof=1):.2f}')

print('\n8. Column means and SDs of rows 1-26 (the generated rows):')
for c in RESP:
    v = Y[c][:26]
    print(f'   {c}: mean {v.mean():.3f}, SD {v.std(ddof=1):.3f}')

print('\n9. Row 27 (the row the generator does not reproduce) against the means of rows 1-26:')
for c in RESP:
    print(f'   {c}: row 27 = {Y[c][26]}, mean of rows 1-26 = {Y[c][:26].mean():.3f}')

print('\n10. Repeated Tensile Strength values in rows 1-26:')
ts = Y['Tensile Strength (MPa)'][:26]
for val in sorted(set(ts)):
    where = [i + 1 for i, v in enumerate(ts) if v == val]
    if len(where) > 1:
        print(f'   {val:.2f}: rows {where}')
