import LeanRank.Sqrt2Descent
import Mathlib.NumberTheory.Real.Irrational

/-!
# `rank E(ℚ) = 0` for 809's `ℤ/2` curve, by a full 2-descent over `ℚ × ℚ(√2)`

Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds).
Used by `NoMSS809Closed.lean` (K9), on which the census counts `(809,409)` and `(609,200)` as closed since the
third decision of run 17 (`docs/DECISIONS.md` §3). Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5
(Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).

`E : y² = x(x² + ax + b)`, `a = 3729952748`, `b = 286616173619549764 = (2·409·809²)²` (K9's model
`Wc 3729952748 286616173619549764` of 809's curve; with `x = X − 1243317583` it is exactly K1's minimal model
`[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]`, 2-isogenous to the twist by −1 of the Jacobian of
`Y² = 809·L1L3L4L5` at (809,409), not the curve `+14` recorded in `second_123.jsonl`; review r17n); `a = 2a'`, `b = a'² − 2m'²` with `a' = 1864976374`,
`m' = 1263234084 = 2²·3·7·29·641·809`, so `x² + ax + b` has the roots `−a' ± m'√2` in `ℚ(√2)`.  The proof
is Stoll's `x − T` map with the étale algebra `ℚ[X]/(X·g) ≅ ℚ × ℚ(√2)`, as in `Descent861`:
* `Ψ : Aˣ/(Aˣ)² → ℚˣ/(ℚˣ)² × Kˣ/(Kˣ)²`, `K = ℚ[X]/(g)`, evaluation at `0` and at the root of `g`, is injective
  (`Ψ_injective`);
* stage 1 (`stage1`): the class `d` of `x` is one of `1, 409·809, 2·809, 2·409` (`RankZeroIsog`'s descent, a
  table modulo `16` and the test `eulC` at `29`; `check1_ok`, by the kernel);
* stage 2 (`stage2`): with `η_d ∈ ℤ[√2]` of norm `d`, `α·η̄_d = r·β²`, `r` a signed product of a sublist of
  `[3, 7, 29, 409, 641, 809]` (`Sqrt2Descent.descent2'`), and the tests: the real place (`real2`), `3, 7, 641`
  (`cluster2`), `409` (`typeI2`), `809` (`typeIV2`) and the residues modulo `64` (`t64_of`) leave only `d = 1`
  and `r ∈ {1, 809}` (`check2_ok`, by the kernel);
* hence `Ψ(im μ)` has at most three elements (in fact two: the class of `(0, 0)` is `(1, 809)`, since
  `a' − m'√2 = 809·(1218 − 641√2)²`, review r17n), and `2^rank · #E(ℚ)[2] = 2^rank · 2 ≤ 3` (Stoll's
  `card_range_μ`): **`finrank_E809`**.
-/

