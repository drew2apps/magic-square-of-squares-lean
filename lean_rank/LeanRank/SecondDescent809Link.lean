import LeanRank.SecondDescent809

/-!
# `809 : 409`: X9's quartics of both cases, the mirror, and the map to `C809`

Written by an AI model (k9, run 17), not read by a person. Identities, not used by the chain (not in the import
closure of `NoMSS809Closed.lean`, on which the census counts `(809,409)`, `(609,200)` as closed since the third
decision of run 17, `docs/DECISIONS.md` §3).

The chain of `SecondDescent809.lean` works with the point of a solution on `C809` directly. This file records,
as identities checked by Lean, that this is X9's route (`LEANABLE_ROUTES.md` §3, row (809,409); round 14's
`sheet_809_409.md`):

* `Q0 s = (809 − 409s)(409 + 809s)(409 − 809s)(1 − s) = L1·L3·L4·L5` (case `t = 0`) and
  `Qinf s = (809 − 409s)(809 + 409s)(409 + 809s)(1 + s) = L1·L2·L3·L6` (case `t = ∞`); `Q0_coeffs`, `Qinf_coeffs`:
  their coefficients are those of the data sheet (quartics `1345`, `1236`).
* `homog_809`: at `s = −iu/v` (`s·v = −iu`), `v⁴·Q0(s) = (409²v² + 809²u²)·((809v² − 409u²) + 1218·uv·i)`, the
  Gaussian integer of `SecondDescent809.core_809`; `class_809`: the hypotheses `h1`, `h2` of `core_809` say
  `(a + ib)² = 809·v⁴·Q0(s)`, i.e. the class `809` of `Q0` in case `t = 0` (NR-1 (1)).
* `link_C809`: a point `(s, W)` of X9's quartic model `W² = −809·Q0(s)` with `s ≠ 1` gives the point
  `x = (3188631432 − 1612052232s)/(1 − s)`, `y = 157657920·W/(1 − s)²` of `C809 : y² = x(x − 4800683664)(x − 2659221832)`
  (any field). With `s = −iu/v` this is the point `X = (3188631432v + 1612052232iu)/(v + iu)` of `core_809`.
* `mirror_809`, `case_inf_to_0`: `s⁴·Q0(−1/s) = −Qinf(s)`, so a point of the case-`∞` model `W² = 809·Qinf(s)`
  (`d = 809`) gives the point `(−1/s, W/s²)` of the case-`0` model (NR-1 (4); in `u, v` this is the swap
  `(u, v) ↦ (v, u)` used by `NoMSS809.fullSquares_809_409`).
* `Q0_zero`: `Q0(0) = 809·409²`; with `Qinf_coeffs`, `lc(Qinf) = −135330329 = −809·409²` (the classes `±809` of
  the two cases).

* `hrank_of_min`, `hrank_of_finite`: the hypothesis `hrank` of the chain (rank `0` of `E′` on the model
  `Wc 3729952748 286616173619549764`, the form agreed with K8) follows from rank `0` of the minimal model
  `[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]` (`x_min = x + 1243317583`), or from finiteness.

Every identity was first checked with sympy (scripts of build agent K9, not in the repository).
-/

open LeanRank.SecondDescent195 (K ι ι_mul_ι)

namespace LeanRank.SecondDescent809Link

variable {F : Type*} [Field F]

/-- `L1·L3·L4·L5` at `809 : 409` (case `t = 0`). -/
def Q0 (s : F) : F := (809 - 409 * s) * (409 + 809 * s) * (409 - 809 * s) * (1 - s)

/-- `L1·L2·L3·L6` at `809 : 409` (case `t = ∞`), the mirror quartic. -/
def Qinf (s : F) : F := (809 - 409 * s) * (809 + 409 * s) * (409 + 809 * s) * (1 + s)

theorem Q0_coeffs (s : F) : Q0 s = 135330329 - 203748258 * s - 461057200 * s ^ 2 + 797157858 * s ^ 3
    - 267682729 * s ^ 4 := by
  unfold Q0; ring

theorem Qinf_coeffs (s : F) : Qinf s = 267682729 + 797157858 * s + 461057200 * s ^ 2 - 203748258 * s ^ 3
    - 135330329 * s ^ 4 := by
  unfold Qinf; ring

theorem Q0_zero : Q0 (0 : F) = 809 * 409 ^ 2 := by unfold Q0; norm_num

