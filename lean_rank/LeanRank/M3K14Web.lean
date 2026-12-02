import LeanRank.M3Identities
import LeanRank.M3Finite

/-!
# Theorem M3-12, second Lean pass (K14): Proposition 5.5 by a derivation, §5.1's tangent line, Lemma 5.4's gaps

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea`. Definitions (`NtX`, `Nt`, `Kc`, `conK`, `gam`,
`M3Identities.cross`, `M3Finite.dot`) are K13's (`LeanRank.M3Identities`, `LeanRank.M3Finite`).

**What this file checks.**

* K14-D, [M3] Proposition 5.5, every algebraic step, in a commutative ring `K` without zero divisors in which `3 ≠ 0`
  (`web_derivation_dom`), and in a field of characteristic 0 with `κ = p(p² - u²)/(u² - 1)` (`web_derivation`): for
  a derivation `D` with `D a = 1`, `D b = p`, `u = ap - b`, `D p ≠ 0` and `F(a, p, u) = 0` (identity (3)): `u² ≠ 1`;
  `D κ = 0`; `κ ≠ 0`; `κ = 1` gives `(1 : a : b) ∈ Γ+`, `κ = -1` gives `(1 : a : b) ∈ Γ-`; and the tangent line
  `(u : -p : 1)` lies on `K_κ`; also `p` is not a constant (`web_const_ne`). In [M3]: `K = k(Γ)`, `D = d/da` (`a` a
  separating transcendental element: `Γ` is neither the centre line nor vertical), `p = b'`, and `D p ≠ 0` says `Γ` is
  not a line.
* K14-G, [M3] §5.1: if a line `c ≠ 0` contains `x` and `dx` (`c·x = c·dx = 0`), then `x × dx = l·c` for some `l`
  (`tangent_parallel`), and `Ñ(x; x × dx) = l⁴ Ñ(x; c)` (`tangent_Nt`, from `Nt_homog`).
* K14-H, [M3] Lemma 5.4: no two members of the pencil `K_λ` meet on `c₀ = 0` (`Kc_no_base_at_infinity`); the line
  and the conic of `K_{±1}` meet in exactly the two points `(±√3 : 1 : ±1)` (`K_pm_meet_two`, `K_pm_meet_exactly`).

