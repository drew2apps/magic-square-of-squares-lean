import LeanRank.GaussDescent

/-!
# `rank E0(ℚ) = 0` for the curve of (861,620), by a full 2-descent over `ℚ × ℚ(i)`

Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds).
Used by `NoMSS861Final.lean` (K10), on which the census counts `(861,620)` as closed since the third decision of
run 17 (`docs/DECISIONS.md` §3). Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5
(Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).

`E0 : y² = x(x² + Ax + B)`, `A = 2289517201409088004`, `B = k²`, `k = 2·13·37·193·241·1481·17755657`
(K1's model of the chain's curve for (861,620); `A = 2A'`, `B = A'² + c'²` with `A' = 1144758600704544002`,
`c' = 272018871442602480`, so `x² + Ax + B` has the roots `−A' ± c'i` in `ℚ(i)`).  `E0(ℚ)[2]` has two
elements and no curve of the isogeny class has a 2-isogeny or full-2-torsion certificate (K1, run 16), so the
proof is Stoll's `x − T` map with the étale algebra `ℚ[X]/(X·g) ≅ ℚ × ℚ(i)`:
* `Ψ : Aˣ/(Aˣ)² → ℚˣ/(ℚˣ)² × Kˣ/(Kˣ)²`, `K = ℚ[X]/(g)`, evaluation at `0` and at the root of `g`, is injective
  (`Ψ_injective`, interpolation with `X` and `g` coprime);
* stage 1 (`stage1`): the class `d` of `x` (the `x`-map) is one of `1, 92833, 17755657, 92833·17755657`
  (`RankZeroIsog`'s descent and a table modulo `32`, the tests `eulC` at `3`, `41` and `eulZ` at `241`;
  `check1_ok`, by the kernel);
* stage 2 (`stage2`): with `η_d` a Gaussian integer of norm `d`, `α·η̄_d = δβ²`, `δ ∈ {r, r·i}` (Pythagorean
  descent, `GaussDescent.descent2`), and the tests at `5, 7, 31` (`cluster`), `13, 37, 193, 17755657`
  (`typeI`) and `241, 1481` (`typeIV`) leave only `d = 1` and `δ ∈ {1, 241·1481·i}` (`check2_ok`, by the
  kernel);
