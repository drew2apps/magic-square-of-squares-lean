import MagicSquareOfSquares.NineTwoPrimesPatterns

/-!
# The centre root of a 3×3 magic square of nine distinct squares has three distinct primes `≡ 1 (mod 4)`

**What is proved here.**
* `normalEndgame_holds`: `NormalEndgame` (T2's end game for N9's normalised support), by the 24
  assignments of `X1, X2, S1, S2` to the roles `a, b, c = a + b, d = a − b`: four each by `propA`
  (pattern AA), `bb_false` (BB), `mixed1_false`, `mixed2_false` (mixed-π, eight in all) and
  `mixedS1_false`, `mixedS2_false` (mixed-σ, eight in all). The case list was written by a script
  outside the repository; nothing in it is trusted, since every case is checked by the kernel.
* `centre_three_split` (Theorem T2 with Lemma R1): `ThreeSplitStatement`, i.e. in the formulation of
  `OpenStatement` (nine distinct positive squares with rows, columns and diagonals summing to `t`),
  the root `e` of the centre `e²` has three distinct prime factors `≡ 1 (mod 4)`.

**This proves nothing open.** It is a necessary condition on a hypothetical 3×3 magic square of
nine distinct squares; it does not decide whether one exists, and it changes no count.

**Prior art; what is this repository's.** The statement is not new. That no primitive square has
centre root `p^k q^l` (all exponents) was claimed earlier, with a different written proof (a
genus-one curve, 2-isogeny descents), in the AI-generated, unrefereed archive
github.com/uwe-schwarz/magic-squares-of-squares (`research/prime-support/two-block-exponent-one.md`,
20 August 2026 by its git log; not checked here); MathPages kmath417 claims more than two primes
`≡ 1 (mod 4)` in outline; Voronsbekher's Zenodo preprint (13 August 2026) has `p^k` and `pq` for
seven squares. The written proof formalised here is Theorem T2 of research round 9
(`experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md`, reviewed by a separate
AI agent, z34) on agent N9's set-up (`nine_two_primes/NINE_TWO_PRIMES.md` §1.1–§1.4, reviewed by
z33), with Lemma R1 (`FewSplitPrimes.lean`). This repository's part is the kernel-checked proof.

**Review status.** The formal statements of these six files were audited by a separate hostile AI
agent (z40, `reviews/review_z40.md`: the hypotheses are `OpenStatement`'s, token for token; the
conclusion is three distinct primes `≡ 1 (mod 4)` dividing `e`; holds). Read by no person.

Written by an AI model (Claude, agent L3; docstrings edited after review z40 by the integrator I15c,
an AI model); not read by a person.
-/

namespace MagicSquareOfSquares.NineTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes

theorem fin4_cases : ∀ i : Fin 4, i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by decide

