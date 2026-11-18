# Reproducing data in "Development and Optimization of Edible Antimicrobial Films Based on Dry Heat–Modified Starches from Kazakhstan" with a random number generator

## Summary

- Rows 1–26 of **Table 6**, all four response columns (tensile strength, elongation at break,
  WVP, transparency), **104 of 104 cells**, equal NumPy's legacy normal generator with seed 42,
  printed to 2 or 1 decimals.
- The recipe is `np.random.seed(42)` followed by four `np.random.normal(mean, sd, 26)` calls, one
  per column, in the table's column order. The tensile column has one draw left out and one
  printed twice.
- The paper presents Table 6 as "measured responses" of 27 film formulations in a Box–Behnken
  design. It does not say any values were simulated.
- The paper's regression equation for transparency (Eq. 5) is the least-squares fit to these 27
  rows: 15 of 15 coefficients agree. The reported optimum and its predicted transparency (77.5%)
  do not follow from Eq. 5.

## Paper

Marat Muratkhan, Kakimova Zhainagul, Kamanova Svetlana, Dana Toimbayeva, Indira Temirova,
Sayagul Tazhina, Dina Khamitova, Saduakhasova Saule, Tamara Tultabayeva, Berdibek Bulashev,
Gulnazym Ospankulova. "Development and Optimization of Edible Antimicrobial Films Based on Dry
Heat–Modified Starches from Kazakhstan." *Foods* 2025; 14(11): 2001.
[doi:10.3390/foods14112001](https://doi.org/10.3390/foods14112001) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12155539).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 6 is captioned "Box–Behnken experimental design matrix and measured responses for edible
antimicrobial films". It lists 27 runs: the coded levels of four factors (A starch
concentration, B gelatinization time, C glycerol concentration, D chitosan concentration), the
standard order, and four measured responses. `starch-film-responses.csv` is the whole table,
transcribed from the article XML.

What the paper says about these values:
- Section 2.8: "A total of 27 experimental runs were generated to explore linear, interaction,
  and quadratic effects of these variables on film characteristics". Here "generated" refers to
  the design's runs.
- Section 3.6: "A Box–Behnken design (BBD) was constructed using Minitab Statistical Software"
  and "The complete Box–Behnken experimental design and measured response values, including
  tensile strength, elongation at break, water vapor permeability, and transparency, are
  presented in Table 5". The text's Table 5 is the article's Table 6; the text's table numbers
  are one lower than the article's throughout this section.
- Sections 2.9–2.10 describe the measurements; for tensile tests, "Five replicates were measured
  for each sample".
- Data Availability Statement: "The original contributions presented in this study are
  included in the article."

## Finding

```python
import numpy as np
np.random.seed(42)
tensile_strength = np.random.normal(10.3, 0.5, 26)   # printed to 2 decimals
elongation       = np.random.normal(47.5, 2.0, 26)   # printed to 1 decimal
wvp              = np.random.normal(270, 12, 26)     # printed to 1 decimal
transparency     = np.random.normal(73, 2.5, 26)     # printed to 1 decimal
```

- **Elongation at Break, WVP and Transparency**: rows 1–26 are the 26 draws of their call, in
  order. 26 of 26 cells each.
- **Tensile Strength**: rows 1–26 are the 26 draws of its call with two edits.
  - One of the draws at stream positions 10 and 11 is not in the table. Both print as 10.07, so
    either could be the one left out.
  - Position 24 (10.03) appears twice, in rows 24 and 25.
  - With those two edits, 26 of 26 cells are reproduced.
- **One program.** The four columns are consecutive stream positions 0–25, 26–51, 52–77 and
  78–103 under one seed, with round `(mean, sd)` pairs.
- **Row 27** (the 27th run, a non-centre point) is not reproduced; see *Not explained*.
- The design columns (coded levels, Std Order) are a standard 27-run Box–Behnken layout and take
  no draws.
- The paper does not say that any values in Table 6 were simulated. It names Minitab 18 (design)
  and SPSS 19.0 (statistics); the stream is NumPy's.

