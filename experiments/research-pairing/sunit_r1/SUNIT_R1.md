# Theorem S1: the centre root is not a prime power (and the three circle points never have rank 1)

Written by an AI model, not read by a person. Tier C: a written proof, reviewed by a separate AI agent (z27, run 14:
holds; one unstated step and one remark completed below). Derived by the coordinator on 27 November 2026. Not the
Theorem S1 of `SELMER_SQUARE.md`. Its corollary for prime-power centre roots is Lemma R1 of run 13 (review z22,
`reviews/review_z22.md` §5, recorded in `sunit_theorem/NOTES.md`), proved there by a `p`-adic valuation count and
kernel-checked in Lean since run 14 by that route (`MagicSquareOfSquares/FewSplitPrimes.lean`, tier A); the proof
below is different (Gauss's lemma in `ℤ[i][Z]`) and gives the statement for any `ξ/ξ̄`, which is not in Lean. The only
ingredient is unique factorisation in `ℤ[i]`.

Notation of `SUNIT_THEOREM.md` (round 7): a seven-square configuration is `c = e²`, `c ± a`, `c ± b`, `c ± (a + b)`, all
squares, `a`, `b`, `a + b` non-zero, in the scaling where the seven integers have no common square factor.
For `x ∈ {a, b, a + b}`: `e² − x = s_x²`, `e² + x = t_x²`, `g_x = t_x + i·s_x` (norm `2e²`), `y_x = g_x²/(2e²)`,
`Re y_x = x/e²`. A 3×3 magic square of nine distinct squares contains such a configuration.

**Theorem S1.** There is no seven-square configuration in which `y_a/i`, `y_b/i`, `y_{a+b}/i` are, up to sign, powers of
one number `μ = ξ/ξ̄`, `ξ` a Gaussian integer of norm greater than 1 and prime to its conjugate. In particular:
**no seven-square configuration, hence no 3×3 magic square of nine distinct squares, has a centre `e²` with `e` a
prime power** (more generally with `e` divisible by only one prime `≡ 1 (mod 4)`).

*Proof.* Suppose `y_x = ε_x·i·μ^{n_x}` with `ε_x = ±1` and integers `n_x`. Then `x/e² = Re y_x = −ε_x·(μ^{n_x} − μ^{−n_x})/(2i)`,
and `n_x ≠ 0` because `x ≠ 0`. Replacing `(ε_x, n_x)` by `(−ε_x, −n_x)` we may take `n_x > 0`. The relation
`a + b = (a + b)` becomes `P(μ) = 0` for the Laurent polynomial

    P(Z) = ε_a(Z^{n_a} − Z^{−n_a}) + ε_b(Z^{n_b} − Z^{−n_b}) − ε_c(Z^{n_c} − Z^{−n_c}),      c := a + b.

`P` is not zero: its part of positive degree is a sum of three monomials `±Z^n`, which cannot cancel completely.
Let `N` be the largest exponent that survives. Since `P(1/Z) = −P(Z)`, the coefficient of `Z^{−N}` is minus that of
`Z^N`, so `Q(Z) = Z^N·P(Z)` is a polynomial with integer coefficients whose constant term `Q(0)` is a non-zero
integer of absolute value at most 3 (a sum of at most three terms `±1`).
`Q(ξ/ξ̄) = 0`. The polynomial `ξ̄·Z − ξ` is primitive in `ℤ[i][Z]` (`ξ` and `ξ̄` are coprime) and has the root `ξ/ξ̄`, so
by Gauss's lemma it divides `Q` in `ℤ[i][Z]`. Hence `ξ` divides `Q(0)` in `ℤ[i]`, so `N(ξ)` divides `Q(0)² ∈ {1, 4, 9}`.
But `ξ` is prime to `ξ̄`, so `N(ξ)` is a product of primes `≡ 1 (mod 4)`, at least 5. Contradiction.

Prime-power case. If `p` is the only prime `≡ 1 (mod 4)` dividing `e`, then (step 1 of `sunit_theorem/SUNIT_THEOREM.md`, with the prime 2 added in run 13 as in `sunit_theorem/NOTES.md`
and review z22 §6: `e` is odd and all its primes are `≡ 1 (mod 4)`) `e = p^k`, and with `π` a
Gaussian prime above `p`: `g_x = unit·(1 + i)·π^j·π̄^{2k−j}`, so `y_x = ±i·(π/π̄)^{2(j−k)}`. Take `ξ = π`. ∎

Remarks.
- The rank form. By step 1, every `y_x/i` lies in `±Γ₀`, `Γ₀ = ⟨π_j/π̄_j⟩` (`π_j` above the primes of `e`), a free
  abelian group. If `y_a, y_b, y_c` and `i` generated a group of rank at most 1, the images of the `y_x/i` in `Γ₀`
  would lie in one cyclic subgroup `⟨μ⟩`, and `μ = ξ/ξ̄` with `ξ = ∏ π_j^{m_j}` (a negative exponent written as a
  power of `π̄_j`), prime to `ξ̄`; rank 0 would give `y_x = ±i`, `x = 0`. So the three circle points generate, modulo
  torsion, a group of rank at least 2. This uses `y_x ∈ ±iΓ₀`; the theorem as stated treats the coset `±i` only.
- Prior art (corrected in run 15 by the integrator I15a, an AI model, after review z35): the prime-power statement
  is in V. Voronsbekher's Zenodo preprint (doi:10.5281/zenodo.21910218, 13 August 2026, unrefereed), for seven
  squares, by `p`-adic valuations (as described by a second source); in this repository it is Lemma R1 of run 13
  (review z22), kernel-checked since run 14. Reviews z22 and z27 had found no outside source. The rank statement is
  implied by the claim of github.com/uwe-schwarz/magic-squares-of-squares (`hourglass-sunit.md` §4, 20 August 2026
  by its git log; AI-generated, unrefereed, not checked here) that no relation among three distinct offsets is
  orientation-coherent; the proof here (Gauss's lemma) is different. MathPages kmath417 argues, by a case analysis
  given partly in outline, that the centre of a nine-square magic square is not a sum of two squares in at most four ways; that covers `p^k` for `k ≤ 4` and `pq`
  for nine squares, not `p^k` in general and not the seven-square configuration.
- The same proof shows more: `ε_a sin(n_a ψ) + ε_b sin(n_b ψ) = ε_c sin(n_c ψ)` has no solution in non-zero integers
  when `e^{iψ} = ξ/ξ̄` as above. No size condition on `k` or `p` is used.

Check (`s1_check.py`, a consistency test, not part of the proof): for `p ∈ {5, 13, 17, 29, 37, 41}` and all `k` with
`p^k < 10^9`, the list of all `x` with `e² ± x` squares contains no triple with `x_1 + x_2 = x_3`.

Independent check (review z27, `experiments/referee_z27/indep_two_primes.py`): for `e = p^k`, `p < 200`, `k ≤ 6`, the
deviation sets by Gaussian factorisation, by Cornacchia's algorithm and (for `e ≤ 3·10⁵`) by brute force agree and
have no relation.
