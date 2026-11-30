Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z48 (`reviews/review_z48.md`: LG-1–LG-6 hold, LG-H conditionally; the sieve to `3·10⁸` holds conditional on LL-2, LL-5, LL-7; LP's ranks hold); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not read by a person.

# NOTES: last_pair_ranks (agent `lastp`, 28 November 2026 UTC)

Experiment, not counted. No existing repository file was edited (`git status` shows only this folder as new, beside
the three round-12 folders already there). No hints file of `scripts/g1_full/` is written (the modules are imported
without `--write`; the conic points they need are found by PARI at run time and checked by the modules).
No novelty is claimed; no prior-art search was run. Software: Python 3, cypari2 (PARI 2.17.4), sympy (inside
`rank_indep.py`). Two cores shared.

## Files

| file | what | run (from the repository root) | time here |
|---|---|---|---|
| `LP.md` | the write-up: curves, ranks (LP-R), the negative result LP-N, implications for Theorem A, the decomposition LP-J and the table of quotients | | |
| `lp_ranks.py`, `lp_ranks.txt` | the twelve curves `E(13|14|23, ±d)` at both ratios (models, conductors, torsion, root numbers, isogeny classes); for `E1, E2, E1′, E2′`: PARI's upper bound, the exact descent with Cassels–Tate (`rank_second.analyse_general`), the natural points built exactly over `Q(i)`, the identifications between the ratios | `python3 -I experiments/research-pairing/last_pair_ranks/lp_ranks.py` | 19 s |
| `lp_quotients.py`, `lp_quotients.txt` | the five elliptic factors of `Jac(X)` at both ratios, rank bounds (PARI), the three identities for the genus-3 curve at 9 points, comparison of the isogeny classes of the two ratios | `python3 -I experiments/research-pairing/last_pair_ranks/lp_quotients.py` | 10 s |
| `lp_eb_analytic.py`, `lp_eb_analytic.txt` | analytic rank of `Eb` (conductor 3.5·10¹³), PARI `ellanalyticrank`, floating point | `python3 -I experiments/research-pairing/last_pair_ranks/lp_eb_analytic.py` | under 30 s |
| `session_search_log.txt` | logs of two explorations that are not reproduced by a script: `ellrank` at efforts 0–6 on `E2, E1′, E2′` (one point class each), and at efforts 5, 8 on the classes of `E(14, d)`, `E(23, −d)` (no point) | | 1 min and 6 min |

Each script ends with `# matches` when its internal checks hold (not a comparison with the committed file; run
`... | diff - file.txt` for that: done once for `lp_ranks.py` and `lp_quotients.py`, identical). `lp_eb_analytic.py`
was run once.

## What is proved

- LP-N (`LP.md` §1): `rank E1(Q(i)) ≥ 2` and `rank E1′(Q(i)) ≥ 2`. Depends on: the exact checks in `lp_ranks.py`
  (the four points lie on the curves; `y ≠ 0`), PARI's `ellcard` at the good primes `5 ≤ p ≤ 59` (torsion bound
  `Z/2`), and the standard decomposition of `E(K) ⊗ Q` for a quadratic field. Written by an AI model, read by nobody.

## What is computed (with counts)

- 4 curves, upper bound of the rank by two methods (PARI `ellrank`; the repository's exact descent with the
  Cassels–Tate pairing): 4 of 4 agree (1, 2, 2, 2).
