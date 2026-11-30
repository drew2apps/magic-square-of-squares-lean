Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by a separate hostile AI agent: z50 (`reviews/review_z50.md`: the six cone closures hold, re-derived with its own 2-descent and Frobenius-free logarithms; gaps: the agents' `k = 6` symmetric runs at 11 and 13 not reproduced (re-derived at 3); no Magma; the residual 34 → 28 one-to-one); sentences below that say "not reviewed" or "nothing is reviewed" describe the delivery. Written by an AI model, not read by a person.

# NOTES for seven_cone_diagonal (sub-agent "conediag", round 14, 29 November 2026)

Task: the three "diagonal" 2a-interior cone supports (k,−k), (k,k), (k−1,−(k−1)), k = 4, 5, 6 (12 sign patterns)
of `seven_goal_eliminations/residual_k6_l6_round13b.txt`. Result and proofs: `CONE_DIAGONAL.md` (statements
7H-D-0 … 7H-D-4). Everything is my own derivation from relation (E) of `seven_two_primes/SEVEN_TWO_PRIMES.md` §1
and the set-up note of the coordinator; the files of the conductor's agents (X7 etc.) were not available.
Nothing is reviewed.

## Files

| file | what | needs |
|---|---|---|
| `CONE_DIAGONAL.md` | statements, proofs, tables, what is not done | — |
| `h2descent.py` | library: 2-descent for odd-degree hyperelliptic Jacobians | cypari2 |
| `7H-D-curves.py` / `.txt` | (E) = 2ie²·(C) (300 cases); separation identities with the residual kept (292 cases); polynomials, factorisations, genera, symmetries, small rational points | cypari2 |
| `7H-D-controls.py` / `.txt` | controls of `h2descent.py`: 15 LMFDB genus-2 curves, 7 genus-3 curves with split Jacobian | cypari2 |
| `7H-D-descent.py` / `.txt` | Selmer ranks of A0, B0, D1 (and attempts on D2, D3, D4) for k = 4, 5, 6; classes of known points; D1 again with all bad primes in S | cypari2 |
| `7H-D-chabauty.py` / `.txt` | Chabauty–Coleman on D1: k = 4 at p = 5, 7; k = 5 at p = 23, 7; k = 6 at p = 13, 11 | **Sage (passagemath)** |
| `7H-D-chabauty_k5_extra.txt` | output of `7H-D-chabauty.py 5 31 47` (two more primes for k = 5) | Sage |
| `7H-D-firstorder.py` / `.txt` | independent check of the Coleman integrals: logarithms modulo p² of combinations of the known classes that vanish modulo p, by exact Cantor arithmetic over ℚ; recomputes `ω̄` where enough combinations are found | **Sage** |
| `7H-D-search.py` / `.txt` | brute-force search for solutions (no PARI, no Sage) | — |

All scripts run from the repository root as `python3 -I experiments/research-pairing/seven_cone_diagonal/<name>.py`,
print `# matches` or `# DIFFERS` on the last line, use fixed seeds and no absolute paths. The `.txt` files are the
standard output (PARI warnings on stderr are not kept).

## What is proved / computed / tested

- **Proved (elementary, 7H-D-0):** the reduction of (E) to the curves D, D1, A0, B0; the three necessary
  conditions "`1+t²`, `P(t)`, `P(−t)` rational squares"; the 12 sign patterns give 3 curves. Identities tested on
  300 (resp. 292) exact cases.
- **Computed (7H-D-1):** dim Sel² of Jac(D1) = 2, 3, 4 for k = 4, 5, 6 (genus 3, 4, 5); explicit classes reach the
  bound; no torsion. All class groups certified (`bnfcertify`): no GRH. Same result with S = all bad primes.
- **Proved given 7H-D-1 and Sage's Coleman integrals (7H-D-2, 3, 4):** no non-trivial solution of (C) for k = 4, 5, 6,
  all four sign patterns, all Gaussian integers. For k = 4: D1(ℚ) has exactly 11 points.
- **Tested:** Sage's Coleman integrals against first-order logarithms on 103 combinations (no disagreement;
  `ω̄` recomputed for k = 4 only). `h2descent.py` on 22 controls (7 exact agreements with the LMFDB 2-Selmer rank, 8 with bound = rank,
  7 genus-3 comparisons with `ellrank`); no disagreement. Brute force: 48 679 parameters `s` per k and 5184 pairs
  `(ζ, η)` per k, no non-trivial solution.

## What failed or was changed on the way (kept for the record)

1. First curve tried: A0: `y² = P(t)` (k = 4, genus 3). Computed bound 3 = genus, known classes of rank 2:
   Chabauty not applicable. D1 has bound 2. (Under finiteness of Ш the rank of Jac(A0) is 3.)
