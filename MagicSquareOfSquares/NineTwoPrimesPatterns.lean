import MagicSquareOfSquares.NineTwoPrimesLemmaH

/-!
# Nine squares, two primes: the patterns BB and mixed (T2 §4, §5)

In the normalisation of `NineTwoPrimesReduction.lean` (`w₁ = Im gW(K, L)` for `X1`,
`w₂ = Im gW(K, 0)` for `X2`, `w₃ = Im gW(K, B)` for `S1`, `w₄ = Im gW(A, L)` for `S2`).

**What is proved here.**
* `fs2_bound` (N9's Proposition FS2, inequality form): if `X^m ≡ ±2 Y^m` and `X^n ≡ ±Y^n` modulo
  `π^N` (`Y` prime to `π`, `n ≥ 1`), then `p^N ≤ 2^n + 1`.
* `fs2_bb`, `fs2_sx1`, `fs2_sx2`: the congruence `p^(2g) ≤ 2^L + 1` (`g = min(A, K − A)`) in the
  pattern BB and in the pattern mixed-σ (both orientations).
* `lemmaS_mx1`, `lemmaS_mx2`: `p^(2g) < q^h` (`h = min(B, L − B)`) in the pattern mixed-π.
* `hbound`: Lemma H(b) with both exponents, `p^(2A) ≤ C p^(2g) q^(2h)` when `2A ≥ K`.
* `size_U`: `q^(2L) ≤ 9 p^(2K)` from Lemma X(ii) with unit coefficients.
* `bb_false` (T2 §4): the pattern BB (`S1 = a₁X1 + a₂X2`, `S2 = b₁X1 + b₂X2`, signs with
  `a₁a₂b₁b₂ = −1`) is impossible. The end game here uses no factor table: from the size bounds,
  `q ≥ 13` forces `L ≤ 4` and then `25 ≤ p^(2g) ≤ 2^L + 1 ≤ 17`; `q = 5` forces `p ≥ 13`, `K ≤ 4` and
  then `25 ≤ q^(2h) ≤ 17`.
* `mixed1_false`, `mixed2_false` (T2 §5): the pattern mixed-π (`S1 = σ₁S2 + σ₂X_ab`, `X_cd = σ₃S2 + σ₄X_ab`,
  `σ₁σ₂σ₃σ₄ = −1`, both choices of `X_ab`) is impossible; mixed-σ is its mirror by `gW_swap` (`mixedS1_false`, `mixedS2_false`).

**This proves nothing open**: these are necessary conditions on a hypothetical magic square.

Written by an AI model (Claude, agent L3); not read by a person.
-/

namespace MagicSquareOfSquares.NineTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes

/-! ### FS2 -/

/-- **FS2, inequality form.** If `π^N ∣ X^m − α Y^m` and `π^N ∣ X^n − β Y^n` with `α = ±2`,
`β = ±1`, `n ≥ 1` and `Y` prime to `π^N`, then `p^N ≤ 2^n + 1`. -/
theorem fs2_bound {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) {N m n : ℕ} {X Y : GaussianInt} {α β : ℤ}
    (h1 : π ^ N ∣ X ^ m - (α : GaussianInt) * Y ^ m)
    (h2 : π ^ N ∣ X ^ n - (β : GaussianInt) * Y ^ n)
    (hcop : IsCoprime (π ^ N) Y) (hα : α = 2 ∨ α = -2) (hβ : β = 1 ∨ β = -1) (hn : n ≠ 0) :
    (p : ℤ) ^ N ≤ 2 ^ n + 1 := by
  have e1 := h1.trans (sub_dvd_pow_sub_pow (X ^ m) ((α : GaussianInt) * Y ^ m) n)
  have e2 := h2.trans (sub_dvd_pow_sub_pow (X ^ n) ((β : GaussianInt) * Y ^ n) m)
  have e3 : π ^ N ∣ ((β ^ m - α ^ n : ℤ) : GaussianInt) * Y ^ (m * n) := by
    have e : ((β ^ m - α ^ n : ℤ) : GaussianInt) * Y ^ (m * n) =
        ((X ^ m) ^ n - ((α : GaussianInt) * Y ^ m) ^ n) -
          ((X ^ n) ^ m - ((β : GaussianInt) * Y ^ n) ^ m) := by
      push_cast
      ring
    rw [e]
    exact dvd_sub e1 e2
  have e4 := (hcop.pow_right (n := m * n)).dvd_of_dvd_mul_right e3
  have e5 := (pow_dvd_intCast_iff_of_split hπ hna hp _ N).mp e4
  have ha : |α| = 2 := by rcases hα with rfl | rfl <;> norm_num
  have hb : |β| = 1 := by rcases hβ with rfl | rfl <;> norm_num
  have hAn : |α ^ n| = 2 ^ n := by rw [abs_pow, ha]
  have hBm : |β ^ m| = 1 := by rw [abs_pow, hb, one_pow]
  have h2n : (2 : ℤ) ≤ 2 ^ n := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn
    have : (0 : ℤ) < 2 ^ k := by positivity
    rw [pow_succ]
    linarith
  have hD : β ^ m - α ^ n ≠ 0 := by
    intro h0
    have h' : β ^ m = α ^ n := by linarith
    rw [h', hAn] at hBm
    linarith
  have hle := Int.le_of_dvd (abs_pos.mpr hD) ((dvd_abs _ _).mpr e5)
  obtain ⟨hb1, hb2⟩ := abs_le.mp (le_of_eq hBm)
  obtain ⟨ha1, ha2⟩ := abs_le.mp (le_of_eq hAn)
  have habs : |β ^ m - α ^ n| ≤ 2 ^ n + 1 := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith

/-! ### Trinomials and binomials at `π` -/

/-- The relation among `X1, X2, S1` modulo `π^(2K)` (from Lemma X). -/
theorem tri_pi (π σ : GaussianInt) (hπ : Prime π) (hna : ¬Associated π (star π)) (K L B : ℕ)
    {c₁ c₂ c₃ : ℤ}
    (h : c₁ * (gW π σ K L K L).im + c₂ * (gW π σ K L K 0).im + c₃ * (gW π σ K L K B).im = 0) :
    π ^ (2 * K) ∣ (c₁ : GaussianInt) * star σ ^ (2 * L) + c₂ * σ ^ (2 * L) +
      c₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) := by
  obtain ⟨l, hl⟩ := lemmaX_pi π σ hπ hna K L B h
  have hs := congrArg star hl
  simp only [star_add, star_mul', star_pow, star_star, star_intCast] at hs
  rw [hs]
  exact dvd_mul_left _ _

theorem gW_S2 (π σ : GaussianInt) (K L A : ℕ) : gW π σ K L A L =
    π ^ (2 * A) * star π ^ (2 * (K - A)) * (σ ^ (2 * L) * star σ ^ (2 * (L - L))) := rfl

/-- The binomial `X1`–`X2` from a relation through `S2`. -/
theorem bin12 {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {K L A : ℕ}
    {e₁ e₂ e₄ : ℤ}
    (h : e₁ * (gW π σ K L K L).im + e₂ * (gW π σ K L K 0).im + e₄ * (gW π σ K L A L).im = 0) :
    π ^ (2 * min A (K - A)) ∣ (e₁ : GaussianInt) * star σ ^ (2 * L) + e₂ * σ ^ (2 * L) := by
  have r : e₁ * (π ^ (2 * K) * (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im +
      e₂ * (π ^ (2 * K) * (σ ^ (2 * 0) * star σ ^ (2 * (L - 0)))).im +
      e₄ * (π ^ (2 * A) * star π ^ (2 * (K - A)) *
        (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im = 0 := by
    rw [← gW_K, ← gW_K, ← gW_S2]
    linear_combination h
  have hb := binom_pi hπ hna (g := min A (K - A)) (by omega) (min_le_left _ _) (min_le_right _ _) r
  have e : (e₁ : GaussianInt) * star (σ ^ (2 * L) * star σ ^ (2 * (L - L))) +
      (e₂ : GaussianInt) * star (σ ^ (2 * 0) * star σ ^ (2 * (L - 0))) =
      (e₁ : GaussianInt) * star σ ^ (2 * L) + e₂ * σ ^ (2 * L) := by
    simp only [star_mul', star_pow, star_star, Nat.sub_self, Nat.sub_zero]
    ring
  rwa [e] at hb

/-- The binomial `X1`–`S1` from a relation through `S2`. -/
theorem bin13 {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {K L A B : ℕ}
    {e₁ e₃ e₄ : ℤ}
    (h : e₁ * (gW π σ K L K L).im + e₃ * (gW π σ K L K B).im + e₄ * (gW π σ K L A L).im = 0) :
    π ^ (2 * min A (K - A)) ∣ (e₁ : GaussianInt) * star σ ^ (2 * L) +
      e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) := by
  have r : e₁ * (π ^ (2 * K) * (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im +
      e₃ * (π ^ (2 * K) * (σ ^ (2 * B) * star σ ^ (2 * (L - B)))).im +
      e₄ * (π ^ (2 * A) * star π ^ (2 * (K - A)) *
        (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im = 0 := by
    rw [← gW_K, ← gW_K, ← gW_S2]
    linear_combination h
  have hb := binom_pi hπ hna (g := min A (K - A)) (by omega) (min_le_left _ _) (min_le_right _ _) r
  have e : (e₁ : GaussianInt) * star (σ ^ (2 * L) * star σ ^ (2 * (L - L))) +
      (e₃ : GaussianInt) * star (σ ^ (2 * B) * star σ ^ (2 * (L - B))) =
      (e₁ : GaussianInt) * star σ ^ (2 * L) + e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) := by
    simp only [star_mul', star_pow, star_star, Nat.sub_self]
    ring
  rwa [e] at hb

/-- The binomial `X2`–`S1` from a relation through `S2`. -/
theorem bin23 {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {K L A B : ℕ}
    {e₂ e₃ e₄ : ℤ}
    (h : e₂ * (gW π σ K L K 0).im + e₃ * (gW π σ K L K B).im + e₄ * (gW π σ K L A L).im = 0) :
    π ^ (2 * min A (K - A)) ∣ (e₂ : GaussianInt) * σ ^ (2 * L) +
      e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) := by
  have r : e₂ * (π ^ (2 * K) * (σ ^ (2 * 0) * star σ ^ (2 * (L - 0)))).im +
      e₃ * (π ^ (2 * K) * (σ ^ (2 * B) * star σ ^ (2 * (L - B)))).im +
      e₄ * (π ^ (2 * A) * star π ^ (2 * (K - A)) *
        (σ ^ (2 * L) * star σ ^ (2 * (L - L)))).im = 0 := by
    rw [← gW_K, ← gW_K, ← gW_S2]
    linear_combination h
  have hb := binom_pi hπ hna (g := min A (K - A)) (by omega) (min_le_left _ _) (min_le_right _ _) r
  have e : (e₂ : GaussianInt) * star (σ ^ (2 * 0) * star σ ^ (2 * (L - 0))) +
      (e₃ : GaussianInt) * star (σ ^ (2 * B) * star σ ^ (2 * (L - B))) =
      (e₂ : GaussianInt) * σ ^ (2 * L) + e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) := by
    simp only [star_mul', star_pow, star_star, Nat.sub_zero]
    ring
  rwa [e] at hb

/-- `π` is prime to every power of `σ` and of `σ̄` (`p ≠ q`). -/
theorem cop_sigma {π σ : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p q : ℕ}
    (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) (N k : ℕ) :
    IsCoprime (π ^ N) (σ ^ k) ∧ IsCoprime (π ^ N) (star σ ^ k) :=
  ⟨((hπ.coprime_iff_not_dvd).mpr (fun h' => hpq (split_eq_of_dvd hπ hna hpp hqp hp hq
      (Or.inl h')))).pow,
   ((hπ.coprime_iff_not_dvd).mpr (fun h' => hpq (split_eq_of_dvd hπ hna hpp hqp hp hq
      (Or.inr h')))).pow⟩

theorem sq_one {a : ℤ} (ha : a = 1 ∨ a = -1) : (a : GaussianInt) * a = 1 := by
  rcases ha with rfl | rfl <;> norm_num

theorem sgn_mul {a b : ℤ} (ha : a = 1 ∨ a = -1) (hb : b = 1 ∨ b = -1) : a * b = 1 ∨ a * b = -1 := by
  rcases ha with rfl | rfl <;> rcases hb with rfl | rfl <;> norm_num

theorem sgn_neg {a : ℤ} (ha : a = 1 ∨ a = -1) : -a = 1 ∨ -a = -1 := by
  rcases ha with rfl | rfl <;> norm_num

theorem two_sgn {a : ℤ} (ha : a = 1 ∨ a = -1) : 2 * a = 2 ∨ 2 * a = -2 := by
  rcases ha with rfl | rfl <;> norm_num

/-! ### FS2 in the patterns BB and mixed-σ -/

/-- **FS2 in the pattern BB** (`S1 = a₁X1 + a₂X2`, `S2 = b₁X1 + b₂X2`, `a₁a₂b₁b₂ = −1`):
`p^(2g) ≤ 2^L + 1`. -/
theorem fs2_bb {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L A B : ℕ} (hBL : B < L) {a₁ a₂ b₁ b₂ : ℤ}
    (ha₁ : a₁ = 1 ∨ a₁ = -1) (hb₁ : b₁ = 1 ∨ b₁ = -1) (hb₂ : b₂ = 1 ∨ b₂ = -1)
    (hc : a₁ * a₂ * b₁ * b₂ = -1)
    (h1 : (gW π σ K L K B).im = a₁ * (gW π σ K L K L).im + a₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L A L).im = b₁ * (gW π σ K L K L).im + b₂ * (gW π σ K L K 0).im) :
    (p : ℤ) ^ (2 * min A (K - A)) ≤ 2 ^ L + 1 := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have hb := bin12 hπ hπa (e₁ := -b₁) (e₂ := -b₂) (e₄ := 1) (σ := σ) (K := K) (L := L) (A := A) (by linear_combination h2)
  have ht := (pow_dvd_pow π (show 2 * min A (K - A) ≤ 2 * K by omega)).trans
    (tri_pi π σ hπ hπa K L B (c₁ := -a₁) (c₂ := -a₂) (c₃ := 1) (by linear_combination h1))
  have eL : σ ^ (2 * L) = σ ^ (2 * B) * σ ^ (2 * (L - B)) := by
    rw [← pow_add]; congr 1; omega
  have eLb : star σ ^ (2 * L) = star σ ^ (2 * B) * star σ ^ (2 * (L - B)) := by
    rw [← pow_add]; congr 1; omega
  have hA1 := sq_one ha₁
  have hB2 := sq_one hb₂
  have hC : (a₁ : GaussianInt) * a₂ * b₁ * b₂ = -1 := by exact_mod_cast hc
  have key1 : star σ ^ (2 * B) * (σ ^ (2 * (L - B)) -
        ((2 * a₁ : ℤ) : GaussianInt) * star σ ^ (2 * (L - B))) =
      (((-a₁ : ℤ) : GaussianInt) * star σ ^ (2 * L) + ((-a₂ : ℤ) : GaussianInt) * σ ^ (2 * L) +
        ((1 : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) -
      ((a₂ * b₂ : ℤ) : GaussianInt) * (((-b₁ : ℤ) : GaussianInt) * star σ ^ (2 * L) +
        ((-b₂ : ℤ) : GaussianInt) * σ ^ (2 * L)) := by
    rw [eL, eLb]
    push_cast
    linear_combination (-((a₁ : GaussianInt) * (star σ ^ (2 * B) * star σ ^ (2 * (L - B))))) * hC +
      ((a₂ : GaussianInt) * b₁ * b₂ * (star σ ^ (2 * B) * star σ ^ (2 * (L - B)))) * hA1 +
      (-((a₂ : GaussianInt) * (σ ^ (2 * B) * σ ^ (2 * (L - B))))) * hB2
  have hk1 : π ^ (2 * min A (K - A)) ∣ star σ ^ (2 * B) * (σ ^ (2 * (L - B)) -
      ((2 * a₁ : ℤ) : GaussianInt) * star σ ^ (2 * (L - B))) := by
    rw [key1]
    exact dvd_sub ht (hb.mul_left _)
  have hk2 := ((hcop (2 * B)).2).dvd_of_dvd_mul_left hk1
  have key2 : σ ^ (2 * L) - ((-(b₁ * b₂) : ℤ) : GaussianInt) * star σ ^ (2 * L) =
      ((-b₂ : ℤ) : GaussianInt) * (((-b₁ : ℤ) : GaussianInt) * star σ ^ (2 * L) +
        ((-b₂ : ℤ) : GaussianInt) * σ ^ (2 * L)) := by
    push_cast
    linear_combination (-(σ ^ (2 * L))) * hB2
  have hk3 : π ^ (2 * min A (K - A)) ∣ σ ^ (2 * L) -
      ((-(b₁ * b₂) : ℤ) : GaussianInt) * star σ ^ (2 * L) := by
    rw [key2]
    exact hb.mul_left _
  have f1 : π ^ (2 * min A (K - A)) ∣ (σ ^ 2) ^ (L - B) -
      ((2 * a₁ : ℤ) : GaussianInt) * (star σ ^ 2) ^ (L - B) := by
    rw [← pow_mul, ← pow_mul]
    exact hk2
  have f2 : π ^ (2 * min A (K - A)) ∣ (σ ^ 2) ^ L -
      ((-(b₁ * b₂) : ℤ) : GaussianInt) * (star σ ^ 2) ^ L := by
    rw [← pow_mul, ← pow_mul]
    exact hk3
  exact fs2_bound hπ hπa hp f1 f2 (hcop 2).2 (two_sgn ha₁) (sgn_neg (sgn_mul hb₁ hb₂)) (by omega)

/-- **FS2 in the pattern mixed-σ, `X_ab = X1`** (`S2 = τ₁S1 + τ₂X1`, `X2 = τ₃S1 + τ₄X1`,
`τ₁τ₂τ₃τ₄ = −1`): `p^(2g) ≤ 2^L + 1`. -/
theorem fs2_sx1 {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L A B : ℕ} (hBL : B < L) {τ₁ τ₂ τ₃ τ₄ : ℤ}
    (hτ₁ : τ₁ = 1 ∨ τ₁ = -1) (hτ₂ : τ₂ = 1 ∨ τ₂ = -1) (hτ₄ : τ₄ = 1 ∨ τ₄ = -1)
    (hc : τ₁ * τ₂ * τ₃ * τ₄ = -1)
    (h1 : (gW π σ K L A L).im = τ₁ * (gW π σ K L K B).im + τ₂ * (gW π σ K L K L).im)
    (h2 : (gW π σ K L K 0).im = τ₃ * (gW π σ K L K B).im + τ₄ * (gW π σ K L K L).im) :
    (p : ℤ) ^ (2 * min A (K - A)) ≤ 2 ^ L + 1 := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have hb := bin13 hπ hπa (e₁ := -τ₂) (e₃ := -τ₁) (e₄ := 1) (σ := σ) (K := K) (L := L) (A := A) (B := B)
    (by linear_combination h1)
  have ht := (pow_dvd_pow π (show 2 * min A (K - A) ≤ 2 * K by omega)).trans
    (tri_pi π σ hπ hπa K L B (c₁ := -τ₄) (c₂ := 1) (c₃ := -τ₃) (by linear_combination h2))
  have eLb : star σ ^ (2 * L) = star σ ^ (2 * B) * star σ ^ (2 * (L - B)) := by
    rw [← pow_add]; congr 1; omega
  have hT1 := sq_one hτ₁
  have hT4 := sq_one hτ₄
  have hC : (τ₁ : GaussianInt) * τ₂ * τ₃ * τ₄ = -1 := by exact_mod_cast hc
  have key1 : σ ^ (2 * L) - ((2 * τ₄ : ℤ) : GaussianInt) * star σ ^ (2 * L) =
      (((-τ₄ : ℤ) : GaussianInt) * star σ ^ (2 * L) + ((1 : ℤ) : GaussianInt) * σ ^ (2 * L) +
        ((-τ₃ : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) -
      ((τ₁ * τ₃ : ℤ) : GaussianInt) * (((-τ₂ : ℤ) : GaussianInt) * star σ ^ (2 * L) +
        ((-τ₁ : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) := by
    push_cast
    linear_combination (-((τ₄ : GaussianInt) * star σ ^ (2 * L))) * hC +
      ((τ₁ : GaussianInt) * τ₂ * τ₃ * star σ ^ (2 * L)) * hT4 +
      (-((τ₃ : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B))))) * hT1
  have hk1 : π ^ (2 * min A (K - A)) ∣ σ ^ (2 * L) -
      ((2 * τ₄ : ℤ) : GaussianInt) * star σ ^ (2 * L) := by
    rw [key1]
    exact dvd_sub ht (hb.mul_left _)
  have key2 : star σ ^ (2 * B) * (σ ^ (2 * (L - B)) -
        ((-(τ₁ * τ₂)) : ℤ) * star σ ^ (2 * (L - B))) =
      ((-τ₁ : ℤ) : GaussianInt) * (((-τ₂ : ℤ) : GaussianInt) * star σ ^ (2 * L) +
        ((-τ₁ : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) := by
    rw [eLb]
    push_cast
    linear_combination (-(star σ ^ (2 * B) * σ ^ (2 * (L - B)))) * hT1
  have hk2 : π ^ (2 * min A (K - A)) ∣ star σ ^ (2 * B) * (σ ^ (2 * (L - B)) -
        ((-(τ₁ * τ₂)) : ℤ) * star σ ^ (2 * (L - B))) := by
    rw [key2]
    exact hb.mul_left _
  have hk3 := ((hcop (2 * B)).2).dvd_of_dvd_mul_left hk2
  have f1 : π ^ (2 * min A (K - A)) ∣ (σ ^ 2) ^ L -
      ((2 * τ₄ : ℤ) : GaussianInt) * (star σ ^ 2) ^ L := by
    rw [← pow_mul, ← pow_mul]
    exact hk1
  have f2 : π ^ (2 * min A (K - A)) ∣ (σ ^ 2) ^ (L - B) -
      ((-(τ₁ * τ₂) : ℤ) : GaussianInt) * (star σ ^ 2) ^ (L - B) := by
    rw [← pow_mul, ← pow_mul]
    exact hk3
  have h := fs2_bound hπ hπa hp f1 f2 (hcop 2).2 (two_sgn hτ₄) (sgn_neg (sgn_mul hτ₁ hτ₂))
    (by omega)
  have h' : (2 : ℤ) ^ (L - B) ≤ 2 ^ L := pow_le_pow_right₀ (by norm_num) (Nat.sub_le L B)
  linarith

/-- **FS2 in the pattern mixed-σ, `X_ab = X2`** (`S2 = τ₁S1 + τ₂X2`, `X1 = τ₃S1 + τ₄X2`,
`τ₁τ₂τ₃τ₄ = −1`): `p^(2g) ≤ 2^L + 1`. -/
theorem fs2_sx2 {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime) (hpq : p ≠ q)
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L A B : ℕ} (hB0 : 0 < B) (hBL : B < L) {τ₁ τ₂ τ₃ τ₄ : ℤ}
    (hτ₁ : τ₁ = 1 ∨ τ₁ = -1) (hτ₂ : τ₂ = 1 ∨ τ₂ = -1) (hτ₄ : τ₄ = 1 ∨ τ₄ = -1)
    (hc : τ₁ * τ₂ * τ₃ * τ₄ = -1)
    (h1 : (gW π σ K L A L).im = τ₁ * (gW π σ K L K B).im + τ₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L K L).im = τ₃ * (gW π σ K L K B).im + τ₄ * (gW π σ K L K 0).im) :
    (p : ℤ) ^ (2 * min A (K - A)) ≤ 2 ^ L + 1 := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have hb := bin23 hπ hπa (e₂ := -τ₂) (e₃ := -τ₁) (e₄ := 1) (σ := σ) (K := K) (L := L) (A := A) (B := B)
    (by linear_combination h1)
  have ht := (pow_dvd_pow π (show 2 * min A (K - A) ≤ 2 * K by omega)).trans
    (tri_pi π σ hπ hπa K L B (c₁ := 1) (c₂ := -τ₄) (c₃ := -τ₃) (by linear_combination h2))
  have eL : σ ^ (2 * L) = σ ^ (2 * B) * σ ^ (2 * (L - B)) := by
    rw [← pow_add]; congr 1; omega
  have hT1 := sq_one hτ₁
  have hT4 := sq_one hτ₄
  have hC : (τ₁ : GaussianInt) * τ₂ * τ₃ * τ₄ = -1 := by exact_mod_cast hc
  have key1 : star σ ^ (2 * L) - ((2 * τ₄ : ℤ) : GaussianInt) * σ ^ (2 * L) =
      (((1 : ℤ) : GaussianInt) * star σ ^ (2 * L) + ((-τ₄ : ℤ) : GaussianInt) * σ ^ (2 * L) +
        ((-τ₃ : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) -
      ((τ₁ * τ₃ : ℤ) : GaussianInt) * (((-τ₂ : ℤ) : GaussianInt) * σ ^ (2 * L) +
        ((-τ₁ : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) := by
    push_cast
    linear_combination (-((τ₄ : GaussianInt) * σ ^ (2 * L))) * hC +
      ((τ₁ : GaussianInt) * τ₂ * τ₃ * σ ^ (2 * L)) * hT4 +
      (-((τ₃ : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B))))) * hT1
  have hk1 : π ^ (2 * min A (K - A)) ∣ star σ ^ (2 * L) -
      ((2 * τ₄ : ℤ) : GaussianInt) * σ ^ (2 * L) := by
    rw [key1]
    exact dvd_sub ht (hb.mul_left _)
  have key2 : σ ^ (2 * (L - B)) * (star σ ^ (2 * B) -
        ((-(τ₁ * τ₂)) : ℤ) * σ ^ (2 * B)) =
      ((-τ₁ : ℤ) : GaussianInt) * (((-τ₂ : ℤ) : GaussianInt) * σ ^ (2 * L) +
        ((-τ₁ : ℤ) : GaussianInt) * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) := by
    rw [eL]
    push_cast
    linear_combination (-(star σ ^ (2 * B) * σ ^ (2 * (L - B)))) * hT1
  have hk2 : π ^ (2 * min A (K - A)) ∣ σ ^ (2 * (L - B)) * (star σ ^ (2 * B) -
        ((-(τ₁ * τ₂)) : ℤ) * σ ^ (2 * B)) := by
    rw [key2]
    exact hb.mul_left _
  have hk3 := ((hcop (2 * (L - B))).1).dvd_of_dvd_mul_left hk2
  have f1 : π ^ (2 * min A (K - A)) ∣ (star σ ^ 2) ^ L -
      ((2 * τ₄ : ℤ) : GaussianInt) * (σ ^ 2) ^ L := by
    rw [← pow_mul, ← pow_mul]
    exact hk1
  have f2 : π ^ (2 * min A (K - A)) ∣ (star σ ^ 2) ^ B -
      ((-(τ₁ * τ₂) : ℤ) : GaussianInt) * (σ ^ 2) ^ B := by
    rw [← pow_mul, ← pow_mul]
    exact hk3
  have h := fs2_bound hπ hπa hp f1 f2 (hcop 2).1 (two_sgn hτ₄) (sgn_neg (sgn_mul hτ₁ hτ₂))
    (by omega)
  have h' : (2 : ℤ) ^ B ≤ 2 ^ L := pow_le_pow_right₀ (by norm_num) hBL.le
  linarith

/-! ### Lemma S in the pattern mixed-π -/

theorem Ep_of12 {π σ : GaussianInt} {N L : ℕ} {e₁ e₂ : ℤ} (he₁ : e₁ = 1 ∨ e₁ = -1)
    (he₂ : e₂ = 1 ∨ e₂ = -1)
    (h : π ^ N ∣ (e₁ : GaussianInt) * star σ ^ (2 * L) + e₂ * σ ^ (2 * L)) : Ep π σ N L := by
  refine ⟨-(e₁ * e₂), sgn_neg (sgn_mul he₁ he₂), ?_⟩
  have hs := sq_one he₂
  have e : σ ^ (2 * L) - ((-(e₁ * e₂) : ℤ) : GaussianInt) * star σ ^ (2 * L) =
      (e₂ : GaussianInt) * ((e₁ : GaussianInt) * star σ ^ (2 * L) + e₂ * σ ^ (2 * L)) := by
    push_cast
    linear_combination (-(σ ^ (2 * L))) * hs
  rw [e]
  exact h.mul_left _

theorem Ep_of13 {π σ : GaussianInt} {N L B : ℕ} (hBL : B ≤ L) {e₁ e₃ : ℤ}
    (he₁ : e₁ = 1 ∨ e₁ = -1) (he₃ : e₃ = 1 ∨ e₃ = -1) (hcop : IsCoprime (π ^ N) (star σ ^ (2 * B)))
    (h : π ^ N ∣ (e₁ : GaussianInt) * star σ ^ (2 * L) +
      e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) : Ep π σ N (L - B) := by
  have eLb : star σ ^ (2 * L) = star σ ^ (2 * B) * star σ ^ (2 * (L - B)) := by
    rw [← pow_add]; congr 1; omega
  have e : (e₁ : GaussianInt) * star σ ^ (2 * L) + e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) =
      star σ ^ (2 * B) * ((e₁ : GaussianInt) * star σ ^ (2 * (L - B)) + e₃ * σ ^ (2 * (L - B))) := by
    rw [eLb]
    ring
  rw [e] at h
  have h' := hcop.dvd_of_dvd_mul_left h
  refine ⟨-(e₁ * e₃), sgn_neg (sgn_mul he₁ he₃), ?_⟩
  have hs := sq_one he₃
  have e2 : σ ^ (2 * (L - B)) - ((-(e₁ * e₃) : ℤ) : GaussianInt) * star σ ^ (2 * (L - B)) =
      (e₃ : GaussianInt) * ((e₁ : GaussianInt) * star σ ^ (2 * (L - B)) + e₃ * σ ^ (2 * (L - B))) := by
    push_cast
    linear_combination (-(σ ^ (2 * (L - B)))) * hs
  rw [e2]
  exact h'.mul_left _

theorem Ep_of23 {π σ : GaussianInt} {N L B : ℕ} (hBL : B ≤ L) {e₂ e₃ : ℤ}
    (he₂ : e₂ = 1 ∨ e₂ = -1) (he₃ : e₃ = 1 ∨ e₃ = -1) (hcop : IsCoprime (π ^ N) (σ ^ (2 * (L - B))))
    (h : π ^ N ∣ (e₂ : GaussianInt) * σ ^ (2 * L) +
      e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B)))) : Ep π σ N B := by
  have eL : σ ^ (2 * L) = σ ^ (2 * B) * σ ^ (2 * (L - B)) := by
    rw [← pow_add]; congr 1; omega
  have e : (e₂ : GaussianInt) * σ ^ (2 * L) + e₃ * (star σ ^ (2 * B) * σ ^ (2 * (L - B))) =
      σ ^ (2 * (L - B)) * ((e₂ : GaussianInt) * σ ^ (2 * B) + e₃ * star σ ^ (2 * B)) := by
    rw [eL]
    ring
  rw [e] at h
  have h' := hcop.dvd_of_dvd_mul_left h
  refine ⟨-(e₂ * e₃), sgn_neg (sgn_mul he₂ he₃), ?_⟩
  have hs := sq_one he₂
  have e2 : σ ^ (2 * B) - ((-(e₂ * e₃) : ℤ) : GaussianInt) * star σ ^ (2 * B) =
      (e₂ : GaussianInt) * ((e₂ : GaussianInt) * σ ^ (2 * B) + e₃ * star σ ^ (2 * B)) := by
    push_cast
    linear_combination (-(σ ^ (2 * B))) * hs
  rw [e2]
  exact h'.mul_left _

theorem gcd_le_min {B L : ℕ} (hB0 : 0 < B) (hBL : B < L) : Nat.gcd (L - B) B ≤ min B (L - B) :=
  le_min (Nat.le_of_dvd hB0 (Nat.gcd_dvd_right _ _))
    (Nat.le_of_dvd (by omega) (Nat.gcd_dvd_left _ _))

/-- **Lemma S in the pattern mixed-π, `X_ab = X1`** (`S1 = σ₁S2 + σ₂X1`, `X2 = σ₃S2 + σ₄X1`):
`p^(2g) < q^h`. -/
theorem lemmaS_mx1 {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hB0 : 0 < B) (hBL : B < L)
    {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K L).im)
    (h2 : (gW π σ K L K 0).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K L).im) :
    p ^ (2 * min A (K - A)) < q ^ min B (L - B) := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have b1 := bin13 hπ hπa (e₁ := -σ₂) (e₃ := 1) (e₄ := -σ₁) (σ := σ) (K := K) (L := L) (A := A) (B := B)
    (by linear_combination h1)
  have b2 := bin12 hπ hπa (e₁ := -σ₄) (e₂ := 1) (e₄ := -σ₃) (σ := σ) (K := K) (L := L) (A := A) (by linear_combination h2)
  have E1 := Ep_of13 hBL.le (sgn_neg hσ₂) (Or.inl rfl) (hcop (2 * B)).2 b1
  have E2 := Ep_of12 (sgn_neg hσ₄) (Or.inl rfl) b2
  have E3 := Ep_sub (fun k => (hcop k).2) (Nat.sub_le L B) E2 E1
  rw [show L - (L - B) = B by omega] at E3
  have E := Ep_gcd (fun k => (hcop k).2) (L - B) B E1 E3
  exact lt_of_lt_of_le (lemmaS hπ hπa hσ hσa hpp hp hq (Nat.gcd_pos_of_pos_right _ hB0).ne' E)
    (Nat.pow_le_pow_right hqp.pos (gcd_le_min hB0 hBL))

/-- **Lemma S in the pattern mixed-π, `X_ab = X2`** (`S1 = σ₁S2 + σ₂X2`, `X1 = σ₃S2 + σ₄X2`). -/
theorem lemmaS_mx2 {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hB0 : 0 < B) (hBL : B < L)
    {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L K L).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K 0).im) :
    p ^ (2 * min A (K - A)) < q ^ min B (L - B) := by
  have hcop := cop_sigma hπ hπa hpp hqp hpq hp hq (2 * min A (K - A))
  have b1 := bin23 hπ hπa (e₂ := -σ₂) (e₃ := 1) (e₄ := -σ₁) (σ := σ) (K := K) (L := L) (A := A) (B := B)
    (by linear_combination h1)
  have b2 := bin12 hπ hπa (e₁ := 1) (e₂ := -σ₄) (e₄ := -σ₃) (σ := σ) (K := K) (L := L) (A := A) (by linear_combination h2)
  have E1 := Ep_of23 hBL.le (sgn_neg hσ₂) (Or.inl rfl) (hcop (2 * (L - B))).1 b1
  have E2 := Ep_of12 (Or.inl rfl) (sgn_neg hσ₄) b2
  have E3 := Ep_sub (fun k => (hcop k).2) hBL.le E2 E1
  have E := Ep_gcd (fun k => (hcop k).2) (L - B) B E3 E1
  exact lt_of_lt_of_le (lemmaS hπ hπa hσ hσa hpp hp hq (Nat.gcd_pos_of_pos_right _ hB0).ne' E)
    (Nat.pow_le_pow_right hqp.pos (gcd_le_min hB0 hBL))

/-! ### Lemma H(b) with both exponents, and the size bound -/

theorem not_dvd_small {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) {e : ℤ}
    (he : e = 1 ∨ e = -1 ∨ e = 2 ∨ e = -2) : ¬(p : ℤ) ∣ e := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have h2 := not_dvd_two_of_split hπ hna hpp hp
  rcases he with rfl | rfl | rfl | rfl
  · exact hpZ.not_dvd_one
  · rw [dvd_neg]; exact hpZ.not_dvd_one
  · exact h2
  · rw [dvd_neg]; exact h2

/-- **Lemma H(b), both exponents:** `p^(2A) ≤ C p^(2(K−A)) q^(2 min(B, L−B))`. -/
theorem hbound {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {c₁ c₂ c₃ d₁ d₂ d₄ C : ℤ}
    (hR1 : c₁ * (gW π σ K L K L).im + c₂ * (gW π σ K L K 0).im + c₃ * (gW π σ K L K B).im = 0)
    (hR2 : d₁ * (gW π σ K L K L).im + d₂ * (gW π σ K L K 0).im + d₄ * (gW π σ K L A L).im = 0)
    (hc₃ : c₃ = 1 ∨ c₃ = -1) (hd₁ : d₁ = 1 ∨ d₁ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (he : c₂ * d₄ = 1 ∨ c₂ * d₄ = -1 ∨ c₂ * d₄ = 2 ∨ c₂ * d₄ = -2)
    (hκ : c₁ * d₂ - c₂ * d₁ = 0 ∨ c₁ * d₂ - c₂ * d₁ = 1 ∨ c₁ * d₂ - c₂ * d₁ = -1 ∨
      c₁ * d₂ - c₂ * d₁ = 2 ∨ c₁ * d₂ - c₂ * d₁ = -2 ∨ c₁ * d₂ - c₂ * d₁ = 3 ∨
      c₁ * d₂ - c₂ * d₁ = -3)
    (hκe : ¬((c₁ * d₂ - c₂ * d₁ = 2 ∨ c₁ * d₂ - c₂ * d₁ = -2) ∧
      (c₂ * d₄ = 2 ∨ c₂ * d₄ = -2)))
    (hC1 : 3 * ((c₃ * d₂) ^ 2 + (c₁ * d₂ - c₂ * d₁) ^ 2 + (c₂ * d₄) ^ 2) ≤ C)
    (hC2 : 4 * ((c₃ * d₁) ^ 2 + (c₃ * d₄) ^ 2 + (c₁ * d₂ - c₂ * d₁) ^ 2 + (c₂ * d₄) ^ 2) ≤ C) :
    (p : ℤ) ^ (2 * A) ≤ C * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) := by
  obtain ⟨l, hT⟩ := lemmaX_pi π σ hπ hπa K L B hR1
  obtain ⟨μ, hU⟩ := lemmaX_sigma π σ hσ hσa K L A hR2
  have hP : (0 : ℤ) ≤ (p : ℤ) ^ (2 * (K - A)) := pow_nonneg (Int.natCast_nonneg p) _
  by_cases hh : B ≤ L - B
  · rw [min_eq_left hh]
    have hne := M2_ne_zero hπ hπa hσ hσa hpp hqp hp hq (g := K - A) (B := B) (by omega)
      (by omega) hc₃ hd₁ hd₄ he hκ hκe
    push_cast at hne
    have h := lemmaH_bound2 hπ hπa hp hq hAK.le hBL.le hT hU hne
    have hQ : (0 : ℤ) ≤ (q : ℤ) ^ (2 * B) := pow_nonneg (Int.natCast_nonneg q) _
    calc (p : ℤ) ^ (2 * A) ≤ _ := h
      _ ≤ C * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * B) :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hC2 hP) hQ
  · rw [min_eq_right (by omega)]
    have h := lemmaH_bound1 hπ hπa hpp hqp hpq hp hq hAK hBL.le
      (not_dvd_small hπ hπa hpp hp he) hT hU
    have hQ : (0 : ℤ) ≤ (q : ℤ) ^ (2 * (L - B)) := pow_nonneg (Int.natCast_nonneg q) _
    calc (p : ℤ) ^ (2 * A) ≤ _ := h
      _ ≤ C * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * (L - B)) :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hC1 hP) hQ

/-- **The size bound** (Lemma X(ii)): `q^(2L) ≤ 9 p^(2K)` for a relation `d₁X1 + d₂X2 + d₄S2 = 0`
with `dᵢ = ±1`. -/
theorem size_U {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) (hq : ((q : ℤ) : GaussianInt) = σ * star σ)
    {K L A : ℕ} (hA0 : 0 < A) (hAK : A < K) {d₁ d₂ d₄ : ℤ} (hd₁ : d₁ = 1 ∨ d₁ = -1)
    (hd₂ : d₂ = 1 ∨ d₂ = -1) (hd₄ : d₄ = 1 ∨ d₄ = -1)
    (h : d₁ * (gW π σ K L K L).im + d₂ * (gW π σ K L K 0).im + d₄ * (gW π σ K L A L).im = 0) :
    (q : ℤ) ^ (2 * L) ≤ 9 * (p : ℤ) ^ (2 * K) := by
  obtain ⟨μ, hU⟩ := lemmaX_sigma π σ hσ hσa K L A h
  have hμ : μ ≠ 0 := by
    rintro rfl
    rw [Int.cast_zero, zero_mul] at hU
    have hd : π ∣ (d₂ : GaussianInt) * star π ^ (2 * K) := by
      have e : (d₂ : GaussianInt) * star π ^ (2 * K) = d₁ * π ^ (2 * K) +
          d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A))) := by linear_combination -hU
      rw [e]
      exact dvd_add ((dvd_pow_self π (by omega)).mul_left _)
        (((dvd_pow_self π (by omega)).mul_right _).mul_left _)
    rcases hπ.dvd_or_dvd hd with h' | h'
    · rcases hd₂ with rfl | rfl
      · exact hπ.not_isUnit (isUnit_of_dvd_one (by simpa using h'))
      · exact hπ.not_isUnit (isUnit_of_dvd_one (by simpa using h'))
    · exact hπa (hπ.associated_of_dvd (prime_star hπ) (hπ.dvd_of_dvd_pow h'))
  have hN := congrArg Zsqrtd.norm hU
  rw [Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow hq _).2] at hN
  have e : (d₁ : GaussianInt) * π ^ (2 * K) - d₂ * star π ^ (2 * K) +
      d₄ * (π ^ (2 * A) * star π ^ (2 * (K - A))) =
      (d₁ : GaussianInt) * π ^ (2 * K) * 1 + ((-d₂ : ℤ) : GaussianInt) * star π ^ (2 * K) * 1 +
        (d₄ : GaussianInt) * π ^ (2 * A) * star π ^ (2 * (K - A)) := by
    push_cast
    ring
  rw [e] at hN
  have h2 := norm_add3_le ((d₁ : GaussianInt) * π ^ (2 * K) * 1)
    (((-d₂ : ℤ) : GaussianInt) * star π ^ (2 * K) * 1)
    ((d₄ : GaussianInt) * π ^ (2 * A) * star π ^ (2 * (K - A)))
  rw [hN, norm_term, norm_term, norm_term, Zsqrtd.norm_one, (norm_split_pow hp (2 * K)).1,
    (norm_split_pow hp (2 * K)).2, (norm_split_pow hp (2 * A)).1,
    (norm_split_pow hp (2 * (K - A))).2] at h2
  have hpk : (p : ℤ) ^ (2 * A) * (p : ℤ) ^ (2 * (K - A)) = (p : ℤ) ^ (2 * K) := by
    rw [← pow_add]; congr 1; omega
  have s1 : d₁ ^ 2 = 1 := by rcases hd₁ with rfl | rfl <;> norm_num
  have s2 : (-d₂) ^ 2 = 1 := by rcases hd₂ with rfl | rfl <;> norm_num
  have s4 : d₄ ^ 2 = 1 := by rcases hd₄ with rfl | rfl <;> norm_num
  rw [s1, s2, s4] at h2
  have hμ1 : 1 ≤ μ * μ := by
    rcases lt_or_gt_of_ne hμ with h' | h' <;> nlinarith
  have hq0 : (0 : ℤ) ≤ (q : ℤ) ^ (2 * L) := pow_nonneg (Int.natCast_nonneg q) _
  nlinarith [hpk, hμ1, hq0]

/-! ### The conjugation `σ ↦ σ̄` and the exchange `π ↔ σ` on the four vectors -/

theorem gW_star_sigma (π σ : GaussianInt) (K L a b : ℕ) (hb : b ≤ L) :
    gW π (star σ) K L a b = gW π σ K L a (L - b) := by
  unfold gW
  rw [star_star, Nat.sub_sub_self hb]
  ring

theorem conj_ims (π σ : GaussianInt) {K L A B : ℕ} (hAK : A ≤ K) (hBL : B ≤ L) :
    (gW π (star σ) K L K L).im = (gW π σ K L K 0).im ∧
    (gW π (star σ) K L K 0).im = (gW π σ K L K L).im ∧
    (gW π (star σ) K L K (L - B)).im = (gW π σ K L K B).im ∧
    (gW π (star σ) K L (K - A) L).im = -(gW π σ K L A L).im := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rw [gW_star_sigma π σ K L K L le_rfl, Nat.sub_self]
  · rw [gW_star_sigma π σ K L K 0 (Nat.zero_le L), Nat.sub_zero]
  · rw [gW_star_sigma π σ K L K (L - B) (Nat.sub_le L B), Nat.sub_sub_self hBL]
  · rw [gW_star_sigma π σ K L (K - A) L le_rfl]
    exact im_gW_flip π σ hAK (le_refl L)

theorem swap_ims (π σ : GaussianInt) (K L A B : ℕ) :
    (gW π σ K L K L).im = (gW σ π L K L K).im ∧
    (gW π σ K L K 0).im = -(gW σ π L K L 0).im ∧
    (gW π σ K L K B).im = (gW σ π L K B K).im ∧
    (gW π σ K L A L).im = (gW σ π L K L A).im := by
  refine ⟨by rw [gW_swap], ?_, by rw [gW_swap], by rw [gW_swap]⟩
  rw [gW_swap]
  have := im_gW_flip σ π (le_refl L) (Nat.zero_le K)
  rw [Nat.sub_self, Nat.sub_zero] at this
  exact this

/-! ### Lemma H in the patterns -/

theorem bb_H_norm {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {a₁ a₂ b₁ b₂ : ℤ} (ha₁ : a₁ = 1 ∨ a₁ = -1)
    (ha₂ : a₂ = 1 ∨ a₂ = -1) (hb₁ : b₁ = 1 ∨ b₁ = -1) (hb₂ : b₂ = 1 ∨ b₂ = -1)
    (h1 : (gW π σ K L K B).im = a₁ * (gW π σ K L K L).im + a₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L A L).im = b₁ * (gW π σ K L K L).im + b₂ * (gW π σ K L K 0).im) :
    (p : ℤ) ^ (2 * A) ≤ 28 * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) :=
  hbound hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL (c₁ := -a₁) (c₂ := -a₂) (c₃ := 1)
    (d₁ := -b₁) (d₂ := -b₂) (d₄ := 1) (C := 28) (by linear_combination h1)
    (by linear_combination h2) (Or.inl rfl) (sgn_neg hb₁) (Or.inl rfl)
    (by rcases ha₂ with rfl | rfl <;> norm_num)
    (by rcases ha₁ with rfl | rfl <;> rcases ha₂ with rfl | rfl <;> rcases hb₁ with rfl | rfl <;>
      rcases hb₂ with rfl | rfl <;> norm_num)
    (by rcases ha₂ with rfl | rfl <;> norm_num)
    (by rcases ha₁ with rfl | rfl <;> rcases ha₂ with rfl | rfl <;> rcases hb₁ with rfl | rfl <;>
      rcases hb₂ with rfl | rfl <;> norm_num)
    (by rcases ha₁ with rfl | rfl <;> rcases ha₂ with rfl | rfl <;> rcases hb₁ with rfl | rfl <;>
      rcases hb₂ with rfl | rfl <;> norm_num)

/-- Lemma H in the pattern BB, any `A`: `p^(2(K−g)) ≤ 28 p^(2g) q^(2h)`. -/
theorem bb_H {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {a₁ a₂ b₁ b₂ : ℤ} (ha₁ : a₁ = 1 ∨ a₁ = -1)
    (ha₂ : a₂ = 1 ∨ a₂ = -1) (hb₁ : b₁ = 1 ∨ b₁ = -1) (hb₂ : b₂ = 1 ∨ b₂ = -1)
    (h1 : (gW π σ K L K B).im = a₁ * (gW π σ K L K L).im + a₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L A L).im = b₁ * (gW π σ K L K L).im + b₂ * (gW π σ K L K 0).im) :
    (p : ℤ) ^ (2 * (K - min A (K - A))) ≤
      28 * (p : ℤ) ^ (2 * min A (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) := by
  by_cases hKA : K ≤ 2 * A
  · rw [min_eq_right (by omega : K - A ≤ A), Nat.sub_sub_self hAK.le]
    exact bb_H_norm hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL ha₁ ha₂ hb₁ hb₂ h1 h2
  · rw [min_eq_left (by omega : A ≤ K - A)]
    obtain ⟨c1, c2, c3, c4⟩ := conj_ims π σ (K := K) (L := L) (A := A) (B := B) hAK.le hBL.le
    obtain ⟨hσa', hq'⟩ := split_star hσa hq
    have h1' : (gW π (star σ) K L K (L - B)).im = a₂ * (gW π (star σ) K L K L).im +
        a₁ * (gW π (star σ) K L K 0).im := by
      rw [c1, c2, c3]
      linear_combination h1
    have h2' : (gW π (star σ) K L (K - A) L).im = (-b₂) * (gW π (star σ) K L K L).im +
        (-b₁) * (gW π (star σ) K L K 0).im := by
      rw [c1, c2, c4]
      linear_combination -h2
    have := bb_H_norm hπ hπa (prime_star hσ) hσa' hpp hqp hpq hp hq' (A := K - A) (B := L - B)
      (by omega) (by omega) (by omega) ha₂ ha₁ (sgn_neg hb₂) (sgn_neg hb₁) h1' h2'
    rwa [Nat.sub_sub_self hAK.le, Nat.sub_sub_self hBL.le, min_comm] at this

theorem mx1_H_norm {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₁ : σ₁ = 1 ∨ σ₁ = -1)
    (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₃ : σ₃ = 1 ∨ σ₃ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (hc : σ₁ * σ₂ * σ₃ * σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K L).im)
    (h2 : (gW π σ K L K 0).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K L).im) :
    (p : ℤ) ^ (2 * A) ≤ 28 * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) := by
  have hs2 : σ₂ * σ₂ = 1 := by rcases hσ₂ with rfl | rfl <;> norm_num
  have hs3 : σ₃ * σ₃ = 1 := by rcases hσ₃ with rfl | rfl <;> norm_num
  exact hbound hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL (c₁ := -(2 * σ₂)) (c₂ := -(σ₁ * σ₃))
    (c₃ := 1) (d₁ := -σ₄) (d₂ := 1) (d₄ := -σ₃) (C := 28)
    (by linear_combination h1 - σ₁ * σ₃ * h2 - σ₂ * (gW π σ K L K L).im * hc +
      σ₁ * σ₃ * σ₄ * (gW π σ K L K L).im * hs2 - σ₁ * (gW π σ K L A L).im * hs3)
    (by linear_combination h2) (Or.inl rfl) (sgn_neg hσ₄) (sgn_neg hσ₃)
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;> norm_num)
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;> norm_num)
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))

theorem mx2_H_norm {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₁ : σ₁ = 1 ∨ σ₁ = -1)
    (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₃ : σ₃ = 1 ∨ σ₃ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (hc : σ₁ * σ₂ * σ₃ * σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L K L).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K 0).im) :
    (p : ℤ) ^ (2 * A) ≤ 28 * (p : ℤ) ^ (2 * (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) := by
  have hs2 : σ₂ * σ₂ = 1 := by rcases hσ₂ with rfl | rfl <;> norm_num
  have hs3 : σ₃ * σ₃ = 1 := by rcases hσ₃ with rfl | rfl <;> norm_num
  exact hbound hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL (c₁ := -(σ₁ * σ₃)) (c₂ := -(2 * σ₂))
    (c₃ := 1) (d₁ := 1) (d₂ := -σ₄) (d₄ := -σ₃) (C := 28)
    (by linear_combination h1 - σ₁ * σ₃ * h2 - σ₂ * (gW π σ K L K 0).im * hc +
      σ₁ * σ₃ * σ₄ * (gW π σ K L K 0).im * hs2 - σ₁ * (gW π σ K L A L).im * hs3)
    (by linear_combination h2) (Or.inl rfl) (Or.inl rfl) (sgn_neg hσ₃)
    (by rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;> norm_num)
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))
    (by rcases hσ₁ with rfl | rfl <;> rcases hσ₂ with rfl | rfl <;> rcases hσ₃ with rfl | rfl <;>
      rcases hσ₄ with rfl | rfl <;> (revert hc; norm_num))

/-- Lemma H in the pattern mixed-π (`X_ab = X1`), any `A`. -/
theorem mx1_H {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₁ : σ₁ = 1 ∨ σ₁ = -1)
    (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₃ : σ₃ = 1 ∨ σ₃ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (hc : σ₁ * σ₂ * σ₃ * σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K L).im)
    (h2 : (gW π σ K L K 0).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K L).im) :
    (p : ℤ) ^ (2 * (K - min A (K - A))) ≤
      28 * (p : ℤ) ^ (2 * min A (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) := by
  by_cases hKA : K ≤ 2 * A
  · rw [min_eq_right (by omega : K - A ≤ A), Nat.sub_sub_self hAK.le]
    exact mx1_H_norm hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL hσ₁ hσ₂ hσ₃ hσ₄ hc h1 h2
  · rw [min_eq_left (by omega : A ≤ K - A)]
    obtain ⟨c1, c2, c3, c4⟩ := conj_ims π σ (K := K) (L := L) (A := A) (B := B) hAK.le hBL.le
    obtain ⟨hσa', hq'⟩ := split_star hσa hq
    have h1' : (gW π (star σ) K L K (L - B)).im = (-σ₁) * (gW π (star σ) K L (K - A) L).im +
        σ₂ * (gW π (star σ) K L K 0).im := by
      rw [c2, c3, c4]
      linear_combination h1
    have h2' : (gW π (star σ) K L K L).im = (-σ₃) * (gW π (star σ) K L (K - A) L).im +
        σ₄ * (gW π (star σ) K L K 0).im := by
      rw [c1, c2, c4]
      linear_combination h2
    have := mx2_H_norm hπ hπa (prime_star hσ) hσa' hpp hqp hpq hp hq' (A := K - A) (B := L - B)
      (by omega) (by omega) (by omega) (sgn_neg hσ₁) hσ₂ (sgn_neg hσ₃) hσ₄
      (by linear_combination hc) h1' h2'
    rwa [Nat.sub_sub_self hAK.le, Nat.sub_sub_self hBL.le, min_comm] at this

/-- Lemma H in the pattern mixed-π (`X_ab = X2`), any `A`. -/
theorem mx2_H {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₁ : σ₁ = 1 ∨ σ₁ = -1)
    (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₃ : σ₃ = 1 ∨ σ₃ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (hc : σ₁ * σ₂ * σ₃ * σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L K L).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K 0).im) :
    (p : ℤ) ^ (2 * (K - min A (K - A))) ≤
      28 * (p : ℤ) ^ (2 * min A (K - A)) * (q : ℤ) ^ (2 * min B (L - B)) := by
  by_cases hKA : K ≤ 2 * A
  · rw [min_eq_right (by omega : K - A ≤ A), Nat.sub_sub_self hAK.le]
    exact mx2_H_norm hπ hπa hσ hσa hpp hqp hpq hp hq hAK hB0 hBL hσ₁ hσ₂ hσ₃ hσ₄ hc h1 h2
  · rw [min_eq_left (by omega : A ≤ K - A)]
    obtain ⟨c1, c2, c3, c4⟩ := conj_ims π σ (K := K) (L := L) (A := A) (B := B) hAK.le hBL.le
    obtain ⟨hσa', hq'⟩ := split_star hσa hq
    have h1' : (gW π (star σ) K L K (L - B)).im = (-σ₁) * (gW π (star σ) K L (K - A) L).im +
        σ₂ * (gW π (star σ) K L K L).im := by
      rw [c1, c3, c4]
      linear_combination h1
    have h2' : (gW π (star σ) K L K 0).im = (-σ₃) * (gW π (star σ) K L (K - A) L).im +
        σ₄ * (gW π (star σ) K L K L).im := by
      rw [c1, c2, c4]
      linear_combination h2
    have := mx1_H_norm hπ hπa (prime_star hσ) hσa' hpp hqp hpq hp hq' (A := K - A) (B := L - B)
      (by omega) (by omega) (by omega) (sgn_neg hσ₁) hσ₂ (sgn_neg hσ₃) hσ₄
      (by linear_combination hc) h1' h2'
    rwa [Nat.sub_sub_self hAK.le, Nat.sub_sub_self hBL.le, min_comm] at this

/-! ### The numerical end games -/

theorem num13 : ∀ L : ℕ, 5 ≤ L → 252 * (2 ^ L + 1) ^ 2 < 13 ^ L := by
  intro L hL
  induction L, hL using Nat.le_induction with
  | base => norm_num
  | succ n _ ih =>
    have h1 : (2 ^ (n + 1) + 1) ^ 2 ≤ 4 * (2 ^ n + 1) ^ 2 := by
      rw [pow_succ 2 n]
      nlinarith [Nat.zero_le (2 ^ n)]
    rw [pow_succ 13 n]
    nlinarith

theorem num25 : ∀ K : ℕ, 4 ≤ K → 28 * (2 ^ K + 1) ^ 2 < 25 ^ K := by
  intro K hK
  induction K, hK using Nat.le_induction with
  | base => norm_num
  | succ n _ ih =>
    have h1 : (2 ^ (n + 1) + 1) ^ 2 ≤ 4 * (2 ^ n + 1) ^ 2 := by
      rw [pow_succ 2 n]
      nlinarith [Nat.zero_le (2 ^ n)]
    rw [pow_succ 25 n]
    nlinarith

theorem bb_half {P Q G H K L : ℕ} (hP : 5 ≤ P) (hQ : 13 ≤ Q) (hG : 1 ≤ G) (hGK : 2 * G ≤ K)
    (hHL : 2 * H ≤ L) (F1 : P ^ (2 * G) ≤ 2 ^ L + 1)
    (F2 : P ^ (2 * (K - G)) ≤ 28 * P ^ (2 * G) * Q ^ (2 * H))
    (F5 : Q ^ (2 * L) ≤ 9 * P ^ (2 * K)) : False := by
  have eP : P ^ (2 * K) = P ^ (2 * (K - G)) * P ^ (2 * G) := by
    rw [← pow_add]; congr 1; omega
  have eQ : Q ^ (2 * L) = Q ^ (2 * (L - H)) * Q ^ (2 * H) := by
    rw [← pow_add]; congr 1; omega
  have h4 : 13 ^ L ≤ Q ^ (2 * (L - H)) :=
    (Nat.pow_le_pow_left hQ L).trans (Nat.pow_le_pow_right (by omega) (by omega))
  have h5 : 25 ≤ P ^ (2 * G) :=
    calc 25 = 5 ^ 2 := by norm_num
      _ ≤ P ^ 2 := Nat.pow_le_pow_left hP 2
      _ ≤ P ^ (2 * G) := Nat.pow_le_pow_right (by omega) (by omega)
  have hb0 : 0 < Q ^ (2 * H) := by positivity
  rw [eP, eQ] at F5
  generalize P ^ (2 * G) = a at F1 F2 F5 h5
  generalize Q ^ (2 * H) = b at F2 F5 hb0
  generalize P ^ (2 * (K - G)) = c at F2 F5
  generalize Q ^ (2 * (L - H)) = d at F5 h4
  have h1 : d * b ≤ 252 * a ^ 2 * b := by nlinarith [Nat.mul_le_mul_right a F2]
  have h2 : d ≤ 252 * a ^ 2 := Nat.le_of_mul_le_mul_right h1 hb0
  have h3 : a ^ 2 ≤ (2 ^ L + 1) ^ 2 := Nat.pow_le_pow_left F1 2
  have hL4 : L ≤ 4 := by
    by_contra hL
    have := num13 L (by omega)
    nlinarith
  have h6 : 2 ^ L ≤ 16 :=
    calc 2 ^ L ≤ 2 ^ 4 := Nat.pow_le_pow_right (by norm_num) hL4
      _ = 16 := by norm_num
  linarith

theorem bb_num {P Q G H K L : ℕ} (hP : P = 5 ∨ 13 ≤ P) (hQ : Q = 5 ∨ 13 ≤ Q) (hPQ : P ≠ Q)
    (hG : 1 ≤ G) (hGK : 2 * G ≤ K) (hH : 1 ≤ H) (hHL : 2 * H ≤ L)
    (F1 : P ^ (2 * G) ≤ 2 ^ L + 1) (F1' : Q ^ (2 * H) ≤ 2 ^ K + 1)
    (F2 : P ^ (2 * (K - G)) ≤ 28 * P ^ (2 * G) * Q ^ (2 * H))
    (F2' : Q ^ (2 * (L - H)) ≤ 28 * Q ^ (2 * H) * P ^ (2 * G))
    (F5 : Q ^ (2 * L) ≤ 9 * P ^ (2 * K)) (F5' : P ^ (2 * K) ≤ 9 * Q ^ (2 * L)) : False := by
  rcases hQ with hQ | hQ
  · have hP13 : 13 ≤ P := by
      rcases hP with hP | hP
      · exact absurd (hP.trans hQ.symm) hPQ
      · exact hP
    exact bb_half (by omega) hP13 hH hHL hGK F1' F2' F5'
  · exact bb_half (by rcases hP with hP | hP <;> omega) hQ hG hGK hHL F1 F2 F5

theorem mixed_num {P Q G H K : ℕ} (hP : 5 ≤ P) (hQ : 5 ≤ Q) (hGK : 2 * G ≤ K) (hH : 1 ≤ H)
    (M1 : P ^ (2 * G) < Q ^ H) (M2 : P ^ (2 * (K - G)) ≤ 28 * P ^ (2 * G) * Q ^ (2 * H))
    (M3 : Q ^ (2 * H) ≤ 2 ^ K + 1) : False := by
  have eP : P ^ (2 * K) = P ^ (2 * (K - G)) * P ^ (2 * G) := by
    rw [← pow_add]; congr 1; omega
  have eQ : Q ^ (2 * H) = (Q ^ H) ^ 2 := by ring
  rw [eQ] at M2 M3
  have h25 : 25 ^ K ≤ P ^ (2 * K) := by
    rw [pow_mul]
    exact Nat.pow_le_pow_left (by nlinarith) K
  have hb5 : 5 ≤ Q ^ H :=
    calc 5 ≤ Q := hQ
      _ = Q ^ 1 := (pow_one Q).symm
      _ ≤ Q ^ H := Nat.pow_le_pow_right (by omega) hH
  have hK : 4 ≤ K := by
    by_contra hK
    have h' : 2 ^ K ≤ 8 :=
      calc 2 ^ K ≤ 2 ^ 3 := Nat.pow_le_pow_right (by norm_num) (by omega)
        _ = 8 := by norm_num
    nlinarith
  have hn := num25 K hK
  rw [eP] at h25
  generalize P ^ (2 * G) = a at M1 M2 h25
  generalize Q ^ H = b at M1 M2 M3 hb5
  generalize P ^ (2 * (K - G)) = c at M2 h25
  have h1 : c * a ≤ 28 * a ^ 2 * b ^ 2 := by nlinarith [Nat.mul_le_mul_right a M2]
  have h2 : a ^ 2 < b ^ 2 := Nat.pow_lt_pow_left M1 (by norm_num)
  have h3 : (b ^ 2) ^ 2 ≤ (2 ^ K + 1) ^ 2 := Nat.pow_le_pow_left M3 2
  have hb0 : 0 < b ^ 2 := by positivity
  have h4 : 28 * a ^ 2 * b ^ 2 < 28 * (b ^ 2) ^ 2 := by nlinarith
  nlinarith

/-! ### The patterns -/

/-- A split prime is `5` or at least `13`. -/
theorem split_five_or {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hpp : p.Prime) (hp : ((p : ℤ) : GaussianInt) = π * star π) : p = 5 ∨ 13 ≤ p := by
  obtain ⟨r, hr, hr1, -, hre⟩ := split_prime_dvd hπ hna (c := (p : ℤ)) ⟨star π, hp⟩
  have hrp : r = p := by
    have h : ((r : ℤ) : GaussianInt) = ((p : ℤ) : GaussianInt) := hre.trans hp.symm
    exact_mod_cast Int.cast_injective h
  subst hrp
  have h9 : r ≠ 9 := by
    rintro rfl
    norm_num at hr
  have h1 : r ≠ 1 := hr.one_lt.ne'
  omega

/-- **The pattern BB is impossible (T2 §4).** `S1 = a₁X1 + a₂X2`, `S2 = b₁X1 + b₂X2` (imaginary
parts, signs, `a₁a₂b₁b₂ = −1`, which is what the roles `S1, S2 ∈ {c, d}` give). -/
theorem bb_false {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {a₁ a₂ b₁ b₂ : ℤ} (ha₁ : a₁ = 1 ∨ a₁ = -1)
    (ha₂ : a₂ = 1 ∨ a₂ = -1) (hb₁ : b₁ = 1 ∨ b₁ = -1) (hb₂ : b₂ = 1 ∨ b₂ = -1)
    (hc : a₁ * a₂ * b₁ * b₂ = -1)
    (h1 : (gW π σ K L K B).im = a₁ * (gW π σ K L K L).im + a₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L A L).im = b₁ * (gW π σ K L K L).im + b₂ * (gW π σ K L K 0).im) :
    False := by
  have F1 := fs2_bb hπ hπa hpp hqp hpq hp hq hBL ha₁ hb₁ hb₂ hc h1 h2
  have F2 := bb_H hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL ha₁ ha₂ hb₁ hb₂ h1 h2
  have F5 := size_U hπ hπa hσ hσa hp hq (L := L) hA0 hAK (sgn_neg hb₁) (sgn_neg hb₂) (Or.inl rfl)
    (by linear_combination h2)
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  have h1s : (gW σ π L K L A).im = b₁ * (gW σ π L K L K).im + (-b₂) * (gW σ π L K L 0).im := by
    linear_combination -s4 + h2 + b₁ * s1 + b₂ * s2
  have h2s : (gW σ π L K B K).im = a₁ * (gW σ π L K L K).im + (-a₂) * (gW σ π L K L 0).im := by
    linear_combination -s3 + h1 + a₁ * s1 + a₂ * s2
  have hcs : b₁ * (-b₂) * a₁ * (-a₂) = -1 := by linear_combination hc
  have F1' := fs2_bb hσ hσa hqp hpp (Ne.symm hpq) hq hp hAK hb₁ ha₁ (sgn_neg ha₂) hcs h1s h2s
  have F2' := bb_H hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hB0 hBL hA0 hAK hb₁ (sgn_neg hb₂)
    ha₁ (sgn_neg ha₂) h1s h2s
  have F5' := size_U hσ hσa hπ hπa hq hp (L := K) hB0 hBL (sgn_neg ha₁) ha₂ (Or.inl rfl)
    (by linear_combination h2s)
  exact bb_num (G := min A (K - A)) (H := min B (L - B)) (K := K) (L := L)
    (split_five_or hπ hπa hpp hp) (split_five_or hσ hσa hqp hq) hpq (by omega)
    (by omega) (by omega) (by omega) (by exact_mod_cast F1) (by exact_mod_cast F1')
    (by exact_mod_cast F2) (by exact_mod_cast F2') (by exact_mod_cast F5) (by exact_mod_cast F5')

/-- **The pattern mixed-π, `X_ab = X1`, is impossible (T2 §5).** `S1 = σ₁S2 + σ₂X1`,
`X2 = σ₃S2 + σ₄X1`, `σ₁σ₂σ₃σ₄ = −1`. -/
theorem mixed1_false {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₁ : σ₁ = 1 ∨ σ₁ = -1)
    (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₃ : σ₃ = 1 ∨ σ₃ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (hc : σ₁ * σ₂ * σ₃ * σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K L).im)
    (h2 : (gW π σ K L K 0).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K L).im) :
    False := by
  have M1 := lemmaS_mx1 hπ hπa hσ hσa hpp hqp hpq hp hq hB0 hBL hσ₂ hσ₄ h1 h2
  have M2 := mx1_H hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL hσ₁ hσ₂ hσ₃ hσ₄ hc h1 h2
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  have h1s : (gW σ π L K B K).im = σ₁ * (gW σ π L K L A).im + σ₂ * (gW σ π L K L K).im := by
    linear_combination -s3 + h1 + σ₁ * s4 + σ₂ * s1
  have h2s : (gW σ π L K L 0).im = (-σ₃) * (gW σ π L K L A).im +
      (-σ₄) * (gW σ π L K L K).im := by
    linear_combination s2 - h2 - σ₃ * s4 - σ₄ * s1
  have M3 := fs2_sx1 hσ hσa hqp hpp (Ne.symm hpq) hq hp hAK hσ₁ hσ₂ (sgn_neg hσ₄)
    (by linear_combination hc) h1s h2s
  exact mixed_num (K := K) (by have := split_five_or hπ hπa hpp hp; omega)
    (by have := split_five_or hσ hσa hqp hq; omega) (by omega) (by omega) M1
    (by exact_mod_cast M2) (by exact_mod_cast M3)

/-- **The pattern mixed-π, `X_ab = X2`, is impossible (T2 §5).** `S1 = σ₁S2 + σ₂X2`,
`X1 = σ₃S2 + σ₄X2`, `σ₁σ₂σ₃σ₄ = −1`. -/
theorem mixed2_false {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {σ₁ σ₂ σ₃ σ₄ : ℤ} (hσ₁ : σ₁ = 1 ∨ σ₁ = -1)
    (hσ₂ : σ₂ = 1 ∨ σ₂ = -1) (hσ₃ : σ₃ = 1 ∨ σ₃ = -1) (hσ₄ : σ₄ = 1 ∨ σ₄ = -1)
    (hc : σ₁ * σ₂ * σ₃ * σ₄ = -1)
    (h1 : (gW π σ K L K B).im = σ₁ * (gW π σ K L A L).im + σ₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L K L).im = σ₃ * (gW π σ K L A L).im + σ₄ * (gW π σ K L K 0).im) :
    False := by
  have M1 := lemmaS_mx2 hπ hπa hσ hσa hpp hqp hpq hp hq hB0 hBL hσ₂ hσ₄ h1 h2
  have M2 := mx2_H hπ hπa hσ hσa hpp hqp hpq hp hq hA0 hAK hB0 hBL hσ₁ hσ₂ hσ₃ hσ₄ hc h1 h2
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  have h1s : (gW σ π L K B K).im = σ₁ * (gW σ π L K L A).im + (-σ₂) * (gW σ π L K L 0).im := by
    linear_combination -s3 + h1 + σ₁ * s4 + σ₂ * s2
  have h2s : (gW σ π L K L K).im = σ₃ * (gW σ π L K L A).im + (-σ₄) * (gW σ π L K L 0).im := by
    linear_combination -s1 + h2 + σ₃ * s4 + σ₄ * s2
  have M3 := fs2_sx2 hσ hσa hqp hpp (Ne.symm hpq) hq hp hA0 hAK hσ₁ (sgn_neg hσ₂) (sgn_neg hσ₄)
    (by linear_combination hc) h1s h2s
  exact mixed_num (K := K) (by have := split_five_or hπ hπa hpp hp; omega)
    (by have := split_five_or hσ hσa hqp hq; omega) (by omega) (by omega) M1
    (by exact_mod_cast M2) (by exact_mod_cast M3)

/-- **The pattern mixed-σ, `X_ab = X1`** (`S2 = τ₁S1 + τ₂X1`, `X2 = τ₃S1 + τ₄X1`): the mirror of
`mixed1_false` under the exchange of `π` and `σ`. -/
theorem mixedS1_false {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {τ₁ τ₂ τ₃ τ₄ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1)
    (hτ₂ : τ₂ = 1 ∨ τ₂ = -1) (hτ₃ : τ₃ = 1 ∨ τ₃ = -1) (hτ₄ : τ₄ = 1 ∨ τ₄ = -1)
    (hc : τ₁ * τ₂ * τ₃ * τ₄ = -1)
    (h1 : (gW π σ K L A L).im = τ₁ * (gW π σ K L K B).im + τ₂ * (gW π σ K L K L).im)
    (h2 : (gW π σ K L K 0).im = τ₃ * (gW π σ K L K B).im + τ₄ * (gW π σ K L K L).im) :
    False := by
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  have h1s : (gW σ π L K L A).im = τ₁ * (gW σ π L K B K).im + τ₂ * (gW σ π L K L K).im := by
    linear_combination -s4 + h1 + τ₁ * s3 + τ₂ * s1
  have h2s : (gW σ π L K L 0).im = (-τ₃) * (gW σ π L K B K).im +
      (-τ₄) * (gW σ π L K L K).im := by
    linear_combination s2 - h2 - τ₃ * s3 - τ₄ * s1
  exact mixed1_false hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hB0 hBL hA0 hAK hτ₁ hτ₂
    (sgn_neg hτ₃) (sgn_neg hτ₄) (by linear_combination hc) h1s h2s

/-- **The pattern mixed-σ, `X_ab = X2`** (`S2 = τ₁S1 + τ₂X2`, `X1 = τ₃S1 + τ₄X2`). -/
theorem mixedS2_false {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L A B : ℕ} (hA0 : 0 < A) (hAK : A < K)
    (hB0 : 0 < B) (hBL : B < L) {τ₁ τ₂ τ₃ τ₄ : ℤ} (hτ₁ : τ₁ = 1 ∨ τ₁ = -1)
    (hτ₂ : τ₂ = 1 ∨ τ₂ = -1) (hτ₃ : τ₃ = 1 ∨ τ₃ = -1) (hτ₄ : τ₄ = 1 ∨ τ₄ = -1)
    (hc : τ₁ * τ₂ * τ₃ * τ₄ = -1)
    (h1 : (gW π σ K L A L).im = τ₁ * (gW π σ K L K B).im + τ₂ * (gW π σ K L K 0).im)
    (h2 : (gW π σ K L K L).im = τ₃ * (gW π σ K L K B).im + τ₄ * (gW π σ K L K 0).im) :
    False := by
  obtain ⟨s1, s2, s3, s4⟩ := swap_ims π σ K L A B
  have h1s : (gW σ π L K L A).im = τ₁ * (gW σ π L K B K).im + (-τ₂) * (gW σ π L K L 0).im := by
    linear_combination -s4 + h1 + τ₁ * s3 + τ₂ * s2
  have h2s : (gW σ π L K L K).im = τ₃ * (gW σ π L K B K).im + (-τ₄) * (gW σ π L K L 0).im := by
    linear_combination -s1 + h2 + τ₃ * s3 + τ₄ * s2
  exact mixed2_false hσ hσa hπ hπa hqp hpp (Ne.symm hpq) hq hp hB0 hBL hA0 hAK hτ₁
    (sgn_neg hτ₂) hτ₃ (sgn_neg hτ₄) (by linear_combination hc) h1s h2s

end MagicSquareOfSquares.NineTwoPrimes

#print axioms MagicSquareOfSquares.NineTwoPrimes.fs2_bb
#print axioms MagicSquareOfSquares.NineTwoPrimes.fs2_sx1
#print axioms MagicSquareOfSquares.NineTwoPrimes.fs2_sx2
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaS_mx1
#print axioms MagicSquareOfSquares.NineTwoPrimes.lemmaS_mx2
#print axioms MagicSquareOfSquares.NineTwoPrimes.size_U
#print axioms MagicSquareOfSquares.NineTwoPrimes.bb_H
#print axioms MagicSquareOfSquares.NineTwoPrimes.mx1_H
#print axioms MagicSquareOfSquares.NineTwoPrimes.mx2_H
#print axioms MagicSquareOfSquares.NineTwoPrimes.bb_num
#print axioms MagicSquareOfSquares.NineTwoPrimes.mixed_num
#print axioms MagicSquareOfSquares.NineTwoPrimes.bb_false
#print axioms MagicSquareOfSquares.NineTwoPrimes.mixed1_false
#print axioms MagicSquareOfSquares.NineTwoPrimes.mixed2_false
#print axioms MagicSquareOfSquares.NineTwoPrimes.mixedS1_false
#print axioms MagicSquareOfSquares.NineTwoPrimes.mixedS2_false