**What it does not check.** In Proposition 5.5: that `a` is a separating transcendental element of `k(Γ)` and
`D = d/da` a derivation of `k(Γ)` over `k` (Γ not the centre line, not vertical), that `D p ≠ 0` when `Γ` is not a line,
that `D κ = 0` gives `κ ∈ k` (`k` algebraically closed in `k(Γ)`), that `gam σ 1 a b = 0` in `k(Γ)` means `Γ = Γ_σ`,
and, for `κ ∉ {0, ±1}`, that the non-constant map `Γ̃ → K_κ`, `x ↦ (u : -p : 1)`, to the smooth cubic `K_κ`
(`M3Identities.K_smooth`) forces geometric genus `≥ 1` (genus of a smooth plane cubic, Riemann–Hurwitz). Biduality and
the Gauss map of [M3]'s proof are not used. In §5.1: that the tangent direction of a curve at `x` is spanned by
`x` and `dx` (Proposition 5.1's reading). Nothing geometric is formalised.
-/

namespace LeanRank.M3K14

open LeanRank.M3Identities

/-! ## K14-D: Proposition 5.5 by a derivation -/

section Web

variable {k K : Type*} [CommRing k] [CommRing K] [Algebra k K]

/-- [M3], proof of Proposition 5.5: `u' = a p'` (from `a' = 1`, `b' = p`, `u = ap - b`). -/
theorem web_Du (Dr : Derivation k K K) (a b p u : K) (ha : Dr a = 1) (hb : Dr b = p) (hu : u = a * p - b) :
    Dr u = a * Dr p := by
  rw [hu, map_sub, Derivation.leibniz, ha, hb]
  simp only [smul_eq_mul]
  ring

/-- `D(x²) = 2x D x`. -/
theorem web_sq (Dr : Derivation k K K) (x : K) : Dr (x ^ 2) = 2 * x * Dr x := by
  rw [pow_two, Derivation.leibniz]
  simp only [smul_eq_mul]
  ring

/-- An element with `D a = 1` is not a constant: `a ∉ {0, 1, -1}` and `a` is not in the image of `k`
(constants have derivative 0). Applied to `p` with `D p ≠ 0` (`web_p_nonconst`). -/
theorem web_const_ne [Nontrivial K] (Dr : Derivation k K K) (a : K) (ha : Dr a = 1) :
    a ≠ 0 ∧ a ≠ 1 ∧ a ≠ -1 ∧ ∀ c : k, a ≠ algebraMap k K c := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro h
    rw [h, Derivation.map_zero] at ha
    exact zero_ne_one ha
  · intro h
    rw [h, Derivation.map_one_eq_zero] at ha
    exact zero_ne_one ha
  · intro h
    rw [h, Derivation.map_neg, Derivation.map_one_eq_zero, neg_zero] at ha
    exact zero_ne_one ha
  · intro c h
    rw [h, Derivation.map_algebraMap] at ha
    exact zero_ne_one ha

/-- If `D p ≠ 0`, then `p` is not a constant: `p ∉ k`. So the map `x ↦ (u : -p : 1)` (the tangent line) is not
constant. -/
theorem web_p_nonconst (Dr : Derivation k K K) (p : K) (hp : Dr p ≠ 0) : ∀ c : k, p ≠ algebraMap k K c := by
  intro c h
  rw [h, Derivation.map_algebraMap] at hp
  exact hp rfl

/-- [M3], Proposition 5.5: "If `u² = 1` then `u' = 0`, so `ap' = 0`, impossible": `u² - 1 ≠ 0`. -/
theorem web_S_ne [IsDomain K] (Dr : Derivation k K K) (a b p u : K) (ha : Dr a = 1) (hb : Dr b = p)
    (hu : u = a * p - b) (hp : Dr p ≠ 0) : u ^ 2 - 1 ≠ 0 := by
  intro h
  have hDu := web_Du Dr a b p u ha hb hu
  have hu1 : (u - 1) * (u + 1) = 0 := by linear_combination h
  have hDu0 : Dr u = 0 := by
    rcases mul_eq_zero.1 hu1 with h1 | h1
    · rw [show u = 1 by linear_combination h1, Derivation.map_one_eq_zero]
    · rw [show u = -1 by linear_combination h1, Derivation.map_neg, Derivation.map_one_eq_zero, neg_zero]
  rw [hDu] at hDu0
  rcases mul_eq_zero.1 hDu0 with h1 | h1
  · exact (web_const_ne Dr a ha).1 h1
  · exact hp h1

/-- [M3], Proposition 5.5, in a commutative ring without zero divisors in which `3 ≠ 0` (e.g. the function field
`k(Γ)`, `k` of characteristic 0), with `κ` given by `κ(u² - 1) = p(p² - u²)`: for a derivation `D` with `D a = 1`,
`D b = p`, `u = ap - b`, `D p ≠ 0` and `F(a, p, u) = 0`:
`u² - 1 ≠ 0`; `D κ = 0` (Lemma 5.3); `κ ≠ 0` (the case `λ = 0` is impossible: `p = 0`, `p = u`, `p = -u` give
`p' = 0`, `a = 1`, `a = -1`); `κ = 1` gives `4(a² - ab + b²) = 3` (`(1 : a : b) ∈ Γ+`) and `κ = -1` gives
`4(a² + ab + b²) = 3` (`Γ-`); the tangent line `(u : -p : 1)` lies on `K_κ`. -/
theorem web_derivation_dom [IsDomain K] (Dr : Derivation k K K) (a b p u κ : K) (h3 : (3 : K) ≠ 0)
    (ha : Dr a = 1) (hb : Dr b = p) (hu : u = a * p - b) (hp : Dr p ≠ 0)
    (hF : 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0)
    (hκ : κ * (u ^ 2 - 1) = p * (p ^ 2 - u ^ 2)) :
    u ^ 2 - 1 ≠ 0 ∧ Dr κ = 0 ∧ κ ≠ 0 ∧ (κ = 1 → gam 1 1 a b = 0) ∧ (κ = -1 → gam (-1) 1 a b = 0) ∧
      Kc κ u (-p) 1 = 0 := by
  have hS := web_S_ne Dr a b p u ha hb hu hp
  have hDu := web_Du Dr a b p u ha hb hu
  have hA := web_const_ne Dr a ha
  have hDκ : Dr κ = 0 :=
    kappa_first_integral_ring Dr a b p u κ ha hb hu hF hκ
      (fun x hx => (mul_eq_zero.1 hx).resolve_left (pow_ne_zero 2 hS))
  -- `D` of a constant `±1` is `0`
  have hD1 : Dr (1 : K) = 0 := Derivation.map_one_eq_zero Dr
  have hDm1 : Dr (-1 : K) = 0 := by rw [Derivation.map_neg, hD1, neg_zero]
  refine ⟨hS, hDκ, ?_, ?_, ?_, ?_⟩
  · -- κ ≠ 0
    intro h0
    rw [h0, zero_mul] at hκ
    have hfac : p * ((p - u) * (p + u)) = 0 := by linear_combination -hκ
    rcases mul_eq_zero.1 hfac with h1 | h1
    · exact hp (by rw [h1, Derivation.map_zero])
    · rcases mul_eq_zero.1 h1 with h2 | h2
      · have hpu : p = u := by linear_combination h2
        have e : Dr p = a * Dr p := by
          calc Dr p = Dr u := by rw [hpu]
            _ = a * Dr p := hDu
        have e2 : (a - 1) * Dr p = 0 := by linear_combination -e
        rcases mul_eq_zero.1 e2 with h3' | h3'
        · exact hA.2.1 (by linear_combination h3')
        · exact hp h3'
      · have hpu : p = -u := by linear_combination h2
        have e : Dr p = -(a * Dr p) := by
          calc Dr p = Dr (-u) := by rw [hpu]
            _ = -(a * Dr p) := by rw [Derivation.map_neg, hDu]
        have e2 : (a + 1) * Dr p = 0 := by linear_combination e
        rcases mul_eq_zero.1 e2 with h3' | h3'
        · exact hA.2.2.1 (by linear_combination h3')
        · exact hp h3'
  · -- κ = 1: Γ+
    intro h1
    rw [h1, one_mul] at hκ
    have hfac : (p + 1) * (u ^ 2 - p ^ 2 + p - 1) = 0 := by linear_combination hκ
    rcases mul_eq_zero.1 hfac with h2 | hh1
    · exact (hp (by rw [show p = -1 by linear_combination h2]; exact hDm1)).elim
    · have hD : Dr (u ^ 2 - p ^ 2 + p - 1) = 0 := by rw [hh1, Derivation.map_zero]
      simp only [Derivation.map_sub, Derivation.map_add, web_sq, hD1, hDu] at hD
      have e2 : (2 * u * a - 2 * p + 1) * Dr p = 0 := by linear_combination hD
      have hh2 : 2 * u * a - 2 * p + 1 = 0 := (mul_eq_zero.1 e2).resolve_right hp
      have hu0 : u ≠ 0 := by
        intro h0
        apply h3
        rw [h0] at hh1 hh2
        linear_combination (-4) * hh1 + (2 * p - 1) * hh2
      have hG : u ^ 2 * gam 1 1 a b = 0 := by
        simp only [gam]
        linear_combination (-4 * p ^ 2 + 4 * p + 4 * u ^ 2 - 1) * hh1
          + (2 * a * p ^ 2 * u - 2 * a * p * u + 2 * a * u + 2 * p ^ 3 - 3 * p ^ 2 - 4 * p * u ^ 2 + 3 * p
            + 2 * u ^ 2 - 1) * hh2
          + 4 * u ^ 2 * (b + a * p - u - a) * hu
      exact (mul_eq_zero.1 hG).resolve_left (pow_ne_zero 2 hu0)
  · -- κ = -1: Γ-
    intro h1
    rw [h1] at hκ
    have hfac : (p - 1) * (u ^ 2 - p ^ 2 - p - 1) = 0 := by linear_combination hκ
    rcases mul_eq_zero.1 hfac with h2 | hh1
    · exact (hp (by rw [show p = 1 by linear_combination h2]; exact hD1)).elim
    · have hD : Dr (u ^ 2 - p ^ 2 - p - 1) = 0 := by rw [hh1, Derivation.map_zero]
      simp only [Derivation.map_sub, web_sq, hD1, hDu] at hD
      have e2 : (2 * u * a - 2 * p - 1) * Dr p = 0 := by linear_combination hD
      have hh2 : 2 * u * a - 2 * p - 1 = 0 := (mul_eq_zero.1 e2).resolve_right hp
      have hu0 : u ≠ 0 := by
        intro h0
        apply h3
        rw [h0] at hh1 hh2
        linear_combination (-4) * hh1 + (2 * p + 1) * hh2
      have hG : u ^ 2 * gam (-1) 1 a b = 0 := by
        simp only [gam]
        linear_combination (-4 * p ^ 2 - 4 * p + 4 * u ^ 2 - 1) * hh1
          + (2 * a * p ^ 2 * u + 2 * a * p * u + 2 * a * u + 2 * p ^ 3 + 3 * p ^ 2 - 4 * p * u ^ 2 + 3 * p
            - 2 * u ^ 2 + 1) * hh2
          + 4 * u ^ 2 * (b + a * p - u + a) * hu
      exact (mul_eq_zero.1 hG).resolve_left (pow_ne_zero 2 hu0)
  · -- the tangent line lies on K_κ
    simp only [Kc]
    linear_combination hκ

end Web

/-- [M3], Proposition 5.5, in a field of characteristic 0 (in [M3]: `K = k(Γ)`, `Dr = d/da`, `p = b'`,
`u = ap - b`; `F = 0` says that `Γ` is an integral curve, `Dr p ≠ 0` that `Γ` is not a line), with
`κ = p(p² - u²)/(u² - 1)`: `u² ≠ 1`; `κ' = 0`; `κ ≠ 0` (and `κ ≠ ∞`, i.e. `u² ≠ 1`); `κ = 1` puts `(1 : a : b)` on
`Γ+`, `κ = -1` on `Γ-`; for every `λ`, `κ = λ` puts the tangent line `(u : -p : 1)` on `K_λ`. -/
theorem web_derivation {k K : Type*} [CommRing k] [Field K] [CharZero K] [Algebra k K]
    (Dr : Derivation k K K) (a b p u : K) (ha : Dr a = 1) (hb : Dr b = p) (hu : u = a * p - b) (hp : Dr p ≠ 0)
    (hF : 2 * a * p * u * (p ^ 2 - 1) + (u ^ 2 - 1) * (u ^ 2 - 3 * p ^ 2) = 0) :
    u ^ 2 - 1 ≠ 0 ∧
    Dr (p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1)) = 0 ∧
    p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) ≠ 0 ∧
    (p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) = 1 → gam 1 1 a b = 0) ∧
    (p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) = -1 → gam (-1) 1 a b = 0) ∧
    ∀ l : K, p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1) = l → Kc l u (-p) 1 = 0 := by
  have hS := web_S_ne Dr a b p u ha hb hu hp
  obtain ⟨-, h2, h3, h4, h5, h6⟩ := web_derivation_dom Dr a b p u (p * (p ^ 2 - u ^ 2) / (u ^ 2 - 1))
    three_ne_zero ha hb hu hp hF (div_mul_cancel₀ _ hS)
  refine ⟨hS, h2, h3, h4, h5, ?_⟩
  intro l hl
  rw [← hl]
  exact h6

