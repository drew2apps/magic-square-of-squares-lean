Written by an AI model, not read by a person.

# NOTES: round17_rank_one_routes (sub-agent g2b, round 17, 30 November 2026)

Task: more rank-one routes of the M2-U kind (two independent maps from a quotient of the fibre curve to one
elliptic curve of generic rank 1, with an explicit relation between the two abscissas), the multiplicity table of
the fibre curve's Jacobian, the coverage on the exceptional pairs, a demonstration. Main text:
`RANK_ONE_ROUTES.md` (statements G2B-0 to G2B-5; the kill-test verdict is its first paragraph). Nothing here
changes the census; no existing file was edited; nothing was sent anywhere.

## Files (all scripts run from the repository root as `python3 -I experiments/research-pairing/round17_rank_one_routes/<name>.py`)

| file | what | run time | output |
|---|---|---|---|
| `G2B_lib.py` | the five forms, the curves in `x = t²`, `ellfromeqn` wrapper, pairs and ratios | (module) | – |
| `G2B_decomp.py` | G2B-0: Frobenius polynomials of the 31 quotients `Y_I` at 8 ratios, multiplicities of the 16 elliptic classes over `ℚ`, twists by −1, ±2, and the test of the non-elliptic parts over `ℚ(i)`, `ℚ(√2)`, `ℚ(√−2)` | 1.5 min CPU (4 min on the shared machine) | `G2B_decomp.txt` |
| `G2B_routes.py` | the routes V, W, B+, B−, D as data (model, section, relation, `K`); `analyse()`; smoke test at 6 pairs | 5 s | `G2B_routes.txt` |
| `G2B_sections.py` | part A: 14 identities (sympy); part B: the 4 + 13 + 13 + 13 polynomial conditions over `ℚ(T)` and their rational roots | 45 s | `G2B_sections.txt` |
| `G2B_generic.py` | generic rank 1 of V, W, B+, B−, D and generic rank 3 of `E_mix` (Gusić–Tadić at one specialisation; explicit points of `E_mix`); independence of the sections at the three pairs left | 10 s | `G2B_generic.txt` |
| `G2B_checks.py` | C1 height bounds on multiples (96 per route), C2 the relations numerically (12 per route), C3 trend of `K` to `r = 30001`, C4 classes | 1 s | `G2B_checks.txt` |
| `G2B_ranks.py RMIN RMAX [--list=…] [--only=…] [--tag=…]` | PARI's proved upper bound for the rank and the root number of all 16 classes at given pairs (data writer; no lower bounds) | minutes per pair for the big curves | `G2B_ranks_data/ranks_list.jsonl` (the 11 pairs and (56,5)), `ranks_list4.jsonl` (the 4 pairs, without `D1a–c`), `ranks_pc_0.jsonl`, `ranks_pc_1.jsonl` (`E_08`, `E_LU` at all 2,930 pairs with `r ≤ 120`: `2 120 PART 2 --only=E08,ELU --tag=pc_PART`, 7 minutes) |
| `G2B_K.py RMIN RMAX PART NPARTS [--list=…] [--step=…] [--tag=…]` | the five routes at every pair: PARI's proved upper bound for the rank (no lower bound), root number, and where the bound is 1: torsion, height, 2-part, divisibility by primes ≤ 19, 2-isogeny values, `K` (data writer) | about 0.5–1 s per pair | `G2B_ranks_data/K_left.jsonl` (the 25 + 12 pairs), `K_sample12.jsonl` (every 12th pair, 245 pairs), `K_2_120_0.jsonl`, `K_2_120_1.jsonl` (the full scan `r ≤ 120`; see below) |
| `REVIEW_G2B_by_g2bcheck.md` | the hostile review, copied unchanged | – | – |
| `G2B_coverage.py` | bookkeeping only (no PARI): which routes apply where; the pairs left; frequencies | 1 s | `G2B_coverage.txt` |
| `G2B_listcheck.py` | the finite lists evaluated at every curve of rank bound 1 in the data files (reads `G2B_ranks_data/K_*.jsonl`): 0 of 36,854 tests hold | 3 s | `G2B_listcheck.txt` |
| `G2B_demo.py` | route V in exact arithmetic with `ea_dm.py`'s routines at 10 pairs | 40 s | `G2B_demo.txt` |
| `G2B_demo2.py` | routes B+, B−, D, W with PARI at 14 (pair, route) cases, the list evaluated at the ratio | 7 s | `G2B_demo2.txt` |

