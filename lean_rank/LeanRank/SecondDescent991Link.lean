import LeanRank.SecondDescent991
import LeanRank.RankZero991

/-!
# The model link at `991 : 263`: X9's quartic, K1's `Einv991`, and `C991`

Written by an AI model (k6, run 17), not read by a person. Experiment: identities that document
the chain of `NoMSS991Final.lean` (counted since run 17); this file is not imported by it.

X9's case `t = 0` uses `E⁽⁻¹⁾` of `Y² = 263·Q₀(s)`, `Q₀ = L1·L2·L3·L5`, i.e. the Jacobian of `Y² = −263·Q₀(s)`
with origin the root `s = 1`. K1 wrote it as `RankZero991.Einv991` (the model of `G1.quartic_root_weierstrass`:
`x = 301080203424/(s − 1)`, `y = 301080203424·Y/(s − 1)²`) and proved its rank 0 through
`C991 : y² = x(x − 42978642333)(x + 43697445792)`, `X = (x + 63145210128)/4`, `Y = y/8`. `SecondDescent991` puts the
point of a solution on `C991` directly. Here the three are tied together:

* `Einv991_to_C991`: `(x, y) ∈ Einv991(ℚ)` gives `((x + 63145210128)/4, y/8) ∈ C991(ℚ)` (K1's shift and scale, as one
  equation);
* `link_quartic_C991`: over `K = ℚ(i)`, a point `(s, Y)` of `Y² = −263·Q₀(s)`, `s ≠ 1`, gives the point
  `X = (301080203424/(s − 1) + 63145210128)/4`, `Yc = 301080203424·Y/(8(s − 1)²)` of `C991(K)`;
* `link_X`: at `s = −iu/v` this `X` is the abscissa used in `SecondDescent991.core_991`
  (`X·(v + iu) = −59483748324·v + 15786302532·iu`).
* `quartic0_hom`, `quartic0_coords`, `quartic_inf_hom`, `quartic_inf_coords`: the homogenised quartics of the two
  cases (`L1L2L3L5`, the mirror `L1L3L4L6`) as products of the forms and in coordinates; `quartic_swap`: the second at
  `(u, v)` is the first at `(v, u)`; `Q0_expand`, `Qinf_expand`: `Q₀(0) = lc(Q∞) = 263·991²`.

Each `linear_combination` checked first with sympy (a script of build agent K6, not in the repository).
-/

open LeanRank.SecondDescent195 (K ι ι_mul_ι)

namespace LeanRank.SecondDescent991

/-- K1's `Einv991` goes to `C991` by `x ↦ (x + 63145210128)/4`, `y ↦ y/8`. -/
theorem Einv991_to_C991 {x y : ℚ}
    (h : y ^ 2 = x ^ 3 + 192310844220 * x ^ 2 + (-17723845646958255412608) * x
      + (-1634200358889429082393692275377152)) :
    (y / 8) ^ 2 = ((x + 63145210128) / 4) * ((x + 63145210128) / 4 - 42978642333)
      * ((x + 63145210128) / 4 + 43697445792) := by
  linear_combination h / 64

/-- **Step 5 in X9's coordinates**: a point `(s, Y)` of `Y² = −263·Q₀(s)` with `s ≠ 1` gives a point of `C991(K)`. -/
theorem link_quartic_C991 {s Y X Yc : K} (hs : s ≠ 1)
    (hY : Y ^ 2 = -263 * ((991 - 263 * s) * (991 + 263 * s) * (263 + 991 * s) * (1 - s)))
    (hX : X * (s - 1) * 4 = 301080203424 + 63145210128 * (s - 1))
    (hYc : Yc * (s - 1) ^ 2 * 8 = 301080203424 * Y) :
    Yc ^ 2 = X * (X - 42978642333) * (X + 43697445792) := by
  have key : 64 * (s - 1) ^ 4 * (Yc ^ 2 - X * (X - 42978642333) * (X + 43697445792)) = 0 := by
    linear_combination (Yc * (s - 1) ^ 2 * 8 + 301080203424 * Y) * hYc
      - ((s - 1) * ((4 * (s - 1) * X) ^ 2 + (4 * (s - 1) * X) * (301080203424 + 63145210128 * (s - 1))
          + (301080203424 + 63145210128 * (s - 1)) ^ 2)
        + 2875213836 * (s - 1) ^ 2 * (4 * (s - 1) * X + (301080203424 + 63145210128 * (s - 1)))
        - 30048910296960382603776 * (s - 1) ^ 3) * hX
      + 90649288893837221323776 * hY
  have hs1 : s - 1 ≠ 0 := sub_ne_zero.mpr hs
  rcases mul_eq_zero.mp key with h | h
  · exact absurd (pow_eq_zero_iff (by norm_num) |>.mp ((mul_eq_zero.mp h).resolve_left (by norm_num))) hs1
  · exact sub_eq_zero.mp h

