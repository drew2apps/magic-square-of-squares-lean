Written by an AI model, not read by a person.

# NOTES: hourglass_fixed_prime_power

Research session, 28 November 2026 (round 11). Tier D (the sweeps; reviewed by z37 on integration, run 15). Nothing committed, pushed, posted or sent.
No priority is claimed (prior art: `../hourglass_fixed_cofactor/FIXED_COFACTOR.md` §6).

## What this folder is

The two-prime case of Theorem HC of `../hourglass_fixed_cofactor/FIXED_COFACTOR.md`, written and implemented
separately (pure Python + PARI factoring through cypari2; same session, same argument, so it is a second code
path, not an independent proof):

> for a fixed prime power `p^k` (`p ≡ 1 mod 4`), every seven-square configuration with centre root `p^k q^l`
> (`q ≡ 1 mod 4` prime, `q ≠ p`, `l ≥ 1`, primitive at both primes) is found by `hgfix.solve_fixed(p, k)`.

Lines are `(m, n)`, `|m| ≤ k`, `|n| ≤ l`, deviation `p^{2(k−|m|)} q^{2(l−|n|)} Im(π^{(4m)} σ^{(4n)})`. Primitive
configurations have the shapes of round 10: (2a) lines `(k, l)`, `(k, −l)`, `(m, n)`; (2b) lines `(k, l)`, `(k, n₂)`,
`(m₃, l)` with `|n₂| < l`, `|m₃| < k`. The relation is linear in `σ^{4l}`:

- all three `|nᵢ| = l` (shape 2a, third line `(m, ±l)`): `C = ε₁π^{4k} − ε₂π̄^{4k} + ε₃p^{2j}π^{(4m)}` does not depend on
  `q`, and a solution needs `N(prim C) = (q^l)⁴` (Step A);
- otherwise one line has `|n| = l − h`, `h ≥ 1`, and `q^{2h}` divides one of `Re π^{2t}`, `Im π^{2t}`, `1 ≤ t ≤ 2k`
  (Step B (i), (ii)); for each such `q` and `h` the exponent `l` is read off the norm of a primitive part
  (Step B (iii)), or `l = h` when the line has `n = 0`.

## Files and how to run (repository root; each ends with `# matches`)

| script | content | time |
|---|---|---|
| `hgfix.py` | library (`solve_fixed`, exact relation, configuration lists) | |
| `brute_check.py` | brute force: 14 primes `p`, `k ≤ 3`, 13 primes `q`, both `σ`, `l ≤ 3`, all 2a/2b configurations and signs (248 976 relations, none zero), and `solve_fixed` on the same `p^k` | 1 s |
| `control.py` | (1) candidate lemma on 209 664 cases: whenever `q^{2h}` divides the relation, `q` is in the candidate list (456 such cases, 0 outside the list); (2) 3000 planted solutions recovered by the linear step | 1 s |
| `control_e2e.py` | 1500 planted solutions (third line weighted by a rational number) recovered by `solve_fixed` itself, all five sub-shapes (2a 380, 2a all `|n| = l` 183, 2a `n = 0` 160, 2b 474, 2b `n = 0` 303) | 2 s |
| `sweep.py B [lo]` | all prime powers `lo < p^k ≤ B` | `10⁷`: 40 s; `10⁸`: 6 min CPU; `(10⁸, 10⁹]`: 63 min CPU |
| `ci_sweep_0_1e6.txt` | the output of `sweep.py 1000000` (39 275 prime powers, no configuration), compared byte for byte in CI (added on integration, run 15, review z37 §9) | 3 s |

    python3 -I experiments/research-pairing/hourglass_fixed_prime_power/brute_check.py
    python3 -I experiments/research-pairing/hourglass_fixed_prime_power/control.py
    python3 -I experiments/research-pairing/hourglass_fixed_prime_power/control_e2e.py
    python3 -I experiments/research-pairing/hourglass_fixed_prime_power/sweep.py 100000000
    python3 -I experiments/research-pairing/hourglass_fixed_prime_power/sweep.py 1000000000 100000000

## Results (computed, exact)

| run | prime powers `p^k` treated | with a candidate `q` | candidate `(p^k, q)` pairs | fourth-power norms in Step A | exact relation evaluations | configurations |
|---|---|---|---|---|---|---|
| `sweep.py 100000000` (`sweep_0_1e8.txt`) | 2 881 182 (largest `k`: 11) | 745 511 | 791 129 | 0 | 13 029 176 | **0** |
| `sweep.py 1000000000 100000000` (`sweep_1e8_1e9.txt`) | 22 544 120 (largest `k`: 12) | 5 866 724 | 6 240 912 | 0 | 102 933 000 | **0** |

Together: all 25 425 302 prime powers `p^k ≤ 10⁹` with `p ≡ 1 mod 4`. Run times on a shared two-core machine: 12 min
wall (6 min CPU) for the first, 88 min wall (63 min CPU) for the second.

So: **computed, no seven-square configuration with centre root `p^k q^l` when `min(p^k, q^l) ≤ 10⁹`.** (Apply the
sweep to whichever prime power is smaller. A prime `2` or `≡ 3 mod 4` in a centre divides out, so both primes are
`≡ 1 mod 4`; a non-primitive configuration divides down to a primitive one with smaller exponents; a one-prime
centre has none, by the "largest exponent occurs twice" step.)

## Status words

- The reduction (why `solve_fixed` is complete) is a written proof in `FIXED_COFACTOR.md` §§1–3 (Theorem HC),
  tier C: two hostile AI reviews (chkfc, z37), read by no person. The sweeps are exact computations that apply it.
- "No configuration" is a statement about all `q` and all `l` for the listed `p^k`, not about all `p^k`.

## Not done

- No review by a person. No Lean. (On integration, run 15: reviewed by z37, `reviews/review_z37.md`: the reduction
  re-derived, the controls rerun, 13 043 prime powers near `10⁹` re-solved with z37's own code; the sweeps themselves
  were not rerun.)
- The sweep was not cross-checked against `../hourglass_fixed_cofactor/hgm_sweep.c` beyond both returning no
  configuration for prime powers `≤ 10⁷` (the two programs count different things). The hostile check
  (`../hourglass_fixed_cofactor_check/`) compared `solve_fixed` with `solve_M` and with brute force on prime powers
  `≤ 700` with weighted relations; it did not re-run the sweeps.
- Nothing uniform in `p^k`: the two-prime problem for seven squares stays open.