- 4 curves, a point of infinite order each (built exactly; 5 natural points, of which the two on `E2` are dependent
  according to PARI's height pairing, floating point).
- 12 curves `E(key, ±d)` described; 4 of the 6 curves of (991,263) are curves of (627,364), 2 are not (exact
  comparison of minimal models).
- 5 classical factors at each ratio: the same 5 isogeny classes (exact comparison); a point of infinite order found
  by PARI on 4 of 5; the fifth has analytic rank 1 (PARI, floating point).
- 2 curves (`E(14, d)`, `E(23, −d)`): bounds 0 and 2, no point at efforts 5 and 8 on 8 curves (exploration).

## What is argued but not checked by a program

- LP-J: the decomposition of the Jacobians of the genus-9 and genus-33 curves over `Q` (restriction of scalars for
  conjugate pairs of characters; splitting of the genus-3 Jacobian). The genus counts were done by hand
  (Riemann–Hurwitz), not by a script.
- The identification of `E1′`, `E2′` with the corner quartics of `KCTP_627.md` (a root-matching argument in the
  session; only "not among the six rational curves of (627,364)" is checked by the script).
- "rank = 2 unless `Sha[2^∞]` is infinite": the 2-parity theorem, quoted from memory; no paper opened.
- The assessment of what could replace [CVV] (`LP.md` §2): from memory, no paper opened, nothing computed.

## What failed or was cut

- A second independent point on `E2`, `E1′`, `E2′`: not found (efforts 0–6). So the three ranks are bounded,
  not decided unconditionally.
- Fisher's `Θ₄` (method 2 of the task): not run on any curve. Reason for the four main curves: the bound after the
  pairing equals the parity prediction. For `E(14, d)`, `E(23, −d)` it is the natural next step and was cut for
  time; the exact descent of `rank_second.py` was not run on these two either.
- PARI `ellanalyticrank` / `lfun` on the four main curves and on `E(14, ·)`, `E(23, ·)`: not attempted
  (conductors 10²⁸ to 10⁴²). `ellheegner`, `ellratpoints`: not run.
- The Mordell–Weil sieve / elliptic Chabauty over `Q(i)` of task (b): not run, because its rank condition fails
  (LP-N); the reason is written in `LP.md` §2.
- Genus-2 quotients: none occur in the decomposition as argued; the genus-2 quotients of the larger five-form
  curve (`scripts/g1_full/genus2/`) were not revisited. The ranks of the factors of the genus-17 four-form curve
  other than those of `X` (the four `E0L`-type curves and four genus-2 Jacobians) were not recomputed; the
  repository's records for them were not re-read in this session.
- `LAST_PAIR.md` was read in full; `HEIGHT_CONSTANTS.md`, `explore3/cassels.py` and `sel.py` were not opened (the
  engine used is `rank_second.py`/`rank_indep.py`); `G1_FULL_SYSTEM.md`, `SECOND_DESCENT_CHAIN.md`,
  `UNIFORM_RANK.md` were searched, not read in full.
- Time: about 95 minutes.

## Follow-up (same day): `E(14, d)`, `E(23, −d)`; `LP.md` §5

| file | what | run (from the repository root) | time here |
|---|---|---|---|
| `lp_theta4.py`, `lp_theta4.txt`, `lp_theta4_detail.txt` | exact complete 2-descent and Cassels–Tate pairing on the full-2-torsion curve of each class; the set-up of Fisher's `Θ₄(d, y)` up to a certified level-3 curve; two controls through the same function | `python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4.py [--write]` (`--find` also runs the conic finder over `Q(√521266)`: killed for memory at 6 GB here; `--nocontrols`) | 70 s |
| `theta4_E1_hints.json` | conic points of the two controls, found by PARI at run time, re-checked exactly by `rank_fisher5.analyse`; cache of `lp_theta4.py` (the imported module's folder is redirected here, so the repository's hints file is not touched) | | |
| `lp_cover_search.py`, `lp_cover_search.txt` | `ell2cover` + `hyperellratpoints` (height 200000) and `ellrank` on the 8 curves of the two classes | `python3 -I experiments/research-pairing/last_pair_ranks/lp_cover_search.py` | 80 s |

`# matches` of `lp_theta4.py` means: controls as expected and both curves end as recorded (`Θ₄` not computed). It does
not mean that a rank was decided. `lp_theta4.py` was run once in its final form (plus partial runs); `lp_cover_search.py`
once.

- **Outcome: both curves undecided (rank 0 or 2).** Nothing proved. Computed (exact): `dim Sel²(F) = 6`, pairing of
  rank 2, bound 2 on both; agreement with PARI on 2 of 2. Computed (exact, conditional as `theta4_440_279/`): the
  reduction of the question to one value `Θ₄(d, y)` per curve, and a certified `C₃` for it.
- **Failed:** the conic points over `Q(√521266)` (default finder: no generator; forced generators: out of memory,
  twice). So no `Θ₄` value on the two curves.
- **Controls:** 2 of 2 as expected (one killed, one not killed). Not tested: a curve with `S′₂ ≠ S′₁` and known rank.
- **Not done:** `L(E, 1)` (conductor 10²⁸); a search on the level-2 lifts `D_λ` or on 4-coverings; `ellrank` above
  effort 8; the other orientation of `Θ₄`; the norm-equation finder; the check whether the torsion equations of
  `SECOND_DESCENT.md` degenerate for `Q14`, `Q23` (`LP.md` §5, last paragraph); the identification of `Q14` with one
  of Lean's eight products. The table row "Selmer orders for the kernels `r₁`, `r₂`" comes from an exploration that is
  not in a script.
- §3 of `LP.md` said "the exact descent of `rank_second.py` on them [was not run]": it is run now (§5).
- Time for the follow-up: about 50 minutes.

## Third round (same day): the conic over `Q(√521266)`, `Θ₄`, the torsion route; `LP.md` §6

| file | what | run (from the repository root) | time here |
|---|---|---|---|
| `lp_theta4.py` (changed), `lp_theta4.txt`, `lp_theta4_detail.txt` | as before, plus a norm-equation finder for the conic points (`find_hint_norm`, with `short_vectors_hp`, `descend_wide`: copies of functions of `scripts/g1_full/rank_fisher_theta4_norm.py` with the changes named in their docstrings; the repository file is imported, not edited). Without `--find` only the cached points of `theta4_E1_hints.json` are used | `python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4.py [--write] [--find] [--nocontrols]` | 75 s without `--find` |
| `theta4_E1_hints.json` (changed) | now also the conic points of `E(23,−d)` (lift `λ = −3`, `ξ = 789`), found by the norm finder in the session (34 s) and re-checked exactly at each run | | |
| `lp_torsion_route.py`, `lp_torsion_route.txt` | the class identities for `Q14`, `Q23`; the degenerate point's trace and anti-trace; the torsion equations and their rational `t` (exact; PARI only for roots, substituted back) | `python3 -I experiments/research-pairing/last_pair_ranks/lp_torsion_route.py` | 2 s |

- **Outcome.** `E(23, −d)`: `Θ₄(d, y) = 0`, computed with controls (2 of 2 as expected) and with K2, K3, K5; the same
  value on a second lift in a session run that is not in a script. No information: rank 0 or 2.
  `E(14, d)`: `Θ₄` not computed (conic points not found in the time box; five attempts recorded in `LP.md` §6).
  Rank 0 or 2. Nothing proved; no rank decided; no point of infinite order found.
- **Resolved:** the caveat of §5. The torsion route does not degenerate on `Q14`, `Q23`, and rank 0 on either curve
  would give `t = ±1` (the conditional statement at the end of `LP.md` §6). Computed exactly; the reduction itself is
  an argument in prose.
- `# matches` of `lp_theta4.py` now means: controls as expected, `E(23, −d)` gives the value 0, `E(14, d)` is not
  computed (`EXPECT_14`). The detail file holds every local term.
- **Tested with counts:** norm finder: 2 conics of 1 curve solved (U, V of `E(23, −d)`); 0 of 1 curve for
  `E(14, d)` (U conic: `rnfisnorm` over 150 s, 240 s, 420 s). `Θ₄` values: 1 target curve (2 lifts), 2 controls.
- **Not done:** `bnfcertify`; restriction of scalars with `qfsolve` (does not apply directly, `LP.md` §6); the other
  2-isogenies and the other orientation; point searches on `C₃`, `C₄`; a second descent on 2-coverings by PARI (not
  available); `Θ₆` or deeper; a control through the norm finder with a known non-zero value; a control with
  `S′₂ ≠ S′₁`.
- **Process notes.** One attempt ran under `ulimit -v` and failed for that reason only (PARI stack reservation).
  Later attempts ran under a watchdog on resident memory (4 GB) and time (about 20 minutes). The explorations'
  logs are outside the repository copy and are not delivered.
- Time for the third round: about 2 hours.

## Fourth round (same day): `Θ₄` on both curves; `LP.md` §7

| file | what | run (from the repository root) | time here |
|---|---|---|---|
| `lp_theta4.py` (changed), `lp_theta4.txt`, `lp_theta4_detail.txt` | both targets, two level-2 lifts each, and the two controls of §5; the finder now has `emb_rows_hp` (embeddings to 2000 digits), a shortcut when the reduced coefficient is a square, and timing lines | `python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4.py [--write] [--nocontrols]` | 70 s with the cached points |
| `lp_conic_e14.py`, `lp_conic_e14.txt`, `lp_conic_e14_points.json` | the conic points of `E(14, d)` written as found, then `Θ₄` (its output carries times and is not identical between runs) | `python3 -I experiments/research-pairing/last_pair_ranks/lp_conic_e14.py` | 41 s |
| `lp_theta4_control.py`, `lp_theta4_control.txt` | seven zero-controls in the shape of the targets, and (440,279) through the norm finder | `python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4_control.py` | about 2 minutes |
| `lp_control_analytic.py`, `lp_control_analytic.txt` | analytic rank 2 of six of those controls (PARI, floating point) | `python3 -I experiments/research-pairing/last_pair_ranks/lp_control_analytic.py` | about 4 minutes |
| `lp_theta4_shape_batch.py`, `lp_theta4_shape_batch.txt` | `Θ₄` on seven larger curves of the same shape and unknown rank | `python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4_shape_batch.py` | about 2 minutes with the cached points |
| `lp_kernel_cover_search.py`, `lp_kernel_cover_search.txt`, `lp_kernel_cover_search_1e6.txt` | point search on the 12 kernel 2-coverings of each `F` (height 3·10⁵; the second file: 10⁶) | `python3 -I experiments/research-pairing/last_pair_ranks/lp_kernel_cover_search.py [height]` | 1 minute; 6 minutes |
| `lp_bsd_heuristic.py`, `lp_bsd_heuristic.txt` | periods, Tamagawa products, what BSD would need under rank 0 and under rank 2 (a heuristic) | `python3 -I experiments/research-pairing/last_pair_ranks/lp_bsd_heuristic.py` | seconds |
| `theta4_E1_hints.json` (changed) | now also the conic points of `E(14, d)` (two lifts), of the second lift of `E(23, −d)`, of the controls and of the batch | | |

- **Outcome.** `Θ₄(d, y) = 0` on both target curves (two lifts each; K2, K3, K5): no information, rank 0 or 2 on
  both. Nothing proved, no rank decided, no point found. Computed (exact, conditional as `theta4_440_279/`).
- **Tested, with counts.** Zero-controls in the targets' shape: 7 of 7 zero (1 by points, 6 by analytic rank 2).
  Same shape, unknown rank: 8 values on 7 curves, 4 non-zero and 4 zero; 1 curve with two isogenies, equal values.
  Not computed in the session's batch: 4 curves refused by an exact check or by time (`no level-4 twist found`
  twice, one empty refusal, one over 150 s), and about 12 with no usable isogeny (no kernel class of the form
  `(c, c, 1)`). (440,279) through the norm finder: not computed (no level-4 twist found), so there is no control
  with a known non-zero value through the norm finder in this folder. Kernel-covering search: 24 coverings, heights
  3·10⁵ and 10⁶, 0 points.