Every script prints the authorship line first and ends with `# matches` or `# DIFFERS`. The files of
`G2B_ranks_data/` are JSON lines (data; they cannot carry the authorship line: they were written by the AI-written
data writers of this folder, read by no person). A data writer called without `--list` scans every pair of its
range into the file of its tag. No output and no data file contains a lower bound of PARI's `ellrank` (review,
item 1); nothing printed depends on PARI's random state. The two data writers print only `# matches`; rerunning them
with the same arguments skips the pairs already in their files (delete the file to recompute). `G2B_coverage.py`
must be rerun after the data writers.

## What is proved (arguments written out in `RANK_ONE_ROUTES.md`; read by nobody)

- G2B-1 (route V): given (H1) and (H2), every solution at a square-type ratio is degenerate. Depends on
  Silverman's height bounds as the repository uses them and on the injectivity of the 2-descent map. No list.
- G2B-2 (W), G2B-3 (E⁺, E⁻), G2B-4 (D): the same form, with finite lists of 1, 13, 13 pairs handled by exact
  computations over `ℚ(T)` (no rational root outside the bad fibres).
- That the section of V (resp. W) has infinite order and is not divisible by 2 modulo torsion at every ratio of
  its type; the torsion of W is `ℤ/4 × ℤ/2` at every twice-square ratio (the reviewer's argument, given Mazur).
- The readings 2 and 4 of the table (quadratic fields give nothing new; the parity obstruction).

## What is computed or tested (counts per distinct case)

- Multiplicities: 16 classes, 29 of 49 dimensions, at 8 ratios, 13–14 primes each; classes confirmed by
  `ellisomat`.
- Lists ratio by ratio (exact rationals): 0 of 36,854 (curve, equation) tests hold, on 1,025 + 750 + 755 + 701 + 1,019 curves.
- Identities: 14 of 14 (sympy). Polynomial conditions: 43 polynomials, all non-zero; rational roots only
  `T = 0, ±1` (bad fibres) for two of them.
- Generic ranks: 1 for V, W, B+, B−, D; 3 for `E_mix` (given the Gusić–Tadić criterion as quoted in round 16 and
  PARI's `ellrank` upper bounds).
- `K` and the hypotheses "as far as tested" (rank bound 1, torsion, no divisibility by primes ≤ 19, 2-isogeny
  values) at all 2,930 pairs with `r ≤ 120` and 11 more: `G2B_coverage.txt` parts D, E, F. Rank bound 1 at
  1,019 (V), 1,025 (W), 750 (B+), 755 (B−), 701 (D) curves; on all of them the other hypotheses hold and `K` is
  below the threshold. Some rank-one route (E_a or new) at 2,645 of 2,930 pairs; with the 17 rank-0 routes of
  round 16, 2 pairs are left ((61,54), (90,17)), and 1 of the twelve residual pairs with `r ≤ 500` ((349,116)).
- Pair curves (G2B-6): `E_08` or `E_LU` of rank bound 0 with torsion of order 8 at 1,286 of 2,930 pairs; a
  route without class step (rank-one or pair curve) at 2,761 of 2,930.
- Exact certificates of (H1), (H2) for V: 9 pairs ((56,5), (25,24), (73,40), (104,33), (104,61), (113,48),
  (119,8), (120,71), (329,16)); at (321,64) the repository's descent refuses and PARI's bound is used instead.

## What failed or was cut

- The repository's exact 2-descent (`rank_second.py`) refuses at (321,64) ("no local point found" at 2), for all
  six orderings of the roots. Not investigated further.
- A first plan to scan the ranks of all 16 classes at all 2,930 pairs was cut (the curves `E_mix`, `D1c` take
  minutes per pair): all 16 classes only at the 16 pairs of `ranks_list*.jsonl`.
- The full scan of the five routes over `r ≤ 120` (`K_2_120_*.jsonl`, 2,930 pairs, two processes, about 35
  minutes of wall time on the shared machine) is complete; the sample of every 12th pair (245 pairs) was run
  first and is kept (`K_sample12.jsonl`, a subset).
- No exact (non-PARI) rank or saturation certificate for W, B+, B−, D.

## Review and corrections (30 November 2026, after the hostile review `REVIEW_G2B_by_g2bcheck.md`)

Verdict of the review: not broken; 9 corrections; no error affecting a theorem. All nine were applied; no new
claim was added.

| item | what | status |
|---|---|---|
| 1 | PARI's `ellrank` lower bounds depend on its random state; "Deterministic" was false; `K_left.jsonl` and `K_2_120_*.jsonl` disagreed in `lo` at 12 rows; section 5 quoted `[lo, hi]` | **applied**: `lo` is no longer computed into any output or data file (removed from the six `K_*`/`ranks_*` data files in place; the writers store `hi`, `w`, torsion, heights, `K` only, and call `setrand(1)` before `ellrank`); `G2B_routes.py`, `G2B_decomp.py`, `G2B_generic.py`, `G2B_demo.py`, `G2B_demo2.py`, `G2B_coverage.py` print upper bounds only; docstrings corrected; the text quotes upper bounds and root numbers only. Re-run: `G2B_routes`, `G2B_generic`, `G2B_demo2`, `G2B_demo`, `G2B_decomp`, `G2B_coverage` (outputs regenerated); `G2B_checks`, `G2B_sections`, `G2B_listcheck` re-run, outputs unchanged. The data writers were re-run on the 18 pairs with `r ≤ 9`: equal to the stored rows (18 of 18 each). The full scans were not repeated |
| 2 | `E_mix`: the model used for the upper bound was linked to `Jac(F0L)` only by "same isogeny class at three ratios" | **applied**: isomorphism over `ℚ(T)` (`c4`, `c6` test) added to `G2B_generic.py` and to G2B-5 and its dependencies, credited |
| 3 | G2B-4, step 3: `a = 0`, `a′ = 0` not treated | **applied**: one line (`t² = −1`), credited |
| 4 | G2B-0: "13 primes" does not by itself bound a multiplicity | **applied**: the method (a), (b), (c) stated in G2B-0 and in `G2B_decomp.py`'s docstring, with what is not proved; an assert added (bounds per quotient add up to at most the genus); status "exact multiplicities computed at 8 ratios" |
| 5 | "closed", "left" in section 5 | **applied**: "has a candidate rank-one route", "no candidate route"; also in `G2B_coverage.py`'s printed text and in the first paragraph |
| 6 | "proved from the table" | **applied**: "proved given the table, which is computed at 8 ratios, at the ratio in question" |
| 7 | G2B-2 "no rational root at all" depends on the normalisation | **applied**: "no rational root off `T = 0, ±1`", with both normalisations and the remark that the four polynomials cover the 8 combinations |
| 8 | W: torsion `ℤ/4 × ℤ/2` is provable at every ratio; V: add "points of odd order lie in `2V(ℚ)`" | **applied**: the reviewer's proof written into G2B-2 (short), credited; the sentence added for V |
| 9 | Silverman 1990 was opened by nobody | **applied**: said so where `B, U` are introduced |

What the review did **not** check (its own list): the exact certificates of `G2B_demo.py` (the repository
routines `rank_second.py`, `lam_exact`, saturation), so "closed with an exact certificate" at 8 pairs is unreviewed;
`G2B_listcheck.py`'s tests; the `E_a` counts (1,559; 2,645; 2,761), the pair-curve counts of G2B-6 (1,286) and
`ranks_pc_*.jsonl`; 6 of the 16 classes of G2B-0 (`D2T`, `D1a–c`, `E^±` of the other type) and the twist
statement; `UNIFORM_RANK.md` Lemmas B, D (used for (H1′)); the fitted asymptotics of `K`; Silverman 1990, Serre,
Demjanenko, Manin (not opened); Gusić–Tadić beyond the first part of the ar5iv page; the Demjanenko–Manin
statement for `E_mix`. The reviewer's scripts are not in this folder (they are in its own folder, read-only).

## Not done

See `RANK_ONE_ROUTES.md` section 7. In particular: a proof of (H2) for all `M`; the explicit Demjanenko–Manin on
`E_mix` (four maps, rank 3); the abelian surfaces; the chain's two-map classes; a hostile review; anything in Lean.

## Sources

Quoted, not opened: Demjanenko 1966, Manin 1969, Serre's *Lectures on the Mordell–Weil theorem* §5.2; Silverman
1990 (through the repository); Gusić–Tadić arXiv:1409.7189 (through round 16's reading); the 2-parity theorem
(through round 16). Read (abstract only): E. Viada, arXiv:1609.04615. Seen by title in search results:
Kulesz–Matera–Schost (uniform bounds, genus 2), Girard–Kulesz (genus 3), Checcoli–Veneziano–Viada
(arXiv:1602.04097, 2006.02538). Searches: three web searches (listed in `RANK_ONE_ROUTES.md` section 9); Zenodo,
GitHub, MathPages, multimagie.com were not searched.
