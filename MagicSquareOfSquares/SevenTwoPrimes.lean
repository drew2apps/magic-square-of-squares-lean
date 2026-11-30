import MagicSquareOfSquares.NineTwoPrimesPatterns

/-!
# Seven squares, two primes `≡ 1 (mod 4)`: the statement, Step U and the support classification S2

Written by an AI model (Claude, agent K3 of run 16); not read by a person.

**The configuration** (the hourglass; Brunori's problem): `Hourglass c a b` says that
`c² − a, c² + a, c² − b, c² + b, c² − (a + b), c² + (a + b)` are squares and that these six numbers and
`c²` are seven distinct integers. No sign condition on `c` is imposed (`c` and `−c` give the same
configuration); the hypotheses force `c ≠ 0`. Seven distinct values is the same as: `a, b, a + b` are
non-zero with pairwise distinct absolute values (`sevenLines_of_hourglass`).

**The statements.**
* `SevenTwoPrimeStatement`: for every hourglass, the centre root `c` has three distinct prime factors
  `≡ 1 (mod 4)`. **This is open**; it is not proved anywhere in this repository (the written proofs of
  `experiments/research-pairing/` prove it for `c` with at most one such prime, Lemma R1, and for two
  primes with small exponents only). It is only a definition here.
* `SevenTwoPrimeBounded k₀ l₀`: the same for the centre roots whose prime factors `≡ 1 (mod 4)` are
  among two primes `p ≠ q` with `p^(k₀+1) ∤ c` and `q^(l₀+1) ∤ c`, i.e. `c = m p^k q^l` with `k ≤ k₀`,
  `l ≤ l₀` and no prime `≡ 1 (mod 4)` in `m`. `SevenTwoPrimesSmall.lean` proves the cases
  `(k₀, l₀) = (1, 1)` (S2(d), `e = pq`) and `(2, 1)` (Theorem Hg21, `e = p²q`; with the primes exchanged
  also `pq²`).
* `hourglass_two_split` (Lemma R1, `FewSplitPrimes.lean`, restated): an hourglass has two distinct
  primes `≡ 1 (mod 4)` in `c`; in particular `c` is not `m p^k`.

**What is proved here** (the set-up of Theorem S2, `experiments/research-pairing/sunit_r2/SUNIT_R2.md`
§0–§2, "Step U (four sides)" and "Shape"):
* the parametrisation of the three lines with two split primes is `NineTwoPrimes.line_form`;
* `seven_support` (Step U and the shape, S2(a)): three deviations `y₀, y₁, y₂ = y₀ + y₁` of the form
  `τᵢ M Im gW(aᵢ, bᵢ)` with pairwise distinct absolute values, not all divisible by `p²` and not all by
  `q²`, have support of shape **2a** (two corners `aᵢ ∈ {0, K}`, `bᵢ ∈ {0, L}` and one non-corner) or
  **2b** (one corner, one vector with `a ∈ {0, K}`, `0 < b < L`, one with `0 < a < K`, `b ∈ {0, L}`);
  three corners are impossible. In S2's notation (`α = a − K/2`, `β = b − L/2`) these are
  `(k, l), (k, −l), v_c` and `(k, l), (k, β_b), (α_c, ±l)`; rule C (two equal vectors) is excluded by the
  distinctness of the seven values.
* `Endgame2a K L`, `Endgame2b K L`: the end-game statements for the normalised supports (relations
  `ε₁ Im W₁ + ε₂ Im W₂ + ε₃ Im W₃ = 0`); `bounded_of_endgames`: if they hold for all `K = 2k`,
  `L = 2l` with `1 ≤ k ≤ k₀`, `1 ≤ l ≤ l₀`, then `SevenTwoPrimeBounded k₀ l₀` holds. The common factor
  is divided out as in `NineTwoPrimesReduction.lean` (strong induction on `|c|`; if `p ∣ c`, `p² ∣ a`
  and `p² ∣ b`, the configuration is divided by `p²`), which is S2's primitive scaling.

**This proves nothing open.** These are steps towards necessary conditions on a hypothetical
hourglass; nothing here decides whether one exists.
-/

namespace MagicSquareOfSquares.SevenTwoPrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

/-! ### The configuration and the statements -/

/-- **The hourglass** (seven-square configuration): `c² ∓ a`, `c² ∓ b`, `c² ∓ (a + b)` are squares,
and the seven numbers `c², c² ∓ a, c² ∓ b, c² ∓ (a + b)` are distinct. -/
def Hourglass (c a b : ℤ) : Prop :=
  IsSquare (c ^ 2 - a) ∧ IsSquare (c ^ 2 + a) ∧ IsSquare (c ^ 2 - b) ∧ IsSquare (c ^ 2 + b) ∧
  IsSquare (c ^ 2 - (a + b)) ∧ IsSquare (c ^ 2 + (a + b)) ∧
  [c ^ 2, c ^ 2 - a, c ^ 2 + a, c ^ 2 - b, c ^ 2 + b, c ^ 2 - (a + b), c ^ 2 + (a + b)].Nodup

/-- **The seven-square two-prime statement (open; not proved).** The centre root of every hourglass
has three distinct prime factors `≡ 1 (mod 4)`. -/
def SevenTwoPrimeStatement : Prop :=
  ∀ c a b : ℤ, Hourglass c a b →
    ∃ p q r : ℕ, p.Prime ∧ q.Prime ∧ r.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ r % 4 = 1 ∧
      p ≠ q ∧ p ≠ r ∧ q ≠ r ∧ (p : ℤ) ∣ c ∧ (q : ℤ) ∣ c ∧ (r : ℤ) ∣ c

/-- **The bounded two-prime statement.** No hourglass has a centre root `c` whose prime factors
`≡ 1 (mod 4)` are among two distinct primes `p, q ≡ 1 (mod 4)` with `p^(k₀+1) ∤ c` and `q^(l₀+1) ∤ c`
(that is, `c = m p^k q^l`, `k ≤ k₀`, `l ≤ l₀`, no prime `≡ 1 (mod 4)` in `m`). -/
def SevenTwoPrimeBounded (k₀ l₀ : ℕ) : Prop :=
  ∀ c a b : ℤ, Hourglass c a b → ∀ p q : ℕ, p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ≠ q →
    (∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ c → r = p ∨ r = q) →
    ¬(p : ℤ) ^ (k₀ + 1) ∣ c → ¬(q : ℤ) ^ (l₀ + 1) ∣ c → False

/-- The three lines through the centre `e²` (internal form of `Hourglass`): `e² ∓ x`, `e² ∓ y`,
`e² ∓ (x + y)` are squares, and `x`, `y`, `x + y` are non-zero with pairwise distinct absolute
values. -/
def SevenLines (e x y : ℤ) : Prop :=
  (∃ P Q : ℤ, e ^ 2 - x = P ^ 2 ∧ e ^ 2 + x = Q ^ 2) ∧
  (∃ P Q : ℤ, e ^ 2 - y = P ^ 2 ∧ e ^ 2 + y = Q ^ 2) ∧
  (∃ P Q : ℤ, e ^ 2 - (x + y) = P ^ 2 ∧ e ^ 2 + (x + y) = Q ^ 2) ∧
  x ≠ 0 ∧ y ≠ 0 ∧ x + y ≠ 0 ∧
  (x ≠ y ∧ x ≠ -y) ∧ (x ≠ x + y ∧ x ≠ -(x + y)) ∧ (y ≠ x + y ∧ y ≠ -(x + y))

theorem sq_of_isSquare {z : ℤ} (h : IsSquare z) : ∃ P : ℤ, z = P ^ 2 := by
  obtain ⟨r, hr⟩ := h
  exact ⟨r, by rw [hr, sq]⟩

/-- An hourglass gives the three lines. -/
theorem sevenLines_of_hourglass {c a b : ℤ} (h : Hourglass c a b) : SevenLines c a b := by
  obtain ⟨s1, s2, s3, s4, s5, s6, hnd⟩ := h
  obtain ⟨P₀, h1⟩ := sq_of_isSquare s1
  obtain ⟨Q₀, h2⟩ := sq_of_isSquare s2
  obtain ⟨P₁, h3⟩ := sq_of_isSquare s3
  obtain ⟨Q₁, h4⟩ := sq_of_isSquare s4
  obtain ⟨P₂, h5⟩ := sq_of_isSquare s5
  obtain ⟨Q₂, h6⟩ := sq_of_isSquare s6
  have ha : a ≠ 0 := by
    intro h0
    have hh : c ^ 2 - a = c ^ 2 := by rw [h0, sub_zero]
    simp [hh] at hnd
  have hb : b ≠ 0 := by
    intro h0
    have hh : c ^ 2 - b = c ^ 2 := by rw [h0, sub_zero]
    simp [hh] at hnd
  have hab : a + b ≠ 0 := by
    intro h0
    have hh : c ^ 2 - (a + b) = c ^ 2 := by rw [h0, sub_zero]
    simp [hh] at hnd
  refine ⟨⟨P₀, Q₀, h1, h2⟩, ⟨P₁, Q₁, h3, h4⟩, ⟨P₂, Q₂, h5, h6⟩, ha, hb, hab, ⟨?_, ?_⟩, ⟨?_, ?_⟩,
    ⟨?_, ?_⟩⟩
  · intro h0
    have hh : c ^ 2 - a = c ^ 2 - b := by rw [h0]
    simp [hh] at hnd
  · intro h0
    have hh : c ^ 2 - a = c ^ 2 + b := by linarith
    simp [hh] at hnd
  · intro h0
    exact hb (by linarith)
  · intro h0
    have hh : c ^ 2 - a = c ^ 2 + (a + b) := by linarith
    simp [hh] at hnd
  · intro h0
    exact ha (by linarith)
  · intro h0
    have hh : c ^ 2 - b = c ^ 2 + (a + b) := by linarith
    simp [hh] at hnd

/-- **Lemma R1 for the hourglass** (`FewSplitPrimes.no_three_lines_of_le_one_split`): the centre root
has two distinct prime factors `≡ 1 (mod 4)`; in particular it is not `m p^k` with no prime
`≡ 1 (mod 4)` in `m`. -/
theorem hourglass_two_split {c a b : ℤ} (h : Hourglass c a b) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p % 4 = 1 ∧ q % 4 = 1 ∧ p ≠ q ∧ (p : ℤ) ∣ c ∧ (q : ℤ) ∣ c := by
  obtain ⟨⟨P₀, Q₀, l0, l0'⟩, ⟨P₁, Q₁, l1, l1'⟩, ⟨P₂, Q₂, l2, l2'⟩, hx, hy, hs, -⟩ :=
    sevenLines_of_hourglass h
  exact no_three_lines_of_le_one_split hx hy hs l0 l0' l1 l1' l2 l2'

/-! ### Step U and the shape (S2 §2) -/

/-- `a ∈ {0, K}` gives `min(a, K − a) = 0`. -/
theorem min_of_corner {a K : ℕ} (h : a = 0 ∨ a = K) : min a (K - a) = 0 := by
  rcases h with rfl | rfl <;> simp

/-- Two indices other than a given one. -/
theorem two_others3 : ∀ j : Fin 3, ∃ i₁ i₂ : Fin 3, i₁ ≠ i₂ ∧ i₁ ≠ j ∧ i₂ ≠ j := by decide

/-- The index other than two given distinct ones. -/
theorem third3 : ∀ i j : Fin 3, i ≠ j → ∃ k : Fin 3, k ≠ i ∧ k ≠ j := by decide

/-- If every pair of `t 0, t 1, t 2` contains a zero, at most one of them is non-zero. -/
theorem one_nonzero (t : Fin 3 → ℕ) (tz : ∀ i j, i ≠ j → t i = 0 ∨ t j = 0) :
    ∃ j : Fin 3, ∀ i, i ≠ j → t i = 0 := by
  by_cases h0 : t 0 = 0
  · by_cases h1 : t 1 = 0
    · refine ⟨2, fun i hi => ?_⟩
      fin_cases i
      · exact h0
      · exact h1
      · exact absurd rfl hi
    · refine ⟨1, fun i hi => ?_⟩
      fin_cases i
      · exact h0
      · exact absurd rfl hi
      · exact (tz 1 2 (by decide)).resolve_left h1
  · refine ⟨0, fun i hi => ?_⟩
    fin_cases i
    · exact absurd rfl hi
    · exact (tz 0 1 (by decide)).resolve_left h0
    · exact (tz 0 2 (by decide)).resolve_left h0

/-- **Step U and the shape (S2(a)), for three lines.** Three deviations `y₀ = a`, `y₁ = b`,
`y₂ = a + b` of the form `yᵢ = τᵢ M Im gW(aᵢ, bᵢ)` (common `K`, `L`, `M`, `p, q ∤ M`), with pairwise
distinct absolute values, such that neither `p²` nor `q²` divides both `y₀` and `y₁`. Then the support
is of shape 2a (two corners `i₁`, `i₂` and a non-corner `j`) or of shape 2b (a corner `i`, a vector
`j₁` with `a ∈ {0, K}`, `0 < b < L`, and a vector `j₂` with `0 < a < K`, `b ∈ {0, L}`). -/
theorem seven_support {π σ : GaussianInt} (hπ : Prime π) (hπa : ¬Associated π (star π))
    (hσ : Prime σ) (hσa : ¬Associated σ (star σ)) {p q : ℕ} (hpp : p.Prime) (hqp : q.Prime)
    (hpq : p ≠ q) (hp : ((p : ℤ) : GaussianInt) = π * star π)
    (hq : ((q : ℤ) : GaussianInt) = σ * star σ) {K L : ℕ} {M : ℤ} (hM : ¬(p : ℤ) ∣ M)
    (hMq : ¬(q : ℤ) ∣ M) (a b : Fin 3 → ℕ) (τ y : Fin 3 → ℤ) (hτ : ∀ i, τ i = 1 ∨ τ i = -1)
    (ha : ∀ i, a i ≤ K) (hb : ∀ i, b i ≤ L)
    (hy : ∀ i, y i = τ i * M * (gW π σ K L (a i) (b i)).im)
    (h2 : y 2 = y 0 + y 1)
    (hdist : ∀ i j, i ≠ j → y i ≠ y j ∧ y i ≠ -y j)
    (hrp : ¬((p : ℤ) ^ 2 ∣ y 0 ∧ (p : ℤ) ^ 2 ∣ y 1))
    (hrq : ¬((q : ℤ) ^ 2 ∣ y 0 ∧ (q : ℤ) ^ 2 ∣ y 1)) :
    (∃ i₁ i₂ j : Fin 3, i₁ ≠ i₂ ∧ i₁ ≠ j ∧ i₂ ≠ j ∧
      ((a i₁ = 0 ∨ a i₁ = K) ∧ (b i₁ = 0 ∨ b i₁ = L)) ∧
      ((a i₂ = 0 ∨ a i₂ = K) ∧ (b i₂ = 0 ∨ b i₂ = L)) ∧
      ¬((a j = 0 ∨ a j = K) ∧ (b j = 0 ∨ b j = L))) ∨
    (∃ i j₁ j₂ : Fin 3, i ≠ j₁ ∧ i ≠ j₂ ∧ j₁ ≠ j₂ ∧
      ((a i = 0 ∨ a i = K) ∧ (b i = 0 ∨ b i = L)) ∧
      ((a j₁ = 0 ∨ a j₁ = K) ∧ 0 < b j₁ ∧ b j₁ < L) ∧
      (0 < a j₂ ∧ a j₂ < K ∧ (b j₂ = 0 ∨ b j₂ = L))) := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hpp
  have hqZ : Prime (q : ℤ) := Nat.prime_iff_prime_int.mp hqp
  have p2 := not_dvd_two_of_split hπ hπa hpp hp
  have q2 := not_dvd_two_of_split hσ hσa hqp hq
  obtain ⟨-, pm1, -⟩ := coef_ok hpZ p2
  obtain ⟨-, qm1, -⟩ := coef_ok hqZ q2
  obtain ⟨t, ht⟩ : ∃ t : Fin 3 → ℕ, ∀ i, t i = min (a i) (K - a i) := ⟨_, fun _ => rfl⟩
  obtain ⟨u, hu⟩ : ∃ u : Fin 3 → ℕ, ∀ i, u i = min (b i) (L - b i) := ⟨_, fun _ => rfl⟩
  have SU : ∀ i j k : Fin 3, ∀ c₁ c₂ c₃ : ℤ, ¬(p : ℤ) ∣ c₁ →
      c₁ * y i + c₂ * y j + c₃ * y k = 0 → ¬(t i < t j ∧ t i < t k) := by
    intro i j k c₁ c₂ c₃ hc h ⟨h12, h13⟩
    rw [hy i, hy j, hy k] at h
    simp only [ht] at h12 h13
    exact stepU_pi hπ hπa hpp hqp hpq hp hq (hτ i) hM hc h h12 h13
  have SV : ∀ i j k : Fin 3, ∀ c₁ c₂ c₃ : ℤ, ¬(q : ℤ) ∣ c₁ →
      c₁ * y i + c₂ * y j + c₃ * y k = 0 → ¬(u i < u j ∧ u i < u k) := by
    intro i j k c₁ c₂ c₃ hc h ⟨h12, h13⟩
    rw [hy i, hy j, hy k] at h
    simp only [hu] at h12 h13
    exact stepU_sigma hσ hσa hpp hqp hpq hp hq (hτ i) hMq hc h h12 h13
  -- some deviation among `y₀, y₁` has `a ∈ {0, K}`: otherwise `p²` divides both
  have hz : t 0 = 0 ∨ t 1 = 0 := by
    by_contra hc
    push Not at hc
    apply hrp
    constructor
    · rw [hy 0]
      exact (pow_dvd_pow (p : ℤ) (show 2 ≤ 2 * min (a 0) (K - a 0) by rw [← ht]; omega)).trans
        (dev_dvd hp K L (a 0) (b 0) (τ 0) M)
    · rw [hy 1]
      exact (pow_dvd_pow (p : ℤ) (show 2 ≤ 2 * min (a 1) (K - a 1) by rw [← ht]; omega)).trans
        (dev_dvd hp K L (a 1) (b 1) (τ 1) M)
  have hz' : u 0 = 0 ∨ u 1 = 0 := by
    by_contra hc
    push Not at hc
    apply hrq
    constructor
    · rw [hy 0]
      exact (pow_dvd_pow (q : ℤ) (show 2 ≤ 2 * min (b 0) (L - b 0) by rw [← hu]; omega)).trans
        (dev_dvd_sigma hq K L (a 0) (b 0) (τ 0) M)
    · rw [hy 1]
      exact (pow_dvd_pow (q : ℤ) (show 2 ≤ 2 * min (b 1) (L - b 1) by rw [← hu]; omega)).trans
        (dev_dvd_sigma hq K L (a 1) (b 1) (τ 1) M)
  -- Step U on the relation `y₀ + y₁ − y₂ = 0` (coefficients `±1`)
  have f0 := SU 0 1 2 (-1) (-1) 1 pm1 (by linarith)
  have f1 := SU 1 0 2 (-1) (-1) 1 pm1 (by linarith)
  have g0 := SV 0 1 2 (-1) (-1) 1 qm1 (by linarith)
  have g1 := SV 1 0 2 (-1) (-1) 1 qm1 (by linarith)
  have tz : ∀ i j : Fin 3, i ≠ j → t i = 0 ∨ t j = 0 := by
    have tz01 : t 0 = 0 ∨ t 1 = 0 := hz
    have tz02 : t 0 = 0 ∨ t 2 = 0 := hz.elim Or.inl (spread f1)
    have tz12 : t 1 = 0 ∨ t 2 = 0 := hz.elim (spread f0) Or.inl
    intro i j hij
    fin_cases i <;> fin_cases j <;>
      first | exact absurd rfl hij | assumption | exact Or.symm (by assumption)
  have uz : ∀ i j : Fin 3, i ≠ j → u i = 0 ∨ u j = 0 := by
    have uz01 : u 0 = 0 ∨ u 1 = 0 := hz'
    have uz02 : u 0 = 0 ∨ u 2 = 0 := hz'.elim Or.inl (spread g1)
    have uz12 : u 1 = 0 ∨ u 2 = 0 := hz'.elim (spread g0) Or.inl
    intro i j hij
    fin_cases i <;> fin_cases j <;>
      first | exact absurd rfl hij | assumption | exact Or.symm (by assumption)
  -- three corners are impossible (two corners in one class have equal `|y|`)
  have cv : ∀ i, t i = 0 → u i = 0 →
      (y i = M * (gW π σ K L K L).im ∨ y i = -(M * (gW π σ K L K L).im) ∨
        y i = M * (gW π σ K L K 0).im ∨ y i = -(M * (gW π σ K L K 0).im)) := by
    intro i h1 h2'
    rw [hy i]
    exact corner_val π σ (corner_of_min (ha i) (by rw [← ht i]; exact h1))
      (corner_of_min (hb i) (by rw [← hu i]; exact h2')) (hτ i) M
  have nc : ∀ i j k : Fin 3, i ≠ j → i ≠ k → j ≠ k → t i = 0 → u i = 0 → t j = 0 → u j = 0 →
      t k = 0 → u k = 0 → False := by
    intro i j k hij hik hjk a1 a2 a3 a4 a5 a6
    exact no_three_vals (cv i a1 a2) (cv j a3 a4) (cv k a5 a6) (hdist i j hij) (hdist i k hik)
      (hdist j k hjk)
  have CA : ∀ i, t i = 0 → (a i = 0 ∨ a i = K) := fun i h => corner_of_min (ha i) (by rw [← ht i]; exact h)
  have CB : ∀ i, u i = 0 → (b i = 0 ∨ b i = L) := fun i h => corner_of_min (hb i) (by rw [← hu i]; exact h)
  have NC : ∀ i, ¬(t i = 0 ∧ u i = 0) → ¬((a i = 0 ∨ a i = K) ∧ (b i = 0 ∨ b i = L)) := by
    intro i h ⟨h1, h2'⟩
    exact h ⟨by rw [ht i]; exact min_of_corner h1, by rw [hu i]; exact min_of_corner h2'⟩
  have MA : ∀ i, t i ≠ 0 → 0 < a i ∧ a i < K := fun i h => mid_of_min (ha i) (by rw [← ht i]; exact h)
  have MB : ∀ i, u i ≠ 0 → 0 < b i ∧ b i < L := fun i h => mid_of_min (hb i) (by rw [← hu i]; exact h)
  obtain ⟨jt, hjt⟩ := one_nonzero t tz
  obtain ⟨ju, hju⟩ := one_nonzero u uz
  by_cases hj : jt = ju
  · rw [← hj] at hju
    obtain ⟨i₁, i₂, h12, h1j, h2j⟩ := two_others3 jt
    refine Or.inl ⟨i₁, i₂, jt, h12, h1j, h2j, ⟨CA _ (hjt _ h1j), CB _ (hju _ h1j)⟩,
      ⟨CA _ (hjt _ h2j), CB _ (hju _ h2j)⟩, NC _ ?_⟩
    rintro ⟨e1, e2⟩
    exact nc i₁ i₂ jt h12 h1j h2j (hjt _ h1j) (hju _ h1j) (hjt _ h2j) (hju _ h2j) e1 e2
  · obtain ⟨k, hkt, hku⟩ := third3 jt ju hj
    have tk := hjt k hkt
    have uk := hju k hku
    have ujt := hju jt hj
    have tju := hjt ju (Ne.symm hj)
    by_cases e1 : t jt = 0
    · refine Or.inl ⟨k, jt, ju, hkt, hku, hj, ⟨CA _ tk, CB _ uk⟩, ⟨CA _ e1, CB _ ujt⟩, NC _ ?_⟩
      rintro ⟨-, e2⟩
      exact nc k jt ju hkt hku hj tk uk e1 ujt tju e2
    · by_cases e2 : u ju = 0
      · exact Or.inl ⟨k, ju, jt, hku, hkt, Ne.symm hj, ⟨CA _ tk, CB _ uk⟩, ⟨CA _ tju, CB _ e2⟩,
          NC _ (fun h => e1 h.1)⟩
      · have m1 := MB ju e2
        have m2 := MA jt e1
        exact Or.inr ⟨k, ju, jt, hku, hkt, Ne.symm hj, ⟨CA _ tk, CB _ uk⟩, ⟨CA _ tju, m1.1, m1.2⟩,
          ⟨m2.1, m2.2, CB _ ujt⟩⟩

/-! ### The end-game statements and the reduction -/

/-- **End game, shape 2a.** For split primes `p = π π̄ ≠ q = σ σ̄` (`p, q ≡ 1 (mod 4)`) and a
non-corner `(a, b)`, `a ≤ K`, `b ≤ L`, with `Im gW(a, b) ≠ 0`, there is no relation
`ε₁ Im gW(K, L) + ε₂ Im gW(K, 0) + ε₃ Im gW(a, b) = 0` with signs `εᵢ = ±1`. -/
def Endgame2a (K L : ℕ) : Prop :=
  ∀ (π σ : GaussianInt) (p q : ℕ), Prime π → ¬Associated π (star π) → Prime σ →
    ¬Associated σ (star σ) → p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ≠ q →
    ((p : ℤ) : GaussianInt) = π * star π → ((q : ℤ) : GaussianInt) = σ * star σ →
    ∀ (a b : ℕ), a ≤ K → b ≤ L → ¬((a = 0 ∨ a = K) ∧ (b = 0 ∨ b = L)) →
    (gW π σ K L a b).im ≠ 0 →
    ∀ (ε₁ ε₂ ε₃ : ℤ), (ε₁ = 1 ∨ ε₁ = -1) → (ε₂ = 1 ∨ ε₂ = -1) → (ε₃ = 1 ∨ ε₃ = -1) →
    ε₁ * (gW π σ K L K L).im + ε₂ * (gW π σ K L K 0).im + ε₃ * (gW π σ K L a b).im = 0 → False

/-- **End game, shape 2b.** For split primes as in `Endgame2a`, a corner `gW(K, b₀)` (`b₀ ∈ {0, L}`),
`0 < A < K`, `0 < B < L`: no relation `ε₁ Im gW(K, b₀) + ε₂ Im gW(K, B) + ε₃ Im gW(A, L) = 0`. -/
def Endgame2b (K L : ℕ) : Prop :=
  ∀ (π σ : GaussianInt) (p q : ℕ), Prime π → ¬Associated π (star π) → Prime σ →
    ¬Associated σ (star σ) → p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ≠ q →
    ((p : ℤ) : GaussianInt) = π * star π → ((q : ℤ) : GaussianInt) = σ * star σ →
    ∀ (A B b₀ : ℕ), 0 < A → A < K → 0 < B → B < L → (b₀ = 0 ∨ b₀ = L) →
    ∀ (ε₁ ε₂ ε₃ : ℤ), (ε₁ = 1 ∨ ε₁ = -1) → (ε₂ = 1 ∨ ε₂ = -1) → (ε₃ = 1 ∨ ε₃ = -1) →
    ε₁ * (gW π σ K L K b₀).im + ε₂ * (gW π σ K L K B).im + ε₃ * (gW π σ K L A L).im = 0 → False

/-- For distinct `i, j, k : Fin 3`, `f i + f j + f k = f 0 + f 1 + f 2`. -/
theorem sum_three (f : Fin 3 → ℤ) (i j k : Fin 3) (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    f i + f j + f k = f 0 + f 1 + f 2 := by
  have key : (i = 0 ∧ j = 1 ∧ k = 2) ∨ (i = 0 ∧ j = 2 ∧ k = 1) ∨ (i = 1 ∧ j = 0 ∧ k = 2) ∨
      (i = 1 ∧ j = 2 ∧ k = 0) ∨ (i = 2 ∧ j = 0 ∧ k = 1) ∨ (i = 2 ∧ j = 1 ∧ k = 0) := by
    revert i j k
    decide
  rcases key with ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ |
    ⟨rfl, rfl, rfl⟩ | ⟨rfl, rfl, rfl⟩ <;> ring

/-- Pairwise distinctness of three values, from the three pairs. -/
theorem hdist3 (y : Fin 3 → ℤ) (h01 : y 0 ≠ y 1 ∧ y 0 ≠ -y 1)
    (h02 : y 0 ≠ y 2 ∧ y 0 ≠ -y 2) (h12 : y 1 ≠ y 2 ∧ y 1 ≠ -y 2) :
    ∀ i j, i ≠ j → y i ≠ y j ∧ y i ≠ -y j := by
  intro i j hij
  fin_cases i <;> fin_cases j <;>
    first | exact absurd rfl hij | assumption | exact dist_symm (by assumption)

/-- From three deviations in some order to a relation `ε₁ w₁ + ε₂ w₂ + ε₃ w₃ = 0` with signs. -/
theorem rel_of_three (y : Fin 3 → ℤ) (h2 : y 2 = y 0 + y 1) {M : ℤ} (hM : M ≠ 0)
    {i₁ i₂ j : Fin 3} (h12 : i₁ ≠ i₂) (h1j : i₁ ≠ j) (h2j : i₂ ≠ j) {s₁ s₂ s₃ w₁ w₂ w₃ : ℤ}
    (hs₁ : s₁ = 1 ∨ s₁ = -1) (hs₂ : s₂ = 1 ∨ s₂ = -1) (hs₃ : s₃ = 1 ∨ s₃ = -1)
    (e₁ : y i₁ = s₁ * (M * w₁)) (e₂ : y i₂ = s₂ * (M * w₂)) (e₃ : y j = s₃ * (M * w₃)) :
    ∃ ε₁ ε₂ ε₃ : ℤ, (ε₁ = 1 ∨ ε₁ = -1) ∧ (ε₂ = 1 ∨ ε₂ = -1) ∧ (ε₃ = 1 ∨ ε₃ = -1) ∧
      ε₁ * w₁ + ε₂ * w₂ + ε₃ * w₃ = 0 := by
  have hc : ∀ i : Fin 3, (![1, 1, -1] : Fin 3 → ℤ) i = 1 ∨ (![1, 1, -1] : Fin 3 → ℤ) i = -1 := by
    intro i
    fin_cases i
    exacts [Or.inl rfl, Or.inl rfl, Or.inr rfl]
  have hsum : (![1, 1, -1] : Fin 3 → ℤ) i₁ * y i₁ + (![1, 1, -1] : Fin 3 → ℤ) i₂ * y i₂ +
      (![1, 1, -1] : Fin 3 → ℤ) j * y j = (![1, 1, -1] : Fin 3 → ℤ) 0 * y 0 +
      (![1, 1, -1] : Fin 3 → ℤ) 1 * y 1 + (![1, 1, -1] : Fin 3 → ℤ) 2 * y 2 :=
    sum_three (fun i => (![1, 1, -1] : Fin 3 → ℤ) i * y i) i₁ i₂ j h12 h1j h2j
  have h0 : (![1, 1, -1] : Fin 3 → ℤ) 0 * y 0 + (![1, 1, -1] : Fin 3 → ℤ) 1 * y 1 +
      (![1, 1, -1] : Fin 3 → ℤ) 2 * y 2 = 0 := by
    show (1 : ℤ) * y 0 + 1 * y 1 + (-1) * y 2 = 0
    rw [h2]
    ring
  rw [h0, e₁, e₂, e₃] at hsum
  refine ⟨(![1, 1, -1] : Fin 3 → ℤ) i₁ * s₁, (![1, 1, -1] : Fin 3 → ℤ) i₂ * s₂,
    (![1, 1, -1] : Fin 3 → ℤ) j * s₃, sgn_mul (hc _) hs₁, sgn_mul (hc _) hs₂,
    sgn_mul (hc _) hs₃, ?_⟩
  apply mul_left_cancel₀ hM
  linear_combination hsum

/-- If `e² = p^K X` with `p ∤ X`, `K = 2k`, then `p^k ∣ e`. -/
theorem pow_half_dvd {p : ℤ} {K : ℕ} {e X : ℤ} (hK : Even K) (h : e ^ 2 = p ^ K * X) :
    p ^ (K / 2) ∣ e := by
  obtain ⟨k, rfl⟩ := hK
  rw [show (k + k) / 2 = k by omega]
  have h' : (p ^ k) ^ 2 ∣ e ^ 2 := ⟨X, by rw [h]; ring⟩
  exact (Int.pow_dvd_pow_iff two_ne_zero).mp h'

/-- **The core: exactly two split primes `p ≠ q` divide `e`, no common factor `p²` or `q²`.** The
three lines reduce to the end games for the exponents `K`, `L` of `p`, `q` in `e²`. -/
theorem core_seven {e x y : ℤ} (hF : SevenLines e x y) {p q : ℕ}
    (hp : p.Prime) (hq : q.Prime) (hp1 : p % 4 = 1) (hq1 : q % 4 = 1) (hpq : p ≠ q)
    (Hpq : ∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ e → r = p ∨ r = q)
    (hE : ∀ K L : ℕ, ∀ M : ℤ, ¬(p : ℤ) ∣ M → ¬(q : ℤ) ∣ M →
      e ^ 2 = (p : ℤ) ^ K * ((q : ℤ) ^ L * M) → Endgame2a K L ∧ Endgame2b K L)
    (dp : ¬((p : ℤ) ^ 2 ∣ x ∧ (p : ℤ) ^ 2 ∣ y)) (dq : ¬((q : ℤ) ^ 2 ∣ x ∧ (q : ℤ) ^ 2 ∣ y)) :
    False := by
  obtain ⟨⟨P₀, Q₀, l0, l0'⟩, ⟨P₁, Q₁, l1, l1'⟩, ⟨P₂, Q₂, l2, l2'⟩, hx, hy, hs, d01, d02, d12⟩ := hF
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
  obtain ⟨k1, l1e, m1⟩ := exps_unique hp hq hpq hM₁ hMq₁ hM₀ hMq₀ (he₁.symm.trans he₀)
  obtain ⟨k2, l2e, m2⟩ := exps_unique hp hq hpq hM₂ hMq₂ hM₀ hMq₀ (he₂.symm.trans he₀)
  rw [k1, l1e, m1] at hy₁
  rw [k1] at ha₁
  rw [l1e] at hb₁
  rw [k2, l2e, m2] at hy₂
  rw [k2] at ha₂
  rw [l2e] at hb₂
  obtain ⟨E2a, E2b⟩ := hE K₀ L₀ M₀ hM₀ hMq₀ he₀
  have hτ : ∀ i, (![τ₀, τ₁, τ₂] : Fin 3 → ℤ) i = 1 ∨ (![τ₀, τ₁, τ₂] : Fin 3 → ℤ) i = -1 := by
    intro i
    fin_cases i
    exacts [hτ₀, hτ₁, hτ₂]
  have ha : ∀ i, (![a₀, a₁, a₂] : Fin 3 → ℕ) i ≤ K₀ := by
    intro i
    fin_cases i
    exacts [ha₀, ha₁, ha₂]
  have hb : ∀ i, (![b₀, b₁, b₂] : Fin 3 → ℕ) i ≤ L₀ := by
    intro i
    fin_cases i
    exacts [hb₀, hb₁, hb₂]
  have hyv : ∀ i, (![x, y, x + y] : Fin 3 → ℤ) i =
      (![τ₀, τ₁, τ₂] : Fin 3 → ℤ) i * M₀ *
        (gW π σ K₀ L₀ ((![a₀, a₁, a₂] : Fin 3 → ℕ) i) ((![b₀, b₁, b₂] : Fin 3 → ℕ) i)).im := by
    intro i
    fin_cases i
    exacts [hy₀, hy₁, hy₂]
  have h2' : (![x, y, x + y] : Fin 3 → ℤ) 2 =
      (![x, y, x + y] : Fin 3 → ℤ) 0 + (![x, y, x + y] : Fin 3 → ℤ) 1 := rfl
  have hdist := hdist3 (![x, y, x + y] : Fin 3 → ℤ) d01 d02 d12
  have hnz : ∀ i, (![x, y, x + y] : Fin 3 → ℤ) i ≠ 0 := by
    intro i
    fin_cases i
    exacts [hx, hy, hs]
  have hM0 : M₀ ≠ 0 := fun h0 => hM₀ (by rw [h0]; exact dvd_zero _)
  have e3 : ∀ i, (![x, y, x + y] : Fin 3 → ℤ) i = (![τ₀, τ₁, τ₂] : Fin 3 → ℤ) i *
      (M₀ * (gW π σ K₀ L₀ ((![a₀, a₁, a₂] : Fin 3 → ℕ) i)
        ((![b₀, b₁, b₂] : Fin 3 → ℕ) i)).im) := fun i => by rw [hyv i]; ring
  have im_ne : ∀ i, (gW π σ K₀ L₀ ((![a₀, a₁, a₂] : Fin 3 → ℕ) i)
      ((![b₀, b₁, b₂] : Fin 3 → ℕ) i)).im ≠ 0 := by
    intro i h0
    apply hnz i
    rw [hyv i, h0, mul_zero]
  rcases seven_support hπ hπa hσ hσa hp hq hpq hpe hqe hM₀ hMq₀ _ _ _ _ hτ ha hb hyv h2' hdist dp dq
    with ⟨i₁, i₂, j, h12, h1j, h2j, c1, c2, hnc⟩ | ⟨i, j₁, j₂, hi1, hi2, h12, ci, s1, s2⟩
  · -- shape 2a
    rcases corner_cls π σ c1.1 c1.2 (hτ i₁) M₀ with ⟨ε₁, hε₁, hi₁⟩ | ⟨ε₁, hε₁, hi₁⟩ <;>
      rcases corner_cls π σ c2.1 c2.2 (hτ i₂) M₀ with ⟨ε₂, hε₂, hi₂⟩ | ⟨ε₂, hε₂, hi₂⟩
    · exact same_cls ((hyv i₁).trans hi₁) ((hyv i₂).trans hi₂) hε₁ hε₂ (hdist i₁ i₂ h12)
    · obtain ⟨f₁, f₂, f₃, hf₁, hf₂, hf₃, hrel⟩ := rel_of_three _ h2' hM0 h12 h1j h2j hε₁ hε₂ (hτ j)
        ((hyv i₁).trans hi₁) ((hyv i₂).trans hi₂) (e3 j)
      exact E2a π σ p q hπ hπa hσ hσa hp hq hp1 hq1 hpq hpe hqe _ _ (ha j) (hb j) hnc (im_ne j)
        f₁ f₂ f₃ hf₁ hf₂ hf₃ hrel
    · obtain ⟨f₁, f₂, f₃, hf₁, hf₂, hf₃, hrel⟩ := rel_of_three _ h2' hM0 (Ne.symm h12) h2j h1j hε₂
        hε₁ (hτ j) ((hyv i₂).trans hi₂) ((hyv i₁).trans hi₁) (e3 j)
      exact E2a π σ p q hπ hπa hσ hσa hp hq hp1 hq1 hpq hpe hqe _ _ (ha j) (hb j) hnc (im_ne j)
        f₁ f₂ f₃ hf₁ hf₂ hf₃ hrel
    · exact same_cls ((hyv i₁).trans hi₁) ((hyv i₂).trans hi₂) hε₁ hε₂ (hdist i₁ i₂ h12)
  · -- shape 2b
    obtain ⟨B, ε₃, hB0, hBL, hε₃, hj₁⟩ := norm_S1 π σ s1.1 s1.2.1 s1.2.2 (hτ j₁) M₀
    obtain ⟨A, ε₄, hA0, hAK, hε₄, hj₂⟩ := norm_S2 π σ s2.1 s2.2.1 s2.2.2 (hτ j₂) M₀
    rcases corner_cls π σ ci.1 ci.2 (hτ i) M₀ with ⟨ε₁, hε₁, hi'⟩ | ⟨ε₁, hε₁, hi'⟩
    · obtain ⟨f₁, f₂, f₃, hf₁, hf₂, hf₃, hrel⟩ := rel_of_three _ h2' hM0 hi1 hi2 h12 hε₁ hε₃ hε₄
        ((hyv i).trans hi') ((hyv j₁).trans hj₁) ((hyv j₂).trans hj₂)
      exact E2b π σ p q hπ hπa hσ hσa hp hq hp1 hq1 hpq hpe hqe A B L₀ hA0 hAK hB0 hBL (Or.inr rfl)
        f₁ f₂ f₃ hf₁ hf₂ hf₃ hrel
    · obtain ⟨f₁, f₂, f₃, hf₁, hf₂, hf₃, hrel⟩ := rel_of_three _ h2' hM0 hi1 hi2 h12 hε₁ hε₃ hε₄
        ((hyv i).trans hi') ((hyv j₁).trans hj₁) ((hyv j₂).trans hj₂)
      exact E2b π σ p q hπ hπa hσ hσa hp hq hp1 hq1 hpq hpe hqe A B 0 hA0 hAK hB0 hBL (Or.inl rfl)
        f₁ f₂ f₃ hf₁ hf₂ hf₃ hrel

/-- Dividing a seven-square configuration by `p²` (`p ∣ e`, `p² ∣ x`, `p² ∣ y`). -/
theorem seven_lines_descend {p : ℤ} (hp : Prime p) {e' x' y' : ℤ}
    (h : SevenLines (p * e') (p ^ 2 * x') (p ^ 2 * y')) : SevenLines e' x' y' := by
  obtain ⟨l0, l1, l2, hx, hy, hs, d01, d02, d12⟩ := h
  refine ⟨line_descend hp rfl l0, line_descend hp rfl l1, line_descend hp (by ring) l2,
    fun h0 => hx (by linear_combination p ^ 2 * h0),
    fun h0 => hy (by linear_combination p ^ 2 * h0),
    fun h0 => hs (by linear_combination p ^ 2 * h0),
    ⟨fun h0 => d01.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d01.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d02.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d02.2 (by linear_combination p ^ 2 * h0)⟩,
    ⟨fun h0 => d12.1 (by linear_combination p ^ 2 * h0),
      fun h0 => d12.2 (by linear_combination p ^ 2 * h0)⟩⟩

/-- The exponent `K` of `p` in `e² = p^K q^L M` (`p, q ∤ M`): `K` is even, `K ≥ 2` when `p ∣ e`, and
`K ≤ 2k₀` when `p^(k₀+1) ∤ e`. -/
theorem exp_bounds {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hpq : p ≠ q) {e M : ℤ} {K L k₀ : ℕ}
    (hM : ¬(p : ℤ) ∣ M) (he : e ^ 2 = (p : ℤ) ^ K * ((q : ℤ) ^ L * M))
    (hpe : (p : ℤ) ∣ e) (hk : ¬(p : ℤ) ^ (k₀ + 1) ∣ e) :
    ∃ k : ℕ, K = 2 * k ∧ 1 ≤ k ∧ k ≤ k₀ := by
  have hpZ : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have npq : ¬(p : ℤ) ∣ (q : ℤ) := fun h' =>
    hpq ((Nat.prime_dvd_prime_iff_eq hp hq).mp (by exact_mod_cast h'))
  have hX : ¬(p : ℤ) ∣ (q : ℤ) ^ L * M := by
    intro hd'
    rcases hpZ.dvd_or_dvd hd' with h' | h'
    · exact npq (hpZ.dvd_of_dvd_pow h')
    · exact hM h'
  have evK : Even K := even_of_sq_eq hp hX he
  obtain ⟨k, hk2⟩ := evK
  refine ⟨k, by omega, ?_, ?_⟩
  · by_contra h0
    have hk0 : k = 0 := by omega
    rw [hk2, hk0, Nat.add_zero, pow_zero, one_mul] at he
    apply hX
    rw [← he]
    exact dvd_pow hpe two_ne_zero
  · by_contra h0
    apply hk
    have hd := pow_half_dvd (p := (p : ℤ)) ⟨k, hk2⟩ he
    rw [hk2, show (k + k) / 2 = k by omega] at hd
    exact (pow_dvd_pow _ (by omega)).trans hd

/-- **The reduction.** If the end games `Endgame2a`, `Endgame2b` hold for all `K = 2k`, `L = 2l` with
`1 ≤ k ≤ k₀`, `1 ≤ l ≤ l₀`, then no seven-square configuration has a centre root whose prime factors
`≡ 1 (mod 4)` are among `p, q` with `p^(k₀+1) ∤ e`, `q^(l₀+1) ∤ e` (strong induction on `|e|`; Lemma
R1 when at most one of `p, q` divides `e`). -/
theorem no_seven_lines {k₀ l₀ : ℕ}
    (hE : ∀ k l : ℕ, 1 ≤ k → k ≤ k₀ → 1 ≤ l → l ≤ l₀ →
      Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l)) :
    ∀ (n : ℕ) (e x y : ℤ), e.natAbs = n → SevenLines e x y →
    ∀ p q : ℕ, p.Prime → q.Prime → p % 4 = 1 → q % 4 = 1 → p ≠ q →
    (∀ r : ℕ, r.Prime → r % 4 = 1 → (r : ℤ) ∣ e → r = p ∨ r = q) →
    ¬(p : ℤ) ^ (k₀ + 1) ∣ e → ¬(q : ℤ) ^ (l₀ + 1) ∣ e → False := by
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro e x y hn hF p q hp hq hp1 hq1 hpq Hpq hk hl
    have hF' := hF
    obtain ⟨⟨P₀, Q₀, l0, l0'⟩, ⟨P₁, Q₁, l1, l1'⟩, ⟨P₂, Q₂, l2, l2'⟩, hx, hy, hs, -⟩ := hF'
    have he : e ≠ 0 := by
      rintro rfl
      apply hx
      nlinarith [sq_nonneg P₀, sq_nonneg Q₀]
    by_cases two : (p : ℤ) ∣ e ∧ (q : ℤ) ∣ e
    · obtain ⟨hpe, hqe⟩ := two
      have desc : ∀ r : ℕ, r.Prime → (r : ℤ) ∣ e → (r : ℤ) ^ 2 ∣ x → (r : ℤ) ^ 2 ∣ y →
          False := by
        intro r hr hre hrx hry
        obtain ⟨e', rfl⟩ := hre
        obtain ⟨x', rfl⟩ := hrx
        obtain ⟨y', rfl⟩ := hry
        have hrZ : Prime (r : ℤ) := Nat.prime_iff_prime_int.mp hr
        have he' : e' ≠ 0 := fun h0 => he (by rw [h0, mul_zero])
        refine ih e'.natAbs ?_ e' x' y' rfl (seven_lines_descend hrZ hF) p q hp hq hp1 hq1 hpq
          ?_ ?_ ?_
        · have e1 : ((r : ℤ) * e').natAbs = r * e'.natAbs := by
            rw [Int.natAbs_mul]
            rfl
          rw [← hn, e1]
          have h1 : 0 < e'.natAbs := Int.natAbs_pos.mpr he'
          have h2 : 2 ≤ r := hr.two_le
          nlinarith
        · intro s hs' hs1 hse
          exact Hpq s hs' hs1 (dvd_mul_of_dvd_right hse _)
        · exact fun h' => hk (dvd_mul_of_dvd_right h' _)
        · exact fun h' => hl (dvd_mul_of_dvd_right h' _)
      by_cases dp : (p : ℤ) ^ 2 ∣ x ∧ (p : ℤ) ^ 2 ∣ y
      · exact desc p hp hpe dp.1 dp.2
      by_cases dq : (q : ℤ) ^ 2 ∣ x ∧ (q : ℤ) ^ 2 ∣ y
      · exact desc q hq hqe dq.1 dq.2
      refine core_seven hF hp hq hp1 hq1 hpq Hpq ?_ dp dq
      intro K L M hM hMq he2
      obtain ⟨k, hK, hk1, hkk⟩ := exp_bounds hp hq hpq hM he2 hpe hk
      obtain ⟨l, hL, hl1, hll⟩ := exp_bounds hq hp (Ne.symm hpq) (e := e) (M := M) (K := L) (L := K)
        hMq (by rw [he2]; ring) hqe hl
      rw [hK, hL]
      exact hE k l hk1 hkk hl1 hll
    · refine false_of_le_one_split hx hy hs l0 l0' l1 l1' l2 l2' ?_
      intro r s hr hs' hr1 hs1 hre hse
      rcases Hpq r hr hr1 hre with h1 | h1 <;> rcases Hpq s hs' hs1 hse with h2 | h2
      · rw [h1, h2]
      · exact (two ⟨by rw [← h1]; exact hre, by rw [← h2]; exact hse⟩).elim
      · exact (two ⟨by rw [← h2]; exact hse, by rw [← h1]; exact hre⟩).elim
      · rw [h1, h2]

/-- **`SevenTwoPrimeBounded k₀ l₀` from the end games** for `K = 2k`, `L = 2l`, `1 ≤ k ≤ k₀`,
`1 ≤ l ≤ l₀`. A conditional statement; the end games for `(k₀, l₀) = (2, 1)` are proved in
`SevenTwoPrimesSmall.lean`. -/
theorem bounded_of_endgames {k₀ l₀ : ℕ}
    (hE : ∀ k l : ℕ, 1 ≤ k → k ≤ k₀ → 1 ≤ l → l ≤ l₀ →
      Endgame2a (2 * k) (2 * l) ∧ Endgame2b (2 * k) (2 * l)) :
    SevenTwoPrimeBounded k₀ l₀ := by
  intro c a b h p q hp hq hp1 hq1 hpq Hpq hk hl
  exact no_seven_lines hE _ c a b rfl (sevenLines_of_hourglass h) p q hp hq hp1 hq1 hpq Hpq hk hl

end MagicSquareOfSquares.SevenTwoPrimes

#print axioms MagicSquareOfSquares.SevenTwoPrimes.sevenLines_of_hourglass
#print axioms MagicSquareOfSquares.SevenTwoPrimes.hourglass_two_split
#print axioms MagicSquareOfSquares.SevenTwoPrimes.seven_support
#print axioms MagicSquareOfSquares.SevenTwoPrimes.core_seven
#print axioms MagicSquareOfSquares.SevenTwoPrimes.no_seven_lines
#print axioms MagicSquareOfSquares.SevenTwoPrimes.bounded_of_endgames
