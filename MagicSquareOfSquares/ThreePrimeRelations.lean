import MagicSquareOfSquares.NineTwoPrimesLemmaH

/-!
# Three primes `≡ 1 (mod 4)`: the relations at one prime (Lemma R, Lemma I, the half relation)

Kernel-checked algebraic steps of the three-prime argument of
`experiments/centre_primes/nine_three_primes_squarefree/THREE_PRIMES_SQUAREFREE.md`, "the note" below:
Lemma I of its section 4 (link 2), Lemma H, the half relation, of its section 5 (link 3), and Lemma R
of its section 6 (link 4). They are statements about Gaussian integers satisfying the linear relations
E1, E2 between imaginary parts of the pattern elements `w_a`; they are **not** statements about magic
squares. The link "magic square with centre root `M0·p₁p₂p₃` ⇒ such Gaussian primes and such a pattern
matrix `K`" (section 2 of the note) is not in this file, nor anywhere in Lean. The argument of the
note stays tier D.

**Model.** `π : Fin 3 → GaussianInt` (in use: Gaussian primes above three primes `≡ 1 (mod 4)`),
`K : Fin 3 → Fin 4 → ℤ` (in use: entries in `{−1, 0, 1}`), `bk π κ = π⁴, π²π̄², π̄⁴` for `κ = 1, 0, −1`
(the note's `b_j(κ) = (π_j^(1+κ) π̄_j^(1−κ))²`; any `κ ∉ {±1}` is treated as `0`),
`col π K a = ∏ᵢ bk (π i) (K i a)` (`w_a`), `step π K a = Im (col π K a)` (`n_a`),
`E1 : n₁ + n₂ − n₃ = 0`, `E2 : n₁ − n₂ − n₄ = 0` (columns `0, 1, 2, 3` here are `1, 2, 3, 4` there).
The note's `A_x = M0² w_x` (section 5); here `M0 = 1` (the relations are homogeneous, and every
divisibility below multiplies by `M0²`).

**What is proved here.** Fix a row `j` with `π_j` prime, not associated to `π̄_j`, `p = π_j π̄_j`.
* `phi_eq_int_mul` (the core of Lemma R(a)): `π̄⁴ Φ = π⁴ Φ̄ ⇒ Φ = t π⁴` with `t ∈ ℤ`;
  `int_of_star_eq`: a Gaussian integer equal to its conjugate is a rational integer.
* `col_twoI`: `2i·n_a = −ε_a (π̄_j⁴ V_a − π_j⁴ V̄_a)` when `ε_a = K j a = ±1`, with
  `V_a = ∏_{i≠j} b_i(−ε_a K i a)`; `relation_identity3` (the exact identity of Lemma R, no zero in the
  row): `2i·E = π̄_j⁴ Φ − π_j⁴ Φ̄` for any relation `E = λ_a n_a + λ_b n_b + λ_c n_c`, `Φ = Σ (−λ ε) V`.
* `lemmaR_a` (and `lemmaR_a_E1`, `lemmaR_a_E2`), Lemma R(a): at a row without a zero in the relation's
  columns, `E = 0 ⇒ Φ = t π_j⁴`, `t ∈ ℤ`; `lemmaR_a_bound`: `t² p_j⁴ ≤ 3(λ_a² + λ_b² + λ_c²) ∏_{i≠j} p_i⁴`
  (for E1, E2: `t² p_j⁴ ≤ 9 Q⁴`, i.e. `|t| ≤ 3Q²/p_j²`; this size bound is not in the note, whose
  chain does not use it).
* `zero_col_dvd`, `lemmaI_int`, `lemmaR_b` (Lemma R(b), and Lemma I): if `K j c = 0` then
  `p_j² ∣ n_c`; in a relation containing `n_c` the other two terms sum to `0 mod p_j²`; and
  `π_j² ∣ Φ` for the two-term `Φ` of the other two columns.
* `half_int`, `half_int_dvd`, `acol_cong`, `half_gauss` (Lemma H): from E1, E2,
  `n₄ − 2n₁ = −n₃` and `n₃ − 2n₁ = −n₄`; with the zero of row `j` in an edge column, `p_j²` divides
  `n_d − 2n₁`, and `π_j² ∣ a_d − 2a₁`, where `a_x = w_x` (`ε_x = −1`) or `−w̄_x` (`ε_x = +1`) and
  `π_j⁴ ∣ 2i n_x − a_x`.
* `two_sq_of_steps` (the arithmetic of the consequence drawn from Lemma H, no Gaussian integers): an odd
  prime `p ∣ e` with `e² + a`, `e² + b` squares, `p ∤ a`, `p ∣ b − 2a` has `p ≡ ±1 (mod 8)`.

**Differences of form from the note.**
* Lemmas R and I are stated here for any integer relation `λ_a n_a + λ_b n_b + λ_c n_c = 0` on three
  columns; the note has the two relations E1, E2.
* The note writes Lemma I and Lemma H as monomial congruences in `u_i = (π_i/π̄_i)²` modulo `π_j²`
  (`∏ u_i^(m_i) = s`, `∏ u_i^(m'_i) = t/2`). Here they are divisibilities without denominators:
  `π_j² ∣ Φ` with the two terms `V_a`, `V_b`, and `π_j² ∣ a_d − 2a₁`; the monomial forms are not stated.
* The note's identity with a zero in the row (the extra term `λ_c p_j² (W_c − W̄_c)`) is used inside the
  proof of `lemmaR_b`, not stated; the local form `F_r(X, Y)` of Lemma R is not stated.