* hence `Ψ(im μ)` has at most three elements (the two classes and that of `(0, 0)`; in fact the class of `(0, 0)`
  is the second class, since `A' − c'i = 241·1481·i·(1125721 − 1424561i)²`, so the image has exactly two
  elements, review r17n), and
  `2^rank · #E0(ℚ)[2] = 2^rank · 2 ≤ 3` (Stoll's `card_range_μ`): **`finrank_E861`**.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.GaussDescent
open LeanRank.RankZeroGen (prods classesOf cover_of_factor eq_mul_ediv_of_emod)
open LeanRank.RankZeroIsog (qv qv_sq_of iexcl iexcl_eq_false)
open LeanRank.RankZero (cls cls_eq cls_one)
open MagicSquareOfSquares.E1Rank (Wc Good Wc_eq)

namespace LeanRank.Descent861

/-! ### 1. Stage 1: the class of `x` -/

/-- The primes of `B = k²`. -/
def S1 : List ℕ := [2, 13, 37, 193, 241, 1481, 17755657]

/-- The four classes of the `x`-map left by stage 1. -/
def D1 : List ℤ := [1, 92833, 17755657, 1648310906281]

/-- The squares modulo `32`. -/
def sq32 : List ℤ := [0, 1, 4, 9, 16, 17, 25]

theorem sq32_ok : ∀ k : ℕ, k < 32 → ((k : ℤ) * k) % ((32 : ℕ) : ℤ) ∈ sq32 := by decide +kernel

/-- `eulC` at `p` excludes `d`. -/
def eulCx (p : ℕ) (d : ℤ) : Bool :=
  (2 * 2289517201409088004 * d) % (p : ℤ) != 0 && !qrI p d &&
    !qrI p (-2 * 2289517201409088004 * d)

/-- `eulZ` at `241` excludes `d` (`A/241 = 9500071375141444`). -/
def eulZx (d : ℤ) : Bool :=
  d % ((241 : ℕ) : ℤ) == 0 && (1384466520307932706250913766056326404 / d) % ((241 : ℕ) : ℤ) == 0 &&
    (2 * 9500071375141444 * (d / ((241 : ℕ) : ℤ))) % ((241 : ℕ) : ℤ) != 0 &&
    (9500071375141444 ^ 2 - 4 * (d / ((241 : ℕ) : ℤ)) *
      ((1384466520307932706250913766056326404 / d) / ((241 : ℕ) : ℤ))) % ((241 : ℕ) : ℤ) == 0 &&
    !qrI 241 (-2 * 9500071375141444 * (d / ((241 : ℕ) : ℤ)))

/-- The class `d` is excluded: real place, `eulC` at `3`, `41`, `eulZ` at `241`, the table mod `32`. -/
def s1excl (d : ℤ) : Bool :=
  decide (d < 0) || eulCx 3 d || eulCx 41 d || eulZx d ||
    iexcl 2289517201409088004 (1384466520307932706250913766056326404 / d) d 2 ((32 : ℕ) : ℤ) sq32

/-- **The stage-1 certificate**: every class of `S1` divides `B` and is in `D1` or excluded. -/
def check1 : Bool :=
  (classesOf S1).all fun d =>
    1384466520307932706250913766056326404 % d == 0 && (decide (d ∈ D1) || s1excl d)

theorem check1_ok : check1 = true := by decide +kernel

theorem hS1 : ∀ p ∈ S1, p.Prime := by
  intro p hp
  simp only [S1, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num

theorem hcovB : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ (1384466520307932706250913766056326404 : ℤ) → p ∈ S1 :=
  cover_of_factor (F := [2, 2, 13, 13, 37, 37, 193, 193, 241, 241, 1481, 1481, 17755657, 17755657])
    (by norm_num) (by decide) (by norm_num)

/-- **Stage 1**: a point with `x ≠ 0` gives `x = n/e²`, `n = d u²`, `d ∈ D1`, `N(α) = d N²`. -/
theorem stage1 {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404))
    (hx : x ≠ 0) :
    ∃ n e u d N : ℤ, d ∈ D1 ∧ e ≠ 0 ∧ u ≠ 0 ∧ x * (e : ℚ) ^ 2 = n ∧ n = d * u ^ 2 ∧ IsCoprime n e ∧
      (n + 1144758600704544002 * e ^ 2) ^ 2 + 272018871442602480 ^ 2 * e ^ 4 = d * N ^ 2 := by
  have h' : y ^ 2 = x * (x ^ 2 + ((2289517201409088004 : ℤ) : ℚ) * x +
      ((1384466520307932706250913766056326404 : ℤ) : ℚ)) := by
    push_cast; exact h
  obtain ⟨n, e, u, d, hdm, he0, hu0, hd0, hxe, hnu, hne, hue, M, hM⟩ :=
    descent_isog' S1 hS1 hcovB h' hx
  have hok := List.all_eq_true.mp check1_ok d hdm
  simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hok
  obtain ⟨hmod, hok⟩ := hok
  have hdb : (1384466520307932706250913766056326404 : ℤ) =
      d * (1384466520307932706250913766056326404 / d) := eq_mul_ediv_of_emod hmod
  obtain ⟨N, hN⟩ := qv_sq_of hdb hd0 hM
  rcases hok with hD | hx1
  · refine ⟨n, e, u, d, N, hD, he0, hu0, hxe, hnu, hne, ?_⟩
    rw [hnu]
    unfold qv at hN
    linear_combination e ^ 4 * hdb - d * hN
  · exfalso
    simp only [s1excl, Bool.or_eq_true, decide_eq_true_eq] at hx1
    rcases hx1 with (((hneg | hC3) | hC41) | hZ) | hI
    · -- the real place
      have he4 : 0 < e ^ 4 := by
        rw [show e ^ 4 = (e ^ 2) ^ 2 by ring]
        exact LeanRank.RankZeroGen.sq_pos' (pow_ne_zero 2 he0)
      have hpos : 0 < d ^ 2 * u ^ 4 + 2289517201409088004 * d * u ^ 2 * e ^ 2 +
          1384466520307932706250913766056326404 * e ^ 4 := by
        nlinarith [sq_nonneg (d * u ^ 2 + 1144758600704544002 * e ^ 2)]
      have : M ^ 2 < 0 := by rw [hM]; exact mul_neg_of_neg_of_pos hneg hpos
      exact absurd this (not_lt.mpr (sq_nonneg M))
    · simp only [eulCx, Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at hC3
      obtain ⟨⟨h3, hq1⟩, hq2⟩ := hC3
      rcases eulC_sound (p := 3) (by norm_num) (by norm_num) (by norm_num) hdb hue hN (by norm_num)
        (not_dvd_of_emod h3) with hh | hh
      · rw [hq1] at hh; exact Bool.false_ne_true hh
      · rw [hq2] at hh; exact Bool.false_ne_true hh
    · simp only [eulCx, Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at hC41
      obtain ⟨⟨h3, hq1⟩, hq2⟩ := hC41
      rcases eulC_sound (p := 41) (by norm_num) (by norm_num) (by norm_num) hdb hue hN (by norm_num)
        (not_dvd_of_emod h3) with hh | hh
      · rw [hq1] at hh; exact Bool.false_ne_true hh
      · rw [hq2] at hh; exact Bool.false_ne_true hh
    · simp only [eulZx, Bool.and_eq_true, beq_iff_eq, bne_iff_ne, ne_eq, Bool.not_eq_true'] at hZ
      obtain ⟨⟨⟨⟨hz1, hz2⟩, hz3⟩, hz4⟩, hz5⟩ := hZ
      have hh := eulZ_sound (p := 241) (by norm_num) (by norm_num) (by norm_num)
        (a' := 9500071375141444) (d' := d / ((241 : ℕ) : ℤ))
        (B' := (1384466520307932706250913766056326404 / d) / ((241 : ℕ) : ℤ)) hue hN
        (eq_mul_ediv_of_emod hz1) (by norm_num) (eq_mul_ediv_of_emod hz2) (not_dvd_of_emod hz3)
        (Int.dvd_of_emod_eq_zero hz4)
      rw [hz5] at hh; exact Bool.false_ne_true hh
    · have hh := iexcl_eq_false (M := 32) (by norm_num) Int.prime_two (by norm_num) sq32_ok hue hN
      rw [hh] at hI; exact Bool.false_ne_true hI

/-! ### 2. Stage 2: the Gaussian class -/

/-- `η_d = ∏_{p ∣ d} ρ_p` (`ρ_p` the prime above `p` not dividing `θ`), of norm `d`. -/
def eta (d : ℤ) : GI :=
  if d = 92833 then ⟨297, 68⟩ else if d = 17755657 then ⟨4189, -456⟩
  else if d = 1648310906281 then ⟨1275141, 149420⟩ else 1

/-- The odd primes of `c'k`. -/
def L2 : List ℕ := [3, 5, 7, 31, 41, 241, 1481, 13, 37, 193, 17755657]

/-- The cluster test (`cluster`) passes. -/
def cl (p : ℕ) (d r : ℤ) : Bool :=
  (r % (p : ℤ) != 0 && qrI p d) || (r % (p : ℤ) == 0 && qrI p (-1144758600704544002 * d))

/-- The test at a split prime with `π ∣ θ` (`typeI`) passes. -/
def tI (p : ℕ) (rρ rπ d : ℤ) (t : ℕ) (r : ℤ) : Bool :=
  qrI p (iota rρ (dl t r) * iota rρ (star (eta d)) * (1144758600704544002 - 272018871442602480 * rρ)) ||
    qrI p (iota rπ (dl t r) * iota rπ (star (eta d)) * d)

/-- The test at `p ∥ A'`, `p² ∣ c'` (`typeIV`) passes. -/
def tIV (p : ℕ) (ρ A1 d : ℤ) (t : ℕ) (r : ℤ) : Bool :=
  qrI p (iota ρ (dl t r) * iota ρ (star (eta d)) * d) ||
    (r % (p : ℤ) == 0 && qrI p (iota ρ (dl t (r / (p : ℤ))) * iota ρ (star (eta d)) * A1))

/-- All nine tests pass. -/
def ok2 (d : ℤ) (t : ℕ) (r : ℤ) : Bool :=
  cl 5 d r && cl 7 d r && cl 31 d r && tI 13 5 8 d t r && tI 37 31 6 d t r &&
    tI 193 112 81 d t r && tI 17755657 2297342 15458315 d t r &&
    tIV 241 177 4750035687570722 d t r && tIV 1481 1016 772963268537842 d t r

/-- The two survivors: `(d, δ) = (1, 1)` and `(1, 241·1481·i)`. -/
def surv (d : ℤ) (t : ℕ) (r : ℤ) : Bool :=
  d == 1 && ((t == 0 && r == 1) || (t == 1 && r == 356921))

/-- **The stage-2 certificate** for the class `d` and `δ ∈ {r, r·i}`. -/
def check2 (d : ℤ) (t : ℕ) : Bool := (prods L2).all fun r => !ok2 d t (r : ℤ) || surv d t (r : ℤ)

theorem check2_ok : ∀ d ∈ D1, ∀ t : ℕ, t < 2 → check2 d t = true := by
  intro d hd t ht
  simp only [D1, List.mem_cons, List.not_mem_nil, or_false] at hd
  interval_cases t <;> rcases hd with rfl | rfl | rfl | rfl
  all_goals decide +kernel

/-- The side conditions of the tests for a class `d`. -/
abbrev sideP (d : ℤ) : Prop :=
  eta d * star (eta d) = (d : GI) ∧ d % ((5 : ℕ) : ℤ) ≠ 0 ∧ d % ((7 : ℕ) : ℤ) ≠ 0 ∧
    d % ((31 : ℕ) : ℤ) ≠ 0 ∧ d % ((241 : ℕ) : ℤ) ≠ 0 ∧ d % ((1481 : ℕ) : ℤ) ≠ 0 ∧
    iota 5 (star (eta d)) % ((13 : ℕ) : ℤ) ≠ 0 ∧
    (d % ((13 : ℕ) : ℤ) = 0 ∨ iota 8 (star (eta d)) % ((13 : ℕ) : ℤ) ≠ 0) ∧
    iota 31 (star (eta d)) % ((37 : ℕ) : ℤ) ≠ 0 ∧
    (d % ((37 : ℕ) : ℤ) = 0 ∨ iota 6 (star (eta d)) % ((37 : ℕ) : ℤ) ≠ 0) ∧
    iota 112 (star (eta d)) % ((193 : ℕ) : ℤ) ≠ 0 ∧
    (d % ((193 : ℕ) : ℤ) = 0 ∨ iota 81 (star (eta d)) % ((193 : ℕ) : ℤ) ≠ 0) ∧
    iota 2297342 (star (eta d)) % ((17755657 : ℕ) : ℤ) ≠ 0 ∧
    (d % ((17755657 : ℕ) : ℤ) = 0 ∨ iota 15458315 (star (eta d)) % ((17755657 : ℕ) : ℤ) ≠ 0) ∧
    iota 177 (star (eta d)) % ((241 : ℕ) : ℤ) ≠ 0 ∧ iota 1016 (star (eta d)) % ((1481 : ℕ) : ℤ) ≠ 0

theorem side_ok : ∀ d ∈ D1, sideP d := by decide +kernel

theorem hL2 : ∀ p ∈ L2, p.Prime := by
  intro p hp
  simp only [L2, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num

theorem hcpS : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ (272018871442602480 : ℤ) → p ∈ 2 :: L2 :=
  cover_of_factor (F := [2, 2, 2, 2, 3, 5, 7, 31, 41, 241, 241, 1481, 1481]) (by norm_num) (by decide)
    (by norm_num)

theorem hdS : ∀ d ∈ D1, ∀ p : ℕ, p.Prime → (p : ℤ) ∣ d → p ∈ 2 :: L2 := by
  intro d hd
  simp only [D1, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl
  · exact cover_of_factor (F := []) (by simp) (by simp) (by norm_num)
  · exact cover_of_factor (F := [13, 37, 193]) (by norm_num) (by decide) (by norm_num)
  · exact cover_of_factor (F := [17755657]) (by norm_num) (by decide) (by norm_num)
  · exact cover_of_factor (F := [13, 37, 193, 17755657]) (by norm_num) (by decide) (by norm_num)

theorem cl_of {p : ℕ} {d r : ℤ}
    (h : (¬ (p : ℤ) ∣ r ∧ qrI p d = true) ∨ ((p : ℤ) ∣ r ∧ qrI p (-1144758600704544002 * d) = true)) :
    cl p d r = true := by
  unfold cl
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have h3 : r % (p : ℤ) ≠ 0 := fun h0 => h1 (Int.dvd_of_emod_eq_zero h0)
    rw [h2]; simp [h3]
  · have h3 : r % (p : ℤ) = 0 := Int.emod_eq_zero_of_dvd h1
    rw [h2]; simp [h3]

theorem tI_of {p : ℕ} {rρ rπ d : ℤ} {t : ℕ} {r : ℤ}
    (h : qrI p (iota rρ (dl t r) * iota rρ (star (eta d)) *
        (1144758600704544002 - 272018871442602480 * rρ)) = true ∨
      qrI p (iota rπ (dl t r) * iota rπ (star (eta d)) * d) = true) :
    tI p rρ rπ d t r = true := by
  unfold tI
  rcases h with h | h <;> simp [h]

theorem tIV_of {p : ℕ} {ρ A1 d : ℤ} {t : ℕ} {r : ℤ}
    (h : qrI p (iota ρ (dl t r) * iota ρ (star (eta d)) * d) = true ∨
      ((p : ℤ) ∣ r ∧ qrI p (iota ρ (dl t (r / (p : ℤ))) * iota ρ (star (eta d)) * A1) = true)) :
    tIV p ρ A1 d t r = true := by
  unfold tIV
  rcases h with h | ⟨h1, h2⟩
  · simp [h]
  · have h3 : r % (p : ℤ) = 0 := Int.emod_eq_zero_of_dvd h1
    simp [h3, h2]

theorem eta_one : eta 1 = 1 := by decide

/-- **Stage 2**: only `d = 1` and `α = δβ²` with `δ ∈ {1, 241·1481·i}` are left. -/
theorem stage2 {n e d u N : ℤ} (hd : d ∈ D1) (he : e ≠ 0) (hne : IsCoprime n e) (hn : n = d * u ^ 2)
    (hG : (n + 1144758600704544002 * e ^ 2) ^ 2 + 272018871442602480 ^ 2 * e ^ 4 = d * N ^ 2) :
    d = 1 ∧ ∃ t : ℕ, ∃ r : ℤ, ((t = 0 ∧ r = 1) ∨ (t = 1 ∧ r = 356921)) ∧
      ∃ β : GI, alpha 1144758600704544002 272018871442602480 n e = dl t r * β ^ 2 := by
  obtain ⟨hη, h5, h7, h31, h241, h1481, h13a, h13b, h37a, h37b, h193a, h193b, hBa, hBb, h241b,
    h1481b⟩ := side_ok d hd
  have hd0 : d ≠ 0 := by rintro rfl; exact h5 (by norm_num)
  obtain ⟨t, ht, r, hr, β, hαβ⟩ :=
    descent2 L2 hL2 hcpS (hdS d hd) (by norm_num) he hd0 hne hη hG
  have hηπ : ∀ {p : ℕ} {rπ : ℤ}, (d % (p : ℤ) = 0 ∨ iota rπ (star (eta d)) % (p : ℤ) ≠ 0) →
      ¬ (p : ℤ) ∣ d → ¬ (p : ℤ) ∣ iota rπ (star (eta d)) := by
    intro p rπ hh hpd
    rcases hh with hh | hh
    · exact absurd (Int.dvd_of_emod_eq_zero hh) hpd
    · exact not_dvd_of_emod hh
  have hok : ok2 d t r = true := by
    simp only [ok2, Bool.and_eq_true, and_assoc]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · exact cl_of (cluster (p := 5) (c1 := 54403774288520496) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h5) hne hn hη hαβ)
    · exact cl_of (cluster (p := 7) (c1 := 38859838777514640) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h7) hne hn hη hαβ)
    · exact cl_of (cluster (p := 31) (c1 := 8774802304600080) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h31) hne hn hη hαβ)
    · exact tI_of (typeI (p := 13) (rρ := 5) (rπ := 8) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h13a)
        (hηπ h13b) hne hn hαβ)
    · exact tI_of (typeI (p := 37) (rρ := 31) (rπ := 6) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h37a)
        (hηπ h37b) hne hn hαβ)
    · exact tI_of (typeI (p := 193) (rρ := 112) (rπ := 81) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h193a)
        (hηπ h193b) hne hn hαβ)
    · exact tI_of (typeI (p := 17755657) (rρ := 2297342) (rπ := 15458315) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod hBa)
        (hηπ hBb) hne hn hαβ)
    · exact tIV_of (typeIV (p := 241) (ρ := 177) (A1 := 4750035687570722) (c2 := 4683439876080)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (not_dvd_of_emod h241) (not_dvd_of_emod h241b) hη hne hn hαβ)
    · exact tIV_of (typeIV (p := 1481) (ρ := 1016) (A1 := 772963268537842) (c2 := 124019197680)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (not_dvd_of_emod h1481) (not_dvd_of_emod h1481b) hη hne hn hαβ)
  have hc := List.all_eq_true.mp (check2_ok d hd t ht) r hr
  rw [hok] at hc
  simp only [Bool.not_true, Bool.false_or, surv, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at hc
  obtain ⟨rfl, htr⟩ := hc
  refine ⟨rfl, t, r, htr, β, ?_⟩
  rw [eta_one, star_one, mul_one] at hαβ
  exact hαβ

/-! ### 3. The curve, `K ≅ ℚ(i)` and `Ψ` -/

/-- **`E0 : y² = x(x² + Ax + B)`**, the curve of (861,620). -/
abbrev E : Affine ℚ := Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404

instance : E.IsCharNeTwoNF := ⟨rfl, rfl⟩

theorem good : Good (2289517201409088004 : ℚ) 1384466520307932706250913766056326404 :=
  ⟨by norm_num, by norm_num⟩

instance : E.IsElliptic := LeanRank.RankZeroMaps.Wc_isElliptic good

/-- `g = x² + Ax + B`. -/
noncomputable def g : ℚ[X] :=
  X ^ 2 + C (2289517201409088004 : ℚ) * X + C (1384466520307932706250913766056326404 : ℚ)

theorem f_eq : E.f = X * g := by
  simp only [Affine.f, E, g, MagicSquareOfSquares.E1Rank.Wc_a₂, MagicSquareOfSquares.E1Rank.Wc_a₄,
    MagicSquareOfSquares.E1Rank.Wc_a₆, map_zero]
  ring

theorem eval_g (x : ℚ) : g.eval x = (x + 1144758600704544002) ^ 2 + 272018871442602480 ^ 2 := by
  simp only [g, eval_add, eval_mul, eval_pow, eval_X, eval_C]; ring

theorem eval_g_pos (x : ℚ) : 0 < g.eval x := by rw [eval_g]; positivity

theorem g_irr : Irreducible g := by
  have hdeg : g.natDegree = 2 := by unfold g; compute_degree!
  exact Polynomial.irreducible_of_degree_le_three_of_not_isRoot
    (by rw [hdeg]; exact Finset.mem_Icc.mpr ⟨by norm_num, by norm_num⟩)
    (fun x hx => (eval_g_pos x).ne' hx)

instance : Fact (Irreducible g) := ⟨g_irr⟩

/-- `K = ℚ[X]/(g) ≅ ℚ(i)`. -/
abbrev K := AdjoinRoot g

theorem hroot : AdjoinRoot.root g ^ 2 + 2289517201409088004 * AdjoinRoot.root g +
    1384466520307932706250913766056326404 = 0 := by
  have h : AdjoinRoot.mk g (X ^ 2 + C (2289517201409088004 : ℚ) * X +
      C (1384466520307932706250913766056326404 : ℚ)) = 0 := AdjoinRoot.mk_self
  simp only [map_add, map_mul, map_pow, AdjoinRoot.mk_X, map_ofNat] at h
  exact h

/-- `j = (θ + A')/c'`, a square root of `−1` in `K`. -/
noncomputable def jK : K := (AdjoinRoot.root g + 1144758600704544002) / 272018871442602480

theorem hc0 : (272018871442602480 : K) ≠ 0 := by
  have : (272018871442602480 : K) = AdjoinRoot.of g 272018871442602480 := (map_ofNat _ _).symm
  rw [this]
  exact (map_ne_zero (AdjoinRoot.of g)).mpr (by norm_num)

theorem hcj : (272018871442602480 : K) * jK = AdjoinRoot.root g + 1144758600704544002 := by
  unfold jK; exact mul_div_cancel₀ _ hc0

theorem hj : jK * jK = ((-1 : ℤ) : K) := by
  have h1 : (272018871442602480 : K) * 272018871442602480 * (jK * jK) = -(272018871442602480 *
      272018871442602480) := by
    have e : (272018871442602480 : K) * 272018871442602480 * (jK * jK) =
        ((272018871442602480 : K) * jK) * ((272018871442602480 : K) * jK) := by ring
    rw [e, hcj]
    linear_combination hroot
  have h2 : (272018871442602480 : K) * 272018871442602480 ≠ 0 := mul_ne_zero hc0 hc0
  push_cast
  have := mul_left_cancel₀ h2 (h1.trans (by ring : -((272018871442602480 : K) * 272018871442602480) =
    (272018871442602480 : K) * 272018871442602480 * (-1)))
  exact this

/-- `ℤ[i] → K`, `i ↦ j`. -/
noncomputable def ιK : GI →+* K := Zsqrtd.lift ⟨jK, hj⟩

theorem ιK_apply (z : GI) : ιK z = (z.re : K) + (z.im : K) * jK := Zsqrtd.lift_apply_apply _ _

/-- `ι(α) = e²(x − θ)`. -/
theorem ιK_alpha {x : ℚ} {n e : ℤ} (hxe : x * (e : ℚ) ^ 2 = n) :
    ιK (alpha 1144758600704544002 272018871442602480 n e) =
      (e : K) ^ 2 * (AdjoinRoot.of g x - AdjoinRoot.root g) := by
  have hn : (n : K) = AdjoinRoot.of g x * (e : K) ^ 2 := by
    have := congrArg (AdjoinRoot.of g) hxe
    rw [map_mul, map_pow, map_intCast, map_intCast] at this
    exact this.symm
  rw [ιK_apply]
  simp only [alpha]
  push_cast
  linear_combination (-(e : K) ^ 2) * hcj + hn

noncomputable def ev0 : E.A →+* ℚ := AdjoinRoot.lift (RingHom.id ℚ) 0 (by
  show E.f.eval 0 = 0
  rw [f_eq]; simp)

noncomputable def evK : E.A →+* K := AdjoinRoot.lift (AdjoinRoot.of g) (AdjoinRoot.root g) (by
  rw [f_eq, eval₂_mul, AdjoinRoot.eval₂_root, mul_zero])

theorem ev0_mk (P : ℚ[X]) : ev0 (AdjoinRoot.mk E.f P) = P.eval 0 := AdjoinRoot.lift_mk _ P

theorem evK_mk (P : ℚ[X]) : evK (AdjoinRoot.mk E.f P) = AdjoinRoot.mk g P := by
  rw [evK, AdjoinRoot.lift_mk, ← AdjoinRoot.aeval_eq, Polynomial.aeval_def, AdjoinRoot.algebraMap_eq]

/-- `Ψ : Aˣ/(Aˣ)² → ℚˣ/(ℚˣ)² × Kˣ/(Kˣ)²`. -/
noncomputable def Ψ : E.M →* Units.modPow ℚ 2 × Units.modPow K 2 :=
  (Units.modPow.map ev0.toMonoidHom 2).prod (Units.modPow.map evK.toMonoidHom 2)

theorem coprime_X_g : IsCoprime (X : ℚ[X]) g := by
  refine ⟨-C (1 / 1384466520307932706250913766056326404) * (X + C 2289517201409088004),
    C (1 / 1384466520307932706250913766056326404), ?_⟩
  have e : -C (1 / (1384466520307932706250913766056326404 : ℚ)) * (X + C 2289517201409088004) * X +
      C (1 / 1384466520307932706250913766056326404) * g =
      C (1 / (1384466520307932706250913766056326404 : ℚ)) * C 1384466520307932706250913766056326404 := by
    unfold g; ring
  rw [e, ← C_mul]
  norm_num

/-- **`Ψ` is injective** (interpolation: `X` and `g` are coprime). -/
theorem Ψ_injective : Function.Injective Ψ := by
  refine (injective_iff_map_eq_one Ψ).mpr fun m hm => ?_
  induction m using QuotientGroup.induction_on with
  | H u =>
    simp only [Ψ, MonoidHom.prod_apply, Units.modPow.map_mk, Prod.mk_eq_one] at hm
    obtain ⟨h0, h1⟩ := hm
    rw [Units.modPow.mk_eq_one_iff_isSquare] at h0 h1 ⊢
    simp only [Units.coe_map, RingHom.toMonoidHom_eq_coe, MonoidHom.coe_ofClass] at h0 h1
    obtain ⟨P, hP⟩ := AdjoinRoot.mk_surjective (u : E.A)
    rw [← hP] at h0 h1 ⊢
    rw [ev0_mk] at h0
    rw [evK_mk] at h1
    obtain ⟨s₀, hs₀⟩ := h0
    obtain ⟨s₁, hs₁⟩ := h1
    obtain ⟨Q, hQ⟩ := AdjoinRoot.mk_surjective s₁
    have hB : (1384466520307932706250913766056326404 : ℚ) ≠ 0 := by norm_num
    set L : ℚ[X] := C (s₀ / 1384466520307932706250913766056326404) * g +
      Q * (1 - C (1 / 1384466520307932706250913766056326404) * g) with hL
    refine ⟨AdjoinRoot.mk E.f L, ?_⟩
    rw [← map_mul, AdjoinRoot.mk_eq_mk, f_eq]
    apply IsCoprime.mul_dvd coprime_X_g
    · have hg0 : g.eval 0 = 1384466520307932706250913766056326404 := by
        simp [g]
      have hL0 : L.eval 0 = s₀ := by
        rw [hL]
        simp only [eval_add, eval_mul, eval_C, eval_sub, eval_one, hg0]
        rw [div_mul_cancel₀ _ hB, one_div_mul_cancel hB, sub_self, mul_zero, add_zero]
      have hr : (P - L * L).IsRoot 0 := by
        rw [Polynomial.IsRoot.def]
        simp only [eval_sub, eval_mul, hL0, hs₀, sub_self]
      have := (Polynomial.dvd_iff_isRoot (p := P - L * L) (a := 0)).mpr hr
      simpa using this
    · rw [← AdjoinRoot.mk_eq_zero, map_sub, map_mul]
      have hLg : AdjoinRoot.mk g L = s₁ := by
        rw [hL]
        simp only [map_add, map_mul, map_sub, map_one, AdjoinRoot.mk_self, mul_zero, zero_add,
          sub_zero, mul_one, hQ]
      rw [hs₁, hLg, sub_self]

/-- The class of `z` in `Kˣ/(Kˣ)²` (and `1` for `z = 0`). -/
noncomputable def clsK (z : K) : Units.modPow K 2 :=
  if hz : z = 0 then 1 else QuotientGroup.mk (Units.mk0 z hz)

theorem clsK_eq {u : Kˣ} {d w : K} (hd : d ≠ 0) (hw : w ≠ 0) (h : (u : K) = d * w ^ 2) :
    (QuotientGroup.mk u : Units.modPow K 2) = clsK d := by
  rw [clsK, dite_eq_right hd, Units.modPow.mk_eq_mk_iff]
  refine ⟨(Units.mk0 w hw)⁻¹, Units.ext ?_⟩
  simp only [Units.val_mk0, Units.val_mul, Units.val_pow_eq_pow_val, Units.val_inv_eq_inv_val, h]
  field_simp

theorem clsK_one : clsK 1 = 1 := by
  rw [clsK, dite_eq_right one_ne_zero]
  exact (Units.modPow.mk_eq_one_iff_isSquare).mpr ⟨1, by simp⟩

/-- `ι(241·1481·i)`. -/
noncomputable def c1 : K := ιK (dl 1 356921)

open Classical in
/-- The image of `Ψ ∘ μ` lies in these three classes. -/
noncomputable def T3 : Finset (Units.modPow ℚ 2 × Units.modPow K 2) :=
  {(cls 1, clsK 1), (cls 1, clsK c1), Ψ (E.μX 0)}

open Classical in
theorem card_T3 : T3.card ≤ 3 := Finset.card_le_three

theorem Ψ_unit {a : E.A} (ha : IsUnit a) :
    Ψ (ha.unit : E.M) = (QuotientGroup.mk (Units.map ev0.toMonoidHom ha.unit),
      QuotientGroup.mk (Units.map evK.toMonoidHom ha.unit)) := rfl

/-- **The descent**: a point with `x ≠ 0` has `x` a square and `x − θ = δ·v²`, `δ ∈ {1, 241·1481·i}`. -/
theorem descent_main {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + 2289517201409088004 * x + 1384466520307932706250913766056326404))
    (hx : x ≠ 0) :
    ∃ t : ℕ, ∃ r : ℤ, ((t = 0 ∧ r = 1) ∨ (t = 1 ∧ r = 356921)) ∧ ∃ w : ℚ, w ≠ 0 ∧ x = 1 * w ^ 2 ∧
      ∃ v : K, AdjoinRoot.of g x - AdjoinRoot.root g = ιK (dl t r) * v ^ 2 := by
  obtain ⟨n, e, u, d, N, hd, he, hu, hxe, hn, hne, hG⟩ := stage1 h hx
  obtain ⟨rfl, t, r, htr, β, hαβ⟩ := stage2 hd he hne hn hG
  have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he
  have heK : (e : K) ≠ 0 := by
    have : (e : K) = AdjoinRoot.of g (e : ℚ) := (map_intCast _ _).symm
    rw [this]
    exact (map_ne_zero (AdjoinRoot.of g)).mpr heQ
  refine ⟨t, r, htr, (u : ℚ) / e, div_ne_zero (by exact_mod_cast hu) heQ, ?_, ιK β / e, ?_⟩
  · have hxe' : x * (e : ℚ) ^ 2 = 1 * (u : ℚ) ^ 2 := by rw [hxe, hn]; push_cast; ring
    field_simp
    linear_combination hxe'
  · have h1 := ιK_alpha hxe
    rw [hαβ, map_mul, map_pow] at h1
    field_simp
    linear_combination -h1

theorem hj0 : jK ≠ 0 := by
  intro h0
  have h1 := hj
  rw [h0, mul_zero] at h1
  push_cast at h1
  exact one_ne_zero (neg_eq_zero.mp h1.symm)

theorem ιK_dl0 : ιK (dl 0 1) = 1 := by
  rw [show dl 0 1 = 1 by ext <;> simp [dl0], map_one]

theorem ιK_dl1 : ιK (dl 1 356921) = (356921 : K) * jK := by
  rw [ιK_apply, dl1]; simp

theorem hδ_ne {t : ℕ} {r : ℤ} (htr : (t = 0 ∧ r = 1) ∨ (t = 1 ∧ r = 356921)) : ιK (dl t r) ≠ 0 := by
  rcases htr with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
  · rw [ιK_dl0]; exact one_ne_zero
  · rw [ιK_dl1]
    refine mul_ne_zero ?_ hj0
    have : (356921 : K) = AdjoinRoot.of g 356921 := (map_ofNat _ _).symm
    rw [this]
    exact (map_ne_zero (AdjoinRoot.of g)).mpr (by norm_num)

/-- `Ψ` of the class of `x − T`, from the descent data. -/
theorem Ψ_mk {x : ℚ} (hfx : E.f.eval x ≠ 0) {w : ℚ} {δ v : K} (hw : w ≠ 0) (hxw : x = 1 * w ^ 2)
    (hδ : δ ≠ 0) (hv : v ≠ 0) (hxv : AdjoinRoot.of g x - AdjoinRoot.root g = δ * v ^ 2) :
    Ψ ((isUnit_mk_sub_X_of_eval_f_ne_zero hfx).unit : E.M) = (cls 1, clsK δ) := by
  have hev0 : ev0 (AdjoinRoot.mk E.f (C x - X)) = 1 * w ^ 2 := by
    rw [ev0_mk]; simp only [eval_sub, eval_C, eval_X, sub_zero]; exact hxw
  have hevK : evK (AdjoinRoot.mk E.f (C x - X)) = δ * v ^ 2 := by
    rw [evK_mk, map_sub, AdjoinRoot.mk_C, AdjoinRoot.mk_X]; exact hxv
  have h1 : (QuotientGroup.mk (Units.map ev0.toMonoidHom (isUnit_mk_sub_X_of_eval_f_ne_zero hfx).unit) :
      Units.modPow ℚ 2) = cls 1 :=
    cls_eq one_ne_zero hw (by rw [Units.coe_map, IsUnit.unit_spec]; exact hev0)
  have h2 : (QuotientGroup.mk (Units.map evK.toMonoidHom (isUnit_mk_sub_X_of_eval_f_ne_zero hfx).unit) :
      Units.modPow K 2) = clsK δ :=
    clsK_eq hδ hv (by rw [Units.coe_map, IsUnit.unit_spec]; exact hevK)
  rw [Ψ_unit, h1, h2]

open Classical in
/-- **The image of every point lies in `T3`.** -/
theorem mem_T3 (P : E.Point) : Ψ (μ (Multiplicative.ofAdd P)) ∈ T3 := by
  rw [μ_apply]
  rcases P with _ | ⟨x, y, h⟩
  · have : Ψ (μ₀ (W := E) 0) = (cls 1, clsK 1) := by
      rw [μ₀_zero, map_one, cls_one, clsK_one]; rfl
    rw [show (0 : E.Point) = .zero from rfl] at this
    rw [this]
    simp [T3]
  · rw [μ₀_some]
    by_cases hx0 : x = 0
    · subst hx0
      simp [T3]
    · have hfx : E.f.eval x ≠ 0 := by
        rw [f_eq, eval_mul, eval_X]
        exact mul_ne_zero hx0 (eval_g_pos x).ne'
      have hxy : y ^ 2 = x * (x ^ 2 + 2289517201409088004 * x +
          1384466520307932706250913766056326404) := Wc_eq.mp h.1
      obtain ⟨t, r, htr, w, hw, hxw, v, hxv⟩ := descent_main hxy hx0
      have hδ := hδ_ne htr
      have hxv0 : AdjoinRoot.of g x - AdjoinRoot.root g ≠ 0 := by
        have : evK (AdjoinRoot.mk E.f (C x - X)) = AdjoinRoot.of g x - AdjoinRoot.root g := by
          rw [evK_mk, map_sub, AdjoinRoot.mk_C, AdjoinRoot.mk_X]
        rw [← this]
        exact ((isUnit_mk_sub_X_of_eval_f_ne_zero hfx).map evK).ne_zero
      have hv : v ≠ 0 := by
        rintro rfl
        apply hxv0; rw [hxv]; ring
      rw [μX_of_eval_f_ne_zero hfx, Ψ_mk hfx hw hxw hδ hv hxv]
      rcases htr with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · rw [ιK_dl0]
        simp [T3]
      · simp [T3, c1]

/-! ### 4. Rank `0` -/

open Classical in
theorem card_range_μ_le : Nat.card (μ (W := E)).range ≤ 3 := by
  have hmem : ∀ m ∈ (μ (W := E)).range, Ψ m ∈ T3 := by
    rintro _ ⟨P, rfl⟩
    exact mem_T3 (Multiplicative.toAdd P)
  have hinj : Function.Injective
      (fun m : (μ (W := E)).range => (⟨Ψ m, hmem m m.2⟩ : T3)) := by
    intro m m' hmm
    exact Subtype.ext (Ψ_injective (congrArg Subtype.val hmm))
  calc Nat.card (μ (W := E)).range ≤ Nat.card T3 := Nat.card_le_card_of_injective _ hinj
    _ = T3.card := by rw [Nat.card_eq_fintype_card, Fintype.card_coe]
    _ ≤ 3 := card_T3

theorem card_roots : Nat.card {x : ℚ // E.f.eval x = 0} = 1 := by
  have : {x : ℚ // E.f.eval x = 0} ≃ ({0} : Finset ℚ) := by
    refine Equiv.subtypeEquivRight fun x => ?_
    rw [f_eq, eval_mul, eval_X, Finset.mem_singleton]
    constructor
    · intro hx
      rcases mul_eq_zero.mp hx with h | h
      · exact h
      · exact absurd h (eval_g_pos x).ne'
    · rintro rfl; simp
  rw [Nat.card_congr this, Nat.card_eq_fintype_card, Fintype.card_coe]
  simp

/-- **`E0(ℚ)[2]` has `2` elements.** -/
theorem card_two_torsion : Nat.card (nsmulAddMonoidHom (α := E.Point) 2).ker = 2 := by
  rw [card_ker_nsmul_two, card_roots]

instance : IsAddFG E.Point := fg_point_of_numberField

/-- **`rank E0(ℚ) = 0`** for `E0 : y² = x(x² + 2289517201409088004x + 1384466520307932706250913766056326404)`,
the curve of (861,620): `2 ^ rank · 2 = #(im μ) ≤ 3`. -/
theorem finrank_E861 :
    Module.finrank ℤ (Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point = 0 := by
  show Module.finrank ℤ E.Point = 0
  have h := card_range_μ (W := E)
  rw [card_two_torsion] at h
  have h3 := card_range_μ_le
  rw [h] at h3
  by_contra hr
  have := Nat.le_self_pow hr 2
  omega

/-- The same statement on the curve written out (`⟨a₁, a₂, a₃, a₄, a₆⟩`). -/
theorem finrank_E861' : Module.finrank ℤ (WeierstrassCurve.Affine.Point (⟨0, 2289517201409088004, 0,
    1384466520307932706250913766056326404, 0⟩ : WeierstrassCurve.Affine ℚ)) = 0 :=
  finrank_E861

/-- **`E0(ℚ)` is finite.** -/
theorem finite_E861 :
    Finite (Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326404).Point := by
  show Finite E.Point
  have ht : Module.IsTorsion ℤ E.Point := Module.finrank_eq_zero_iff_isTorsion.mp finrank_E861
  apply AddCommGroup.finite_of_fg_isAddTorsion
  intro P
  obtain ⟨a, ha⟩ := @ht P
  exact isOfFinAddOrder_iff_zsmul_eq_zero.mpr
    ⟨a, nonZeroDivisors.coe_ne_zero a, by rwa [Submonoid.smul_def] at ha⟩

end LeanRank.Descent861

#print axioms LeanRank.Descent861.check1_ok
#print axioms LeanRank.Descent861.stage1
#print axioms LeanRank.Descent861.check2_ok
#print axioms LeanRank.Descent861.side_ok
#print axioms LeanRank.Descent861.stage2
#print axioms LeanRank.Descent861.g_irr
#print axioms LeanRank.Descent861.hj
#print axioms LeanRank.Descent861.Ψ_injective
#print axioms LeanRank.Descent861.descent_main
#print axioms LeanRank.Descent861.mem_T3
#print axioms LeanRank.Descent861.card_two_torsion
#print axioms LeanRank.Descent861.finrank_E861
#print axioms LeanRank.Descent861.finrank_E861'
#print axioms LeanRank.Descent861.finite_E861
