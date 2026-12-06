# Checking sheet: the second descent for seven open ratios

(Updated by the integrator I13 in run 13 after reviews z18, z21 and z25: the "under review" items are reviewed, and step 2's Lean status is current; and by the integrator I13b after the pre-publication review of run 13: W1's findings on references are applied, and `LEDGER.md` rows are named instead of line numbers. Written by AI models, not read by a person.)

Written by an AI model (W1), not read by a person; 28 November 2026 (UTC). It changes nothing: the seven were open in
the census when it was written (`LEDGER.md` tier B, row "9 open"); since run 16 (195,28), (223,167) and since run 17
(719,161), (440,279) are counted closed on their Lean proofs (`LEDGER.md` tier B; `docs/DECISIONS.md`), and since the
third decision of run 17 (609,200), (809,409), (861,620) too (row "3 closed in tier A since run 17"; `docs/DECISIONS.md`
§3): none of the seven is open.

**(195,28), (223,167), (440,279), (609,200), (719,161), (809,409), (861,620)**: `SECOND_DESCENT_CHAIN.md` steps 1–11,
tier D in `LEDGER.md`. Tiers as there: **Lean** (A), **written proof** (C; "by hand": prose with no row of its own),
**exact script** (D), **quoted** (E); PARI, Magma, eclib are cross-checks. Commands run in `scripts/census/second_descent/`,
other paths from the repository root; NINE = `195,28 223,167 440,279 719,161 627,364 609,200 809,409 861,620 991,263`.
Times: W1's (2 shared cores, load about 3, PARI 2.17.4; output identical to the file); "(bundle)": the authors'.

## In order of risk (1–5 are the chain's "What a reader has to check", in its order)

1. **Step 3, the local step.** Of the 131,072 or 524,288 tuples of the sets `D_j` (step 2), exactly two pass the local
   test at every prime ≤ 200 and every bad prime: those of the two degenerate solutions. Chain step 3; `GAUSS_DESCENT.md`
   §2 (procedure; a unit ≡ 1 mod π⁵ of ℤ₂[i] is a square, by hand); `LAST_PAIR.md` §12 (four rational classes; the
   scaling by units of ℤ_p, without which a program is unsound). Exact script, three implementations of one
   specification, all by AI models (`gauss_descent.py`, `tuple_descent.py`, `indep_class.py`); that four classes fix
   the quartic's class `d`: one (`indep_fourclass.py`, 36 of 36). Trust: the shared specification; the self-tests.
   - `python3 indep_class.py NINE | diff - indep_class.txt` (92 s; `--selftest`, 329 s); `python3 indep_fourclass.py`
     (< 1 s); in `scripts/census/gauss_descent/`, `python3 gauss_descent.py --pmax=200 NINE` (237 s; nine lines of
     `gauss_descent_157.txt`); in `scripts/census/cover_descent/`, `python3 tuple_descent.py batch magic FILE 1`, FILE holding
     NINE (2 s; nine lines of `tuple_123.txt`, good primes to 150).
   - **Reviewed (z21: holds; its own fifth implementation agrees prime by prime):** `experiments/census/local_step_exhaustion/`, a brute force written from the prose: every primitive pair modulo
     `p^N` at each such prime, `N` chosen so that each prime's set is exact (docstring of `local_bf.py`). The same two
     tuples at all nine ratios open in 0.7.0 in both systems, the same counts as `indep_class.py` at every prime where a count
     changes (`local_bf_compare.txt`). Addresses item 1; it takes `D_j` from the same Lemma, so it does not test step 2.
     `python3 -I experiments/census/local_step_exhaustion/local_bf.py five` (124 s, bundle), `four` (100 s), `--selftest` (102 s);
     `python3 -I experiments/census/local_step_exhaustion/local_bf_compare.py` (105 s).
2. **Step 2, the half of the Lemma not in Lean.** Each Gaussian form is `δ_j·β_j²` with `δ_j ∈ D_j`: an odd exponent at
   a split prime forces the conjugate (unique factorisation in ℤ[i]; units ±1, ±i). `GAUSS_DESCENT.md` §1, by hand;
   the resultant half is Lean (`support_alpha0` … `support_gammaU`, `GaussDescent.lean`); the valuation half is Lean
   since run 13 (`GaussValuation.lean`, review z25); three one-line steps remain by hand (`SECOND_DESCENT_CHAIN.md`
   step 2). Four rational classes: `LAST_PAIR.md` §11, S1–S2 by hand,
   S3 Lean (Lean has one form's class, `CoverDescent.exists_class`; the per-form support is not stated: W1's reading).
   Tests (`scripts/census/gauss_descent/`): 51,434 incidences of real points (`real_points.py`), 100 planted systems
   (`gd_control.py 1 100`, about 7 minutes, `GAUSS_DESCENT.md` §6).