* The note concludes `p_j ≡ 1 (mod 8)`; `two_sq_of_steps` gives `±1 (mod 8)` and does not assume
  `p ≡ 1 (mod 4)`, which excludes `7`. That `p_j ∤ n₁` is a hypothesis here.

**Satisfiability.** The `example`s at the end meet every hypothesis of `lemmaR_a` and of `lemmaR_b` on
explicit split primes, with a relation that is an identity in the steps (`n₂·n₁ − n₁·n₂ + 0·n₃ = 0`),
not with E1 or E2. E1 and E2 do hold together for degenerate pattern matrices: columns `(v, 0, v, v)`
(steps `(n, 0, n, n)`) and `(0, v, v, −v)` (steps `(0, n, n, −n)`), for any primes. No instance is known
with four non-zero steps of distinct absolute values, and the note is a written argument that a magic
square of squares gives none. So `lemmaR_a_E1`, `lemmaR_a_E2`, `half_gauss`, `half_gauss'`, whose
hypotheses fail on both degenerate families, and every statement here used with E1, E2 on a
non-degenerate `K`, are conditional: their hypotheses may never hold. That is expected of steps inside
a proof by contradiction. A search of all `K` with entries in `{−1, 0, 1}` for three triples of primes
(Python, not Lean) is `reviews/checks/revlean/e1search.py`.

**Not in Lean:** the size lemmas and the elimination (Lemmas C, Z, Z′, the bound of section 5, E, V, B,
Y, S), the certificates, link 1 and the dictionary of section 2. These are identities and
divisibilities used inside proofs by contradiction; nothing here decides whether a magic square of
squares exists. Equivalent comparisons are in the public notes of U. Schwarz (AI-generated,
unrefereed) and C. D. Long (unrefereed): section 8 of the note and `docs/NOVELTY.md`, row TRI-03.

Written by an AI model (Claude), 24 December 2026 UTC; not read by a person.
-/

namespace MagicSquareOfSquares.ThreePrimes

open MagicSquareOfSquares.GaussValuation MagicSquareOfSquares.FewSplitPrimes
  MagicSquareOfSquares.NineTwoPrimes

/-! ### Blocks -/

/-- `b(κ) = π⁴, π²π̄², π̄⁴` for `κ = 1, 0, −1`; any other `κ` gives `π²π̄²`. -/
def bk (π : GaussianInt) (κ : ℤ) : GaussianInt :=
  if κ = 1 then π ^ 4 else if κ = -1 then star π ^ 4 else π ^ 2 * star π ^ 2

theorem bk_one (π : GaussianInt) : bk π 1 = π ^ 4 := by norm_num [bk]

theorem bk_neg_one (π : GaussianInt) : bk π (-1) = star π ^ 4 := by norm_num [bk]

theorem bk_zero (π : GaussianInt) : bk π 0 = π ^ 2 * star π ^ 2 := by norm_num [bk]

/-- `conj b(κ) = b(−κ)`, for every `κ`. -/
theorem star_bk (π : GaussianInt) (κ : ℤ) : star (bk π κ) = bk π (-κ) := by
  by_cases h1 : κ = 1
  · subst h1
    rw [bk_one, bk_neg_one, star_pow]
  · by_cases h2 : κ = -1
    · subst h2
      rw [bk_neg_one, neg_neg, bk_one, star_pow, star_star]
    · have h3 : -κ ≠ 1 := by omega
      have h4 : -κ ≠ -1 := by omega
      unfold bk
      rw [if_neg h1, if_neg h2, if_neg h3, if_neg h4, star_mul', star_pow, star_pow, star_star,
        mul_comm]

theorem bk_norm {π : GaussianInt} {p : ℕ} (hp : ((p : ℤ) : GaussianInt) = π * star π) (κ : ℤ) :
    (bk π κ).norm = (p : ℤ) ^ 4 := by
  unfold bk
  split_ifs
  · exact (norm_split_pow hp 4).1
  · exact (norm_split_pow hp 4).2
  · rw [Zsqrtd.norm_mul, (norm_split_pow hp 2).1, (norm_split_pow hp 2).2]
    ring

/-- A Gaussian integer equal to its conjugate is a rational integer. -/
theorem int_of_star_eq {R : GaussianInt} (h : star R = R) : R = ((R.re : ℤ) : GaussianInt) := by
  have him : R.im = 0 := by
    have h' := congrArg Zsqrtd.im h
    rw [Zsqrtd.im_star] at h'
    omega
  apply Zsqrtd.ext
  · rw [Zsqrtd.re_intCast]
  · rw [Zsqrtd.im_intCast, him]

/-- `2i`. -/
def twoI : GaussianInt := ⟨0, 2⟩

/-- `v − v̄ = 2i · Im v`. -/
theorem sub_star_eq (v : GaussianInt) : v - star v = ((v.im : ℤ) : GaussianInt) * twoI := by
  apply Zsqrtd.ext
  · simp only [twoI, Zsqrtd.re_sub, Zsqrtd.re_star, Zsqrtd.re_mul, Zsqrtd.re_intCast,
      Zsqrtd.im_intCast]
    ring
  · simp only [twoI, Zsqrtd.im_sub, Zsqrtd.im_star, Zsqrtd.im_mul, Zsqrtd.re_intCast,
      Zsqrtd.im_intCast]
    ring

