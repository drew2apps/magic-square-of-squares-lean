import MagicSquareOfSquares.NineTwoPrimes

/-!
# Nine squares, two primes: the statement and its reduction to a normalised end game

**The statement** (`ThreeSplitStatement`, in the formulation of `OpenStatement` used by
`FewSplitPrimes.centre_of_magic_square`): the centre root `e` of a 3×3 magic square of nine distinct
positive squares has at least three distinct prime factors `≡ 1 (mod 4)`. This is Theorem T2 of
`experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md` together with Lemma R1
(`FewSplitPrimes.lean`). It is not proved in this file; it is proved, from this file's reduction, in
`NineTwoPrimesFinal.lean` (`centre_three_split`). The statement is not new; for its prior art see
`NineTwoPrimesFinal.lean`.

**What is proved here** (`threeSplit_of_endgame`): `ThreeSplitStatement` follows from
`NormalEndgame`, the statement that no four integers `y₀, y₁, y₂ = y₀ + y₁, y₃ = y₀ − y₁` with
pairwise distinct absolute values are, in some order, `±M Im(π^(2K) σ^(2L))`,
`±M Im(π^(2K) σ̄^(2L))`, `±M Im(π^(2K) σ^(2B) σ̄^(2(L−B)))` and
`±M Im(π^(2A) π̄^(2(K−A)) σ^(2L))` (`0 < A < K`, `0 < B < L`, `K`, `L` even, `M ≠ 0`; split
primes `p = π π̄ ≠ q = σ σ̄`), i.e. N9's four vectors `X1 = (k, l)`, `X2 = (k, −l)`, `S1 = (k, β)`,
`S2 = (α, l)` of `NINE_TWO_PRIMES.md` §1.4. `NormalEndgame` is what T2's §2–§6 (Lemma X, Lemma H,
patterns BB, mixed, AA) claim to prove; it is proved in `NineTwoPrimesFinal.lean`
(`normalEndgame_holds`), not in this file.

The reduction:
* `four_lines_of_isMSS`: a magic square of nine distinct squares gives the four lines
  `e² ∓ x`, `e² ∓ y`, `e² ∓ (x + y)`, `e² ∓ (x − y)` of squares (`FourLines`, with `x = a² − e²`,
  `y = c² − e²`; the deviations have pairwise distinct non-zero absolute values).
* `no_four_lines` (strong induction on `|e|`): if at most two primes `≡ 1 (mod 4)` divide `e`:
  with at most one, Lemma R1 (`false_of_le_one_split`); with two, `p` and `q`, if `p ∣ e` and
  `p² ∣ x, y` the square is divided by `p²` (`four_lines_descend`), and otherwise (`core_two`) the
  parametrisation (`line_form`), the support (`support`) and the normalisation of the four vectors
  (`norm_S1`, `norm_S2`, `corner_cls`) give the hypotheses of `NormalEndgame`. This is how the
  common factor is handled: N9 §1.1 divides by the gcd of the nine roots; here only
  "not (`p ∣ e` and `p² ∣ x` and `p² ∣ y`)" is reached, which is all that §1.4 uses.

**This proves nothing open**: this file proves the implication `NormalEndgame → ThreeSplitStatement`;
`ThreeSplitStatement` is only a necessary condition on a hypothetical magic square.

Written by an AI model (Claude, agent L3); not read by a person.
-/

namespace MagicSquareOfSquares.NineTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes

/-- **The statement (Theorem T2 with Lemma R1)**, proved in `NineTwoPrimesFinal.lean`. In the formulation of
`OpenStatement` (nine distinct positive squares, rows, columns and diagonals with sum `t`): the
centre root `e` has three distinct prime factors `≡ 1 (mod 4)`. -/
def ThreeSplitStatement : Prop :=
  ∀ (m : Fin 3 → Fin 3 → ℕ) (t : ℕ), m.Injective2 → (∀ i j, 0 < m i j ∧ IsSquare (m i j)) →
    (∀ i, ∑ j, m i j = t) → (∀ j, ∑ i, m i j = t) → m 0 0 + m 1 1 + m 2 2 = t →
    m 0 2 + m 1 1 + m 2 0 = t → ∀ e : ℕ, m 1 1 = e ^ 2 →
    ∃ p q r : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ r % 4 = 1 ∧
      p ≠ q ∧ p ≠ r ∧ q ≠ r ∧ p ∣ e ∧ q ∣ e ∧ r ∣ e

