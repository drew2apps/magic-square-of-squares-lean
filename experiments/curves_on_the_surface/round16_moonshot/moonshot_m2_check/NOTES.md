# moonshot_m2_check: hostile review of Theorem M2-U

Written by an AI model, not read by a person. Sub-agent "m2check", 29 November 2026 (round 16). New folder; no
existing file of the repository was edited; nothing here changes the census. The review itself is
`REVIEW_M2U.md` (findings CK2-1 to CK2-8, verdict per item, what was not checked).

## Files and how to run them

All from the repository root, `python3 -I experiments/research-pairing/moonshot_m2_check/<script>`; each prints
`# matches` or `# DIFFERS` on its last line; outputs saved as `.txt` next to the script. `CK2_table.py` must run
first (the others read `CK2_table.jsonl`). None imports `M2c_uniform.py`. None uses Sage.

| file | what | needs | time |
|---|---|---|---|
| `CK2_table.py` → `CK2_table.jsonl`, `CK2_table.txt` | every exceptional ratio with `r ≤ 120`, both types (5,860): PARI rank bound, torsion, `ĥ` of the section, my own `B`, `U`, `K` | cypari2; 2 processes | 9 min |
| `CK2_algebra.py` → `.txt` | 26 identities of step (1): maps, factorisations, classes, `G`, `G_d = 2R`, torsion differences, discriminant, scaling | sympy | 10 s |
| `CK2_heights.py` → `.txt` | 20 ratios: `B`, `U` against the repository's routine, PARI's normalisation, the two-sided bound on multiples, `K` | cypari2; imports `exact_last_pair.py` to compare | 2 s |
| `CK2_polys.py` → `.txt` | the 7 + 17 polynomials by division polynomials, control with Fractions, roots by reduction mod `p`; reads `M2c_uniform_sections.txt` as text to compare degrees | cypari2 | 1 min |
| `CK2_h1.py` → `.txt` | part S: torsion and saturation at 2, 3, …, 19 on 30 ratios, then on all 1,835 with rank bound 1; part D: `X(aP)X(a′P) ≠ c²` in exact rationals at all 1,835 | cypari2 | 5 s |
| `CK2_search.c`, `CK2_search.py` → `.txt` | complete search of `t` to height `10⁶` at all 5,860 ratios; controls; `hyperellratpoints` on 120 curves `C` | gcc (128-bit integers), cypari2 | 1 min |
| `CK2_extra.py` → `.txt` | X1 the bound `82 log M + C`; X2 the congruence mod 3 on the twice-square type; X3 combinations of `ellrank`'s points at rank `≥ 2` | cypari2 | 35 s |

`CK2_search.py` compiles the C file into a folder made by `tempfile` (no path is written in the script).
`CK2_extra.py` X3 uses the points `ellrank` returns (seed fixed with `setrand(1)`); which points are found can
depend on the PARI version, the printed facts about each `t` are re-checked in exact integers.

## Proved (arguments written out in `REVIEW_M2U.md`; they depend on what is named)

- Step (1) of M2-U on both types, both maps, three coordinates (polynomial identities, sympy). CK2-1.
- `E_a(ℚ)` has no point of order 4 at any exceptional ratio (parity and sign of the differences `e_i − e_j`). CK2-2.
- On the square type `G ∉ 2E_a(ℚ) + E_a[2]` at every ratio, so `G` has infinite order (uses injectivity of the
  2-descent map, quoted). CK2-3.
- The direction of the inequality of step (2) (elementary, given Silverman's bounds as quoted). CK2-4.
- On the twice-square type exactly one of `b, b′` is divisible by 3 (given the reduction homomorphism on points
  of non-singular reduction of an integral model, quoted). CK2-6.

## Computed or tested (counts per distinct case)

- Torsion `(ℤ/2)²`: 5,860 of 5,860 ratios (`elltors`); gcd of point counts = 4: 1,835 of 1,835.
- `K`: square type `[35.69, 37.06]` on 849 ratios with rank bound 1, twice-square type `[17.09, 20.00]` on 986;
  1,559 of 2,930 pairs: the same numbers as `M2c_uniform_data.txt`.
- Normalisation and bounds: 20 of 20 ratios; 240 of 240 multiples inside `[−U, B]`.
- 24 of 24 polynomials non-zero, 24 of 24 degrees equal to section 11's; rational roots `{0, ±1}` (square type),
  none (twice-square type).
- `X(aP)X(a′P) = c²`: 0 of 22,705 tests at 1,835 ratios.
- Saturation at `ℓ ≤ 19`: 1,835 of 1,835 ratios, every `ℓ`.
- Search: 5,860 ratios, height `10⁶`, 1.79·10⁹ candidates: no non-degenerate `t` with `F0, F8, F4` squares at any
  ratio (rank bound 1: 1,835 ratios; rank bound `≥ 2`: 4,025 ratios).
- Congruence mod 3: 11,832 of 11,832 valuations as predicted.

## What failed or came out negative

- The positive control asked for in item 4 (a non-degenerate `t`, or at least a non-degenerate point of `C`, at
  a ratio of rank `≥ 2`) **was not found**: 0 at 4,025 ratios (three forms), 0 on 120 curves `C` to height 3000,
  0 among 133,812 combinations of points on 117 curves. Only planted and degenerate controls show that the tools
  find points. So the search does not test the rank hypothesis of the theorem.
- The test of `B`, `U` on multiples reaches only `0.39·B`; it cannot by itself exclude a factor 2 in `B`. The
  normalisation rests on the doubling argument and on the source check below.
- First runs of `CK2_polys.py` stopped on two mistakes of mine (a type comparison; the degree of the zero
  polynomial); corrected, no result changed.

## Sources opened, and not opened

- Silverman, Math. Comp. 55 (1990): the AMS page gives only the abstract. A scan (scispace copy) was read
  through the fetch tool, which reported the constants 0.973 and 1.07, integral coefficients, and that
  Silverman's `ĥ` is half of `lim 4⁻ⁿh(x(2ⁿP))`; it could not read the coefficients of `μ(E)`.
- Cremona–Prickett–Siksek (copy on S. Siksek's page), through the fetch tool: Section 10, Theorem 15 has the
  constants 2.14 and 1.946 and says their height is double Silverman's.
- Not opened: Tate 1983, Shioda, Demjanenko, Manin, Serre.

## Not done

See the last section of `REVIEW_M2U.md`. In particular: no check of the Shioda heights, of Tate's limit, of the
hand proof of `82 log M + C`, of the sample `120 < r ≤ 500`, of `ea_dm.py`, of PARI's `ellrank`, of Lean; no
saturation above 19; no ratio with `r > 120`; no function-field computation in Sage; the case `G = N·G0`.

## Coordinator's note (round 16 hand-off)

Written by an AI model, not read by a person. The line "Written by an AI model, not read by a person." was added by the
coordinator as the first line of the `.txt` script outputs of this folder that did not carry it. A re-run
reproduces such an output from its second line on: `python3 -I <script> | diff - <(tail -n +2 <output>)`.
Files read by scripts as data (`.json`, `.jsonl`, `.gz`, basis files, `sieve_out/`) are unchanged.