open WeierstrassCurve WeierstrassCurve.Affine Polynomial
open LeanRank.Sqrt2Descent
open LeanRank.GaussDescent (qrI not_dvd_of_emod descent_isog' eulC_sound)
open LeanRank.RankZeroGen (prods classesOf cover_of_factor eq_mul_ediv_of_emod)
open LeanRank.RankZeroIsog (qv qv_sq_of iexcl iexcl_eq_false)
open LeanRank.RankZero (cls cls_eq cls_one)
open MagicSquareOfSquares.E1Rank (Wc Good Wc_eq)

namespace LeanRank.Descent809

/-! ### 0. `2` is not a square in `ℚ` -/

theorem no_sq_two_rat {q : ℚ} (h : q ^ 2 = 2) : False := by
  have h' : (q : ℝ) ^ 2 = 2 := by exact_mod_cast h
  have : Real.sqrt 2 = ((|q| : ℚ) : ℝ) := by
    rw [Rat.cast_abs, ← h', Real.sqrt_sq_eq_abs]
  exact irrational_sqrt_two.ne_rat _ this

theorem no_sq_two {X Y : ℤ} (hY : Y ≠ 0) (h : X ^ 2 = 2 * Y ^ 2) : False := by
  apply no_sq_two_rat (q := (X : ℚ) / Y)
  have hYQ : (Y : ℚ) ≠ 0 := by exact_mod_cast hY
  rw [div_pow, div_eq_iff (pow_ne_zero 2 hYQ)]
  exact_mod_cast h

/-! ### 1. Stage 1: the class of `x` -/

/-- The primes of `b`. -/
def S1 : List ℕ := [2, 409, 809]

/-- The four classes of the `x`-map left by stage 1. -/
def D1 : List ℤ := [1, 330881, 1618, 818]

/-- The squares modulo `16`. -/
def sq16 : List ℤ := [0, 1, 4, 9]

theorem sq16_ok : ∀ k : ℕ, k < 16 → ((k : ℤ) * k) % ((16 : ℕ) : ℤ) ∈ sq16 := by decide +kernel

/-- `eulC` at `p` excludes `d`. -/
def eulCx (p : ℕ) (d : ℤ) : Bool :=
  (2 * 3729952748 * d) % (p : ℤ) != 0 && !qrI p d && !qrI p (-2 * 3729952748 * d)

/-- The class `d` is excluded: `eulC` at `29` or the table modulo `16`. -/
def s1excl (d : ℤ) : Bool :=
  eulCx 29 d || iexcl 3729952748 (286616173619549764 / d) d 2 ((16 : ℕ) : ℤ) sq16

/-- **The stage-1 certificate**: every class of `S1` divides `b` and is in `D1` or excluded. -/
def check1 : Bool :=
  (classesOf S1).all fun d => 286616173619549764 % d == 0 && (decide (d ∈ D1) || s1excl d)

theorem check1_ok : check1 = true := by decide +kernel

theorem hS1 : ∀ p ∈ S1, p.Prime := by
  intro p hp
  simp only [S1, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl <;> norm_num

theorem hcovB : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ (286616173619549764 : ℤ) → p ∈ S1 :=
  cover_of_factor (F := [2, 2, 409, 409, 809, 809, 809, 809]) (by norm_num) (by decide) (by norm_num)

/-- **Stage 1**: a point with `x ≠ 0` gives `x = n/e²`, `n = d u²`, `d ∈ D1`, `N(α) = d N²`. -/
theorem stage1 {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + 3729952748 * x + 286616173619549764)) (hx : x ≠ 0) :
    ∃ n e u d N : ℤ, d ∈ D1 ∧ e ≠ 0 ∧ u ≠ 0 ∧ x * (e : ℚ) ^ 2 = n ∧ n = d * u ^ 2 ∧ IsCoprime n e ∧
      (n + 1864976374 * e ^ 2) ^ 2 - 2 * 1263234084 ^ 2 * e ^ 4 = d * N ^ 2 := by
  have h' : y ^ 2 = x * (x ^ 2 + ((3729952748 : ℤ) : ℚ) * x + ((286616173619549764 : ℤ) : ℚ)) := by
    push_cast; exact h
  obtain ⟨n, e, u, d, hdm, he0, hu0, hd0, hxe, hnu, hne, hue, M, hM⟩ :=
    descent_isog' S1 hS1 hcovB h' hx
  have hok := List.all_eq_true.mp check1_ok d hdm
  simp only [Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq, decide_eq_true_eq] at hok
  obtain ⟨hmod, hok⟩ := hok
  have hdb : (286616173619549764 : ℤ) = d * (286616173619549764 / d) := eq_mul_ediv_of_emod hmod
  obtain ⟨N, hN⟩ := qv_sq_of hdb hd0 hM
  rcases hok with hD | hx1
  · refine ⟨n, e, u, d, N, hD, he0, hu0, hxe, hnu, hne, ?_⟩
    rw [hnu]
    unfold qv at hN
    linear_combination e ^ 4 * hdb - d * hN
  · exfalso
    simp only [s1excl, Bool.or_eq_true] at hx1
    rcases hx1 with hC29 | hI
    · simp only [eulCx, Bool.and_eq_true, bne_iff_ne, ne_eq, Bool.not_eq_true'] at hC29
      obtain ⟨⟨h3, hq1⟩, hq2⟩ := hC29
      rcases eulC_sound (p := 29) (by norm_num) (by norm_num) (by norm_num) hdb hue hN (by norm_num)
        (not_dvd_of_emod h3) with hh | hh
      · rw [hq1] at hh; exact Bool.false_ne_true hh
      · rw [hq2] at hh; exact Bool.false_ne_true hh
    · have hh := iexcl_eq_false (M := 16) (by norm_num) Int.prime_two (by norm_num) sq16_ok hue hN
      rw [hh] at hI; exact Bool.false_ne_true hI

/-! ### 2. Stage 2: the class in `ℚ(√2)` -/

/-- `η_d ∈ ℤ[√2]` of norm `d`: `ε√2 = 2 + √2` for `2`, `21 + 4√2` for `409`, `29 + 4√2` for `809`. -/
def eta (d : ℤ) : Z2 :=
  if d = 330881 then ⟨641, 200⟩ else if d = 1618 then ⟨66, 37⟩ else if d = 818 then ⟨50, 29⟩ else 1

/-- The odd primes of `m'b`. -/
def L2 : List ℕ := [3, 7, 29, 409, 641, 809]

/-- The cluster test (`cluster2`) passes. -/
def cl (p : ℕ) (d r : ℤ) : Bool :=
  (r % (p : ℤ) != 0 && qrI p d) || (r % (p : ℤ) == 0 && qrI p (-1864976374 * d))

/-- The test at a split prime with `π ∣ θ` (`typeI2`) passes. -/
def tI (p : ℕ) (rρ rπ d r : ℤ) : Bool :=
  qrI p (r * iota2 rρ (star (eta d)) * (1864976374 - 1263234084 * rρ)) ||
    qrI p (r * iota2 rπ (star (eta d)) * d)

/-- The test at `p ∣ a'`, `p ∣ m'` (`typeIV2`) passes (or does not apply: `p ∣ d`). -/
def tIV (p : ℕ) (ρ A1 c1 d r : ℤ) : Bool :=
  d % (p : ℤ) == 0 || qrI p (r * iota2 ρ (star (eta d)) * d) ||
    (r % (p : ℤ) == 0 && qrI p (r / (p : ℤ) * iota2 ρ (star (eta d)) * (A1 - c1 * ρ)))

/-- All seven tests pass. -/
def ok2 (d r : ℤ) : Bool :=
  decide (0 < r) && cl 3 d r && cl 7 d r && cl 641 d r && tI 409 97 312 d r &&
    tIV 809 614 2305286 1561476 d r && t64 1864976374 1263234084 d (eta d) r

/-- The two survivors: `(d, r) = (1, 1)` and `(1, 809)`. -/
def surv (d r : ℤ) : Bool := d == 1 && (r == 1 || r == 809)

/-- **The stage-2 certificate** for the class `d`. -/
def check2 (d : ℤ) : Bool := (classesOf L2).all fun r => !ok2 d r || surv d r

theorem check2_ok : ∀ d ∈ D1, check2 d = true := by
  intro d hd
  simp only [D1, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl
  all_goals decide +kernel

/-- The side conditions of the tests for a class `d`. -/
abbrev sideP (d : ℤ) : Prop :=
  eta d * star (eta d) = (d : Z2) ∧ 0 < d ∧ d % ((3 : ℕ) : ℤ) ≠ 0 ∧ d % ((7 : ℕ) : ℤ) ≠ 0 ∧
    d % ((641 : ℕ) : ℤ) ≠ 0 ∧ iota2 97 (star (eta d)) % ((409 : ℕ) : ℤ) ≠ 0 ∧
    (d % ((409 : ℕ) : ℤ) = 0 ∨ iota2 312 (star (eta d)) % ((409 : ℕ) : ℤ) ≠ 0) ∧
    (d % ((809 : ℕ) : ℤ) = 0 ∨ iota2 614 (star (eta d)) % ((809 : ℕ) : ℤ) ≠ 0) ∧
    0 < (star (eta d)).re ∧ (star (eta d)).im ≤ 0

theorem side_ok : ∀ d ∈ D1, sideP d := by decide +kernel

theorem hL2 : ∀ p ∈ L2, p.Prime := by
  intro p hp
  simp only [L2, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num

theorem hmS : ∀ p : ℕ, p.Prime → (p : ℤ) ∣ (1263234084 : ℤ) → p ∈ 2 :: L2 :=
  cover_of_factor (F := [2, 2, 3, 7, 29, 641, 809]) (by norm_num) (by decide) (by norm_num)

theorem hdS : ∀ d ∈ D1, ∀ p : ℕ, p.Prime → (p : ℤ) ∣ d → p ∈ 2 :: L2 := by
  intro d hd
  simp only [D1, List.mem_cons, List.not_mem_nil, or_false] at hd
  rcases hd with rfl | rfl | rfl | rfl
  · exact cover_of_factor (F := []) (by simp) (by simp) (by norm_num)
  · exact cover_of_factor (F := [409, 809]) (by norm_num) (by decide) (by norm_num)
  · exact cover_of_factor (F := [2, 809]) (by norm_num) (by decide) (by norm_num)
  · exact cover_of_factor (F := [2, 409]) (by norm_num) (by decide) (by norm_num)

theorem cl_of {p : ℕ} {d r : ℤ}
    (h : (¬ (p : ℤ) ∣ r ∧ qrI p d = true) ∨ ((p : ℤ) ∣ r ∧ qrI p (-1864976374 * d) = true)) :
    cl p d r = true := by
  unfold cl
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · have h3 : r % (p : ℤ) ≠ 0 := fun h0 => h1 (Int.dvd_of_emod_eq_zero h0)
    rw [h2]; simp [h3]
  · have h3 : r % (p : ℤ) = 0 := Int.emod_eq_zero_of_dvd h1
    rw [h2]; simp [h3]

theorem tI_of {p : ℕ} {rρ rπ d r : ℤ}
    (h : qrI p (r * iota2 rρ (star (eta d)) * (1864976374 - 1263234084 * rρ)) = true ∨
      qrI p (r * iota2 rπ (star (eta d)) * d) = true) :
    tI p rρ rπ d r = true := by
  unfold tI
  rcases h with h | h <;> simp [h]

theorem tIV_of {p : ℕ} {ρ A1 c1 d r : ℤ}
    (h : ¬ (p : ℤ) ∣ d → (qrI p (r * iota2 ρ (star (eta d)) * d) = true ∨
      ((p : ℤ) ∣ r ∧ qrI p (r / p * iota2 ρ (star (eta d)) * (A1 - c1 * ρ)) = true))) :
    tIV p ρ A1 c1 d r = true := by
  unfold tIV
  by_cases hpd : (p : ℤ) ∣ d
  · have h0 : d % (p : ℤ) = 0 := Int.emod_eq_zero_of_dvd hpd
    simp [h0]
  · rcases h hpd with h | ⟨h1, h2⟩
    · simp [h]
    · have h3 : r % (p : ℤ) = 0 := Int.emod_eq_zero_of_dvd h1
      simp [h3, h2]

theorem eta_one : eta 1 = 1 := by decide

/-- **Stage 2**: only `d = 1` and `α = r·β²` with `r ∈ {1, 809}` are left. -/
theorem stage2 {n e d u N : ℤ} (hd : d ∈ D1) (he : e ≠ 0) (hu : u ≠ 0) (hne : IsCoprime n e)
    (hn : n = d * u ^ 2)
    (hG : (n + 1864976374 * e ^ 2) ^ 2 - 2 * 1263234084 ^ 2 * e ^ 4 = d * N ^ 2) :
    d = 1 ∧ ∃ r : ℤ, (r = 1 ∨ r = 809) ∧
      ∃ β : Z2, alpha2 1864976374 1263234084 n e = (r : Z2) * β ^ 2 := by
  obtain ⟨hη, hdpos, h3, h7, h641, h409a, h409b, h809, hre, him⟩ := side_ok d hd
  have hd0 : d ≠ 0 := hdpos.ne'
  have hN : N ≠ 0 := by
    rintro rfl
    exact no_sq_two (X := n + 1864976374 * e ^ 2) (Y := 1263234084 * e ^ 2)
      (mul_ne_zero (by norm_num) (pow_ne_zero 2 he)) (by linear_combination hG)
  obtain ⟨r, hr, β, hαβ⟩ := descent2' L2 hL2 hmS (hdS d hd) hd0 hN hne hη hG
  have hnpos : 0 < n := by rw [hn]; exact mul_pos hdpos (LeanRank.RankZeroGen.sq_pos' hu)
  have hηπ : ∀ {p : ℕ} {s : ℤ}, (d % (p : ℤ) = 0 ∨ iota2 s (star (eta d)) % (p : ℤ) ≠ 0) →
      ¬ (p : ℤ) ∣ d → ¬ (p : ℤ) ∣ iota2 s (star (eta d)) := by
    intro p s hh hpd
    rcases hh with hh | hh
    · exact absurd (Int.dvd_of_emod_eq_zero hh) hpd
    · exact not_dvd_of_emod hh
  have hok : ok2 d r = true := by
    simp only [ok2, Bool.and_eq_true, decide_eq_true_eq, and_assoc]
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · exact real2 hnpos (by norm_num) (by norm_num) hre him hαβ
    · exact cl_of (cluster2 (p := 3) (c1 := 421078028) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h3) hne hn hη hαβ)
    · exact cl_of (cluster2 (p := 7) (c1 := 180462012) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h7) hne hn hη hαβ)
    · exact cl_of (cluster2 (p := 641) (c1 := 1970724) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h641) hne hn hη hαβ)
    · exact tI_of (typeI2 (p := 409) (rρ := 97) (rπ := 312) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (not_dvd_of_emod h409a)
        (hηπ h409b) hne hn hαβ)
    · exact tIV_of fun hdp => typeIV2 (p := 809) (ρ := 614) (A1 := 2305286) (c1 := 1561476)
        (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
        (by norm_num) hdp (hηπ h809 hdp) hη hne hn hαβ
    · exact t64_of hne hn hαβ
  have hc := List.all_eq_true.mp (check2_ok d hd) r hr
  rw [hok] at hc
  simp only [Bool.not_true, Bool.false_or, surv, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq] at hc
  obtain ⟨rfl, hr'⟩ := hc
  refine ⟨rfl, r, hr', β, ?_⟩
  rw [eta_one, star_one, mul_one] at hαβ
  exact hαβ

/-! ### 3. The curve, `K ≅ ℚ(√2)` and `Ψ` -/

/-- **`E : y² = x(x² + ax + b)`**, 809's `ℤ/2` curve (K9's model). -/
abbrev E : Affine ℚ := Wc (3729952748 : ℚ) 286616173619549764

instance : E.IsCharNeTwoNF := ⟨rfl, rfl⟩

theorem good : Good (3729952748 : ℚ) 286616173619549764 := ⟨by norm_num, by norm_num⟩

instance : E.IsElliptic := LeanRank.RankZeroMaps.Wc_isElliptic good

/-- `g = x² + ax + b`. -/
noncomputable def g : ℚ[X] := X ^ 2 + C (3729952748 : ℚ) * X + C (286616173619549764 : ℚ)

theorem f_eq : E.f = X * g := by
  simp only [Affine.f, E, g, MagicSquareOfSquares.E1Rank.Wc_a₂, MagicSquareOfSquares.E1Rank.Wc_a₄,
    MagicSquareOfSquares.E1Rank.Wc_a₆, map_zero]
  ring

theorem eval_g (x : ℚ) : g.eval x = (x + 1864976374) ^ 2 - 2 * 1263234084 ^ 2 := by
  simp only [g, eval_add, eval_mul, eval_pow, eval_X, eval_C]; ring

/-- `g` has no rational root (`2` is not a square). -/
theorem eval_g_ne (x : ℚ) : g.eval x ≠ 0 := by
  intro h0
  rw [eval_g] at h0
  apply no_sq_two_rat (q := (x + 1864976374) / 1263234084)
  rw [div_pow, div_eq_iff (by norm_num)]
  linear_combination h0

theorem g_irr : Irreducible g := by
  have hdeg : g.natDegree = 2 := by unfold g; compute_degree!
  exact Polynomial.irreducible_of_degree_le_three_of_not_isRoot
    (by rw [hdeg]; exact Finset.mem_Icc.mpr ⟨by norm_num, by norm_num⟩)
    (fun x hx => eval_g_ne x hx)

instance : Fact (Irreducible g) := ⟨g_irr⟩

/-- `K = ℚ[X]/(g) ≅ ℚ(√2)`. -/
abbrev K := AdjoinRoot g

theorem hroot : AdjoinRoot.root g ^ 2 + 3729952748 * AdjoinRoot.root g + 286616173619549764 = 0 := by
  have h : AdjoinRoot.mk g (X ^ 2 + C (3729952748 : ℚ) * X + C (286616173619549764 : ℚ)) = 0 :=
    AdjoinRoot.mk_self
  simp only [map_add, map_mul, map_pow, AdjoinRoot.mk_X, map_ofNat] at h
  exact h

/-- `j = (θ + a')/m'`, a square root of `2` in `K`. -/
noncomputable def jK : K := (AdjoinRoot.root g + 1864976374) / 1263234084

theorem hc0 : (1263234084 : K) ≠ 0 := by
  have : (1263234084 : K) = AdjoinRoot.of g 1263234084 := (map_ofNat _ _).symm
  rw [this]
  exact (map_ne_zero (AdjoinRoot.of g)).mpr (by norm_num)

theorem hcj : (1263234084 : K) * jK = AdjoinRoot.root g + 1864976374 := by
  unfold jK; exact mul_div_cancel₀ _ hc0

theorem hj : jK * jK = ((2 : ℤ) : K) := by
  have h1 : (1263234084 : K) * 1263234084 * (jK * jK) = 2 * (1263234084 * 1263234084) := by
    have e : (1263234084 : K) * 1263234084 * (jK * jK) =
        ((1263234084 : K) * jK) * ((1263234084 : K) * jK) := by ring
    rw [e, hcj]
    linear_combination hroot
  have h2 : (1263234084 : K) * 1263234084 ≠ 0 := mul_ne_zero hc0 hc0
  push_cast
  exact mul_left_cancel₀ h2 (h1.trans (by ring))

/-- `ℤ[√2] → K`, `√2 ↦ j`. -/
noncomputable def ιK : Z2 →+* K := Zsqrtd.lift ⟨jK, hj⟩

theorem ιK_apply (z : Z2) : ιK z = (z.re : K) + (z.im : K) * jK := Zsqrtd.lift_apply_apply _ _

/-- `ι(α) = e²(x − θ)`. -/
theorem ιK_alpha {x : ℚ} {n e : ℤ} (hxe : x * (e : ℚ) ^ 2 = n) :
    ιK (alpha2 1864976374 1263234084 n e) = (e : K) ^ 2 * (AdjoinRoot.of g x - AdjoinRoot.root g) := by
  have hn : (n : K) = AdjoinRoot.of g x * (e : K) ^ 2 := by
    have := congrArg (AdjoinRoot.of g) hxe
    rw [map_mul, map_pow, map_intCast, map_intCast] at this
    exact this.symm
  rw [ιK_apply]
  simp only [alpha2]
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
  refine ⟨-C (1 / 286616173619549764) * (X + C 3729952748), C (1 / 286616173619549764), ?_⟩
  have e : -C (1 / (286616173619549764 : ℚ)) * (X + C 3729952748) * X +
      C (1 / 286616173619549764) * g =
      C (1 / (286616173619549764 : ℚ)) * C 286616173619549764 := by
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
    have hB : (286616173619549764 : ℚ) ≠ 0 := by norm_num
    set L : ℚ[X] := C (s₀ / 286616173619549764) * g +
      Q * (1 - C (1 / 286616173619549764) * g) with hL
    refine ⟨AdjoinRoot.mk E.f L, ?_⟩
    rw [← map_mul, AdjoinRoot.mk_eq_mk, f_eq]
    apply IsCoprime.mul_dvd coprime_X_g
    · have hg0 : g.eval 0 = 286616173619549764 := by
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

open Classical in
/-- The image of `Ψ ∘ μ` lies in these three classes. -/
noncomputable def T3 : Finset (Units.modPow ℚ 2 × Units.modPow K 2) :=
  {(cls 1, clsK 1), (cls 1, clsK 809), Ψ (E.μX 0)}

open Classical in
theorem card_T3 : T3.card ≤ 3 := Finset.card_le_three

theorem Ψ_unit {a : E.A} (ha : IsUnit a) :
    Ψ (ha.unit : E.M) = (QuotientGroup.mk (Units.map ev0.toMonoidHom ha.unit),
      QuotientGroup.mk (Units.map evK.toMonoidHom ha.unit)) := rfl

/-- **The descent**: a point with `x ≠ 0` has `x` a square and `x − θ = r·v²`, `r ∈ {1, 809}`. -/
theorem descent_main {x y : ℚ}
    (h : y ^ 2 = x * (x ^ 2 + 3729952748 * x + 286616173619549764)) (hx : x ≠ 0) :
    ∃ r : ℤ, (r = 1 ∨ r = 809) ∧ ∃ w : ℚ, w ≠ 0 ∧ x = 1 * w ^ 2 ∧
      ∃ v : K, AdjoinRoot.of g x - AdjoinRoot.root g = (r : K) * v ^ 2 := by
  obtain ⟨n, e, u, d, N, hd, he, hu, hxe, hn, hne, hG⟩ := stage1 h hx
  obtain ⟨rfl, r, hr, β, hαβ⟩ := stage2 hd he hu hne hn hG
  have heQ : (e : ℚ) ≠ 0 := by exact_mod_cast he
  have heK : (e : K) ≠ 0 := by
    have : (e : K) = AdjoinRoot.of g (e : ℚ) := (map_intCast _ _).symm
    rw [this]
    exact (map_ne_zero (AdjoinRoot.of g)).mpr heQ
  refine ⟨r, hr, (u : ℚ) / e, div_ne_zero (by exact_mod_cast hu) heQ, ?_, ιK β / e, ?_⟩
  · have hxe' : x * (e : ℚ) ^ 2 = 1 * (u : ℚ) ^ 2 := by rw [hxe, hn]; push_cast; ring
    field_simp
    linear_combination hxe'
  · have h1 := ιK_alpha hxe
    rw [hαβ, map_mul, map_pow, map_intCast] at h1
    field_simp
    linear_combination -h1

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
        exact mul_ne_zero hx0 (eval_g_ne x)
      have hxy : y ^ 2 = x * (x ^ 2 + 3729952748 * x + 286616173619549764) := Wc_eq.mp h.1
      obtain ⟨r, hr, w, hw, hxw, v, hxv⟩ := descent_main hxy hx0
      have hxv0 : AdjoinRoot.of g x - AdjoinRoot.root g ≠ 0 := by
        have : evK (AdjoinRoot.mk E.f (C x - X)) = AdjoinRoot.of g x - AdjoinRoot.root g := by
          rw [evK_mk, map_sub, AdjoinRoot.mk_C, AdjoinRoot.mk_X]
        rw [← this]
        exact ((isUnit_mk_sub_X_of_eval_f_ne_zero hfx).map evK).ne_zero
      have hδ : (r : K) ≠ 0 := by
        intro h0
        apply hxv0; rw [hxv, h0]; ring
      have hv : v ≠ 0 := by
        rintro rfl
        apply hxv0; rw [hxv]; ring
      rw [μX_of_eval_f_ne_zero hfx, Ψ_mk hfx hw hxw hδ hv hxv]
      rcases hr with rfl | rfl
      · simp [T3]
      · simp [T3]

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
      · exact absurd h (eval_g_ne x)
    · rintro rfl; simp
  rw [Nat.card_congr this, Nat.card_eq_fintype_card, Fintype.card_coe]
  simp

/-- **`E(ℚ)[2]` has `2` elements.** -/
theorem card_two_torsion : Nat.card (nsmulAddMonoidHom (α := E.Point) 2).ker = 2 := by
  rw [card_ker_nsmul_two, card_roots]

instance : IsAddFG E.Point := fg_point_of_numberField

/-- **`rank E(ℚ) = 0`** for 809's curve `E : y² = x(x² + 3729952748x + 286616173619549764)`:
`2 ^ rank · 2 = #(im μ) ≤ 3`. -/
theorem finrank_E809 :
    Module.finrank ℤ (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point = 0 := by
  show Module.finrank ℤ E.Point = 0
  have h := card_range_μ (W := E)
  rw [card_two_torsion] at h
  have h3 := card_range_μ_le
  rw [h] at h3
  by_contra hr
  have := Nat.le_self_pow hr 2
  omega

/-- **`E(ℚ)` is finite.** -/
theorem finite_E809 :
    Finite (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point := by
  show Finite E.Point
  have ht : Module.IsTorsion ℤ E.Point := Module.finrank_eq_zero_iff_isTorsion.mp finrank_E809
  apply AddCommGroup.finite_of_fg_isAddTorsion
  intro P
  obtain ⟨a, ha⟩ := @ht P
  exact isOfFinAddOrder_iff_zsmul_eq_zero.mpr
    ⟨a, nonZeroDivisors.coe_ne_zero a, by rwa [Submonoid.smul_def] at ha⟩

end LeanRank.Descent809

#print axioms LeanRank.Descent809.no_sq_two
#print axioms LeanRank.Descent809.check1_ok
#print axioms LeanRank.Descent809.stage1
#print axioms LeanRank.Descent809.check2_ok
#print axioms LeanRank.Descent809.side_ok
#print axioms LeanRank.Descent809.stage2
#print axioms LeanRank.Descent809.g_irr
#print axioms LeanRank.Descent809.hj
#print axioms LeanRank.Descent809.Ψ_injective
#print axioms LeanRank.Descent809.descent_main
#print axioms LeanRank.Descent809.mem_T3
#print axioms LeanRank.Descent809.card_two_torsion
#print axioms LeanRank.Descent809.finrank_E809
#print axioms LeanRank.Descent809.finite_E809
