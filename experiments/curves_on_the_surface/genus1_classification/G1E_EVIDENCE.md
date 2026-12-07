Written with Claude (an AI model) for this project (agent g1e).

# G1E evidence added after G1E.md was frozen for review (dae7f54)

G1E.md and the kit files are not changed after 2 Dec ~13:20 UTC (REFG1E reviewing). This file collects later
results, dated. Nothing here changes a statement of G1E.md; it only fills in its sec. 5.6 ("results so far").

## 2 Dec 2026, 15:42 UTC -- symbolic cross-check of Lemma D (`symbolic_check.py`, `sym_driver.sh`)

Evidence, not proof (computed modulo the prime q = 2^62 - 57, which sympy confirms prime). For each minor M_j of the
GENERIC line L_c (c a variable), at each special point and fibre centre (as rational functions of c, denominators
cleared), the generic local expansion is formed and every coefficient (a polynomial in c over F_q) outside the
reference region of G1E.md sec. 4.2/5.3 is checked to vanish; the content must be attained.

| minor | points done | coefficients outside the reference region | contents attained |
|---|---|---|---|
| M_0 | all 13 (x = 0, +-1; y = 0, +-1; x+y = 0 (2 centres), +-2; alpha = 0 (2), alpha = +-beta (2 each); infinity) | 0 everywhere | yes everywhere |
| M_1 | x = 0, +-1 (running: the rest) | 0 | yes |
| M_2 | (queued) | | |

Logs: `symbolic_check_0_part1.log`, `symbolic_check_0_part2.log`, `sym/sym_M<j>_<point>.log`. Times: 20 s to 42 min
per point (alpha = +-beta and infinity are the slowest). Run at nice 19 from 15:43 UTC.

## 2 Dec 2026, 19:45 UTC -- update

| minor | points done | coefficients outside the reference region | contents attained |
|---|---|---|---|
| M_0 | all 13 | 0 | yes |
| M_1 | 12 of 13 (all but infinity, running) | 0 | yes |
| M_2 | queued | | |

Also: REFG1E (reports/refg1e.md) reproduced route (a) end to end with its own code and its own C_j, and certified 5
lines with its own code. G1E.md edited after the review (S1, S2, N1-N4; sec. 14 lists them); kit files unchanged.

## 3 Dec 2026, 02:10 UTC -- symbolic cross-check COMPLETE

All three minors M_0, M_1, M_2 at all 13 special points (all fibre centres, infinity included): 39 point results,
**no generic coefficient outside the reference region anywhere, and every content attained** (logs:
symbolic_check_0_part1.log, symbolic_check_0_part2.log, sym/sym_M<j>_<point>.log). So, modulo the prime
q = 2^62 - 57, the conclusion of Lemma D (the generic supports lie in the reference regions of G1E.md sec. 4.2/5.3)
is confirmed directly with c as a variable, without the degree bound and without the 544 specialisations.
Evidence only (modulo q); the proof remains Lemma D + the exact specialisations, which REFG1E reproduced
independently.