/-- **T2's end game holds (kernel-checked)**: `NormalEndgame`. -/
theorem normalEndgame_holds : NormalEndgame := by
  intro π σ p q hπ hπa hσ hσa hpp hqp hpq hp hq K L A B _ _ hA0 hAK hB0 hBL M hM y h2 h3 _
    i₁ i₂ j₁ j₂ h12 h13 h14 h23 h24 h34 ε₁ ε₂ ε₃ ε₄ hε₁ hε₂ hε₃ hε₄ hX1 hX2 hS1 hS2
  have e1 : ε₁ * ε₁ = 1 := by rcases hε₁ with rfl | rfl <;> norm_num
  have e2 : ε₂ * ε₂ = 1 := by rcases hε₂ with rfl | rfl <;> norm_num
  have e3 : ε₃ * ε₃ = 1 := by rcases hε₃ with rfl | rfl <;> norm_num
  have e4 : ε₄ * ε₄ = 1 := by rcases hε₄ with rfl | rfl <;> norm_num
  rcases fin4_cases i₁ with rfl | rfl | rfl | rfl <;> rcases fin4_cases i₂ with rfl | rfl | rfl | rfl <;>
    rcases fin4_cases j₁ with rfl | rfl | rfl | rfl <;>
    rcases fin4_cases j₂ with rfl | rfl | rfl | rfl
  all_goals first | exact absurd rfl h12 | exact absurd rfl h13 | exact absurd rfl h14 |
    exact absurd rfl h23 | exact absurd rfl h24 | exact absurd rfl h34 | skip
  · -- roles (X1, X2, S1, S2) at positions (0, 1, 2, 3)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₁) * (gW π σ K L K L).im + (ε₃ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h2 + ε₃ * hX1 + ε₃ * hX2)
      have R2 : (gW π σ K L A L).im = (ε₄ * ε₁) * (gW π σ K L K L).im + (-(ε₄ * ε₂)) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h3 + ε₄ * hX1 + (-ε₄) * hX2)
      exact bb_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₁) (sgn_mul hε₃ hε₂) (sgn_mul hε₄ hε₁) (sgn_neg (sgn_mul hε₄ hε₂))
        (by rw [show (ε₃ * ε₁) * (ε₃ * ε₂) * (ε₄ * ε₁) * (-(ε₄ * ε₂)) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (0, 1, 3, 2)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₁) * (gW π σ K L K L).im + (-(ε₃ * ε₂)) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h3 + ε₃ * hX1 + (-ε₃) * hX2)
      have R2 : (gW π σ K L A L).im = (ε₄ * ε₁) * (gW π σ K L K L).im + (ε₄ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h2 + ε₄ * hX1 + ε₄ * hX2)
      exact bb_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₁) (sgn_neg (sgn_mul hε₃ hε₂)) (sgn_mul hε₄ hε₁) (sgn_mul hε₄ hε₂)
        (by rw [show (ε₃ * ε₁) * (-(ε₃ * ε₂)) * (ε₄ * ε₁) * (ε₄ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (0, 2, 1, 3)
      have R1 : (gW π σ K L A L).im = (-(ε₄ * ε₃)) * (gW π σ K L K B).im + (ε₄ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h3 + ε₄ * hX1 + (-ε₄) * hS1)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₃) * (gW π σ K L K B).im + (ε₂ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h2 + ε₂ * hX1 + ε₂ * hS1)
      exact mixedS1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_neg (sgn_mul hε₄ hε₃)) (sgn_mul hε₄ hε₁) (sgn_mul hε₂ hε₃) (sgn_mul hε₂ hε₁)
        (by rw [show (-(ε₄ * ε₃)) * (ε₄ * ε₁) * (ε₂ * ε₃) * (ε₂ * ε₁) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (0, 2, 3, 1)
      have R1 : (gW π σ K L K B).im = (-(ε₃ * ε₄)) * (gW π σ K L A L).im + (ε₃ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h3 + ε₃ * hX1 + (-ε₃) * hS2)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₄) * (gW π σ K L A L).im + (ε₂ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h2 + ε₂ * hX1 + ε₂ * hS2)
      exact mixed1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_neg (sgn_mul hε₃ hε₄)) (sgn_mul hε₃ hε₁) (sgn_mul hε₂ hε₄) (sgn_mul hε₂ hε₁)
        (by rw [show (-(ε₃ * ε₄)) * (ε₃ * ε₁) * (ε₂ * ε₄) * (ε₂ * ε₁) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (0, 3, 1, 2)
      have R1 : (gW π σ K L A L).im = (ε₄ * ε₃) * (gW π σ K L K B).im + (ε₄ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h2 + ε₄ * hX1 + ε₄ * hS1)
      have R2 : (gW π σ K L K 0).im = (-(ε₂ * ε₃)) * (gW π σ K L K B).im + (ε₂ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h3 + ε₂ * hX1 + (-ε₂) * hS1)
      exact mixedS1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₄ hε₃) (sgn_mul hε₄ hε₁) (sgn_neg (sgn_mul hε₂ hε₃)) (sgn_mul hε₂ hε₁)
        (by rw [show (ε₄ * ε₃) * (ε₄ * ε₁) * (-(ε₂ * ε₃)) * (ε₂ * ε₁) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (0, 3, 2, 1)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₄) * (gW π σ K L A L).im + (ε₃ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h2 + ε₃ * hX1 + ε₃ * hS2)
      have R2 : (gW π σ K L K 0).im = (-(ε₂ * ε₄)) * (gW π σ K L A L).im + (ε₂ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h3 + ε₂ * hX1 + (-ε₂) * hS2)
      exact mixed1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₄) (sgn_mul hε₃ hε₁) (sgn_neg (sgn_mul hε₂ hε₄)) (sgn_mul hε₂ hε₁)
        (by rw [show (ε₃ * ε₄) * (ε₃ * ε₁) * (-(ε₂ * ε₄)) * (ε₂ * ε₁) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (1, 0, 2, 3)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₁) * (gW π σ K L K L).im + (ε₃ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h2 + ε₃ * hX2 + ε₃ * hX1)
      have R2 : (gW π σ K L A L).im = (-(ε₄ * ε₁)) * (gW π σ K L K L).im + (ε₄ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h3 + ε₄ * hX2 + (-ε₄) * hX1)
      exact bb_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₁) (sgn_mul hε₃ hε₂) (sgn_neg (sgn_mul hε₄ hε₁)) (sgn_mul hε₄ hε₂)
        (by rw [show (ε₃ * ε₁) * (ε₃ * ε₂) * (-(ε₄ * ε₁)) * (ε₄ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (1, 0, 3, 2)
      have R1 : (gW π σ K L K B).im = (-(ε₃ * ε₁)) * (gW π σ K L K L).im + (ε₃ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h3 + ε₃ * hX2 + (-ε₃) * hX1)
      have R2 : (gW π σ K L A L).im = (ε₄ * ε₁) * (gW π σ K L K L).im + (ε₄ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h2 + ε₄ * hX2 + ε₄ * hX1)
      exact bb_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_neg (sgn_mul hε₃ hε₁)) (sgn_mul hε₃ hε₂) (sgn_mul hε₄ hε₁) (sgn_mul hε₄ hε₂)
        (by rw [show (-(ε₃ * ε₁)) * (ε₃ * ε₂) * (ε₄ * ε₁) * (ε₄ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (1, 2, 0, 3)
      have R1 : (gW π σ K L A L).im = (ε₄ * ε₃) * (gW π σ K L K B).im + (-(ε₄ * ε₁)) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h3 + ε₄ * hS1 + (-ε₄) * hX1)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₃) * (gW π σ K L K B).im + (ε₂ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h2 + ε₂ * hS1 + ε₂ * hX1)
      exact mixedS1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₄ hε₃) (sgn_neg (sgn_mul hε₄ hε₁)) (sgn_mul hε₂ hε₃) (sgn_mul hε₂ hε₁)
        (by rw [show (ε₄ * ε₃) * (-(ε₄ * ε₁)) * (ε₂ * ε₃) * (ε₂ * ε₁) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (1, 2, 3, 0)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₄) * (gW π σ K L A L).im + (-(ε₃ * ε₁)) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h3 + ε₃ * hS2 + (-ε₃) * hX1)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₄) * (gW π σ K L A L).im + (ε₂ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h2 + ε₂ * hS2 + ε₂ * hX1)
      exact mixed1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₄) (sgn_neg (sgn_mul hε₃ hε₁)) (sgn_mul hε₂ hε₄) (sgn_mul hε₂ hε₁)
        (by rw [show (ε₃ * ε₄) * (-(ε₃ * ε₁)) * (ε₂ * ε₄) * (ε₂ * ε₁) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (1, 3, 0, 2)
      have R1 : (gW π σ K L A L).im = (ε₄ * ε₃) * (gW π σ K L K B).im + (ε₄ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h2 + ε₄ * hS1 + ε₄ * hX1)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₃) * (gW π σ K L K B).im + (-(ε₂ * ε₁)) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h3 + ε₂ * hS1 + (-ε₂) * hX1)
      exact mixedS1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₄ hε₃) (sgn_mul hε₄ hε₁) (sgn_mul hε₂ hε₃) (sgn_neg (sgn_mul hε₂ hε₁))
        (by rw [show (ε₄ * ε₃) * (ε₄ * ε₁) * (ε₂ * ε₃) * (-(ε₂ * ε₁)) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (1, 3, 2, 0)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₄) * (gW π σ K L A L).im + (ε₃ * ε₁) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h2 + ε₃ * hS2 + ε₃ * hX1)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₄) * (gW π σ K L A L).im + (-(ε₂ * ε₁)) * (gW π σ K L K L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h3 + ε₂ * hS2 + (-ε₂) * hX1)
      exact mixed1_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₄) (sgn_mul hε₃ hε₁) (sgn_mul hε₂ hε₄) (sgn_neg (sgn_mul hε₂ hε₁))
        (by rw [show (ε₃ * ε₄) * (ε₃ * ε₁) * (ε₂ * ε₄) * (-(ε₂ * ε₁)) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (2, 0, 1, 3)
      have R1 : (gW π σ K L A L).im = (-(ε₄ * ε₃)) * (gW π σ K L K B).im + (ε₄ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h3 + ε₄ * hX2 + (-ε₄) * hS1)
      have R2 : (gW π σ K L K L).im = (ε₁ * ε₃) * (gW π σ K L K B).im + (ε₁ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h2 + ε₁ * hX2 + ε₁ * hS1)
      exact mixedS2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_neg (sgn_mul hε₄ hε₃)) (sgn_mul hε₄ hε₂) (sgn_mul hε₁ hε₃) (sgn_mul hε₁ hε₂)
        (by rw [show (-(ε₄ * ε₃)) * (ε₄ * ε₂) * (ε₁ * ε₃) * (ε₁ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (2, 0, 3, 1)
      have R1 : (gW π σ K L K B).im = (-(ε₃ * ε₄)) * (gW π σ K L A L).im + (ε₃ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h3 + ε₃ * hX2 + (-ε₃) * hS2)
      have R2 : (gW π σ K L K L).im = (ε₁ * ε₄) * (gW π σ K L A L).im + (ε₁ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h2 + ε₁ * hX2 + ε₁ * hS2)
      exact mixed2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_neg (sgn_mul hε₃ hε₄)) (sgn_mul hε₃ hε₂) (sgn_mul hε₁ hε₄) (sgn_mul hε₁ hε₂)
        (by rw [show (-(ε₃ * ε₄)) * (ε₃ * ε₂) * (ε₁ * ε₄) * (ε₁ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (2, 1, 0, 3)
      have R1 : (gW π σ K L A L).im = (ε₄ * ε₃) * (gW π σ K L K B).im + (-(ε₄ * ε₂)) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h3 + ε₄ * hS1 + (-ε₄) * hX2)
      have R2 : (gW π σ K L K L).im = (ε₁ * ε₃) * (gW π σ K L K B).im + (ε₁ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h2 + ε₁ * hS1 + ε₁ * hX2)
      exact mixedS2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₄ hε₃) (sgn_neg (sgn_mul hε₄ hε₂)) (sgn_mul hε₁ hε₃) (sgn_mul hε₁ hε₂)
        (by rw [show (ε₄ * ε₃) * (-(ε₄ * ε₂)) * (ε₁ * ε₃) * (ε₁ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (2, 1, 3, 0)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₄) * (gW π σ K L A L).im + (-(ε₃ * ε₂)) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h3 + ε₃ * hS2 + (-ε₃) * hX2)
      have R2 : (gW π σ K L K L).im = (ε₁ * ε₄) * (gW π σ K L A L).im + (ε₁ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h2 + ε₁ * hS2 + ε₁ * hX2)
      exact mixed2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₄) (sgn_neg (sgn_mul hε₃ hε₂)) (sgn_mul hε₁ hε₄) (sgn_mul hε₁ hε₂)
        (by rw [show (ε₃ * ε₄) * (-(ε₃ * ε₂)) * (ε₁ * ε₄) * (ε₁ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (2, 3, 0, 1)
      have R1 : (gW π σ K L K L).im = (ε₁ * ε₃) * (gW π σ K L K B).im + (ε₁ * ε₄) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h2 + ε₁ * hS1 + ε₁ * hS2)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₃) * (gW π σ K L K B).im + (-(ε₂ * ε₄)) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h3 + ε₂ * hS1 + (-ε₂) * hS2)
      exact propA hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₁ hε₃) (sgn_mul hε₁ hε₄) (sgn_mul hε₂ hε₃) (sgn_neg (sgn_mul hε₂ hε₄)) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (2, 3, 1, 0)
      have R1 : (gW π σ K L K L).im = (ε₁ * ε₃) * (gW π σ K L K B).im + (ε₁ * ε₄) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h2 + ε₁ * hS2 + ε₁ * hS1)
      have R2 : (gW π σ K L K 0).im = (-(ε₂ * ε₃)) * (gW π σ K L K B).im + (ε₂ * ε₄) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h3 + ε₂ * hS2 + (-ε₂) * hS1)
      exact propA hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₁ hε₃) (sgn_mul hε₁ hε₄) (sgn_neg (sgn_mul hε₂ hε₃)) (sgn_mul hε₂ hε₄) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (3, 0, 1, 2)
      have R1 : (gW π σ K L A L).im = (ε₄ * ε₃) * (gW π σ K L K B).im + (ε₄ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h2 + ε₄ * hX2 + ε₄ * hS1)
      have R2 : (gW π σ K L K L).im = (-(ε₁ * ε₃)) * (gW π σ K L K B).im + (ε₁ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h3 + ε₁ * hX2 + (-ε₁) * hS1)
      exact mixedS2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₄ hε₃) (sgn_mul hε₄ hε₂) (sgn_neg (sgn_mul hε₁ hε₃)) (sgn_mul hε₁ hε₂)
        (by rw [show (ε₄ * ε₃) * (ε₄ * ε₂) * (-(ε₁ * ε₃)) * (ε₁ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (3, 0, 2, 1)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₄) * (gW π σ K L A L).im + (ε₃ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h2 + ε₃ * hX2 + ε₃ * hS2)
      have R2 : (gW π σ K L K L).im = (-(ε₁ * ε₄)) * (gW π σ K L A L).im + (ε₁ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h3 + ε₁ * hX2 + (-ε₁) * hS2)
      exact mixed2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₄) (sgn_mul hε₃ hε₂) (sgn_neg (sgn_mul hε₁ hε₄)) (sgn_mul hε₁ hε₂)
        (by rw [show (ε₃ * ε₄) * (ε₃ * ε₂) * (-(ε₁ * ε₄)) * (ε₁ * ε₂) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (3, 1, 0, 2)
      have R1 : (gW π σ K L A L).im = (ε₄ * ε₃) * (gW π σ K L K B).im + (ε₄ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L A L).im)) * e4 - ε₄ * hS2 + ε₄ * h2 + ε₄ * hS1 + ε₄ * hX2)
      have R2 : (gW π σ K L K L).im = (ε₁ * ε₃) * (gW π σ K L K B).im + (-(ε₁ * ε₂)) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h3 + ε₁ * hS1 + (-ε₁) * hX2)
      exact mixedS2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₄ hε₃) (sgn_mul hε₄ hε₂) (sgn_mul hε₁ hε₃) (sgn_neg (sgn_mul hε₁ hε₂))
        (by rw [show (ε₄ * ε₃) * (ε₄ * ε₂) * (ε₁ * ε₃) * (-(ε₁ * ε₂)) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (3, 1, 2, 0)
      have R1 : (gW π σ K L K B).im = (ε₃ * ε₄) * (gW π σ K L A L).im + (ε₃ * ε₂) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K B).im)) * e3 - ε₃ * hS1 + ε₃ * h2 + ε₃ * hS2 + ε₃ * hX2)
      have R2 : (gW π σ K L K L).im = (ε₁ * ε₄) * (gW π σ K L A L).im + (-(ε₁ * ε₂)) * (gW π σ K L K 0).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h3 + ε₁ * hS2 + (-ε₁) * hX2)
      exact mixed2_false hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₃ hε₄) (sgn_mul hε₃ hε₂) (sgn_mul hε₁ hε₄) (sgn_neg (sgn_mul hε₁ hε₂))
        (by rw [show (ε₃ * ε₄) * (ε₃ * ε₂) * (ε₁ * ε₄) * (-(ε₁ * ε₂)) = -(ε₁ * ε₁ * (ε₂ * ε₂) * (ε₃ * ε₃) * (ε₄ * ε₄)) by ring, e1, e2, e3, e4]; norm_num) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (3, 2, 0, 1)
      have R1 : (gW π σ K L K L).im = (ε₁ * ε₃) * (gW π σ K L K B).im + (-(ε₁ * ε₄)) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h3 + ε₁ * hS1 + (-ε₁) * hS2)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₃) * (gW π σ K L K B).im + (ε₂ * ε₄) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h2 + ε₂ * hS1 + ε₂ * hS2)
      exact propA hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_mul hε₁ hε₃) (sgn_neg (sgn_mul hε₁ hε₄)) (sgn_mul hε₂ hε₃) (sgn_mul hε₂ hε₄) R1 R2
  · -- roles (X1, X2, S1, S2) at positions (3, 2, 1, 0)
      have R1 : (gW π σ K L K L).im = (-(ε₁ * ε₃)) * (gW π σ K L K B).im + (ε₁ * ε₄) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K L).im)) * e1 - ε₁ * hX1 + ε₁ * h3 + ε₁ * hS2 + (-ε₁) * hS1)
      have R2 : (gW π σ K L K 0).im = (ε₂ * ε₃) * (gW π σ K L K B).im + (ε₂ * ε₄) * (gW π σ K L A L).im :=
        mul_left_cancel₀ hM (by linear_combination (-(M * (gW π σ K L K 0).im)) * e2 - ε₂ * hX2 + ε₂ * h2 + ε₂ * hS2 + ε₂ * hS1)
      exact propA hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL (sgn_neg (sgn_mul hε₁ hε₃)) (sgn_mul hε₁ hε₄) (sgn_mul hε₂ hε₃) (sgn_mul hε₂ hε₄) R1 R2

