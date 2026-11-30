Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z41 (`reviews/review_z41.md`: 7C-T, 7C-A, 7C-B, the reduction of 7C-P and 7C-Q2 hold, tier C; the residual is 84, not 86), z42 (`local_law_2_5/`), z43 (`nine_ratios_specs/`), prior art z44; sentences below that say "not reviewed" or "no reviewer" describe the delivery. Written by an AI model, not read by a person.

# NOTES: seven_cyclotomic

Research session, 28 November 2026 (round 12). Tier D: not reviewed. Nothing committed, pushed, posted or sent.
No priority is claimed (`SEVEN_CYCLO.md` §8). Names: 7C-T, 7C-A, 7C-B, 7C-P, 7C-Q2.

## Files

| file | what it is |
|---|---|
| `SEVEN_CYCLO.md` | statements and proofs; what holds for all exponents, what is a finite check, what is open |
| `cyc7.py` | library: irreducible factors of `Xⁿ ∓ Yⁿ` over `ℚ(i)` (degrees, coefficient sums), the inequalities of 7C-A/7C-B for a support and sign pattern, exact Farkas certificates of infeasibility (rational arithmetic), the no-prime-pair test, `status` |
| `pinch.py` | 7C-P: explicit factors (sympy), cofactor bounds, the elimination (PARI resultants through cypari2), `analyse` |
| `lemma_check.py` → `.txt` | the first-step divisibility and its sign conventions on 150 480 small exact cases (needs `../hourglass_fixed_prime_power/hgfix.py`) |
| `pinch_control.py` | 30 planted solutions through the elimination of `pinch.py` |
| `pinch_33.py` → `.txt` | the 2b support `(3,3), (3,−2), (2,−3)` alone (4 min) |
| `q2_identity.py` → `.txt` | the 144 polynomial identities behind 7C-Q2 |
| `update_residual.py` → `update_residual.txt`, `residual_k6_l6_round12.txt`, `closed_round12.txt` | the round-10 residual list (minus the 22 supports closed in round 11) run through `status` / `analyse`; the new list; the supports closed here with the method per sign pattern and the log of the pinched cases |
| `landscape.py` → `landscape_12.txt` | all supports full at neither prime for `k, l ≤ 12`, by inequalities and (C2) only (no pinch step) |

## How to run (repository root; each ends with `# matches`)

    python3 -I experiments/research-pairing/seven_cyclotomic/lemma_check.py        # 1 s
    python3 -I experiments/research-pairing/seven_cyclotomic/q2_identity.py        # 2 s
    python3 -I experiments/research-pairing/seven_cyclotomic/pinch_control.py      # 40 s
    python3 -I experiments/research-pairing/seven_cyclotomic/landscape.py 12       # 1 min
    python3 -I experiments/research-pairing/seven_cyclotomic/update_residual.py    # about 55 min (progress lines on stderr)

`update_residual.py` reads `../seven_two_primes/residual_k6_l6.txt` (round 10; delivered in `round10.tgz`, not in main).
Needs sympy and cypari2. Deterministic.

## Results

`update_residual.txt`: 153 supports in the round-10 list (two more lines of the file are closed by Theorem P4
there); 22 closed in round 11; 372 open sign patterns examined here: 64 closed by proof, 44 with C2, 16 by pinch,
12 by C2 + pinch; **45 supports closed in this run (18 proof, 16 C2, 11 pinch; the 2a pinch cases with
third sign −1 were supplied by review z41 and, after its fix R14, by the conductor's rerun of `update_residual.py`, run 16); 86 left open by this run, 84 after review z41 (10 π-side, 10 σ-side,
25 interior, 39 of shape 2b)**; per `k + l`: 2, 6, 10, 20, 21, 16, 11 for `k + l = 6, …, 12`. 80 pinched pairs of factors were
solved (none undecided, no admissible rational point); 44 sign patterns met an
uncomputed pinched alternative (all `k + l > 8`).
`pinch_33.txt`: the last `p³q³` support, 87 systems per pair of factors, closed in all four sign patterns (also
covered by `update_residual.py`).
`landscape_12.txt`: supports full at neither prime, `k, l ≤ 12`: 61 373 sign patterns closed by proof, 34 552 with
C2, 10 779 open (no pinch step there).
`lemma_check.txt`: 150 480 cases; the relation is divisible by `q^{2h}` in 328 of them and by `p^{2j}` in 328; the stated
binomial is divisible every time, and never with the opposite sign.

## Status words

- 7C-T, 7C-A, 7C-B, 7C-P (the reduction): written proofs in `SEVEN_CYCLO.md`, tier D, not reviewed.
- "closed by proof": exact rational certificates that the inequalities have no solution in primes; no relation
  evaluated. "closed with C2": the same after adding `p^k ≥ 10⁹`, `q^l ≥ 10⁹`; rests on the sweep (C2) (computed).
- "closed by pinch": exact elimination per case (PARI resultants and rational roots, computed), for all primes.
- Everything depends on the round-10 classification and inequalities being right (under review z38) and on
  Theorem FC (under review z37).

## Not done

- No reviewer, no Lean.
- The pinch step is run only for `k + l ≤ 8` and at most 64 systems per pair of factors; the other pinched cases
  are listed as "NOT COMPUTED (cap)" in `closed_round12.txt` and stay open.
- 7C-A (b) for a prime dividing the index is replaced by a call to (C2).
- Side supports: only the inequalities are applied here (Step A size and the refined Step B at the other prime).
- Nothing for genuine cones (`d₁d₂ > 16jh`): those supports stay open.