Run `python replay.py` (NumPy only). It compares every cell with the printed text, writes
`compare.csv` and exits non-zero on any mismatch. Its last line is:

    104 of 104 cells in rows 1-26 reproduced at the printed precision.

## Published vs generated values

Generated values are rounded to the printed precision; `compare.csv` has every row with the
exact generated value, the stream position and the difference. Row 27 is not reproduced (–).

<table>
<tr><th rowspan="2">Run Order</th><th colspan="2">Tensile Strength (MPa)</th><th colspan="2">Elongation at Break (%)</th><th colspan="2">WVP (g/m2/day)</th><th colspan="2">Transparency (%)</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>10.55</td><td>10.55</td><td>45.2</td><td>45.2</td><td>261.9</td><td>261.9</td><td>73.2</td><td>73.2</td></tr>
<tr><td>2</td><td>10.23</td><td>10.23</td><td>48.3</td><td>48.3</td><td>277.3</td><td>277.3</td><td>68.0</td><td>68.0</td></tr>
<tr><td>3</td><td>10.62</td><td>10.62</td><td>46.3</td><td>46.3</td><td>282.4</td><td>282.4</td><td>72.5</td><td>72.5</td></tr>
<tr><td>…</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>11</td><td>10.07</td><td>10.07</td><td>47.9</td><td>47.9</td><td>256.7</td><td>256.7</td><td>71.7</td><td>71.7</td></tr>
<tr><td>…</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td></td></tr>
<tr><td>23</td><td>9.59</td><td>9.59</td><td>48.2</td><td>48.2</td><td>238.6</td><td>238.6</td><td>69.5</td><td>69.5</td></tr>
<tr><td>24</td><td>10.03</td><td>10.03</td><td>44.0</td><td>44.0</td><td>279.9</td><td>279.9</td><td>71.9</td><td>71.9</td></tr>
<tr><td>25</td><td>10.03</td><td>10.03</td><td>48.1</td><td>48.1</td><td>271.0</td><td>271.0</td><td>72.1</td><td>72.1</td></tr>
<tr><td>26</td><td>10.36</td><td>10.36</td><td>46.7</td><td>46.7</td><td>266.4</td><td>266.4</td><td>71.0</td><td>71.0</td></tr>
<tr><td>27</td><td>10.22</td><td>–</td><td>45.4</td><td>–</td><td>264.9</td><td>–</td><td>70.2</td><td>–</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Eq. 5 is the least-squares fit to Table 6, including row 27.**
   - Refitting the full quadratic model to all 27 rows gives all 15 printed coefficients of
     Eq. 5 at their printed precision. Three refit values fall exactly on a rounding tie (AC
     0.525, AD −0.875, BD 0.025) and are printed as round-half-to-even would print them.
   - The refit's p-value for A² is 0.100, the value Section 3.6 reports ("p = 0.100"), and the
     linear terms have p = 0.609, 0.617, 0.723, 0.864 ("p > 0.05").
   - Fitting rows 1–26 only gives different coefficients (for example B −1.065, BC +2.770).
2. **The reported optimum does not follow from Eq. 5.**
   - A grid of 21 levels per factor (−1.0 to +1.0 in steps of 0.1) has 194,481 points, the
     number in the text ("194,481 simulated conditions").
   - On that grid the maximum of Eq. 5 is 74.55, at A = −0.1, B = −0.9, C = −1.0, D = +1.0.
   - At the paper's optimum (A = +1.0, B = −0.1, C = −0.2, D = −0.1), Eq. 5 gives 72.63, not
     the reported "optimal transparency (77.5%)".
3. **Coded-to-actual conversions.** With Table 5's levels, B = −0.1 is 29.0 min (paper: 28.2 min)
   and C = −0.2 is 2.6% glycerol. Table 7 prints "≈2.8%"; Section 3.6 gives both 2.8% and 2.6%.
4. **The factors explain little of any response.** The full quadratic model on all 27 rows gives
   R² = 0.474, 0.353, 0.388 and 0.350, with overall p = 0.681, 0.912, 0.863 and 0.915 for tensile
   strength, elongation, WVP and transparency.
