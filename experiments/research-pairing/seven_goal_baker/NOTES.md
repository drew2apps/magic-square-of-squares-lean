Written by an AI model, not read by a person.

> Integrator's note (run 16): reviewed by separate hostile AI agents: z47 (`reviews/review_z47.md`: 7G-E-1, 7G-E-2, 7G-M-1, 7G-F, 7G-W, 7G-B1–B3 hold; 7G-B5 conditional on a tier-E input; 7G-N are argued remarks; 86 → 54 reproduced one-to-one, 84 − 30 with z41's F2); sentences below that say "not reviewed" or "no reviewer" describe the delivery. Old names: Theorem FC = Theorem HC, (C2) = (HC2) (renamed after review z37). Written by an AI model, not read by a person.

# NOTES: seven_goal_baker (round 13, sub-agent "baker", 28 November 2026)

Tier D. Nothing committed, pushed, posted or sent. No priority is claimed (prior-art search: `BAKER.md` §8).
Question: can Baker's method (linear forms in logarithms) bound the exponents of a seven-square configuration
with centre root `p^k q^l` effectively? Answer in `BAKER.md`: yes for fixed `(p, q)` (explicit, about `10²¹`), no
in terms of `p` alone, no for fixed exponents; nothing archimedean is forced small.

## Files

| file | content | run time |
|---|---|---|
| `BAKER.md` | the note: 7G-B1 … 7G-B6, cited theorems and how they were checked, prior art, not done | |
| `bk.py` | library: exact valuations in `ℤ[i]`, the half-sums `S_q`, `S_p`, order and level of `σ/σ̄` modulo `π`; imports `../hourglass_fixed_prime_power/hgfix.py` | |
| `lte_first_step.py` → `lte_first_step.txt` | 7G-B2: exact formula for `v_π(wⁿ − ζ)`; comparison with Yu's bound for two numbers | 2 s |
| `two_term.py` → `two_term.txt` | 7G-B1 and 7G-B3: valuation patterns of all supports `k, l ≤ 8`; `Im S = 0`, divisibility and size on weighted relations; valuations by exact division | 1 s |
| `trinomial_lower.py` → `trinomial_lower.txt` | 7G-B4: roots of `T` on the circle (exact gcd), the lower bound `1/(8k − 2j)`, the inequality with `z^{12k} − b` | 2 s |
| `yu_numbers.py` → `yu_numbers.txt` | the constants `C_Y(p)`, `K₀(p, q)`, the bound for `l` when only `p` is fixed, the archimedean numbers | < 1 s |
| `fixed_pair_sweep.py` → `fixed_pair_sweep_100.txt` | `hgfix.solve_fixed(p, k)` for 11 primes, `k ≤ 100`, the other primes supplied as `q` | 95 s |

Run from the repository root (each ends with `# matches`):

    python3 -I experiments/research-pairing/seven_goal_baker/lte_first_step.py
    python3 -I experiments/research-pairing/seven_goal_baker/two_term.py
    python3 -I experiments/research-pairing/seven_goal_baker/trinomial_lower.py
    python3 -I experiments/research-pairing/seven_goal_baker/yu_numbers.py
    python3 -I experiments/research-pairing/seven_goal_baker/fixed_pair_sweep.py 100

`trinomial_lower.py` and `yu_numbers.py` use floating point (numpy grid; logarithms printed to 3 digits); the
other three are exact. `trinomial_lower.py` needs numpy and sympy.

## Proved (written out in BAKER.md; read by no person and no reviewer)

- **7G-B1** half-sum identity `S_q = ±c_q q^{4l−2h}`, `S_p = ±c_p p^{4k−2j}`, `c_q c_p ≤ 9p^{2j}q^{2h}`. Depends on Lemmas 1, 2
  of Theorem HC. It is Steps A and B (iii) of Theorem HC rewritten.
- **7G-B2** first step: `2j ≤ ν_p(q) + log(4l)/log p`, `2h ≤ ν_q(p) + log(4k)/log q`; `ν` exact, `p^{ν_p(q)} < q^{D/2}`.
  Lifting-the-exponent lemma.
