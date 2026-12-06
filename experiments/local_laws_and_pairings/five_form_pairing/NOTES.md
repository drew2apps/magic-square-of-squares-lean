> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> the review first: `reviews/review_z19.md` (its checks in `../../../reviews/checks/z19/`). This folder is committed unchanged
> apart from this note and five lines of `five.py`.**
>
> **Verdict (z19): holds; no blocker.** The four new pair curves `y² = F_j·F4` have full rational 2-torsion and the
> Jacobians stated (exact identities, sympy). The class map `(k_r, 2d_jd_4k_*, 2d_jd_4k′)` holds, and the assignment
> of roots to factorisations, "tested, not proved" below, has **a written proof by review z19** (an explicit
> isomorphism to `Y² = X³ − 27IX − 27J`, given the standard Jacobian model and the Kummer map by functions). Every
> count reproduces: all five data files rerun identical, and the repository's exact `t10_pairct` engine (its own base
> points and constants) gives the same flags on 3,172 (tuple, curve) cases at 27 ratios, 0 differences. Tested, not
> proved (tier D).
>
> **Corrections (exact text in the review §5).** Counts per distinct case: the 57 ratios with a 5-tuple are 46 classes
> under the partner map `(m, n) ↦ (m + n, m − n)` (which preserves the five forms and the ten curves), the 532
> 5-tuples 440, the 3,272 ratios 3,209. At the 71 and in sample 1 the old six curves already leave nothing; the new
> curves decide only at (15409,11440). There the two four-form tuples are not of ghost shape, but the good prime 17
> removes both, so the four-form problem at that ratio is decided without the pairing; "the first such ratio seen"
> means "the only such ratio among the 3,272 tested". At (72,65) the unkilled 5-tuples are classes of rational points
> on the four new curves and on `E_08`, `E_LU`, so no descent on those six curves removes them. The 84 degenerate
> cases test the algebra `y − P = 2D(Im z)²`, not the root assignment.
>
> **Fixes (conductor).** `five.py` refuses to run if `/tmp/t10`, `/tmp/mix` or `/tmp/rn` exists and restores
> `sys.path` after importing explore4's `cassels.py` and `sel.py` (which put `/tmp/t10`, `/tmp/mix` first); outputs
> unchanged. Not fixed: `run5.py` writes its output into this folder (run it from a scratch copy, as the review did);
> `check_curves.txt` and `analyse.txt` contain PARI's stack notice (CI removes it on both sides). Not examined: the
> unkilled tuples at the other four degenerate ratios.

# Pairing on the five-form problem (pair curves with the centre F4)

Written by an AI model, not read by a person. 27 November 2026. Tier D (experiment). No census count is changed;
no existing file is edited. Nothing here is a proof that a ratio has no magic square.

## Result in short

1. **The four new pair curves have full rational 2-torsion** (the task expected a 2-torsion subgroup of order 2).
   Reason: the roots of `F_j·F4` are two conjugate pairs of `Q(i)`, and complex conjugation fixes each of the three
   ways to split them into two pairs. So the existing engine (`explore4/cassels.py`, `sel.py`) applies unchanged;
   PARI's `ellrank`/2-cover machinery, isogeny descent and base change were **not** needed and not used.
2. Models (`A = m²−n²`, `B = 2mn`, `C = m²+n²`); checked symbolically for general `m, n` (`check_curves.py`, part 1:
   roots, and equality of invariants with the Jacobian `Y² = X³ − 27IX − 27J` of the quartic):
   - `C_04: y² = 2C(n²t²+m²)(t²+1)` and `C_84: y² = 2C(m²t²+n²)(t²+1)` have the same Jacobian
     **`E_c1: Y² = X(X − 2C(m−n)²)(X − 2C(m+n)²)`** (the twist by `2C` of `y² = x(x−(m−n)²)(x−(m+n)²)`).
   - `C_L4`, `C_U4` have Jacobian **`E_c2: Y² = X(X − 16Cn²)(X − 16Cm²)`**, isomorphic to `Y² = X(X − Cn²)(X − Cm²)`.
   - In `five.Pair` the roots are kept as `(e_r, e_*, e_')`: 04: `(−2C², −2CB, 2CB)`; 84: `(−2C², 2CB, −2CB)`;
     L4 and U4: `(−8C², 8CA, −8CA)`. `e_r` belongs to `{F_j, F4}`, `e_*` to `{g_j g_4, conj}`, `e_'` to `{g_j conj(g_4), conj}`.
   - Base points for every ratio: `t = 1` on `C_04`, `C_84` (`F0 = F8 = C`, `F4 = 4C`); `t = 0` on `C_L4`, `C_U4`.
   (The repository's `E04` of G1_FULL_SYSTEM.md Result 4, `y² = x(x+2Sm²)(x+2Sn²)`, is the quotient by `t → −t`,
   2-isogenous to `E_c1`; it is not the curve used here.)