5. **Centre-point replicates vary as much as the whole design.** Rows 12, 14 and 16 are the three
   centre points (all factors 0). Their SD is 0.50 / 2.45 / 16.62 / 1.63 against 0.46 / 1.81 /
   11.55 / 1.94 for all 27 rows (same order of responses).
6. **Row 27 against the generated rows.** Row 27's tensile strength, 10.22, equals the mean of
   rows 1–26 (10.222) at the printed precision. Its other three cells (45.4, 264.9, 70.2) are
   not the column means (46.935, 271.535, 72.477).
7. **Repeated tensile values** in rows 1–26: 9.59, 10.03, 10.07 and 10.18 each appear twice. All
   but 10.03 are two different draws that print alike.

## Not explained

- **Row 27.** None of its four cells is the next draw of its own column (that draw is the next
  column's first value). `replay.py` prints where each value occurs in the first 200 draws under
  its column's map:
  - Tensile Strength 10.22 equals the draw at position 104, the first draw after the four
    columns. It also equals the mean of rows 1–26 (observation 6).
  - Elongation 45.4 occurs at positions 33, 132 and 182; Transparency 70.2 at position 62;
    WVP 264.9 at none.
  - Single matches at 1–2 decimals are expected by chance among 200 positions, so none of row 27
    is counted as reproduced.
- **The tensile column's two edits.** Why one draw (position 10 or 11) is missing and position 24
  is printed twice is not known; editing rows in a spreadsheet is one possible route.
- **Values outside Table 6.** Tables 2–4, 9 and 10 (means ± SD), Table 8 and the validation
  transparency of 77.64% were not matched. The original table screen covered all ten tables and
  reported a finding only in Table 6; short tables give it little to test.

## Open checks

- Section 3.6 says "The detailed ANOVA and related tables are provided in the attachment." No
  supplementary file for this article was screened or compared.
- Figure 7 (response surfaces) was not compared with Eq. 5 or Table 6.
- Earlier or related work by the same authors was not compared: a Shakarim University abstract
  on these films and a 2025 *Applied Sciences* paper by Muratkhan and colleagues on Kazakh
  starches turned up in a web search but were not downloaded.

## Technical notes

- NumPy's legacy `normal()` uses the polar Box–Muller method, which makes normals in pairs and
  caches the second. The 104 draws here are 52 whole pairs, starting at the first pair after
  `np.random.seed(42)` (the screen's `numpy_legacy:normal:even`).
- The table screen reported the tensile column as one block at positions 11–24 (14 values). A
  deep screen of the transcribed table (`screen/`) also finds positions 0–10 for rows 1–11.
  `replay.py` maps every row to its stream position explicitly (`TS_POS`).
- WVP row 23 (238.6, the column's lowest value) was set aside by the screen's fit; it is the
  draw at position 74 and reproduces like the rest (`compare.csv`).

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 6, column 'Elongation at Break (%)' | `np.random.seed(42)`, then `np.random.normal(47.5, 2, 52)` | — | 26–51 | 26 of 26 |
| F1B2 | Table 6, column 'Transparency (%)' | `np.random.seed(42)`, then `np.random.normal(73, 2.5, 104)` | — | 78–103 | 26 of 26 |
| F1B3 | Table 6, column 'WVP (g/m2/day)' | `np.random.seed(42)`, then `np.random.normal(270, 12, 78)` | — | 52–77 | 25 of 25 |
| F1B4 | Table 6, column 'Tensile Strength (MPa)' | `np.random.seed(42)`, then `np.random.normal(10.3, 0.5, 25)` | — | 11–24 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the values, the generating recipe, checks, what is not explained, status |
| `starch-film-responses.csv` | Table 6 as published, all 27 rows, transcribed from the article XML |
| `replay.py` | regenerates rows 1–26 of the four response columns with NumPy and compares every cell; exits non-zero on any mismatch |
| `checks.py` | checks that need no generator: Eq. 5 refit, grid search, coded levels, model fit, centre points |
| `compare.csv` | stream position, published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | the `rngdetect screen --deep` output for the transcribed table |
| `requirements.txt` | `numpy`, `scipy` |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research was funded by the Ministry of Science and Higher Education of the Republic of Kazakhstan, grant number BR21882447."