/-- **The abscissa of `core_991` is X9's**: at `s·v = −iu`, `v ≠ 0`, the equation of `X` in `core_991` is the
equation `X·(s − 1)·4 = 301080203424 + 63145210128·(s − 1)` of `link_quartic_C991`. -/
theorem link_X {u v s X : K} (hv : v ≠ 0) (hsv : s * v = -(ι * u))
    (hz : X * (v + ι * u) = -59483748324 * v + 15786302532 * ι * u) :
    X * (s - 1) * 4 = 301080203424 + 63145210128 * (s - 1) := by
  apply mul_right_cancel₀ hv
  linear_combination (-4) * hz + (4 * X - 63145210128) * hsv

/-! ### The quartics of the two cases, homogenised (NR-1 (1), (4)) -/

/-- **Case `t = 0`**: `v⁴·Q₀(s)`, `Q₀ = L1·L2·L3·L5`, at `s·v = −iu` is `α0·conj(α0)·conj(α8)·(v + iu)`. -/
theorem quartic0_hom {s u v : K} (hsv : s * v = -(ι * u)) :
    v ^ 4 * ((991 - 263 * s) * (991 + 263 * s) * (263 + 991 * s) * (1 - s)) =
      (991 * v + 263 * ι * u) * (991 * v - 263 * ι * u) * (263 * v - 991 * ι * u) * (v + ι * u) := by
  linear_combination (-68546479 * ι ^ 3 * u ^ 3 + 68546479 * ι ^ 2 * s * u ^ 2 * v - 50355032 * ι ^ 2 * u ^ 2 * v - 68546479 * ι * s ^ 2 * u * v ^ 2 + 50355032 * ι * s * u * v ^ 2 + 991433718 * ι * u * v ^ 2 + 68546479 * s ^ 3 * v ^ 3 - 50355032 * s ^ 2 * v ^ 3 - 991433718 * s * v ^ 3 + 714954968 * v ^ 3) * hsv

/-- … in coordinates: `N(α0)·((263v² + 991u²) − 728uv·i)`, the form of `core_991`'s hypotheses. -/
theorem quartic0_coords (u v : K) :
    (991 * v + 263 * ι * u) * (991 * v - 263 * ι * u) * (263 * v - 991 * ι * u) * (v + ι * u) =
      (982081 * v ^ 2 + 69169 * u ^ 2) * (263 * v ^ 2 + 991 * u ^ 2)
        + ι * ((982081 * v ^ 2 + 69169 * u ^ 2) * (-728 * u * v)) := by
  linear_combination (68546479 * ι ^ 2 * u ^ 4 + 50355032 * ι * u ^ 3 * v - 68546479 * u ^ 4 - 991433718 * u ^ 2 * v ^ 2) * ι_mul_ι

