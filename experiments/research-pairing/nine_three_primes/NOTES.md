# NOTES — nine_three_primes

Written by an AI model, not read by a person. Agent `three`, 28 November 2026. Reviewed in run 15 by
a separate hostile AI agent (z36, part A: holds, tier C). Theorems P and Q are called N3-P and N3-Q in the note and in
LEDGER.md (the scripts and their outputs keep "Theorem P", "Theorem Q").

## Files
- `NINE_THREE_PRIMES.md` — the note (results in §0).
- `classify.py` → `classify_3.txt` — Step U supports for all `k1 ≤ k2 ≤ k3 ≤ 3`; counts excluded by N3-P or N3-Q. About 18 s.
- `classify_lib.py` — the functions of `classify.py`, imported by the other scripts.
- `curves111.py` → `curves111.txt` — (1) Theorem N3-P (quartic, rank); (2) all 33,984 cases for `k = (1,1,1)`;
  (3) Theorem N3-Q: the 64 abstract planar patterns; (4) brute-force cross-check. About 100 s.
- `nonplanar111.py` → `nonplanar111.txt` — eliminated plane curves for the six open orbits of `k = (1,1,1)`. 13 s.
- `o1_quotients.py` → `o1_quotients.txt` — failed attempt: elliptic quotients of the first open orbit. 2 s.
- `lemma_x3h3_check.py` → `lemma_x3h3_check.txt` — bookkeeping of Lemmas X3, H3 on Gaussian primes. 4 s.
- `search3.py` → `search3_3000_900_250_1000.txt` — exact search with controls. About 76 s.

`curves111.py`, stage 2: the branch for a repeated factor of `f0² + f1²` (where `sqf_part`, the radical, is not a valid
reduction of "`Q` = square") now returns 'open' instead of continuing (review z36; never reached, output unchanged).
Stage 3 uses the primitive part of `f0² + f1²`; in its four cases the content is 1 (integrator's check, run 15), so
no twist is lost.

## How to run (from the repository root; each prints `# matches` or `# DIFFERS` on the last line)
    python3 -I experiments/research-pairing/nine_three_primes/classify.py 3
    python3 -I experiments/research-pairing/nine_three_primes/curves111.py
    python3 -I experiments/research-pairing/nine_three_primes/nonplanar111.py
    python3 -I experiments/research-pairing/nine_three_primes/o1_quotients.py
    python3 -I experiments/research-pairing/nine_three_primes/lemma_x3h3_check.py
    python3 -I experiments/research-pairing/nine_three_primes/search3.py 3000 900 250 1000 2000000
Needs sympy and cypari2 (PARI 2.17: `ellfromeqn`, `ellrank`, `elltors`, `factor` of bivariate polynomials).

## Proved (written out; depends on N9 §1.1–1.3 carried to three primes, unique factorisation in ℤ[i], PARI `ellrank`; review z36 adds L(E,1) ≠ 0 for the five Jacobians)
- Step U + primitivity ⟺ at most one non-extreme vector per coordinate; seven coarse shapes.
- Theorem N3-P: no solution with `±v_a ± v_b ± v_c ± v_d = 0`; VVVV impossible for all exponents.
  Depends on: rank 0 of the Jacobian of `y² = T⁴ − 3T² + 1` (conductor 80; `ellrank` returns bounds (0, 0)).
- Theorem N3-Q: no three vectors with `±v_x ± v_y ± v_z = 0` or `2v_x ± v_y ± v_z = 0`, all exponents. Depends on rank 0
  (`ellrank` bounds (0, 0)) for curves of conductor 32, 48, 56, 80 and on complete point lists (points found =
  torsion order). The unit-relation part is rules L, F of Theorem S2 (`sunit_r2`), re-derived.
- Consequence for `e = p1p2p3`: 101 of 177 supports excluded; six orbits (76 supports) open.
- Lemma X3, Lemma H3 and the inequalities of §3 (hand proofs; bookkeeping machine-checked on non-solutions).

## Tested (exact, counts per distinct case)
- literal Step U vs structural description: 632,920 four-subsets, 0 disagreements.
- 33,984 (support, roles, signs) cases for `k = (1,1,1)`: 192 by Theorem N3-P, 19,200 by a planar triple, 14,592 open.
- 64 abstract planar patterns (32 distinct curves): all excluded; brute force: 66,852 rational points, 23,632 not
  degenerate, 0 counterexamples.
- 1152 cases of the six open orbit representatives: resultant never zero; one non-torsion factor each.
- Lemma X3: 17,460 (relation, prime) pairs; Lemma H3: 30,540 pairs (4000 random configurations, seed fixed).
- search: 1,543,465 + 194,472 + 417,008 triples, no three-full-line configuration; controls 15,862 + 858 + 2024 roots.

## Failed / open
- The squarefree three-prime theorem is not proved: six orbits (76 supports) remain.
- First open orbit: 18 elliptic quotients, all of rank 1 or 2 (`o1_quotients.txt`).
- No elimination of the first-step congruences to a condition on a single prime (§3).
- Genus computed exactly only for 96 cases of the first open orbit (genus 2 and 3 projections).

## Not done
Review by a person; Lean; genus/irreducibility over ℚ̄ of the open curves; rational points on the genus-2/3 curves; mixed
volumes; anomalous locus of `W`; prior-art reading; exponents `k_i = 4`; dependent triples with other relations;
near-miss search of type "two lines plus two halves" beyond the control ranges.
Web: one search and one page (ar5iv 1703.03891, introduction) for the statement of the bounded height theorem;
the general-type claim for `W` is from memory and unchecked.