/-! ## K14-G: §5.1, the tangent line and `x × dx` -/

/-- `Ñ(x; w)` is homogeneous of degree 4 in `w`. -/
theorem Nt_homog {R : Type*} [CommRing R] (l E α β w₀ w₁ w₂ : R) :
    Nt E α β (l * w₀) (l * w₁) (l * w₂) = l ^ 4 * Nt E α β w₀ w₁ w₂ := by
  simp only [Nt]
  ring

/-- `c × (x × y) = (c·y) x - (c·x) y` (with K13's `M3Identities.cross` and `M3Finite.dot`). -/
theorem cross_cross' {R : Type*} [CommRing R] (c x y : R × R × R) :
    M3Identities.cross c (M3Identities.cross x y)
      = (M3Finite.dot c y * x.1 - M3Finite.dot c x * y.1, M3Finite.dot c y * x.2.1 - M3Finite.dot c x * y.2.1,
          M3Finite.dot c y * x.2.2 - M3Finite.dot c x * y.2.2) := by
  ext <;> simp only [M3Identities.cross, M3Finite.dot] <;> ring

/-- Over a field, `c × w = 0` and `c ≠ 0` give `w = l·c`. -/
theorem par_of_cross_eq_zero {K : Type*} [Field K] (c w : K × K × K) (hc : c ≠ (0, 0, 0))
    (h : M3Identities.cross c w = (0, 0, 0)) : ∃ l : K, w = (l * c.1, l * c.2.1, l * c.2.2) := by
  obtain ⟨c1, c2, c3⟩ := c
  obtain ⟨w1, w2, w3⟩ := w
  simp only [M3Identities.cross, Prod.mk.injEq] at h
  obtain ⟨h1, h2, h3⟩ := h
  simp only [Prod.mk.injEq]
  by_cases hc1 : c1 = 0
  · by_cases hc2 : c2 = 0
    · have hc3 : c3 ≠ 0 := by
        intro hc3
        exact hc (by rw [hc1, hc2, hc3])
      refine ⟨w3 / c3, ?_, ?_, (div_mul_cancel₀ w3 hc3).symm⟩
      · rw [div_mul_eq_mul_div, eq_div_iff hc3]
        linear_combination h2
      · rw [div_mul_eq_mul_div, eq_div_iff hc3]
        linear_combination -h1
    · refine ⟨w2 / c2, ?_, (div_mul_cancel₀ w2 hc2).symm, ?_⟩
      · rw [div_mul_eq_mul_div, eq_div_iff hc2]
        linear_combination -h3
      · rw [div_mul_eq_mul_div, eq_div_iff hc2]
        linear_combination h1
  · refine ⟨w1 / c1, (div_mul_cancel₀ w1 hc1).symm, ?_, ?_⟩
    · rw [div_mul_eq_mul_div, eq_div_iff hc1]
      linear_combination h3
    · rw [div_mul_eq_mul_div, eq_div_iff hc1]
      linear_combination -h2

/-- [M3], §5.1: "on a curve through `x` with tangent line `c` the vector `x × dx` is a multiple of `c`": over a field,
if the line `c ≠ 0` contains `x` and `dx`, then `x × dx = l·c` for some `l`. -/
theorem tangent_parallel {K : Type*} [Field K] (x dx c : K × K × K) (hc : c ≠ (0, 0, 0))
    (h0 : M3Finite.dot c x = 0) (h1 : M3Finite.dot c dx = 0) :
    ∃ l : K, M3Identities.cross x dx = (l * c.1, l * c.2.1, l * c.2.2) := by
  apply par_of_cross_eq_zero c _ hc
  rw [cross_cross', h0, h1]
  simp

/-- [M3], §5.1: with `x × dx = l·c` as above, `Ñ(x; x × dx) = l⁴ Ñ(x; c)`; so `η₄` annihilates the tangent direction
iff `Ñ(x; c) = 0` (when `x × dx ≠ 0`, i.e. `l ≠ 0`). -/
theorem tangent_Nt {K : Type*} [Field K] (E α β dE dα dβ c₀ c₁ c₂ : K) (hc : (c₀, c₁, c₂) ≠ (0, 0, 0))
    (h0 : c₀ * E + c₁ * α + c₂ * β = 0) (h1 : c₀ * dE + c₁ * dα + c₂ * dβ = 0) :
    ∃ l : K, M3Identities.cross (E, α, β) (dE, dα, dβ) = (l * c₀, l * c₁, l * c₂) ∧
      NtX E α β dE dα dβ = l ^ 4 * Nt E α β c₀ c₁ c₂ := by
  obtain ⟨l, hl⟩ := tangent_parallel (E, α, β) (dE, dα, dβ) (c₀, c₁, c₂) hc h0 h1
  refine ⟨l, hl, ?_⟩
  simp only [M3Identities.cross, Prod.mk.injEq] at hl
  simp only [NtX]
  rw [hl.1, hl.2.1, hl.2.2]
  exact Nt_homog l E α β c₀ c₁ c₂

/-! ## K14-H: Lemma 5.4, the base points at infinity and the two meeting points -/

/-- [M3], Lemma 5.4 / §5.3: two distinct members of the pencil have no common point on `c₀ = 0`:
`Kc λ 0 c₁ c₂ - Kc μ 0 c₁ c₂ = (μ - λ) c₂³`. So every base point has `c₀ ≠ 0` (and then `M3Identities.Kc_base_converse`
applies in the chart `c₀ = 1`). -/
theorem Kc_no_base_at_infinity {K : Type*} [Field K] (l m c₁ c₂ : K) (hlm : l ≠ m)
    (h1 : Kc l 0 c₁ c₂ = 0) (h2 : Kc m 0 c₁ c₂ = 0) : c₁ = 0 ∧ c₂ = 0 := by
  have e : (m - l) * c₂ ^ 3 = 0 := by
    simp only [Kc] at h1 h2
    linear_combination h1 - h2
  have hc2 : c₂ = 0 :=
    (pow_eq_zero_iff (by norm_num : (3 : ℕ) ≠ 0)).1 ((mul_eq_zero.1 e).resolve_left (sub_ne_zero.2 (Ne.symm hlm)))
  refine ⟨?_, hc2⟩
  simp only [Kc, hc2] at h1
  have e1 : c₁ ^ 3 = 0 := by linear_combination h1
  exact (pow_eq_zero_iff (by norm_num : (3 : ℕ) ≠ 0)).1 e1

/-- [M3], Lemma 5.4: the line `c₁ = σc₂` and the conic `c₁² + σc₁c₂ + c₂² = c₀²` of `K_σ` (`σ = ±1`) meet at
`(r : 1 : σ)` and `(-r : 1 : σ)`, `r² = 3`, two distinct points. -/
theorem K_pm_meet_two {K : Type*} [Field K] [CharZero K] (r : K) (hr : r ^ 2 = 3) :
    (Kc 1 r 1 1 = 0 ∧ Kc 1 (-r) 1 1 = 0 ∧ conK 1 r 1 1 = 0 ∧ conK 1 (-r) 1 1 = 0 ∧
      M3Identities.cross ((r, 1, 1) : K × K × K) (-r, 1, 1) ≠ (0, 0, 0)) ∧
    (Kc (-1) r 1 (-1) = 0 ∧ Kc (-1) (-r) 1 (-1) = 0 ∧ conK (-1) r 1 (-1) = 0 ∧ conK (-1) (-r) 1 (-1) = 0 ∧
      M3Identities.cross ((r, 1, -1) : K × K × K) (-r, 1, -1) ≠ (0, 0, 0)) := by
  have hr0 : r ≠ 0 := by
    intro h
    rw [h] at hr
    norm_num at hr
  have h2r : (2 : K) * r ≠ 0 := mul_ne_zero two_ne_zero hr0
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩⟩
  · simp only [Kc]; ring
  · simp only [Kc]; ring
  · simp only [conK]; linear_combination -hr
  · simp only [conK]; linear_combination -hr
  · intro h
    simp only [M3Identities.cross, Prod.mk.injEq] at h
    exact h2r (by linear_combination h.2.2)
  · simp only [Kc]; ring
  · simp only [Kc]; ring
  · simp only [conK]; linear_combination -hr
  · simp only [conK]; linear_combination -hr
  · intro h
    simp only [M3Identities.cross, Prod.mk.injEq] at h
    exact h2r (by linear_combination h.2.2)

/-- [M3], Lemma 5.4, "meeting in two points": every common point `(c₀ : c₁ : c₂)` of the line `c₂ = σc₁` (the line
`c₁ = σc₂` of `K_σ`, as `σ² = 1`) and the conic `c₁² + σc₁c₂ + c₂² = c₀²` (`σ = ±1`, `r² = 3`) has `c₀ = ±r c₁`, so it
is `c₁·(r : 1 : σ)` or `c₁·(-r : 1 : σ)` (and `c₁ ≠ 0` unless the point is `0`). -/
theorem K_pm_meet_exactly {K : Type*} [Field K] (r σ c₀ c₁ c₂ : K) (hr : r ^ 2 = 3) (hσ : σ ^ 2 = 1)
    (hline : c₂ = σ * c₁) (hconic : conK σ c₀ c₁ c₂ = 0) :
    c₂ = σ * c₁ ∧ (c₀ = r * c₁ ∨ c₀ = -(r * c₁)) := by
  refine ⟨hline, ?_⟩
  simp only [conK, hline] at hconic
  have e : (c₀ - r * c₁) * (c₀ + r * c₁) = 0 := by
    linear_combination -hconic + 2 * c₁ ^ 2 * hσ - c₁ ^ 2 * hr
  rcases mul_eq_zero.1 e with h | h
  · exact Or.inl (by linear_combination h)
  · exact Or.inr (by linear_combination h)

end LeanRank.M3K14

#print axioms LeanRank.M3K14.web_Du
#print axioms LeanRank.M3K14.web_sq
#print axioms LeanRank.M3K14.web_const_ne
#print axioms LeanRank.M3K14.web_p_nonconst
#print axioms LeanRank.M3K14.web_S_ne
#print axioms LeanRank.M3K14.web_derivation_dom
#print axioms LeanRank.M3K14.web_derivation
#print axioms LeanRank.M3K14.Nt_homog
#print axioms LeanRank.M3K14.cross_cross'
#print axioms LeanRank.M3K14.par_of_cross_eq_zero
#print axioms LeanRank.M3K14.tangent_parallel
#print axioms LeanRank.M3K14.tangent_Nt
#print axioms LeanRank.M3K14.Kc_no_base_at_infinity
#print axioms LeanRank.M3K14.K_pm_meet_two
#print axioms LeanRank.M3K14.K_pm_meet_exactly