/-- **Case `t = ∞`**: `v⁴·Q∞(s)`, `Q∞ = L1·L3·L4·L6` (the mirror quartic), at `s·v = −iu` is
`α0·conj(α8)·α8·(v − iu)`. -/
theorem quartic_inf_hom {s u v : K} (hsv : s * v = -(ι * u)) :
    v ^ 4 * ((991 - 263 * s) * (263 + 991 * s) * (263 - 991 * s) * (1 + s)) =
      (991 * v + 263 * ι * u) * (263 * v - 991 * ι * u) * (263 * v + 991 * ι * u) * (v - ι * u) := by
  linear_combination (-258287303 * ι ^ 3 * u ^ 3 + 258287303 * ι ^ 2 * s * u ^ 2 * v - 714954968 * ι ^ 2 * u ^ 2 * v - 258287303 * ι * s ^ 2 * u * v ^ 2 + 714954968 * ι * s * u * v ^ 2 + 991433718 * ι * u * v ^ 2 + 258287303 * s ^ 3 * v ^ 3 - 714954968 * s ^ 2 * v ^ 3 - 991433718 * s * v ^ 3 + 50355032 * v ^ 3) * hsv

/-- … in coordinates: `N(α8)·((991v² + 263u²) − 728uv·i)`. -/
theorem quartic_inf_coords (u v : K) :
    (991 * v + 263 * ι * u) * (263 * v - 991 * ι * u) * (263 * v + 991 * ι * u) * (v - ι * u) =
      (69169 * v ^ 2 + 982081 * u ^ 2) * (991 * v ^ 2 + 263 * u ^ 2)
        + ι * ((69169 * v ^ 2 + 982081 * u ^ 2) * (-728 * u * v)) := by
  linear_combination (258287303 * ι ^ 2 * u ^ 4 + 714954968 * ι * u ^ 3 * v - 258287303 * u ^ 4 - 991433718 * u ^ 2 * v ^ 2) * ι_mul_ι

/-- **The mirror** (NR-1 (4)): the homogenised quartic of case `t = ∞` at `(u, v)` is that of case `t = 0` at
`(v, u)`; this is why `NoMSS991.fullSquares_991_263` may treat case `t = ∞` by the swap `(u, V) ↦ (V, u)`. -/
theorem quartic_swap (u v : K) :
    (991 * v + 263 * ι * u) * (263 * v - 991 * ι * u) * (263 * v + 991 * ι * u) * (v - ι * u) =
      (991 * u + 263 * ι * v) * (991 * u - 263 * ι * v) * (263 * u - 991 * ι * v) * (u + ι * v) := by
  linear_combination (ι ^ 2 * (258287303 * u ^ 4 - 68546479 * v ^ 4) + ι * (714954968 * u ^ 3 * v - 50355032 * u * v ^ 3) - 258287303 * u ^ 4 + 68546479 * v ^ 4) * ι_mul_ι

/-- The classes of the two cases: `Q₀(0) = lc(Q∞) = 263·991²` (so `d = 263` in both, X9's `d0 = d∞`). -/
theorem Q0_expand (s : K) : (991 - 263 * s) * (991 + 263 * s) * (263 + 991 * s) * (1 - s) =
    68546479 * s ^ 4 - 50355032 * s ^ 3 - 991433718 * s ^ 2 + 714954968 * s + 263 * 991 ^ 2 := by
  ring

theorem Qinf_expand (s : K) : (991 - 263 * s) * (263 + 991 * s) * (263 - 991 * s) * (1 + s) =
    263 * 991 ^ 2 * s ^ 4 - 714954968 * s ^ 3 - 991433718 * s ^ 2 + 50355032 * s + 68546479 := by
  ring

end LeanRank.SecondDescent991

#print axioms LeanRank.SecondDescent991.Einv991_to_C991
#print axioms LeanRank.SecondDescent991.link_quartic_C991
#print axioms LeanRank.SecondDescent991.link_X
#print axioms LeanRank.SecondDescent991.quartic0_hom
#print axioms LeanRank.SecondDescent991.quartic0_coords
#print axioms LeanRank.SecondDescent991.quartic_inf_hom
#print axioms LeanRank.SecondDescent991.quartic_inf_coords
#print axioms LeanRank.SecondDescent991.quartic_swap
#print axioms LeanRank.SecondDescent991.Q0_expand
#print axioms LeanRank.SecondDescent991.Qinf_expand