/-- **The normalised end game (T2's §2–§6)**, proved in `NineTwoPrimesFinal.lean`. For split primes
`p = π π̄ ≠ q = σ σ̄`, even `K`, `L`, `0 < A < K`, `0 < B < L`, `M ≠ 0`: there are no `y₀, …, y₃`
with `y₂ = y₀ + y₁`, `y₃ = y₀ − y₁`, pairwise distinct absolute values, which in some order
(`i₁, i₂, j₁, j₂`) are `±M Im gW(K, L)`, `±M Im gW(K, 0)`, `±M Im gW(K, B)`, `±M Im gW(A, L)`.
The hypotheses `Even K`, `Even L` and the distinctness of the absolute values are not used by its
proof (`normalEndgame_holds`). -/
def NormalEndgame : Prop :=
  ∀ (π σ : GaussianInt) (p q : ℕ), Prime π → ¬Associated π (star π) → Prime σ →
    ¬Associated σ (star σ) → p.Prime → q.Prime → p ≠ q →
    ((p : ℤ) : GaussianInt) = π * star π → ((q : ℤ) : GaussianInt) = σ * star σ →
    ∀ (K L A B : ℕ), Even K → Even L → 0 < A → A < K → 0 < B → B < L →
    ∀ (M : ℤ), M ≠ 0 → ∀ (y : Fin 4 → ℤ), y 2 = y 0 + y 1 → y 3 = y 0 - y 1 →
    (∀ i j, i ≠ j → y i ≠ y j ∧ y i ≠ -y j) →
    ∀ (i₁ i₂ j₁ j₂ : Fin 4), i₁ ≠ i₂ → i₁ ≠ j₁ → i₁ ≠ j₂ → i₂ ≠ j₁ → i₂ ≠ j₂ → j₁ ≠ j₂ →
    ∀ (ε₁ ε₂ ε₃ ε₄ : ℤ), (ε₁ = 1 ∨ ε₁ = -1) → (ε₂ = 1 ∨ ε₂ = -1) → (ε₃ = 1 ∨ ε₃ = -1) →
    (ε₄ = 1 ∨ ε₄ = -1) →
    y i₁ = ε₁ * (M * (gW π σ K L K L).im) → y i₂ = ε₂ * (M * (gW π σ K L K 0).im) →
    y j₁ = ε₃ * (M * (gW π σ K L K B).im) → y j₂ = ε₄ * (M * (gW π σ K L A L).im) → False

/-- The four lines through the centre `e²`: `e² ∓ x`, `e² ∓ y`, `e² ∓ (x + y)`, `e² ∓ (x − y)` are
squares, and `x`, `y`, `x + y`, `x − y` have pairwise distinct non-zero absolute values. -/
def FourLines (e x y : ℤ) : Prop :=
  (∃ P Q : ℤ, e ^ 2 - x = P ^ 2 ∧ e ^ 2 + x = Q ^ 2) ∧
  (∃ P Q : ℤ, e ^ 2 - y = P ^ 2 ∧ e ^ 2 + y = Q ^ 2) ∧
  (∃ P Q : ℤ, e ^ 2 - (x + y) = P ^ 2 ∧ e ^ 2 + (x + y) = Q ^ 2) ∧
  (∃ P Q : ℤ, e ^ 2 - (x - y) = P ^ 2 ∧ e ^ 2 + (x - y) = Q ^ 2) ∧
  x ≠ 0 ∧ y ≠ 0 ∧ x + y ≠ 0 ∧ x - y ≠ 0 ∧
  (x ≠ y ∧ x ≠ -y) ∧ (x ≠ x + y ∧ x ≠ -(x + y)) ∧ (x ≠ x - y ∧ x ≠ -(x - y)) ∧
  (y ≠ x + y ∧ y ≠ -(x + y)) ∧ (y ≠ x - y ∧ y ≠ -(x - y)) ∧
  (x + y ≠ x - y ∧ x + y ≠ -(x - y))

/-! ### Small lemmas -/

/-- If `e² = p^K X` with `p ∤ X`, then `K` is even. -/
theorem even_of_sq_eq {p : ℕ} (hp : p.Prime) {K : ℕ} {e X : ℤ} (hX : ¬(p : ℤ) ∣ X)
    (h : e ^ 2 = (p : ℤ) ^ K * X) : Even K := by
  have : Fact p.Prime := ⟨hp⟩
  have hX0 : X.natAbs ≠ 0 := by
    intro h0
    exact hX (by rw [Int.natAbs_eq_zero.mp h0]; exact dvd_zero _)
  have hXp : ¬p ∣ X.natAbs := fun hd => hX (Int.natCast_dvd.mpr hd)
  have h' : e.natAbs ^ 2 = p ^ K * X.natAbs := by
    have := congrArg Int.natAbs h
    rw [Int.natAbs_pow, Int.natAbs_mul, Int.natAbs_pow] at this
    exact this
  have h2 := congrArg (padicValNat p) h'
  rw [padicValNat.pow,
    padicValNat.mul (pow_ne_zero _ hp.ne_zero) hX0, padicValNat.prime_pow,
    padicValNat.eq_zero_of_not_dvd hXp] at h2
  exact ⟨padicValNat p e.natAbs, by omega⟩

/-- Dividing a line by `p²`. -/
theorem line_descend {p : ℤ} (hp : Prime p) {e' z z' : ℤ} (hz : z = p ^ 2 * z')
    (h : ∃ P Q : ℤ, (p * e') ^ 2 - z = P ^ 2 ∧ (p * e') ^ 2 + z = Q ^ 2) :
    ∃ P Q : ℤ, e' ^ 2 - z' = P ^ 2 ∧ e' ^ 2 + z' = Q ^ 2 := by
  obtain ⟨P, Q, h1, h2⟩ := h
  subst hz
  have hp2 : (p ^ 2 : ℤ) ≠ 0 := pow_ne_zero 2 hp.ne_zero
  obtain ⟨P', rfl⟩ : p ∣ P := hp.dvd_of_dvd_pow (show p ∣ P ^ 2 from
    ⟨p * (e' ^ 2 - z'), by rw [← h1]; ring⟩)
  obtain ⟨Q', rfl⟩ : p ∣ Q := hp.dvd_of_dvd_pow (show p ∣ Q ^ 2 from
    ⟨p * (e' ^ 2 + z'), by rw [← h2]; ring⟩)
  refine ⟨P', Q', mul_left_cancel₀ hp2 ?_, mul_left_cancel₀ hp2 ?_⟩
  · linear_combination h1
  · linear_combination h2