2. The first version of the local-image routine sampled only `ℚ_p`-points and random quadratic/cubic
   polynomials and did not reach the dimension of `J(ℚ_2)/2J(ℚ_2)` (3 of 4 for A0). Added: `ℚ_p`-rational
   2-torsion (from the `p`-adic factorisation, at two precisions), and systematic sampling of points over all 7
   quadratic extensions of `ℚ_2` and two cubic ones. The routine refuses to continue unless the dimension is
   exactly the theoretical one. For genus ≥ 4 curves with many 2-adic places (D2, D3, D4; B0 for k = 5; A0 for
   k = 6) it still does not reach it: **no bound for those curves**.
3. For k = 5, 6 the rational points of D1 give only rank 2 resp. 3 (bound 3 resp. 4). The missing class comes from
   points over quadratic fields, found by a search over quadratic `x`-polynomials with coefficients ≤ 30 (k = 5
   also ≤ 150: nothing more; the search script was exploratory and is not in the folder; `7H-D-descent.py`
   re-checks that the listed polynomials are divisors): `U` a root of unity of order 8 (k = 5) or 12 (k = 6).
4. Chabauty alone cannot close k = 5, 6 (more residue disks than known points at every usable prime; in a disk
   without zero of `ω̄` the integral has exactly one `p`-adic zero when `p ∤ #J(𝔽_p)`), so the side conditions
   of the problem are used to discard disks. Primes that do not close: k = 5: p = 7 and 11 (`ω̄` vanishes on a
   disk of `x = 0` or `∞`), p = 17, 31, 47 (two admissible abscissas without known point);
   k = 6: p = 11 with the weak conditions only (closed with the strong ones). Primes that close: k = 4: 5 (all of
   D1(ℚ)), 7; k = 5: 23, 19 (strong conditions; here the generators over ℚ(√5) are used); k = 6: 13, 11.
5. `sage.misc.profiler` is missing from passagemath; `7H-D-chabauty.py` installs a stub (the class is only used
   for timing inside Sage's Monsky–Washnitzer code).
6. A test of Sage's Coleman integrals against tiny integrals (integral to a second point of the same residue
   disk, by the Frobenius route and by the power series) agreed to full precision but is **vacuous**: Sage
   computes both through the same Teichmüller point, so the Frobenius part cancels. It was dropped. What is
   kept: the characteristic polynomial of Sage's Frobenius matrix equals PARI's `hyperellcharpoly` modulo
   `p^11`/`p^12` at the six pairs (k, p) used (printed by `7H-D-chabauty.py`), and the redundancy of the classes.
7. `/usr/bin/time` does not exist on this machine; one regeneration of the outputs was lost and redone.

## Not done

- The annihilating differential modulo `p` was recomputed without Sage's Frobenius only for k = 4 (p = 5, 7),
  by `7H-D-firstorder.py`. For k = 5, 6 that script confirms Sage's integrals modulo p² on the combinations it
  finds (25 and 0 for k = 5; 65 and 1 for k = 6) but their first-order logarithms span less than g − 1
  dimensions, so `ω̄` is not recomputed there; a second-order computation (logarithms modulo p³) would be needed.
- No independent check of the Selmer ranks of the three actual curves by another system (Magma). Controls only
  up to genus 3. This is the main thing a reviewer should redo.
- No determination of D1(ℚ) for k = 5, 6; no Mordell–Weil sieve; no even-degree descent; no descent on the
  genus-13 cover "V = V_1² and both square-root curves" or on the covers from "V is a 2k-th power".
- The lattice reduction (R1) of the set-up note was not examined.
- Prior art: four web searches (listed in `CONE_DIAGONAL.md` §8), result pages not opened; multimagie.com and the
  GitHub repositories named in the rules were not opened in this session.
- Stoll's paper was not re-read; the facts used from it are named in the docstring of `h2descent.py`.

## Commands and run times

From the repository root, with D = experiments/research-pairing/seven_cone_diagonal (times on a machine with two
cores shared with other jobs, load 3 to 6):

    python3 -I $D/7H-D-curves.py    > $D/7H-D-curves.txt       #   3 s
    python3 -I $D/7H-D-search.py    > $D/7H-D-search.txt       #   7 s
    python3 -I $D/7H-D-controls.py  > $D/7H-D-controls.txt     #   7 s (15 s under load)
    python3 -I $D/7H-D-descent.py   > $D/7H-D-descent.txt      # 278 s (most of it in the attempts on D2, D3, D4)
    python3 -I $D/7H-D-chabauty.py  > $D/7H-D-chabauty.txt     # 141 s   (needs Sage/passagemath)
    python3 -I $D/7H-D-chabauty.py 5 11 17 31 47 > $D/7H-D-chabauty_k5_extra.txt   # 222 s
    python3 -I $D/7H-D-firstorder.py > $D/7H-D-firstorder.txt  # 101 s   (needs Sage/passagemath)