- **Argued, not machine-checked:** that every level-4 pairing of the isogeny class equals one value `ε`, and that
  `ε = 0` leaves "rank 2" or "rank 0 with `Sha(F) ⊇ (Z/8)² × (Z/2)²`" (`LP.md` §7); that the class `c` of `S₁` has
  image `(c, c, 1)` in `Sel²(F)` (used to choose the classes; consistent with every run: `c ∈ S₁` is asserted, and
  `Θ₂(c, ·) = +1` on the classes used on every lift examined).
- **Heuristic only:** the BSD estimates and the sentence "leans to rank 2, weakly". The "one in four" is a guess.
- **Process.** The long `rnfisnorm` attempt was stopped after 10 minutes (reason in `LP.md` §7). The unmodified
  repository finder's precision limit is a property of `scripts/g1_full/rank_fisher_theta4_norm.py` (`emb_rows`
  and `short_vectors` at 15 and 150 digits): it matters for real quadratic fields with a large regulator; that file
  was not edited. A side effect found: the repository's `check_g0` prints sizes of integers above Python's default
  4300-digit limit; `lp_theta4.py` lifts the limit (`sys.set_int_max_str_digits(0)`).
- **Not done:** the level-8 pairing; `Θ₃` for the kernel `r₁`; the kernels `r₂`; the exchanged sides; a control
  with a known non-zero value in the targets' shape (would need a rank-0 curve of that shape with a computable
  `L`-value: none found with conductor below 10¹³); `bnfcertify`; Magma (not available) for a 4- or 8-descent.
- Time for the fourth round: about 55 minutes of the 100.
- **Session checks that are not in a script** (fourth round): (i) on the four same-shape curves with a non-zero
  value, the value was recomputed on up to four level-2 lifts: 9 lift values, all non-zero (the other 7 lifts tried
  were refused: no level-4 twist found); (ii) in `scripts/second_descent/second_123.jsonl` the analogous curves at
  the 74 square-type ratios of that list have recorded upper bound 0 for `E(14, d)` in 18 ratios and for
  `E(23, −d)` in 19, so nothing in the family forces positive rank (upper bounds by PARI, a selected list: context,
  not evidence).