/-- **Dividing the square by `p²`** (`p ∣ e`, `p² ∣ x`, `p² ∣ y`). -/
theorem four_lines_descend {p : ℤ} (hp : Prime p) {e' x' y' : ℤ}
    (h : FourLines (p * e') (p ^ 2 * x') (p ^ 2 * y')) : FourLines e' x' y' := by
  obtain ⟨l0, l1, l2, l3, hx, hy, hs, hd, d01, d02, d03, d12, d13, d23⟩ := h
  refine ⟨line_descend hp rfl l0, line_descend hp rfl l1, line_descend hp (by ring) l2,
    line_descend hp (by ring) l3, fun h0 => hx (by linear_combination p ^ 2 * h0),
    fun h0 => hy (by linear_combination p ^ 2 * h0),
    fun h0 => hs (by linear_combination p ^ 2 * h0),
    fun h0 => hd (by linear_combination p ^ 2 * h0),
    ⟨fun h0 => d01.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d01.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d02.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d02.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d03.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d03.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d12.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d12.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d13.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d13.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d23.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d23.2 (by linear_combination p ^ 2 * h0)⟩⟩

theorem dist_symm {u v : ℤ} (h : u ≠ v ∧ u ≠ -v) : v ≠ u ∧ v ≠ -u :=
  ⟨fun h0 => h.1 h0.symm, fun h0 => h.2 (by rw [h0, neg_neg])⟩

/-- Pairwise distinctness of four values, from the six pairs. -/
theorem hdist_of_pairs (y : Fin 4 → ℤ) (h01 : y 0 ≠ y 1 ∧ y 0 ≠ -y 1)
    (h02 : y 0 ≠ y 2 ∧ y 0 ≠ -y 2) (h03 : y 0 ≠ y 3 ∧ y 0 ≠ -y 3)
    (h12 : y 1 ≠ y 2 ∧ y 1 ≠ -y 2) (h13 : y 1 ≠ y 3 ∧ y 1 ≠ -y 3)
    (h23 : y 2 ≠ y 3 ∧ y 2 ≠ -y 3) : ∀ i j, i ≠ j → y i ≠ y j ∧ y i ≠ -y j := by
  intro i j hij
  fin_cases i <;> fin_cases j <;>
    first | exact absurd rfl hij | assumption | exact dist_symm (by assumption)

/-- Two indices other than two given distinct ones. -/
theorem two_others : ∀ j₁ j₂ : Fin 4, j₁ ≠ j₂ →
    ∃ i₁ i₂ : Fin 4, i₁ ≠ i₂ ∧ i₁ ≠ j₁ ∧ i₁ ≠ j₂ ∧ i₂ ≠ j₁ ∧ i₂ ≠ j₂ := by
  decide

/-- Normal form of `S1`: `a ∈ {0, K}`, `0 < b < L` gives `±M Im gW(K, B)`, `0 < B < L`. -/
theorem norm_S1 (π σ : GaussianInt) {K L a b : ℕ} (ha : a = 0 ∨ a = K) (hb0 : 0 < b)
    (hbL : b < L) {τ : ℤ} (hτ : τ = 1 ∨ τ = -1) (M : ℤ) :
    ∃ (B : ℕ) (ε : ℤ), 0 < B ∧ B < L ∧ (ε = 1 ∨ ε = -1) ∧
      τ * M * (gW π σ K L a b).im = ε * (M * (gW π σ K L K B).im) := by
  rcases ha with rfl | rfl
  · refine ⟨L - b, -τ, by omega, by omega, ?_, ?_⟩
    · rcases hτ with rfl | rfl <;> norm_num
    · have f := im_gW_flip π σ (le_refl K) (Nat.sub_le L b)
      rw [Nat.sub_self, Nat.sub_sub_self hbL.le] at f
      rw [f]
      ring
  · exact ⟨b, τ, hb0, hbL, hτ, by ring⟩

/-- Normal form of `S2`: `0 < a < K`, `b ∈ {0, L}` gives `±M Im gW(A, L)`, `0 < A < K`. -/
theorem norm_S2 (π σ : GaussianInt) {K L a b : ℕ} (ha0 : 0 < a) (haK : a < K)
    (hb : b = 0 ∨ b = L) {τ : ℤ} (hτ : τ = 1 ∨ τ = -1) (M : ℤ) :
    ∃ (A : ℕ) (ε : ℤ), 0 < A ∧ A < K ∧ (ε = 1 ∨ ε = -1) ∧
      τ * M * (gW π σ K L a b).im = ε * (M * (gW π σ K L A L).im) := by
  rcases hb with rfl | rfl
  · refine ⟨K - a, -τ, by omega, by omega, ?_, ?_⟩
    · rcases hτ with rfl | rfl <;> norm_num
    · have f := im_gW_flip π σ (Nat.sub_le K a) (le_refl L)
      rw [Nat.sub_sub_self haK.le, Nat.sub_self] at f
      rw [f]
      ring
  · exact ⟨a, τ, ha0, haK, hτ, by ring⟩

/-- A corner is `±M Im gW(K, L)` or `±M Im gW(K, 0)`. -/
theorem corner_cls (π σ : GaussianInt) {K L a b : ℕ} (ha : a = 0 ∨ a = K) (hb : b = 0 ∨ b = L)
    {τ : ℤ} (hτ : τ = 1 ∨ τ = -1) (M : ℤ) :
    (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧
      τ * M * (gW π σ K L a b).im = ε * (M * (gW π σ K L K L).im)) ∨
    (∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧
      τ * M * (gW π σ K L a b).im = ε * (M * (gW π σ K L K 0).im)) := by
  rcases corner_val π σ ha hb hτ M with h | h | h | h
  · exact Or.inl ⟨1, Or.inl rfl, by rw [h]; ring⟩
  · exact Or.inl ⟨-1, Or.inr rfl, by rw [h]; ring⟩
  · exact Or.inr ⟨1, Or.inl rfl, by rw [h]; ring⟩
  · exact Or.inr ⟨-1, Or.inr rfl, by rw [h]; ring⟩

/-- Two values `±w` have equal absolute values. -/
theorem same_cls {u v w ε ε' : ℤ} (hu : u = ε * w) (hv : v = ε' * w) (hε : ε = 1 ∨ ε = -1)
    (hε' : ε' = 1 ∨ ε' = -1) (h : u ≠ v ∧ u ≠ -v) : False := by
  rcases hε with rfl | rfl <;> rcases hε' with rfl | rfl
  · exact h.1 (by rw [hu, hv])
  · exact h.2 (by rw [hu, hv]; ring)
  · exact h.2 (by rw [hu, hv]; ring)
  · exact h.1 (by rw [hu, hv])

/-! ### The reduction -/

/-- **The case of exactly two primes `p ≠ q ≡ 1 (mod 4)` dividing `e`, without a common factor
`p²` or `q²`**: reduced to `NormalEndgame` by the parametrisation and the support. -/
theorem core_two (hE : NormalEndgame) {e x y : ℤ} (hF : FourLines e x y) {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hp1 : p % 4 = 1) (hq1 : q % 4 = 1) (hpq : p ≠ q)
    (Hpq : ∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ e → r = p ∨ r = q)
    (dp : ¬((p : ℤ) ^ 2 ∣ x ∧ (p : ℤ) ^ 2 ∣ y)) (dq : ¬((q : ℤ) ^ 2 ∣ x ∧ (q : ℤ) ^ 2 ∣ y)) :
    False := by
  obtain ⟨⟨P₀, Q₀, l0, l0'⟩, ⟨P₁, Q₁, l1, l1'⟩, ⟨P₂, Q₂, l2, l2'⟩, ⟨P₃, Q₃, l3, l3'⟩, hx, hy, hs,
    hd, d01, d02, d03, d12, d13, d23⟩ := hF
  have he : e ≠ 0 := by
    rintro rfl
    apply hx
    nlinarith [sq_nonneg P₀, sq_nonneg Q₀]
  obtain ⟨π, hπ, hπa, hpe⟩ := exists_split_of_mod_four hp hp1
  obtain ⟨σ, hσ, hσa, hqe⟩ := exists_split_of_mod_four hq hq1
  have H : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ (e : GaussianInt) → ¬Associated ϖ (star ϖ) →
      Associated ϖ π ∨ Associated ϖ (star π) ∨ Associated ϖ σ ∨ Associated ϖ (star σ) := by
    intro ϖ hϖ hdc hs'
    obtain ⟨r, hr, hr1, hrc, hre⟩ := split_prime_dvd hϖ hs' hdc
    rcases Hpq r hr hr1 hrc with h | h
    · rw [h, hpe] at hre
      have hd' : ϖ ∣ π * star π := ⟨star ϖ, hre⟩
      rcases hϖ.dvd_or_dvd hd' with h' | h'
      · exact Or.inl (hϖ.associated_of_dvd hπ h')
      · exact Or.inr (Or.inl (hϖ.associated_of_dvd (prime_star hπ) h'))
    · rw [h, hqe] at hre
      have hd' : ϖ ∣ σ * star σ := ⟨star ϖ, hre⟩
      rcases hϖ.dvd_or_dvd hd' with h' | h'
      · exact Or.inr (Or.inr (Or.inl (hϖ.associated_of_dvd hσ h')))
      · exact Or.inr (Or.inr (Or.inr (hϖ.associated_of_dvd (prime_star hσ) h')))
  obtain ⟨τ₀, M₀, n₀, K₀, L₀, a₀, b₀, hτ₀, hM₀, hMq₀, -, ha₀, hb₀, he₀, hy₀⟩ :=
    line_form hπ hπa hσ hσa hp hq hpe hqe he H l0 l0'
  obtain ⟨τ₁, M₁, n₁, K₁, L₁, a₁, b₁, hτ₁, hM₁, hMq₁, -, ha₁, hb₁, he₁, hy₁⟩ :=
    line_form hπ hπa hσ hσa hp hq hpe hqe he H l1 l1'
  obtain ⟨τ₂, M₂, n₂, K₂, L₂, a₂, b₂, hτ₂, hM₂, hMq₂, -, ha₂, hb₂, he₂, hy₂⟩ :=
    line_form hπ hπa hσ hσa hp hq hpe hqe he H l2 l2'
  obtain ⟨τ₃, M₃, n₃, K₃, L₃, a₃, b₃, hτ₃, hM₃, hMq₃, -, ha₃, hb₃, he₃, hy₃⟩ :=
    line_form hπ hπa hσ hσa hp hq hpe hqe he H l3 l3'
  obtain ⟨k1, l1e, m1⟩ := exps_unique hp hq hpq hM₁ hMq₁ hM₀ hMq₀ (he₁.symm.trans he₀)
  obtain ⟨k2, l2e, m2⟩ := exps_unique hp hq hpq hM₂ hMq₂ hM₀ hMq₀ (he₂.symm.trans he₀)
  obtain ⟨k3, l3e, m3⟩ := exps_unique hp hq hpq hM₃ hMq₃ hM₀ hMq₀ (he₃.symm.trans he₀)
  rw [k1, l1e, m1] at hy₁
  rw [k1] at ha₁
  rw [l1e] at hb₁
  rw [k2, l2e, m2] at hy₂
  rw [k2] at ha₂
  rw [l2e] at hb₂
  rw [k3, l3e, m3] at hy₃
  rw [k3] at ha₃
  rw [l3e] at hb₃
  have hτ : ∀ i, (![τ₀, τ₁, τ₂, τ₃] : Fin 4 → ℤ) i = 1 ∨ (![τ₀, τ₁, τ₂, τ₃] : Fin 4 → ℤ) i = -1 := by
    intro i
    fin_cases i
    exacts [hτ₀, hτ₁, hτ₂, hτ₃]
  have ha : ∀ i, (![a₀, a₁, a₂, a₃] : Fin 4 → ℕ) i ≤ K₀ := by
    intro i
    fin_cases i
    exacts [ha₀, ha₁, ha₂, ha₃]
  have hb : ∀ i, (![b₀, b₁, b₂, b₃] : Fin 4 → ℕ) i ≤ L₀ := by
    intro i
    fin_cases i
    exacts [hb₀, hb₁, hb₂, hb₃]
  have hyv : ∀ i, (![x, y, x + y, x - y] : Fin 4 → ℤ) i =
      (![τ₀, τ₁, τ₂, τ₃] : Fin 4 → ℤ) i * M₀ *
        (gW π σ K₀ L₀ ((![a₀, a₁, a₂, a₃] : Fin 4 → ℕ) i)
          ((![b₀, b₁, b₂, b₃] : Fin 4 → ℕ) i)).im := by
    intro i
    fin_cases i
    exacts [hy₀, hy₁, hy₂, hy₃]
  have h2' : (![x, y, x + y, x - y] : Fin 4 → ℤ) 2 =
      (![x, y, x + y, x - y] : Fin 4 → ℤ) 0 + (![x, y, x + y, x - y] : Fin 4 → ℤ) 1 := rfl
  have h3' : (![x, y, x + y, x - y] : Fin 4 → ℤ) 3 =
      (![x, y, x + y, x - y] : Fin 4 → ℤ) 0 - (![x, y, x + y, x - y] : Fin 4 → ℤ) 1 := rfl
  have hdist := hdist_of_pairs (![x, y, x + y, x - y] : Fin 4 → ℤ) d01 d02 d03 d12 d13 d23
  obtain ⟨j₁, j₂, hne, hS1a, hS1b0, hS1bL, hS2a0, hS2aK, hS2b, hrest⟩ :=
    support hπ hπa hσ hσa hp hq hpq hpe hqe hM₀ hMq₀ _ _ _ _ hτ ha hb hyv h2' h3' hdist dp dq
  obtain ⟨i₁, i₂, h12, h11, h12', h21, h22⟩ := two_others j₁ j₂ hne
  have c1 := hrest i₁ h11 h12'
  have c2 := hrest i₂ h21 h22
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hqZ : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hq
  have npq : ¬(p : ℤ) ∣ (q : ℤ) := fun h' =>
    hpq ((Nat.prime_dvd_prime_iff_eq hp hq).mp (by exact_mod_cast h'))
  have nqp : ¬(q : ℤ) ∣ (p : ℤ) := fun h' =>
    hpq ((Nat.prime_dvd_prime_iff_eq hq hp).mp (by exact_mod_cast h')).symm
  have evK : Even K₀ := by
    refine even_of_sq_eq hp ?_ he₀
    intro hd'
    rcases hpZ.dvd_or_dvd hd' with h' | h'
    · exact npq (hpZ.dvd_of_dvd_pow h')
    · exact hM₀ h'
  have evL : Even L₀ := by
    refine even_of_sq_eq hq (X := (p : ℤ) ^ K₀ * M₀) ?_ (by rw [he₀]; ring)
    intro hd'
    rcases hqZ.dvd_or_dvd hd' with h' | h'
    · exact nqp (hqZ.dvd_of_dvd_pow h')
    · exact hMq₀ h'
  have hM0 : M₀ ≠ 0 := fun h0 => hM₀ (by rw [h0]; exact dvd_zero _)
  obtain ⟨B, ε₃, hB0, hBL, hε₃, hj₁⟩ := norm_S1 π σ hS1a hS1b0 hS1bL (hτ j₁) M₀
  obtain ⟨A, ε₄, hA0, hAK, hε₄, hj₂⟩ := norm_S2 π σ hS2a0 hS2aK hS2b (hτ j₂) M₀
  have hj₁' := (hyv j₁).trans hj₁
  have hj₂' := (hyv j₂).trans hj₂
  rcases corner_cls π σ c1.1 c1.2 (hτ i₁) M₀ with ⟨ε₁, hε₁, hi₁⟩ | ⟨ε₁, hε₁, hi₁⟩ <;>
    rcases corner_cls π σ c2.1 c2.2 (hτ i₂) M₀ with ⟨ε₂, hε₂, hi₂⟩ | ⟨ε₂, hε₂, hi₂⟩
  · exact same_cls ((hyv i₁).trans hi₁) ((hyv i₂).trans hi₂) hε₁ hε₂ (hdist i₁ i₂ h12)
  · exact hE π σ p q hπ hπa hσ hσa hp hq hpq hpe hqe K₀ L₀ A B evK evL hA0 hAK hB0 hBL M₀ hM0
      _ h2' h3' hdist i₁ i₂ j₁ j₂ h12 h11 h12' h21 h22 hne ε₁ ε₂ ε₃ ε₄ hε₁ hε₂ hε₃ hε₄
      ((hyv i₁).trans hi₁) ((hyv i₂).trans hi₂) hj₁' hj₂'
  · exact hE π σ p q hπ hπa hσ hσa hp hq hpq hpe hqe K₀ L₀ A B evK evL hA0 hAK hB0 hBL M₀ hM0
      _ h2' h3' hdist i₂ i₁ j₁ j₂ (Ne.symm h12) h21 h22 h11 h12' hne ε₂ ε₁ ε₃ ε₄ hε₂ hε₁ hε₃ hε₄
      ((hyv i₂).trans hi₂) ((hyv i₁).trans hi₁) hj₁' hj₂'
  · exact same_cls ((hyv i₁).trans hi₁) ((hyv i₂).trans hi₂) hε₁ hε₂ (hdist i₁ i₂ h12)

/-- **No four lines with at most two primes `≡ 1 (mod 4)` in the centre root**, given
`NormalEndgame` (strong induction on `|e|`; Lemma R1 for at most one such prime). -/
theorem no_four_lines (hE : NormalEndgame) : ∀ (n : ℕ) (e x y : ℤ), e.natAbs = n →
    FourLines e x y →
    (∀ p q r : ℕ, p.Prime → q.Prime → r.Prime → p % 4 = 1 → q % 4 = 1 → r % 4 = 1 →
      (p : ℤ) ∣ e → (q : ℤ) ∣ e → (r : ℤ) ∣ e → p = q ∨ p = r ∨ q = r) → False := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro e x y hn hF H
    have hF' := hF
    obtain ⟨⟨P₀, Q₀, l0, l0'⟩, ⟨P₁, Q₁, l1, l1'⟩, ⟨P₂, Q₂, l2, l2'⟩, -, hx, hy, hs, -⟩ := hF'
    have he : e ≠ 0 := by
      rintro rfl
      apply hx
      nlinarith [sq_nonneg P₀, sq_nonneg Q₀]
    by_cases two : ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧
        (p : ℤ) ∣ e ∧ (q : ℤ) ∣ e
    · obtain ⟨p, q, hp, hq, hp1, hq1, hpq, hpe, hqe⟩ := two
      have Hpq : ∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ e → r = p ∨ r = q := by
        intro r hr hr1 hre
        rcases H p q r hp hq hr hp1 hq1 hr1 hpe hqe hre with h | h | h
        · exact absurd h hpq
        · exact Or.inl h.symm
        · exact Or.inr h.symm
      have desc : ∀ r : ℕ, r.Prime → (r : ℤ) ∣ e → (r : ℤ) ^ 2 ∣ x → (r : ℤ) ^ 2 ∣ y →
          False := by
        intro r hr hre hrx hry
        obtain ⟨e', rfl⟩ := hre
        obtain ⟨x', rfl⟩ := hrx
        obtain ⟨y', rfl⟩ := hry
        have hrZ : Prime (r : ℤ) := Nat.prime_iff_prime_int.mp hr
        have he' : e' ≠ 0 := fun h0 => he (by rw [h0, mul_zero])
        refine ih e'.natAbs ?_ e' x' y' rfl (four_lines_descend hrZ hF) ?_
        · have e1 : ((r : ℤ) * e').natAbs = r * e'.natAbs := by
            rw [Int.natAbs_mul]
            rfl
          rw [← hn, e1]
          have h1 : 0 < e'.natAbs := Int.natAbs_pos.mpr he'
          have h2 : 2 ≤ r := hr.two_le
          nlinarith
        · intro p' q' r' h1 h2 h3 h4 h5 h6 h7 h8 h9
          exact H p' q' r' h1 h2 h3 h4 h5 h6 (dvd_mul_of_dvd_right h7 _)
            (dvd_mul_of_dvd_right h8 _) (dvd_mul_of_dvd_right h9 _)
      by_cases dp : (p : ℤ) ^ 2 ∣ x ∧ (p : ℤ) ^ 2 ∣ y
      · exact desc p hp hpe dp.1 dp.2
      by_cases dq : (q : ℤ) ^ 2 ∣ x ∧ (q : ℤ) ^ 2 ∣ y
      · exact desc q hq hqe dq.1 dq.2
      exact core_two hE hF hp hq hp1 hq1 hpq Hpq dp dq
    · exact false_of_le_one_split hx hy hs l0 l0' l1 l1' l2 l2' (fun p q hp hq hp1 hq1 hpe hqe => by
        by_contra hpq
        exact two ⟨p, q, hp, hq, hp1, hq1, hpq, hpe, hqe⟩)

/-- The four lines through the centre of a magic square of nine distinct squares. -/
theorem four_lines_of_isMSS {a b c d e f g h i T : ℤ} (hM : IsMSS a b c d e f g h i T)
    (hnd : [a ^ 2, b ^ 2, c ^ 2, d ^ 2, e ^ 2, f ^ 2, g ^ 2, h ^ 2, i ^ 2].Nodup) :
    FourLines e (a ^ 2 - e ^ 2) (c ^ 2 - e ^ 2) := by
  have hT := hM.sum_eq
  obtain ⟨r1, r2, r3, c1, c2, c3, d1, d2⟩ := hM
  have hae : a ^ 2 ≠ e ^ 2 := by intro hh; simp [hh] at hnd
  have hce : c ^ 2 ≠ e ^ 2 := by intro hh; simp [hh] at hnd
  have hbe : b ^ 2 ≠ e ^ 2 := by intro hh; simp [hh] at hnd
  have hde : d ^ 2 ≠ e ^ 2 := by intro hh; simp [hh] at hnd
  have hac : a ^ 2 ≠ c ^ 2 := by intro hh; simp [hh] at hnd
  have hic : i ^ 2 ≠ c ^ 2 := by intro hh; simp [hh] at hnd
  have hab : a ^ 2 ≠ b ^ 2 := by intro hh; simp [hh] at hnd
  have had : a ^ 2 ≠ d ^ 2 := by intro hh; simp [hh] at hnd
  have hbc : b ^ 2 ≠ c ^ 2 := by intro hh; simp [hh] at hnd
  have hdg : d ^ 2 ≠ g ^ 2 := by intro hh; simp [hh] at hnd
  refine ⟨⟨i, a, by linarith, by ring⟩, ⟨g, c, by linarith, by ring⟩,
    ⟨b, h, by linarith, by linarith⟩, ⟨d, f, by linarith, by linarith⟩,
    fun h0 => hae (by linarith), fun h0 => hce (by linarith), fun h0 => hbe (by linarith),
    fun h0 => hde (by linarith),
    ⟨fun h0 => hac (by linarith), fun h0 => hic (by linarith)⟩,
    ⟨fun h0 => hce (by linarith), fun h0 => hab (by linarith)⟩,
    ⟨fun h0 => hce (by linarith), fun h0 => had (by linarith)⟩,
    ⟨fun h0 => hae (by linarith), fun h0 => hbc (by linarith)⟩,
    ⟨fun h0 => hdg (by linarith), fun h0 => hae (by linarith)⟩,
    ⟨fun h0 => hce (by linarith), fun h0 => hae (by linarith)⟩⟩

/-- **The reduction (M1): `NormalEndgame` implies `ThreeSplitStatement`.** If the normalised end
game of T2 holds, the centre root of every 3×3 magic square of nine distinct positive squares has
three distinct prime factors `≡ 1 (mod 4)`. A conditional statement (`NormalEndgame` is proved in
`NineTwoPrimesFinal.lean`, `normalEndgame_holds`, which gives `centre_three_split`); nothing open is
decided. -/
theorem threeSplit_of_endgame (hE : NormalEndgame) : ThreeSplitStatement := by
  intro m t hinj hsq hrow hcol hdiag hanti e he
  have H : IsMagicSquareOfSquares m t := ⟨fun i j => (hsq i j).2, hrow, hcol, hdiag, hanti⟩
  obtain ⟨r, hr, HR⟩ := H.exists_roots
  have hnd0 : ([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2), (2, 0), (2, 1), (2, 2)] :
      List (Fin 3 × Fin 3)).Nodup := by decide
  have hinj' : Function.Injective (fun q : Fin 3 × Fin 3 => ((m q.1 q.2 : ℕ) : ℤ)) := by
    rintro ⟨u, v⟩ ⟨u', v'⟩ hq
    have hq' : ((m u v : ℕ) : ℤ) = (m u' v' : ℕ) := hq
    obtain ⟨h1, h2⟩ := hinj (Nat.cast_injective hq')
    rw [h1, h2]
  have hmap := hnd0.map hinj'
  have hF := four_lines_of_isMSS HR (by simpa [hr] using hmap)
  have hre : r 1 1 = e := Nat.pow_left_injective two_ne_zero ((hr 1 1).symm.trans he)
  by_contra hne
  apply no_four_lines hE _ _ _ _ rfl hF
  intro p q s hp hq hs hp1 hq1 hs1 hpe hqe hse
  by_contra hc
  push Not at hc
  apply hne
  refine ⟨p, q, s, hp, hq, hs, hp1, hq1, hs1, hc.1, hc.2.1, hc.2.2, ?_, ?_, ?_⟩
  · rw [← hre]
    exact Int.natCast_dvd_natCast.mp hpe
  · rw [← hre]
    exact Int.natCast_dvd_natCast.mp hqe
  · rw [← hre]
    exact Int.natCast_dvd_natCast.mp hse

end MagicSquareOfSquares.NineTwoPrimes

#print axioms MagicSquareOfSquares.NineTwoPrimes.no_four_lines
#print axioms MagicSquareOfSquares.NineTwoPrimes.threeSplit_of_endgame
