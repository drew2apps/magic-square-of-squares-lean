# NOTES: hourglass_long_shots

Written by an AI model, not read by a person. Sub-agent `ff`, 28 November 2026 (round 11, "far-fetched routes"
for seven squares with centre root `p^k q^l`). Reviewed in run 15 by a separate hostile AI agent (z38, `reviews/review_z38.md`):
the written proofs hold (tier C), the counts are tier D (reproduced exactly). Names changed after z38 (old names in
parentheses): Theorem HgCyc (C), Corollary HgCyc1 (C1), Lemmas HgT (T), HgQ4 (Q); the scripts keep the old names. No existing repository file was
changed; nothing was sent or published. The two-prime theorem for seven squares is still not proved.

## Files

| file | what it is |
|---|---|
| `LONG_SHOTS.md` | the note: counts per route, Theorem HgCyc, Corollary HgCyc1, Lemmas HgT and HgQ4 with proofs, the curves of route 2, dead ends, what was not done |
| `lslib.py` | exact helpers (Gaussian integers, formal polynomials, parser of the round-10 residual lists, normal form of a side support with a formal check of the identity); no PARI |
| `cyclo_sizes.py` / `.txt` | Theorem HgCyc applied to all side families with `K ≤ 16`; exact checks of its ingredients; counts of residual supports closed (sympy for gcd and division in `ℤ[z]`; no PARI) |
| `side_search.py` / `.txt` | exact search, uniform in the second prime and its exponent: is `U` ever `μ·unit·Y^{4L}`? (no PARI) |
| `curves_pari.py` / `.txt` | route 2: the hyperelliptic quotient curves `y² = D(c)` of the four residual side families, points of small height, simplicity of the Jacobians, irreducibility of the cofactors (PARI through cypari2) |
| `input_residual_k6_l6.txt`, `input_residual_k16_l1.txt`, `input_residual_k10_l2.txt` | inputs: the residual lists of the round-10 folder `seven_two_primes`, copied unchanged (that folder is not in this repository copy) |

## How to run (from the repository root; each ends with `# matches`)

    python3 -I experiments/research-pairing/hourglass_long_shots/cyclo_sizes.py     # 1 s
    python3 -I experiments/research-pairing/hourglass_long_shots/curves_pari.py     # 4 s
    python3 -I experiments/research-pairing/hourglass_long_shots/side_search.py     # 18 s

## Proved (written proofs in `LONG_SHOTS.md`; dependencies)

- **Theorem HgCyc** (side family with a cyclotomic common factor `G` of `P`, `P*`, degree `d`, cofactor of coefficient
  sum `L₁`): `q^{2L} ≤ L₁p^{2K−d}`, hence `p^{8g+d−2K} ≤ 4L₁` (`e₁ = +1`) or `p^{4g+d−2K} ≤ 2L₁` (`e₁ = −1`). Depends on the
  identity (X) of round 9/10 (Lemma X, tier D; the formal identity is re-verified here for 178 sign patterns),
  on the root-of-unity statement in the proof of Theorem HgSide(d) of round 10, and on unique factorisation in `ℤ[i]`.
- **Corollary HgCyc1**: the families `(4g, 3g, +1, ±1)` and `(5g, 3g, −1, +1)` have no solution, for all `g ≥ 1` and all
  exponents `L` of the other prime (two polynomial factorisations, checked with sympy).
- **Lemma HgT**: `v₃(μ) ≤ 1` for `e₁ = +1` (so the residual twist is exactly `μ = ±3`), `3 ∤ μ` for `e₁ = −1`.
  **Lemma HgQ4**: `μ` is a fourth power modulo `p`.

## Computed (scripts applying the proved statements)

- 54 families with `K ≤ 16` have `d ≥ 1`; in 41 the exponent of Theorem HgCyc is positive and the bound on `p` is below
  5 (no prime left; the finite-check branch was never entered); 13 are not covered.
- Of the 153 residual supports for `k, l ≤ 6`: **22 closed** (all side: third vector `(3, ±l)` with `k = 4`,
  `l = 2..6`; with `k = 5`, `l = 1..6`; and the mirrors). **131 remain: 53 interior, 24 side, 54 of shape 2b.**
  Strip `l = 1`, `k ≤ 16`: 7 of 32 closed (one already by Theorem Hg41). Strip `l ≤ 2`, `k ≤ 10`: 8 of 24 side supports.
- Computed (PARI): `D(c)` squarefree, irreducible; rational points of `y² = D(c)` of height `≤ 10⁵` are at
  `c ∈ {−1, 0, ±1/2, 1}` only; the Jacobians of `y² = D`, `2(1−c)D`, `2(1+c)D`, `(1−c²)D` are simple over `ℚ` (Frobenius
  polynomial irreducible modulo 7 and 13) for the four families; for all 480 families with `K ≤ 16` the cofactor
  `P/gcd(P, P*)` is irreducible over `ℚ` and `ℚ(i)`.

## Tested (experiments, exact arithmetic)

- `cyclo_sizes.py` part 3: 9384 cases (family, prime `p ≤ 400`, orientation), 0 failures, of: `N_c ∈ ℤ`, `U = N_cU'`,
  `|U'| ≤ L₁p^{2K−d}`, `N_c |` content, `Im U`/`Re U` formulas, Lemma HgT.
- `side_search.py`: 1 262 712 cases (264 families `K ≤ 12`, 4783 primes `p < 10⁵`) and 1 328 720 cases (the four
  residual families, 332 180 primes `p < 10⁷`): `U` is never `μ·unit·Y^{4L}`. Content of `U` is 1 or 3 in all of the
  latter. 11 400 cases of the congruence behind Lemma HgQ4.
- `curves_pari.py` part 1: 844 cases of `|U|² = p^{4K}D(c)`.
- There is no solution to test a proof on; the tests are of intermediate identities and of the conclusion.

## What failed or was dropped (details in `LONG_SHOTS.md` §1.3, §2–§5)

- Bilu–Hanrot–Voutier: no term of a Lucas sequence is forced to lack a primitive divisor; removes 0 supports.
- Ljunggren/Mann: nothing beyond the cyclotomic factor that Theorem HgCyc uses.
- Route 2: no elliptic quotient exists for the hyperelliptic quotients tried (Jacobians simple); no rank can
  be computed with PARI for genus 4 to 6; no Chabauty.
- Route 3: the congruences at one prime are exhausted after Lemmas HgA and HgB of round 10; no second inequality.
- Route 4: Bennett–Ellenberg–Ng (`A⁴ + B² = Cⁿ`) removes a sub-case only, no whole support (by citation).
- Route 5: one heuristic paragraph; no conditional theorem.

## Not done

- Nothing for the 53 interior and 54 2b supports. Nothing beyond `μ = ±3`, Lemma HgQ4 and the search for the 24
  side supports (families `(5,4)`, `(6,5)`).
- Reviewed in run 15 by a separate hostile AI agent (z38: the written proofs hold); no Lean; no prior-art search for
  Theorem HgCyc, Lemma HgT, Lemma HgQ4 (no novelty is claimed). Web: only Ellenberg's arXiv abstract (math/0311497)
  and Bennett's PDF of Bennett–Ellenberg–Ng were opened; Bilu–Hanrot–Voutier, Ljunggren, Mann, Darmon–Merel,
  Bennett–Skinner are cited from memory.
- `LONG_SHOTS.md` §3 (the identity `N = r·D̄₀'` for 2b) was derived by hand for one support, without a script.
- The round-10 inputs (Lemma X, Theorem HgSide, Theorem Hgl1, the support classification S2) were used, not re-proved.