3. **Step 7, rank 0 beyond 2-descent.**
   - (609,200), (809,409), one curve: every 2-descent of the class gives at least 4 (exact). Rank 0 by the complete
     2-descent with the Cassels–Tate pairing on the 2-isogenous curve with full 2-torsion (dim Sel² = 6, pairing of
     rank 4): `rank0_ct.py`, exact script, one, and review z7's own; quoted: the pairing's Brauer–Manin formula, Vélu,
     isogeny invariance. PARI's `ellrank` after its pairing (`s = 4`); Magma (`magma_second_ranks_raw.txt`). `L(E,1)`
     would need about 3.7·10¹⁴ terms. `python3 rank0_ct.py; python3 rank0_ct.py --negative` (7 s, `# matches`).
   - (440,279), (719,161), one curve `y² = x(x − 719²)(x + 161²)`: 2-Selmer bound 2 (exact). `L(E,1) ∈ [1.104924973,
     1.104924975]`, conductor 1,929,934,048, `aₙ`, root number computed here (`lball_exact.py`; exact script, one; one
     AI review recomputed it); quoted: modularity, Carayol, Atkin–Lehner, Kolyvagin. Magma (`magma_last_raw.txt`).
     `python3 lball_exact.py --all | diff - <(cat lball_exact.txt lball_exact_negative.txt)` (63 s).
   - **Reviewed (z18: holds with gaps; tier C, beside the `L`-value route, not instead of it; one implementation run in two orientations):** two computations of Fisher's `Θ₄` on this curve, `≠ 0` on two of its three 2-isogenies,
     so rank ≤ 0 with no `L`-function: `experiments/census/theta4_719_161/e_theta.py` (about 60 s, bundle; `--negative` 4 s, 7 of 7
     refused), `experiments/census/theta4_440_279/theta4_E1.py` (17 s, bundle; controls 62 s). Addresses
     item 3 for (440,279)/(719,161). Tier C (review z18); conditional on Fisher 2017 (r12e: Thm 2.1, Thm 3.1, Lemma 2.2, Lemma 7.1;
     theta4: §§2–4, Lemma 7.1, Thms 7.2–7.4), read through summaries, and on the written steps of tier C's `Θ₄` rows
     (evenness of `div g0`, good reduction); theta4 drives them with three changes (two bodies re-done without an
     assertion, the one-field check of `rank_fisher5` step (4) bypassed, more twist places) and a new written argument
     for the cone pair of Lemma 7.1. Two AI sessions on the same modules (`scripts/census/g1_full/rank_indep.py`,
     `rank_fisher5.py`, `rank_fisher_theta4*.py`).
4. **Step 8, the special points** (`P = O`, `x = 0`, `2rx + A = 0`, `x(P) = x(T)`; `T = O` or of order 2): finitely
   many more candidates. One sentence of chain step 8, and code (`second_exact.py` lines 229–251); `SECOND_DESCENT.md`
   §3 does not treat them, §7 lists them as to be checked. By hand (thin); exact script, one.
5. **Step 6, the Galois descent.** `P + σP ∈ E(ℚ)`; `P − σP` lies in the −1 part of `E(K)`, identified with `E⁽⁻¹⁾(ℚ)`
   by the twist: by hand, standard. `x(σP) = −Ax/(2rx + A)`: Lean (`sigma_x`; `sigma_involution`, `G1Sigma.lean`).

## Lower risk

6. Step 7, (195,28), (223,167), (861,620): `indep_rank.py`, exact script, one: a 2-isogeny descent with per-class
   certificates (195,28); full 2-descents without them, on an isogenous curve (223,167), over ℚ × ℚ(i) (861,620); PARI,
   Magma, eclib; torsion exact. `python3 indep_rank.py magma_second_ranks.json | grep -v "PARI stack" | diff -
   indep_rank.txt` (4 s).
7. Steps 4–5: `v⁴·Q(s0)` as products of the forms, `d` at both degenerate solutions, the model `x = c1/(s − r)`: Lean,
   all `m, n` (`quartic_b`, `quartic_p14`, `quartic_p23`, `class_*`, `degenerate_*`, `quartic_b_degenerate`,
   `quartic_b_frey`, `quartic_root_weierstrass`); to `Q(s0)`: by hand, one line; the recorded `d`: exact script, two;
   the recorded curve is `E` or `E⁽⁻¹⁾`: exact script, one (`second_exact.py`).
8. Steps 8–9: the equation without `y`, Lean (`add_sum`, `add_prod`, `sigma_equation`); never identically zero
   (`second_exact.py` line 242 stops otherwise); its rational `t` are `0, ±1` only: exact script, two (Sage
   `second_descent.py`, sympy `second_exact.py`). `python3 second_exact.py | diff - second_exact.txt` (5 s).
9. Steps 10, 11, 1: partners, Lean (`partner_forms`, `partner_forms_half`, for `t ≠ 1`); `t = ±1` no solution of
   (719,161), exact script (`indep_fourclass.py`); trivial points give repeated entries, by hand; a square gives the
   five forms, Lean (`IsMSS.fullSquares`; `h + f ≠ 0`, `b ≠ d`). Lean: CI job `build`; not timed here (no toolchain).

## Quoted (`LEDGER.md` tier E; `REFERENCES.md`)

- J. W. S. Cassels, Second descents for elliptic curves, J. reine angew. Math. 494 (1998) 101–127; A. Skorobogatov,
  *Torsors and rational points*, 6.2: `LEDGER.md` tier E, row "The Cassels–Tate pairing on Sel²"; in `REFERENCES.md`
  since run 13 (W1's finding). T. Fisher, Higher descents on an elliptic curve with a rational 2-torsion point, Math.
  Comp. 86 (2017) 2493–2518, arXiv:1509.03234: tier E row "T. Fisher" and `REFERENCES.md`. Silverman, *AEC*, VII.3.1,
  X.4: tier E row "Cremona–Prickett–Siksek 2006". Modularity (Wiles; Breuil–Conrad–Diamond–Taylor), Carayol,
  Atkin–Lehner, Kolyvagin (with Gross–Zagier, Bump–Friedberg–Hoffstein, Murty–Murty): named in chain step 7 and in the
  tier-D row "`L(E,1) > 0` for the curve of (440,279)"; since run 13 a tier-E row ("Modularity of elliptic curves over
  ℚ") and a `REFERENCES.md` entry (W1's finding).