/-- **The class of case `t = 0` in coordinates**: at `s·v = −iu`,
`v⁴·Q0(s) = (409²v² + 809²u²)·((809v² − 409u²) + 1218·uv·i)`. -/
theorem homog_809 {u v s : K} (hs : s * v = -(ι * u)) :
    v ^ 4 * Q0 s = (167281 * v ^ 2 + 654481 * u ^ 2) * ((809 * v ^ 2 - 409 * u ^ 2) + ι * (1218 * u * v)) := by
  unfold Q0
  linear_combination (267682729 * ι ^ 3 * u ^ 3 + 797157858 * ι ^ 2 * u ^ 2 * v + 461057200 * ι * u * v ^ 2
      - 267682729 * s ^ 3 * v ^ 3 + s ^ 2 * (267682729 * ι * u * v ^ 2 + 797157858 * v ^ 3)
      + s * (-267682729 * ι ^ 2 * u ^ 2 * v - 797157858 * ι * u * v ^ 2 - 461057200 * v ^ 3)
      - 203748258 * v ^ 3) * hs
    + (-267682729 * ι ^ 2 * u ^ 4 - 797157858 * ι * u ^ 3 * v + 267682729 * u ^ 4
      - 461057200 * u ^ 2 * v ^ 2) * ι_mul_ι

/-- **The hypotheses of `core_809` are the class `809` of `Q0`**: they give `(a + ib)² = 809·v⁴·Q0(s)` at
`s·v = −iu`. -/
theorem class_809 {u v a b : ℤ} {s : K} (hs : s * (v : K) = -(ι * (u : K)))
    (h1 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (809 * v ^ 2 - 409 * u ^ 2)) = a ^ 2 - b ^ 2)
    (h2 : 809 * ((167281 * v ^ 2 + 654481 * u ^ 2) * (1218 * u * v)) = 2 * a * b) :
    ((a : K) + ι * (b : K)) ^ 2 = 809 * ((v : K) ^ 4 * Q0 s) := by
  have h1K : (809 : K) * ((167281 * (v : K) ^ 2 + 654481 * (u : K) ^ 2) * (809 * (v : K) ^ 2 - 409 * (u : K) ^ 2))
      = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (809 : K) * ((167281 * (v : K) ^ 2 + 654481 * (u : K) ^ 2) * (1218 * (u : K) * (v : K)))
      = 2 * (a : K) * (b : K) := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h2
  rw [homog_809 hs, SecondDescent809.hab_of h1K h2K]
  ring

/-- **X9's quartic of case `t = 0` → `C809`**: a point `(s, W)` of `W² = −809·Q0(s)` with `s ≠ 1` gives the point
`x = (3188631432 − 1612052232s)/(1 − s)`, `y = 157657920·W/(1 − s)²` of `y² = x(x − 4800683664)(x − 2659221832)`. -/
theorem link_C809 {s W x y : F} (hs1 : 1 - s ≠ 0) (hx : x * (1 - s) = 3188631432 - 1612052232 * s)
    (hy : y * (1 - s) ^ 2 = 157657920 * W) (h : W ^ 2 = -809 * Q0 s) :
    y ^ 2 = x * (x - 4800683664) * (x - 2659221832) := by
  unfold Q0 at h
  have key : (1 - s) ^ 4 * (y ^ 2 - x * (x - 4800683664) * (x - 2659221832)) = 0 := by
    linear_combination (y * (1 - s) ^ 2 + 157657920 * W) * hy
      - ((1 - s) * ((x * (1 - s)) ^ 2 + (x * (1 - s)) * (3188631432 - 1612052232 * s)
          + (3188631432 - 1612052232 * s) ^ 2
          - 7459905496 * (1 - s) * (x * (1 - s) + (3188631432 - 1612052232 * s))
          + 12766082807834552448 * (1 - s) ^ 2)) * hx
      + 157657920 ^ 2 * h
  rcases mul_eq_zero.mp key with h0 | h0
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h0) hs1
  · exact sub_eq_zero.mp h0

/-- **The mirror** (NR-1 (4)): `s⁴·Q0(r) = −Qinf(s)` at `r·s = −1` (that is, `r = −1/s`). -/
theorem mirror_809 {s r : F} (hr : r * s = -1) : s ^ 4 * Q0 r = -Qinf s := by
  unfold Q0 Qinf
  linear_combination (-267682729 * r ^ 3 * s ^ 3 + r ^ 2 * (797157858 * s ^ 3 + 267682729 * s ^ 2)
      + r * (-461057200 * s ^ 3 - 797157858 * s ^ 2 - 267682729 * s) - 203748258 * s ^ 3
      + 461057200 * s ^ 2 + 797157858 * s + 267682729) * hr