/-! ### Lemma R(a), the one-prime core (section 6 of the note) -/

/-- **Lemma R(a), core.** If `π` is a Gaussian prime not associated to `π̄`, `p = π π̄`, and
`π̄⁴ Φ = π⁴ Φ̄`, then `Φ = t π⁴` with `t` a rational integer. -/
theorem phi_eq_int_mul {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π * star π) {Φ : GaussianInt}
    (h : star π ^ 4 * Φ = π ^ 4 * star Φ) : ∃ t : ℤ, Φ = (t : GaussianInt) * π ^ 4 := by
  have hRs : star (star π ^ 4 * Φ) = star π ^ 4 * Φ := by
    rw [star_mul', star_pow, star_star, h]
  have hint := int_of_star_eq hRs
  have hcop : IsCoprime (π ^ 4) (star π ^ 4) :=
    ((hπ.coprime_iff_not_dvd).mpr (not_dvd_star_of_not_associated hπ hna)).pow
  have h1 : π ^ 4 ∣ star π ^ 4 * Φ := ⟨star Φ, h⟩
  have h2 : star π ^ 4 ∣ star π ^ 4 * Φ := dvd_mul_right _ _
  have h3 : ((p : ℤ) : GaussianInt) ^ 4 ∣ (((star π ^ 4 * Φ).re : ℤ) : GaussianInt) := by
    rw [← hint, hp, mul_pow]
    exact hcop.mul_dvd h1 h2
  rw [pow_intCast_dvd_intCast_iff] at h3
  obtain ⟨s, hs⟩ := h3
  refine ⟨s, ?_⟩
  have hne : star π ^ 4 ≠ 0 := pow_ne_zero _ (prime_star hπ).ne_zero
  apply mul_left_cancel₀ hne
  calc star π ^ 4 * Φ = (((star π ^ 4 * Φ).re : ℤ) : GaussianInt) := hint
    _ = ((p : ℤ) : GaussianInt) ^ 4 * (s : GaussianInt) := by rw [hs, Int.cast_mul, Int.cast_pow]
    _ = star π ^ 4 * ((s : GaussianInt) * π ^ 4) := by rw [hp]; ring

/-! ### The pattern elements -/

/-- A pattern matrix: 3 rows (primes) × 4 columns (`n₁, n₂, n₃, n₄`). -/
abbrev Pat := Fin 3 → Fin 4 → ℤ

/-- `w_a = ∏ᵢ b_i(K i a)`. -/
def col (π : Fin 3 → GaussianInt) (K : Pat) (a : Fin 4) : GaussianInt :=
  ∏ i, bk (π i) (K i a)

/-- `n_a = Im w_a`. -/
def step (π : Fin 3 → GaussianInt) (K : Pat) (a : Fin 4) : ℤ := (col π K a).im

/-- `E1 : n₁ + n₂ − n₃ = 0`. -/
def E1 (π : Fin 3 → GaussianInt) (K : Pat) : Prop := step π K 0 + step π K 1 - step π K 2 = 0

/-- `E2 : n₁ − n₂ − n₄ = 0`. -/
def E2 (π : Fin 3 → GaussianInt) (K : Pat) : Prop := step π K 0 - step π K 1 - step π K 3 = 0

/-- `W_a = ∏_{i ≠ j} b_i(K i a)` (the note's `W_a`, section 6). -/
def Wr (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a : Fin 4) : GaussianInt :=
  ∏ i ∈ Finset.univ.erase j, bk (π i) (K i a)

/-- `V_a = ∏_{i ≠ j} b_i(−ε_a K i a)`, `ε_a = K j a` (the note's `V_a`, section 6). -/
def Vr (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a : Fin 4) : GaussianInt :=
  ∏ i ∈ Finset.univ.erase j, bk (π i) (-(K j a) * K i a)

theorem col_split (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a : Fin 4) :
    col π K a = bk (π j) (K j a) * Wr π K j a := by
  unfold col Wr
  exact (Finset.mul_prod_erase Finset.univ (fun i => bk (π i) (K i a)) (Finset.mem_univ j)).symm

theorem Vr_of_neg {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {a : Fin 4} (h : K j a = -1) :
    Vr π K j a = Wr π K j a := by
  unfold Vr Wr
  rw [h]
  simp only [neg_neg, one_mul]

theorem Vr_of_pos {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {a : Fin 4} (h : K j a = 1) :
    Vr π K j a = star (Wr π K j a) := by
  unfold Vr Wr
  rw [h, ← starRingEnd_apply, map_prod]
  simp only [starRingEnd_apply, star_bk, neg_mul, one_mul]

/-- **Lemma R, one column.** For `ε_a = K j a = ±1`: `2i·n_a = −ε_a (π̄_j⁴ V_a − π_j⁴ V̄_a)`. -/
theorem col_twoI (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a : Fin 4)
    (hε : K j a = 1 ∨ K j a = -1) :
    ((step π K a : ℤ) : GaussianInt) * twoI =
      -((K j a : ℤ) : GaussianInt) *
        (star (π j) ^ 4 * Vr π K j a - π j ^ 4 * star (Vr π K j a)) := by
  rw [step, ← sub_star_eq, col_split π K j a]
  rcases hε with h | h
  · rw [Vr_of_pos h, h, bk_one, star_star, star_mul', star_pow, Int.cast_one]
    ring
  · rw [Vr_of_neg h, h, bk_neg_one, star_mul', star_pow, star_star, Int.cast_neg, Int.cast_one]
    ring

/-! ### Lemma R for a three-term relation -/

/-- `Φ = Σ (−λ ε) V` over three columns `a, b, c` of a relation `λ_a n_a + λ_b n_b + λ_c n_c`. -/
def phi3 (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a b c : Fin 4) (la lb lc : ℤ) :
    GaussianInt :=
  -((la * K j a : ℤ) : GaussianInt) * Vr π K j a - ((lb * K j b : ℤ) : GaussianInt) * Vr π K j b
    - ((lc * K j c : ℤ) : GaussianInt) * Vr π K j c

/-- **Lemma R, the exact identity** (no zero in the row). For three columns with non-zero entries in
row `j`: `2i·(λ_a n_a + λ_b n_b + λ_c n_c) = π̄_j⁴ Φ − π_j⁴ Φ̄`. No hypothesis on `π`. -/
theorem relation_identity3 (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a b c : Fin 4)
    (la lb lc : ℤ) (ha : K j a = 1 ∨ K j a = -1) (hb : K j b = 1 ∨ K j b = -1)
    (hc : K j c = 1 ∨ K j c = -1) :
    ((la * step π K a + lb * step π K b + lc * step π K c : ℤ) : GaussianInt) * twoI =
      star (π j) ^ 4 * phi3 π K j a b c la lb lc -
        π j ^ 4 * star (phi3 π K j a b c la lb lc) := by
  have ea := col_twoI π K j a ha
  have eb := col_twoI π K j b hb
  have ec := col_twoI π K j c hc
  simp only [phi3, star_sub, star_neg, star_mul', star_intCast]
  push_cast at ea eb ec ⊢
  linear_combination (la : GaussianInt) * ea + (lb : GaussianInt) * eb + (lc : GaussianInt) * ec

/-- **Lemma R(a)** (section 6 of the note). At a row `j` with `π_j` a Gaussian prime not associated to
its conjugate, `p_j = π_j π̄_j`, and non-zero entries in the three columns of a relation
`λ_a n_a + λ_b n_b + λ_c n_c = 0`: `Φ = t π_j⁴` with `t` a rational integer. -/
theorem lemmaR_a {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} (hπ : Prime (π j))
    (hna : ¬Associated (π j) (star (π j))) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) {a b c : Fin 4} {la lb lc : ℤ}
    (ha : K j a = 1 ∨ K j a = -1) (hb : K j b = 1 ∨ K j b = -1) (hc : K j c = 1 ∨ K j c = -1)
    (hE : la * step π K a + lb * step π K b + lc * step π K c = 0) :
    ∃ t : ℤ, phi3 π K j a b c la lb lc = (t : GaussianInt) * π j ^ 4 := by
  apply phi_eq_int_mul hπ hna hp
  have h := relation_identity3 π K j a b c la lb lc ha hb hc
  rw [hE, Int.cast_zero, zero_mul] at h
  exact sub_eq_zero.mp h.symm

/-- Lemma R(a) for `E1` (`λ = (1, 1, −1)` on columns `n₁, n₂, n₃`). -/
theorem lemmaR_a_E1 {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} (hπ : Prime (π j))
    (hna : ¬Associated (π j) (star (π j))) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j))
    (h0 : K j 0 = 1 ∨ K j 0 = -1) (h1 : K j 1 = 1 ∨ K j 1 = -1) (h2 : K j 2 = 1 ∨ K j 2 = -1)
    (hE : E1 π K) : ∃ t : ℤ, phi3 π K j 0 1 2 1 1 (-1) = (t : GaussianInt) * π j ^ 4 :=
  lemmaR_a hπ hna hp h0 h1 h2 (by unfold E1 at hE; linarith)

/-- Lemma R(a) for `E2` (`λ = (1, −1, −1)` on columns `n₁, n₂, n₄`). -/
theorem lemmaR_a_E2 {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} (hπ : Prime (π j))
    (hna : ¬Associated (π j) (star (π j))) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j))
    (h0 : K j 0 = 1 ∨ K j 0 = -1) (h1 : K j 1 = 1 ∨ K j 1 = -1) (h3 : K j 3 = 1 ∨ K j 3 = -1)
    (hE : E2 π K) : ∃ t : ℤ, phi3 π K j 0 1 3 1 (-1) (-1) = (t : GaussianInt) * π j ^ 4 :=
  lemmaR_a hπ hna hp h0 h1 h3 (by unfold E2 at hE; linarith)

theorem norm_Vr {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {a : Fin 4} {p : Fin 3 → ℕ}
    (hp : ∀ i, ((p i : ℤ) : GaussianInt) = π i * star (π i)) :
    (Vr π K j a).norm = ∏ i ∈ Finset.univ.erase j, ((p i : ℤ)) ^ 4 := by
  let N : GaussianInt →* ℤ :=
    { toFun := Zsqrtd.norm, map_one' := Zsqrtd.norm_one, map_mul' := Zsqrtd.norm_mul }
  have e : (Vr π K j a).norm = N (Vr π K j a) := rfl
  rw [e, Vr, map_prod]
  exact Finset.prod_congr rfl (fun i _ => bk_norm (hp i) _)

/-- The size bound of Lemma R(a): `t² p_j⁴ ≤ 3 (λ_a² + λ_b² + λ_c²) ∏_{i ≠ j} p_i⁴`. -/
theorem lemmaR_a_bound {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : Fin 3 → ℕ}
    (hp : ∀ i, ((p i : ℤ) : GaussianInt) = π i * star (π i)) {a b c : Fin 4} {la lb lc : ℤ}
    (ha : K j a = 1 ∨ K j a = -1) (hb : K j b = 1 ∨ K j b = -1) (hc : K j c = 1 ∨ K j c = -1)
    {t : ℤ} (ht : phi3 π K j a b c la lb lc = (t : GaussianInt) * π j ^ 4) :
    t ^ 2 * (p j : ℤ) ^ 4 ≤
      3 * (la ^ 2 + lb ^ 2 + lc ^ 2) * ∏ i ∈ Finset.univ.erase j, ((p i : ℤ)) ^ 4 := by
  have hN : (phi3 π K j a b c la lb lc).norm = t ^ 2 * (p j : ℤ) ^ 4 := by
    rw [ht, Zsqrtd.norm_mul, Zsqrtd.norm_intCast, (norm_split_pow (hp j) 4).1]
    ring
  have term : ∀ (l : ℤ) (d : Fin 4), (K j d = 1 ∨ K j d = -1) →
      ((-((l * K j d : ℤ) : GaussianInt)) * Vr π K j d).norm =
        l ^ 2 * ∏ i ∈ Finset.univ.erase j, ((p i : ℤ)) ^ 4 := by
    intro l d hd
    rw [Zsqrtd.norm_mul, Zsqrtd.norm_neg, Zsqrtd.norm_intCast, norm_Vr hp]
    rcases hd with h | h <;> rw [h] <;> ring
  have hsplit : phi3 π K j a b c la lb lc =
      (-((la * K j a : ℤ) : GaussianInt)) * Vr π K j a +
        (-((lb * K j b : ℤ) : GaussianInt)) * Vr π K j b +
        (-((lc * K j c : ℤ) : GaussianInt)) * Vr π K j c := by
    unfold phi3
    ring
  have h3 := norm_add3_le ((-((la * K j a : ℤ) : GaussianInt)) * Vr π K j a)
    ((-((lb * K j b : ℤ) : GaussianInt)) * Vr π K j b)
    ((-((lc * K j c : ℤ) : GaussianInt)) * Vr π K j c)
  rw [← hsplit, hN, term la a ha, term lb b hb, term lc c hc] at h3
  nlinarith [h3]

/-! ### Lemma R(b) = Lemma I (a zero in the row) -/

/-- A zero `K j c = 0` gives `p_j² ∣ n_c`. -/
theorem zero_col_dvd {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {c : Fin 4} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (hc : K j c = 0) :
    (p : ℤ) ^ 2 ∣ step π K c := by
  have e : col π K c = (((p : ℤ) ^ 2 : ℤ) : GaussianInt) * Wr π K j c := by
    rw [col_split π K j c, hc, bk_zero, Int.cast_pow, hp]
    ring
  exact ⟨(Wr π K j c).im, by rw [step, e, im_intCast_mul]⟩

theorem zero_col_dvd_gauss {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {c : Fin 4} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (hc : K j c = 0) :
    π j ^ 2 ∣ ((step π K c : ℤ) : GaussianInt) := by
  obtain ⟨m, hm⟩ := zero_col_dvd hp hc
  rw [hm, Int.cast_mul, Int.cast_pow, hp]
  exact ⟨star (π j) ^ 2 * (m : GaussianInt), by ring⟩

/-- **Lemma I, integer form** (section 4 of the note): with the zero of row `j` in column `c` of a relation
`λ_a n_a + λ_b n_b + λ_c n_c = 0`, `p_j² ∣ λ_a n_a + λ_b n_b`. -/
theorem lemmaI_int {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) {a b c : Fin 4} {la lb lc : ℤ}
    (hc : K j c = 0) (hE : la * step π K a + lb * step π K b + lc * step π K c = 0) :
    (p : ℤ) ^ 2 ∣ la * step π K a + lb * step π K b := by
  have h := zero_col_dvd hp hc
  have e : la * step π K a + lb * step π K b = -(lc * step π K c) := by linarith
  rw [e]
  exact dvd_neg.mpr (dvd_mul_of_dvd_right h _)

/-- `Φ = (−λ_a ε_a) V_a + (−λ_b ε_b) V_b` over the two non-zero columns. -/
def phi2 (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a b : Fin 4) (la lb : ℤ) :
    GaussianInt :=
  -((la * K j a : ℤ) : GaussianInt) * Vr π K j a - ((lb * K j b : ℤ) : GaussianInt) * Vr π K j b

/-- **Lemma R(b)** (section 6 of the note; Lemma I of section 4 in Gaussian form). With exactly
one zero of row `j` among the three columns of `λ_a n_a + λ_b n_b + λ_c n_c = 0`, in column `c`:
`π_j² ∣ Φ`, `Φ` the two-term sum over `a, b`. -/
theorem lemmaR_b {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} (hπ : Prime (π j))
    (hna : ¬Associated (π j) (star (π j))) {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) {a b c : Fin 4} {la lb lc : ℤ}
    (ha : K j a = 1 ∨ K j a = -1) (hb : K j b = 1 ∨ K j b = -1) (hc : K j c = 0)
    (hE : la * step π K a + lb * step π K b + lc * step π K c = 0) :
    π j ^ 2 ∣ phi2 π K j a b la lb := by
  have ea := col_twoI π K j a ha
  have eb := col_twoI π K j b hb
  have hE' : (la : GaussianInt) * (step π K a : GaussianInt) + (lb : GaussianInt) * step π K b +
      (lc : GaussianInt) * step π K c = 0 := by exact_mod_cast hE
  have key : star (π j) ^ 4 * phi2 π K j a b la lb =
      π j ^ 4 * star (phi2 π K j a b la lb) -
        twoI * (lc : GaussianInt) * ((step π K c : ℤ) : GaussianInt) := by
    simp only [phi2, star_sub, star_neg, star_mul', star_intCast]
    push_cast at ea eb ⊢
    linear_combination twoI * hE' - (la : GaussianInt) * ea - (lb : GaussianInt) * eb
  have hXc := zero_col_dvd_gauss hp hc
  have hcop : IsCoprime (π j ^ 2) (star (π j) ^ 4) :=
    ((hπ.coprime_iff_not_dvd).mpr (not_dvd_star_of_not_associated hπ hna)).pow
  apply hcop.dvd_of_dvd_mul_left
  rw [key]
  exact dvd_sub (dvd_mul_of_dvd_left (pow_dvd_pow _ (by norm_num)) _)
    (dvd_mul_of_dvd_right hXc _)

/-! ### The half relation (Lemma H, section 5 of the note) -/

/-- From `E1`, `E2`: `n₄ − 2n₁ = −n₃` and `n₃ − 2n₁ = −n₄`. -/
theorem half_int {π : Fin 3 → GaussianInt} {K : Pat} (h1 : E1 π K) (h2 : E2 π K) :
    step π K 3 - 2 * step π K 0 = -step π K 2 ∧ step π K 2 - 2 * step π K 0 = -step π K 3 := by
  unfold E1 at h1
  unfold E2 at h2
  constructor <;> linarith

/-- **Half relation, integer form**: zero of row `j` in column `n₃` ⇒ `p_j² ∣ n₄ − 2n₁`. -/
theorem half_int_dvd {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (h1 : E1 π K) (h2 : E2 π K)
    (hc : K j 2 = 0) : (p : ℤ) ^ 2 ∣ step π K 3 - 2 * step π K 0 := by
  rw [(half_int h1 h2).1]
  exact dvd_neg.mpr (zero_col_dvd hp hc)

/-- **Half relation, integer form**: zero of row `j` in column `n₄` ⇒ `p_j² ∣ n₃ − 2n₁`. -/
theorem half_int_dvd' {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (h1 : E1 π K) (h2 : E2 π K)
    (hc : K j 3 = 0) : (p : ℤ) ^ 2 ∣ step π K 2 - 2 * step π K 0 := by
  rw [(half_int h1 h2).2]
  exact dvd_neg.mpr (zero_col_dvd hp hc)

/-- `a_x = w_x` if `ε_x = −1`, `−w̄_x` otherwise (the note's `a_x`, section 5, with `M0 = 1`). -/
def acol (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a : Fin 4) : GaussianInt :=
  if K j a = -1 then col π K a else -star (col π K a)

/-- **Lemma H, first step.** For `ε_x = ±1`: `π_j⁴ ∣ 2i·n_x − a_x`. -/
theorem acol_cong (π : Fin 3 → GaussianInt) (K : Pat) (j : Fin 3) (a : Fin 4)
    (hε : K j a = 1 ∨ K j a = -1) :
    π j ^ 4 ∣ ((step π K a : ℤ) : GaussianInt) * twoI - acol π K j a := by
  rw [step, ← sub_star_eq]
  rcases hε with h | h
  · have hne : K j a ≠ -1 := by rw [h]; norm_num
    rw [acol, if_neg hne, col_split π K j a, h, bk_one]
    exact ⟨Wr π K j a, by ring⟩
  · rw [acol, if_pos h, col_split π K j a, h, bk_neg_one, star_mul', star_pow, star_star]
    exact ⟨-star (Wr π K j a), by ring⟩

theorem half_gauss_gen {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) {c d : Fin 4}
    (hrel : step π K d - 2 * step π K 0 = -step π K c) (hc : K j c = 0)
    (h0 : K j 0 = 1 ∨ K j 0 = -1) (hd : K j d = 1 ∨ K j d = -1) :
    π j ^ 2 ∣ acol π K j d - 2 * acol π K j 0 := by
  have hXc := zero_col_dvd_gauss hp hc
  have hd4 := acol_cong π K j d hd
  have h04 := acol_cong π K j 0 h0
  have hrelc : ((step π K d : ℤ) : GaussianInt) - 2 * ((step π K 0 : ℤ) : GaussianInt) =
      -((step π K c : ℤ) : GaussianInt) := by exact_mod_cast hrel
  have e : acol π K j d - 2 * acol π K j 0 =
      -(((step π K d : ℤ) : GaussianInt) * twoI - acol π K j d) +
        2 * (((step π K 0 : ℤ) : GaussianInt) * twoI - acol π K j 0) -
        twoI * ((step π K c : ℤ) : GaussianInt) := by
    linear_combination twoI * hrelc
  rw [e]
  have h42 : π j ^ 2 ∣ π j ^ 4 := pow_dvd_pow _ (by norm_num)
  exact dvd_sub (dvd_add (dvd_neg.mpr (h42.trans hd4)) (dvd_mul_of_dvd_right (h42.trans h04) _))
    (dvd_mul_of_dvd_right hXc _)

/-- **Half relation, Gaussian form** (Lemma H), zero of row `j` in column `n₃`
(`c = 3`, `d = 4` there): `π_j² ∣ a₄ − 2a₁`. -/
theorem half_gauss {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (h1 : E1 π K) (h2 : E2 π K)
    (hc : K j 2 = 0) (h0 : K j 0 = 1 ∨ K j 0 = -1) (hd : K j 3 = 1 ∨ K j 3 = -1) :
    π j ^ 2 ∣ acol π K j 3 - 2 * acol π K j 0 :=
  half_gauss_gen hp (half_int h1 h2).1 hc h0 hd

/-- **Half relation, Gaussian form**, zero of row `j` in column `n₄` (`c = 4`, `d = 3` there):
`π_j² ∣ a₃ − 2a₁`. -/
theorem half_gauss' {π : Fin 3 → GaussianInt} {K : Pat} {j : Fin 3} {p : ℕ}
    (hp : ((p : ℤ) : GaussianInt) = π j * star (π j)) (h1 : E1 π K) (h2 : E2 π K)
    (hc : K j 3 = 0) (h0 : K j 0 = 1 ∨ K j 0 = -1) (hd : K j 2 = 1 ∨ K j 2 = -1) :
    π j ^ 2 ∣ acol π K j 2 - 2 * acol π K j 0 :=
  half_gauss_gen hp (half_int h1 h2).2 hc h0 hd

/-! ### `p ≡ ±1 (mod 8)` (the consequence of Lemma H, section 5 of the note) -/

/-- **The mod-8 step.** An odd prime `p ∣ e` with `e² + a`, `e² + b` squares, `p ∤ a` and
`p ∣ b − 2a` satisfies `p ≡ ±1 (mod 8)`. -/
theorem two_sq_of_steps {p : ℕ} [Fact p.Prime] (hp2 : p ≠ 2) {e a b : ℤ} (hpe : (p : ℤ) ∣ e)
    (ha : IsSquare (e ^ 2 + a)) (hb : IsSquare (e ^ 2 + b)) (hpa : ¬(p : ℤ) ∣ a)
    (hab : (p : ℤ) ∣ b - 2 * a) : p % 8 = 1 ∨ p % 8 = 7 := by
  obtain ⟨x, hx⟩ := ha
  obtain ⟨y, hy⟩ := hb
  have he : (e : ZMod p) = 0 := (ZMod.intCast_zmod_eq_zero_iff_dvd e p).mpr hpe
  have hx' : (a : ZMod p) = (x : ZMod p) * x := by
    have h := congrArg (Int.cast : ℤ → ZMod p) hx
    push_cast at h
    rw [he, zero_pow two_ne_zero, zero_add] at h
    exact h
  have hy' : (b : ZMod p) = (y : ZMod p) * y := by
    have h := congrArg (Int.cast : ℤ → ZMod p) hy
    push_cast at h
    rw [he, zero_pow two_ne_zero, zero_add] at h
    exact h
  have hab' : (b : ZMod p) = 2 * a := by
    have h := (ZMod.intCast_zmod_eq_zero_iff_dvd (b - 2 * a) p).mpr hab
    push_cast at h
    exact sub_eq_zero.mp h
  have ha0 : (a : ZMod p) ≠ 0 := fun h => hpa ((ZMod.intCast_zmod_eq_zero_iff_dvd a p).mp h)
  have hx0 : (x : ZMod p) ≠ 0 := by
    intro h
    apply ha0
    rw [hx', h, zero_mul]
  have hxx : (x : ZMod p) * x ≠ 0 := mul_ne_zero hx0 hx0
  have h2 : (2 : ZMod p) * ((x : ZMod p) * x) = (y : ZMod p) * y := by
    rw [← hx', ← hab', hy']
  have hsq : IsSquare (2 : ZMod p) := by
    refine ⟨(y : ZMod p) * (x : ZMod p)⁻¹, ?_⟩
    calc (2 : ZMod p) = 2 * ((x : ZMod p) * x) * ((x : ZMod p) * x)⁻¹ := by
          rw [mul_assoc, mul_inv_cancel₀ hxx, mul_one]
      _ = (y : ZMod p) * (x : ZMod p)⁻¹ * ((y : ZMod p) * (x : ZMod p)⁻¹) := by
          rw [h2]
          ring
  exact (ZMod.exists_sq_eq_two_iff hp2).mp hsq

/-! ### Non-vacuity: explicit Gaussian primes `2 + i`, `3 + 2i`, `4 + i` (norms 5, 13, 17) -/

/-- Three explicit Gaussian primes above `5, 13, 17`. -/
def πex : Fin 3 → GaussianInt := ![⟨2, 1⟩, ⟨3, 2⟩, ⟨4, 1⟩]

/-- An explicit pattern matrix with no zero in row 0 and the zero of row 1 in column `n₃`. -/
def Kex : Pat := ![![-1, -1, -1, -1], ![-1, 1, 0, 1], ![1, 1, 1, -1]]

/-- The core hypothesis of `phi_eq_int_mul` is met by `Φ = 3 (2 + i)⁴`. -/
example : star (⟨2, 1⟩ : GaussianInt) ^ 4 * (3 * (⟨2, 1⟩ : GaussianInt) ^ 4) =
    (⟨2, 1⟩ : GaussianInt) ^ 4 * star (3 * (⟨2, 1⟩ : GaussianInt) ^ 4) := by decide

/-- `col_twoI` evaluated on the explicit data (row 0, column `n₁`), by the kernel. -/
example : ((step πex Kex 0 : ℤ) : GaussianInt) * twoI =
    -((Kex 0 0 : ℤ) : GaussianInt) *
      (star (πex 0) ^ 4 * Vr πex Kex 0 0 - πex 0 ^ 4 * star (Vr πex Kex 0 0)) := by
  decide +kernel

/-- Every hypothesis of `lemmaR_a` is met on explicit primes, with the relation
`n₂ · n₁ − n₁ · n₂ + 0 · n₃ = 0` (row 0, no zero). -/
example : ∃ t : ℤ, phi3 πex Kex 0 0 1 2 (step πex Kex 1) (-step πex Kex 0) 0 =
    (t : GaussianInt) * πex 0 ^ 4 :=
  lemmaR_a (p := 5) split_five.1 split_five.2.2 (by decide) (by decide) (by decide) (by decide)
    (by ring)

/-- Every hypothesis of `lemmaR_b` is met on explicit primes (row 1, zero in column `n₃`;
`π = 3 + 2i`, `p = 13`). -/
example : (πex 1) ^ 2 ∣ phi2 πex Kex 1 0 1 (step πex Kex 1) (-step πex Kex 0) :=
  lemmaR_b (p := 13) (c := 2) (lc := 0) (prime_of_norm_eq (p := 13) (by norm_num) (by decide))
    (fun h => by
      obtain ⟨w, hw⟩ : πex 1 ∣ πex 1 + star (πex 1) := dvd_add dvd_rfl h.dvd
      have hn := congrArg Zsqrtd.norm hw
      rw [Zsqrtd.norm_mul] at hn
      have h36 : Zsqrtd.norm (πex 1 + star (πex 1)) = 36 := by decide
      have h13 : Zsqrtd.norm (πex 1) = 13 := by decide
      rw [h36, h13] at hn
      omega)
    (by decide) (by decide) (by decide) (by decide) (by ring)

/-- `two_sq_of_steps` is met at `p = 17` (`e = 0`, `a = 1`, `b = 36 ≡ 2`) and at `p = 7`
(`a = 1`, `b = 9`): both residues `1` and `7` modulo 8 occur. -/
example : 17 % 8 = 1 ∨ 17 % 8 = 7 := by
  have : Fact (Nat.Prime 17) := ⟨by norm_num⟩
  exact two_sq_of_steps (p := 17) (by norm_num) (e := 0) (a := 1) (b := 36) (dvd_zero _)
    ⟨1, by norm_num⟩ ⟨6, by norm_num⟩ (by norm_num) (by norm_num)

example : 7 % 8 = 1 ∨ 7 % 8 = 7 := by
  have : Fact (Nat.Prime 7) := ⟨by norm_num⟩
  exact two_sq_of_steps (p := 7) (by norm_num) (e := 0) (a := 1) (b := 9) (dvd_zero _)
    ⟨1, by norm_num⟩ ⟨3, by norm_num⟩ (by norm_num) (by norm_num)

end MagicSquareOfSquares.ThreePrimes

#print axioms MagicSquareOfSquares.ThreePrimes.bk_one
#print axioms MagicSquareOfSquares.ThreePrimes.bk_neg_one
#print axioms MagicSquareOfSquares.ThreePrimes.bk_zero
#print axioms MagicSquareOfSquares.ThreePrimes.star_bk
#print axioms MagicSquareOfSquares.ThreePrimes.bk_norm
#print axioms MagicSquareOfSquares.ThreePrimes.int_of_star_eq
#print axioms MagicSquareOfSquares.ThreePrimes.sub_star_eq
#print axioms MagicSquareOfSquares.ThreePrimes.phi_eq_int_mul
#print axioms MagicSquareOfSquares.ThreePrimes.col_split
#print axioms MagicSquareOfSquares.ThreePrimes.Vr_of_neg
#print axioms MagicSquareOfSquares.ThreePrimes.Vr_of_pos
#print axioms MagicSquareOfSquares.ThreePrimes.col_twoI
#print axioms MagicSquareOfSquares.ThreePrimes.relation_identity3
#print axioms MagicSquareOfSquares.ThreePrimes.lemmaR_a
#print axioms MagicSquareOfSquares.ThreePrimes.lemmaR_a_E1
#print axioms MagicSquareOfSquares.ThreePrimes.lemmaR_a_E2
#print axioms MagicSquareOfSquares.ThreePrimes.norm_Vr
#print axioms MagicSquareOfSquares.ThreePrimes.lemmaR_a_bound
#print axioms MagicSquareOfSquares.ThreePrimes.zero_col_dvd
#print axioms MagicSquareOfSquares.ThreePrimes.zero_col_dvd_gauss
#print axioms MagicSquareOfSquares.ThreePrimes.lemmaI_int
#print axioms MagicSquareOfSquares.ThreePrimes.lemmaR_b
#print axioms MagicSquareOfSquares.ThreePrimes.half_int
#print axioms MagicSquareOfSquares.ThreePrimes.half_int_dvd
#print axioms MagicSquareOfSquares.ThreePrimes.half_int_dvd'
#print axioms MagicSquareOfSquares.ThreePrimes.acol_cong
#print axioms MagicSquareOfSquares.ThreePrimes.half_gauss_gen
#print axioms MagicSquareOfSquares.ThreePrimes.half_gauss
#print axioms MagicSquareOfSquares.ThreePrimes.half_gauss'
#print axioms MagicSquareOfSquares.ThreePrimes.two_sq_of_steps