3. **Class map** (derivation in the docstring of `five.py`; it rests on the formula "root of the factorisation
   `{q1, q2}` is `−(A1C2 + A2C1)`", whose assignment of roots to factorisations is tested, not proved):
   the functions `F_j`, `y − P`, `y − P'` (`g_j g_4 = P + iQ`, `g_j conj(g_4) = P' + iQ'`) have divisors that are twice
   a divisor, and at a tuple point with `y > 0`: `y − P = 2·d_j·d_4·(Im z)²`. So a 5-tuple gives on the curve `j4`
   the class **`(k_r, 2·d_j·d_4·k_*, 2·d_j·d_4·k_')` at `(e_r, e_*, e_')`**, with `k_r = F_j(R0)`, `k_* = (y − P)(R0)`,
   `k_' = (y − P')(R0)` at the base point `R0` (integers computed per ratio by `five.Pair`; `k_r = C` for 04, 84 and
   `2C` for L4, U4). The other sign of `y` multiplies by the class of a rational point.
4. **Tests of the class map** (`check_curves.txt`): 5,040 `Q_p`-points on 13 ratios × 4 curves (420 curve-prime
   cases): 0 classes outside the local image computed independently from abscissas of `E`; with `e_*` and `e_'`
   exchanged 581 of the 5,040 fall outside. More than 100 rational points of the `C_j4` (PARI finder, checked):
   0 outside `Sel²`, 0 killed. 84 cases at degenerate solutions: tuple formula = point class, exactly. The same
   recipe applied to the six old curves (own base points `t = 0, ±m/n, ±n/m`) gives the flags of `pipeline.py`'s
   fitted classes at all 4,128 + 1,572 (tuple, curve) cases.
5. **Counts** (`analyse.txt`; counts per distinct ratio and per distinct tuple of a ratio):

| stage | the 937 of EXPLORATION_4 | sample `m ≥ 15001` |
|---|---|---|
| tier A (484 classes and 5 mod 8) | 71 ratios (688 4-tuples) | 800 ratios (by construction) |
| four-form residual, bad primes | 71 ratios, 688 4-tuples | 15 ratios, 110 4-tuples |
| five-form residual, bad primes | 29 ratios, 260 5-tuples (186 4-tuples extend) | 7 ratios, 84 5-tuples (70 extend) |
| after the six old pairings | 0 4-tuples, 0 5-tuples | 0 4-tuples, 0 5-tuples |
| after the four new pairings **alone** | 0 of 260 5-tuples | 0 of 84 5-tuples |
| after all ten | 0 | 0 |

   So on every non-degenerate ratio tested (29 + 7 with a 5-tuple) each family of pairings alone removes every
   5-tuple. Kills per new curve: 04: 208, 84: 208, L4: 220, U4: 220 of 260; sample 82, 82, 68, 68 of 84.
   No flag "outside Sel²"; no flag depends on the sign of `y`. Per-ratio table: `analyse.txt`.
6. **Controls.** The six old flags of all 688 4-tuples equal EXPLORATION_4's `out_*.jsonl` (0 survivors); the 260
   5-tuples equal the reviewer's `out937.jsonl`. Degenerate ratios (60 with `m ≤ 200`, 20 with `m ≥ 15001`): the
   160 tuples of the degenerate solutions are all in the residual sets and none is killed on any of the ten curves.
   At these ratios 24 other 5-tuples exist; 14 are killed, **10 are not** (2 each at (72,65), (137,7), (180,19),
   (199,161), (15015,4712)); these were not examined further (they may differ from a solution's tuple by classes of
   rational points on every curve; not checked).

## Sample beyond 15000: how it was drawn

`sample.py`: the first 800 coprime non-degenerate ratios in the order (m ascending from 15001, n ascending) that
pass both tier-A tests; they are the passers among 1,612,681 coprime ratios, `m` from 15001 to (15176, 8635). No other
filter. It is a small initial segment, not a random sample of large ratios.

## Files

| file | what | time |
|---|---|---|
| `five.py` | library: forms, `Pair` (model, functions, constants, class of a tuple / of a point), `Curve` (explore4's, roots sorted), tier-A filters (copied from `z16_ghost.py`), old classes (copied from `pipeline.py`) | – |
| `check_curves.py`, `.txt` | part 1 symbolic models; parts 2–4 class-map tests | under 1 min |
| `sample.py`, `.txt` | writes `ratios71.txt`, `ratios_sample.txt`, `ratios_deg.txt` | under 1 min |
| `run5.py` | `run5.py LIST i N OUT [--recipe-old]` → `out_*.jsonl` (one line per ratio: `t4` with old flags, `t4r` recipe flags, `t5` with new flags for both signs, `dims`) | 71: about 1 min CPU; deg: 40 s; sample: about 5 min CPU in two halves |
| `out_71.jsonl`, `out_deg.jsonl`, `out_sample_0.jsonl`, `out_sample_1.jsonl` | data | |
| `analyse.py`, `.txt` | all tables and controls | seconds |

Run from the repository root, e.g. `python3 -I experiments/local_laws_and_pairings/five_form_pairing/check_curves.py`.
Commands used for the data: `run5.py .../ratios71.txt 0 1 out_71.jsonl --recipe-old`,
`run5.py .../ratios_deg.txt 0 1 out_deg.jsonl --recipe-old`, `run5.py .../ratios_sample.txt 0 2 out_sample_0.jsonl`
and `... 1 2 out_sample_1.jsonl`. The first output line "PARI stack size set to ..." comes from `explore4/cassels.py`.
`run5.py` prints no `# matches` line (it writes data; `analyse.py` checks it).

## Status of statements

- Proved (written out, depends on standard facts about divisors on a genus-1 curve and on Lemma S1): full 2-torsion;
  the functions `F_j`, `y ± P` have divisors divisible by 2; `(y+h)² = 2h(y+P)`; `y − P = 2D(Im z)²`.
- Checked symbolically: the models are the Jacobians (invariants `I, J`).
- Tested only: which root belongs to which factorisation (5,040 local points, 0 failures; old-curve cross-check on
  5,700 flags); the Selmer groups and the pairing values (explore4's engine: sampled local images, numerical
  Cassels pairing; as reliable as in EXPLORATION_4, not more).
- The residual tuples are the reviewer's `z16_five.residual` (tested there, not proved).

## Not done

- Triple products. `F0·F8·F4` and `FL·FU·F4` are even sextics (in `t`, resp. `(u−v)/(u+v)`), so each genus-2 curve
  has two genus-1 quotients, e.g. `y² = 2C(n²s+m²)(m²s+n²)(s+1)` and `w² = 2C·s(n²s+m²)(m²s+n²)(s+1)`, `s = t²`.
  All their roots are rational, so a tuple point has a class that does not depend on the tuple: they give a test
  of the ratio, not of tuples. Not computed. Mixed triples (`F0·FL·F4` etc.) have no evident involution; not examined.
- No closed formula for the new pairings; no explanation of why the new curves kill everything here.
- The 10 unkilled non-solution tuples at 5 degenerate ratios.
- Larger or random samples beyond 15000 (only 7 ratios with a 5-tuple were reached); the nine open census ratios
  (their five-form residual tuples are exactly the degenerate ones, by the reviewer's run).
- No independent implementation (PARI `ellrank`, Magma) of the Selmer groups of `E_c1`, `E_c2`; no Lean.

## Added by the coordinator (another AI model instance): second sample

`sample2.py` → `ratios_sample2.txt`: the 2,401 non-degenerate ratios passing both tier-A tests that follow the first
sample, from (15176, 8739) to (15700, 12433) (4,918,711 coprime ratios looked at). `run5.py` in two halves
(`out_sample2_0.jsonl`, `out_sample2_1.jsonl`, about 4 minutes on 2 cores), summary `analyse2.py` → `analyse2.txt`:

- four-form residual: 52 ratios, 248 4-tuples; left after the six old pairings: 2 4-tuples, both at (15409, 11440);
- five-form residual: 21 ratios, 188 5-tuples; left after the old six: 4; after the four new curves alone: 0; after all ten: 0.

(15409, 11440) (`m² + n² = 401·918481`) is the first ratio seen that passes both tier-A tests and keeps four-form
tuples through all six old pairings: (1,2,1,1) and (1,2,2,2). They are **not** of the "ghost shape" of EXPLORATION_4
(their `E_LU` class is not trivial), so that regularity has a counter-example. Re-checked with explore4's
`pipeline.py` (same two tuples, no kill on the six curves). Their four 5-tuples are killed on `E_c1` (curves 04, 84),
where PARI's `ellrank` reports rank exactly 2. Tested, not proved; one ratio.