/-- **Theorem T2 with Lemma R1 (kernel-checked).** In a 3×3 magic square of nine distinct positive
squares (the conditions of `OpenStatement`), the root `e` of the centre `e²` has at least three
distinct prime factors `≡ 1 (mod 4)`. A necessary condition on a hypothetical square; it does not
decide whether one exists. No primitivity is assumed. Not new: claimed earlier (AI-generated,
unrefereed) in github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026; the proof formalised
is round 9's (review z34) on N9's set-up (review z33). -/
theorem centre_three_split : ThreeSplitStatement :=
  threeSplit_of_endgame normalEndgame_holds

/-- The same, stated with the hypotheses of `FewSplitPrimes.centre_of_magic_square`. -/
theorem centre_of_magic_square_three {m : Fin 3 → Fin 3 → ℕ} {t : ℕ} (hinj : m.Injective2)
    (hsq : ∀ i j, 0 < m i j ∧ IsSquare (m i j)) (hrow : ∀ i, ∑ j, m i j = t)
    (hcol : ∀ j, ∑ i, m i j = t) (hdiag : m 0 0 + m 1 1 + m 2 2 = t)
    (hanti : m 0 2 + m 1 1 + m 2 0 = t) {e : ℕ} (he : m 1 1 = e ^ 2) :
    ∃ p q r : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ r % 4 = 1 ∧
      p ≠ q ∧ p ≠ r ∧ q ≠ r ∧ p ∣ e ∧ q ∣ e ∧ r ∣ e :=
  centre_three_split m t hinj hsq hrow hcol hdiag hanti e he

end MagicSquareOfSquares.NineTwoPrimes

#print axioms MagicSquareOfSquares.NineTwoPrimes.normalEndgame_holds
#print axioms MagicSquareOfSquares.NineTwoPrimes.centre_three_split
#print axioms MagicSquareOfSquares.NineTwoPrimes.centre_of_magic_square_three