All outputs end with `# matches`. For `7H-D-chabauty.py` with arguments the last line only says that the run
finished (no expectations are attached to other primes).
Session length: about 75 minutes of wall-clock time.

## Follow-up (coordinator's request): independent check of the sibling's Chabauty steps (seven_cone_symmetric)

Files: `7H-D-xcheck-sym.py` / `.txt` (needs Sage and cypari2; nothing of the sibling folder is imported; its
write-up `CONE_SYMMETRIC.md` and its script were read in order to attack them). The descents were not redone.

What the script does: rebuilds C1 (k = 5) and the odd model of C2 (k = 6) and checks them against the polynomials
in the request; Coleman vectors of the known points as (1/2)∫ from ι(P) to P (the sibling integrates from
infinity; the two agree modulo p^12); saturated annihilator V from a Smith form; then for every residue disk a
power-series expansion (16 terms; uniformiser x − x0, y at Weierstrass points, x^g/y at infinity) and a
Newton-polygon/Strassmann recursion that isolates the common zeros of all λ_v, v ∈ V. No first-order rule is used.
Sage's Frobenius matrix is compared with PARI's `hyperellcharpoly` at each (curve, p).

Results (see the `.txt`; primes 11, 13 and, added here, 17):

- k = 5, C1 (genus 4): p-adic rank of the two Coleman vectors is 2 at p = 11, 13, 17 (claimed rank confirmed as a
  lower bound; the upper bound is the descent). dim V = 2, V mod p has no common zero. Disks: p = 11: 17 = 5
  (known points, one common zero each) + 12 without common zero; p = 13: 10 = 5 + 1 Weierstrass + 4; p = 17:
  21 = 5 + 16. **Agreement** with the sibling at 11 and 13 (same counts), and the same conclusion at 17:
  C1(ℚ) = {∞, (−3, ±1), (0, ±2)}.
- k = 6, C2 (genus 5, odd model): vector of (4, 2048) non-zero, dim V = 4. p = 11: 7 disks = 3 + 4 empty;
  p = 13: 9 = 3 + 4 empty + 2 disks whose only common zero is the point x = 0 of the odd model (to p^7), i.e. the
  two points at infinity of the even model, not rational. **Agreement** at 11 and 13. p = 17 (added): 22 disks = 3 + 1 Weierstrass + 16 empty + 2 with
  only the non-rational point x = 0: same conclusion, C2(ℚ) = {(0,0), (−1, ±2)}.
- Every disk or ball was discarded at p-adic valuation ≤ 1 of the integrals, so the sibling's first-order rule
  (b) (which reads the integrals modulo p²) is sufficient here and its 14 digits are ample.

Attack on the sibling's rules (my reading; nothing found that breaks the result):

- Rule (a) is sound: one differential of V not vanishing modulo p at the residue point gives Strassmann index 1.
  V must be saturated; the sibling's kernel (identity block on the free columns, integrality asserted) is.
- Rule (b) is sound as a necessary condition: the terms of degree ≥ 2 in t have valuation ≥ 2 for p ≥ 3, the
  case v_p(c_v) ≤ 0 is treated separately (needed: at p = 13 the integrals of the known points of C1 are NOT in
  pℤ_p — elementary divisors p^0, p^1 — so "integrals in pℤ_p" would be a false assumption; the script does not
  make it). It needs the Coleman integral of the lift correct modulo p² only.
- Rule (c) is sound: div(y − i x S_{k−1}(x+2)) = W + (k−1)∞_a − k∞_b on C2 (re-derived by hand from
  y² + (xS)² = −4x), so (2k−1)[∞_a − W] = 0, and numerically all integrals vanish there.
- Shared dependence not removed: both folders use Sage's Kedlaya/Coleman code (here checked against PARI's zeta
  function to the working precision of 18 digits; no integral was recomputed without it for these two curves).
- Reduction 7H-S-1…3 re-derived (exact identities with the residual kept, 380 cases): correct for primes p ≠ q.
  **One gap in the wording of the generalisation**: the sentence "none for any two coprime Gaussian integers of
  odd norm" is false as written. σ = π̄ (coprime to π, same norm) gives A = πσ/(π̄σ̄) = 1 and relation (E) holds
  identically for the sign patterns (1, ε, −ε) (30 of 30 cases tested). These solutions lie on the degenerate
  component s = 0 (the first term of (E) vanishes), so they are not configurations; the statement is right for
  coprime NORMS. The sibling's own exception clause ("unless both are units times rationals") misses this case.

Run: `python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-xcheck-sym.py > …/7H-D-xcheck-sym.txt`,
401 s on the loaded machine (about 150 s of CPU); ends with `# matches`.

Not done in this follow-up: no descent; no second implementation of the Coleman integrals; the recursion depth is
capped at 3 (never reached); precision 18 digits, information below p^9 ignored.