/-- **Case `t = ∞` → case `t = 0`**: a point `(s, W)` of `W² = 809·Qinf(s)`, `s ≠ 0`, gives the point
`(r, Z) = (−1/s, W/s²)` of `Z² = −809·Q0(r)`. -/
theorem case_inf_to_0 {s r W Z : F} (hs : s ≠ 0) (hr : r * s = -1) (hZ : Z * s ^ 2 = W)
    (h : W ^ 2 = 809 * Qinf s) : Z ^ 2 = -809 * Q0 r := by
  have hm := mirror_809 hr
  have key : s ^ 4 * (Z ^ 2 + 809 * Q0 r) = 0 := by
    linear_combination (Z * s ^ 2 + W) * hZ + h + 809 * hm
  rcases mul_eq_zero.mp key with h0 | h0
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp h0) hs
  · linear_combination h0

/-! ### Other forms of `hrank`: the minimal model, finiteness -/

open WeierstrassCurve WeierstrassCurve.Affine in
/-- The minimal model `[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]` of `E′` is elliptic. -/
theorem Wmin_isElliptic :
    (LeanRank.RankZeroMaps.Wg (-1) (-4350899660484700737) 3487581724270396365227526273).IsElliptic := by
  rw [isElliptic_iff, isUnit_iff_ne_zero]
  simp only [LeanRank.RankZeroMaps.Wg, WeierstrassCurve.Δ, WeierstrassCurve.b₂, WeierstrassCurve.b₄,
    WeierstrassCurve.b₆, WeierstrassCurve.b₈]
  norm_num

open WeierstrassCurve WeierstrassCurve.Affine in
/-- `(x, y) ↦ (x + 1243317583, y)` from `E′ : y² = x(x² + 3729952748x + 286616173619549764)` to its minimal model
(PARI's `ellminimalmodel`: `[u, r, s, t] = [1, −1243317583, 0, 0]`). -/
noncomputable def toMin :
    (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point →
      (LeanRank.RankZeroMaps.Wg (-1) (-4350899660484700737) 3487581724270396365227526273).Point
  | .zero => 0
  | .some x y h => .some (x + 1243317583) y (by
      have := Wmin_isElliptic
      refine (LeanRank.RankZeroMaps.Wg (-1) (-4350899660484700737)
        3487581724270396365227526273).equation_iff_nonsingular.mp (LeanRank.RankZeroMaps.Wg_eq.mpr ?_)
      have h1 := MagicSquareOfSquares.E1Rank.Wc_eq.mp h.1
      linear_combination h1)

theorem toMin_injective : Function.Injective toMin := by
  rintro (_ | ⟨x, y, h⟩) (_ | ⟨x', y', h'⟩) hxy
  · rfl
  · simp only [toMin] at hxy
    exact absurd hxy.symm (WeierstrassCurve.Affine.Point.some_ne_zero _)
  · simp only [toMin] at hxy
    exact absurd hxy (WeierstrassCurve.Affine.Point.some_ne_zero _)
  · simp only [toMin, WeierstrassCurve.Affine.Point.some.injEq] at hxy
    exact MagicSquareOfSquares.E1Rank.some_eq (by linarith [hxy.1]) hxy.2

/-- **`hrank` from rank `0` of the minimal model** `[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]`. -/
theorem hrank_of_min
    (h : Module.finrank ℤ
      (LeanRank.RankZeroMaps.Wg (-1) (-4350899660484700737) 3487581724270396365227526273).Point = 0) :
    Module.finrank ℤ (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point = 0 := by
  have := Wmin_isElliptic
  have hfin := SecondDescent809.finite_of_finrank_zero h
  have := hfin
  exact LeanRank.RankZeroMaps.finrank_eq_zero_of_finite (Finite.of_injective _ toMin_injective)

/-- **`hrank` from finiteness** of `E′(ℚ)`. -/
theorem hrank_of_finite
    (h : Finite (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point) :
    Module.finrank ℤ (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549764).Point = 0 :=
  LeanRank.RankZeroMaps.finrank_eq_zero_of_finite h


end LeanRank.SecondDescent809Link

#print axioms LeanRank.SecondDescent809Link.Q0_coeffs
#print axioms LeanRank.SecondDescent809Link.Qinf_coeffs
#print axioms LeanRank.SecondDescent809Link.Q0_zero
#print axioms LeanRank.SecondDescent809Link.homog_809
#print axioms LeanRank.SecondDescent809Link.class_809
#print axioms LeanRank.SecondDescent809Link.link_C809
#print axioms LeanRank.SecondDescent809Link.mirror_809
#print axioms LeanRank.SecondDescent809Link.case_inf_to_0
#print axioms LeanRank.SecondDescent809Link.Wmin_isElliptic
#print axioms LeanRank.SecondDescent809Link.toMin_injective
#print axioms LeanRank.SecondDescent809Link.hrank_of_min
#print axioms LeanRank.SecondDescent809Link.hrank_of_finite