- **7G-B3** two-term congruence modulo `𝔭^{4k−2j}` with a coefficient of height `≤ log 9 + 2j log p + 2h log q`.
- **7G-B4** `|T(z)| ≥ |z^{12k} − b|/(2π)`; criterion for a root of `T` on the circle; `|T(z)| ≥ 1/(8k − 2j)` otherwise;
  window `p^{2k}/(8k − 2j) ≤ |μ|q^{2l} < 3p^{2k}` for the side families without cyclotomic factor.
- **7G-B5** (given Yu's theorem as quoted from arXiv:2207.14492, Theorem 5.4): inequalities (Y_p), (Y_q) and
  `max(k, l) ≤ K₀(p, q)`; `K₀(5, 13) ≈ 1.43·10²¹`.
- **7G-B6 (a)** (given Yu's theorem): for fixed `p` and side supports a bound for `l`, not for `k`.

## Negative (reasons written in BAKER.md §4, §6; not theorems)

- No archimedean linear form is forced small; the size windows bound a linear form that is not small.
- Nothing bounds `k` in terms of `p` alone; for fixed exponents nothing bounds the primes (rational, not
  integral, points). After HC2 every residual support keeps all prime pairs with `p^k, q^l > 10⁹`.

## Tested / computed (counts are distinct cases)

- `lte_first_step.py`: 840 triples `(p, q, orientation)`, primes below 200; 809 368 cases `(p, q, σ, n, ζ)` for the
  inequality, 202 342 for the exact formula; `ν = 1` in 828 triples, `ν = 2` in 12.
- `two_term.py`: part A 7136 supports (`k, l ≤ 8`), all of one of the three patterns of 7G-B3 (1008 of shape 2b of
  the impossible pattern at each prime); part B 4000 distinct weighted relations (`Im S = 0`, divisibility, size,
  for both half-sums; unweighted half-sums never zero; 191 weighted half-sums are zero, which only weights other
  than ±1 allow); part C 16 416 weighted relations enumerated, 11 640 (relation, side) pairs with a unit weight
  checked by exact division. The congruence itself is a consequence of the valuations: part C tests the
  bookkeeping of 7G-B3, not an independent fact. No relation with weight ±1 occurred (it would be a configuration).
- `trinomial_lower.py`: 264 families (`k ≤ 12`); criterion = exact gcd in all (26 with a root); the bound on grids
  of `32000k` points for 238 families (floating point; smallest quotient 3.16) and exactly at 211 primes (50 218 cases).
- `fixed_pair_sweep.py 100`: 1100 calls, 3046 triples `(p, k, q)` with `H(q) ≥ 1` (largest `H`: 2), 5 010 984 exact
  relation evaluations, 0 fourth-power norms in Step A, **0 configurations**; control 3 of 3 planted solutions with
  `k ≥ 20` found. Statement: for the 55 pairs of primes `≡ 1 (mod 4)` below 100, no configuration with centre root
  `p^k q^l` with `min(k, l) ≤ 100`. It depends on Theorem HC and on `hgfix.solve_fixed` with a supplied list.

## What failed or was cut

- First version of `two_term.py` required weighted half-sums to be non-zero; that is false for weights other than
  ±1 (three terms of different absolute value); the test now applies to the unweighted sums. First part C had
  only 9 cases; replaced by a systematic enumeration.
- First version of `yu_numbers.py` computed `ν_p(q)` for `p ≈ 10⁶` by powers in `ℤ[i]` and did not finish; replaced
  by arithmetic modulo `p⁶` (compared with the exact routine for primes below 200).
- Cut for time: `k ≤ 100` and 11 primes in the sweep (95 s; larger runs were not tried).

## Not done

- No reviewer, no Lean. Yu's paper, Laurent 2008, Bugeaud–Laurent 1996, Bugeaud–Győry 1996 were not opened;
  Yu's and Yamada's statements were read in secondary or primary arXiv sources through a summarising fetch tool
  (`BAKER.md` §7). The constant should be checked against Yu's paper.
- No reduction step for fixed `(p, q)` (the coefficient `c₀` is not fixed).
- The Thue–Mahler remark for fixed `(p, j)` (7G-B6 (b) 3) is a sketch without constants.
- `|μ| = 3` (rounds 10–11) not re-derived. Cyclotomic exceptions: no uniform lower bound.
- Prior-art search bounded: one web search, the local copy of uwe-schwarz's archive (text search), this
  repository; MathSciNet, zbMATH, Zenodo, MathPages, multimagie.com not searched in this session.
