import LeanRank.SecondDescent861

/-!
# `E0` is the Weierstrass model of the twist `−713842·q₊L2L3`, and `core_861`'s point is the solution's

Written by an AI model (k10, run 17), not read by a person. Identities, not used by the chain (not in the import
closure of `NoMSS861Final.lean`, on which the census counts `(861,620)` as closed since the third decision of
run 17, `docs/DECISIONS.md` §3).

`SecondDescent861.core_861` writes down the point `P = (X, Y)` of a solution directly on
`E0 = E1Rank.Wc A B : y² = x(x² + Ax + B)`. This file proves, as identities checked by the kernel, that this is the
chain's step 5 (`SECOND_DESCENT_CHAIN.md`): `E0` is the Weierstrass model of the quartic twist
`C⁽⁻¹⁾ : Y² = −713842·Q(s)`, `Q = q₊·L2·L3` at `861 : 620`, at its rational point `s = r = −861/620` (the root of
`L2 = 861 + 620s`), and `P` is the image of the point `(s₀, Y₀) = (−iu/v, i(a + ib)/v²)` of `C⁽⁻¹⁾` given by the
class of `L4`'s `class_861_620` (`713842·v⁴·Q(−iu/v) = (a + ib)²`). The rank-0 hypothesis is about `E0`; this file is
not used by the chain's proof (whose hypothesis `hrank` is stated on `E0` itself), it only identifies `E0` with the
curve the chain names.

* `quartic_value`: with `s·v = −iu`, `v⁴·Q(s) = Re + i·Im` (the two integer coordinates of `V23 861 620 u v`);
* `twist_point`: then `(Y₀·v²)² = −713842·v⁴·Q(s)`, i.e. `(s, Y₀)` lies on `C⁽⁻¹⁾`;
* `model_861` (any field of characteristic 0): with `w·(620s + 861) = 620` (`w = 1/(s − r)`), the point
  `(X, Y') = (a₃w − e, a₃·Y·w²)`, `a₃ = 209982612356735849013721/192200`, `e = 506540744980400609661/310`, of a point
  `(s, Y)` of `C⁽⁻¹⁾` satisfies `Y'² = X(X² + AX + B)`;
* `point_of_solution`: for a solution, `w = 620v/(861v − 620iu)` and this image is exactly the point of `core_861`:
  `X·(861v − 620iu) = αv + βiu`, `Y'·(861v − 620iu)² = c·i·(a + ib)`, on `E0` over `ℚ(i)`.

Every `linear_combination` was first checked as a polynomial identity with sympy (scripts of build agent K10, not in
the repository). No `sorry`, no `native_decide`.
-/

open WeierstrassCurve WeierstrassCurve.Affine
open LeanRank.SecondDescent195 (K ι ι_mul_ι)

namespace LeanRank.SecondDescent861Link

/-- The quartic `q₊·L2·L3` at `861 : 620` (`S = 861² + 620² = 1125721`, `D = 861² − 620² = 356921`). -/
def Q861 {F : Type*} [Field F] (s : F) : F :=
  (1125721 * s ^ 2 - 2 * 356921 * s + 1125721) * (861 + 620 * s) * (620 + 861 * s)

/-- **The value of the quartic at `s = −iu/v`**: `v⁴·Q(s)` has the integer coordinates of `V23 861 620 u v`. -/
theorem quartic_value {s u v : K} (hs : s * v = -ι * u) :
    v ^ 4 * Q861 s = (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4)
      + ι * (886184633401 * (u ^ 3 * v - u * v ^ 3)) := by
  unfold Q861
  linear_combination (-600932384220 * ι ^ 3 * u ^ 3 + 600932384220 * ι ^ 2 * s * u ^ 2 * v + 886184633401 * ι ^ 2 * u ^ 2 * v - 600932384220 * ι * s ^ 2 * u * v ^ 2 - 886184633401 * ι * s * u * v ^ 2 - 398277838358 * ι * u * v ^ 2 + 600932384220 * s ^ 3 * v ^ 3 + 886184633401 * s ^ 2 * v ^ 3 + 398277838358 * s * v ^ 3 + 886184633401 * v ^ 3) * hs + (600932384220 * ι ^ 2 * u ^ 4 - 886184633401 * ι * u ^ 3 * v - 600932384220 * u ^ 4 + 398277838358 * u ^ 2 * v ^ 2) * ι_mul_ι

/-- **The point of a solution on the twist `C⁽⁻¹⁾ : Y² = −713842·Q(s)`.** -/
theorem twist_point {s u v a b Yq : K} (hs : s * v = -ι * u) (hYq : Yq * v ^ 2 = ι * (a + ι * b))
    (hab : (a + ι * b) ^ 2 = 713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4)
      + ι * (713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)))) :
    (Yq * v ^ 2) ^ 2 = -713842 * (v ^ 4 * Q861 s) := by
  have hQ := quartic_value hs
  linear_combination (Yq * v ^ 2 + ι * (a + ι * b)) * hYq + ι ^ 2 * hab + 713842 * hQ
    + 713842 * ((600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4)
      + ι * (886184633401 * (u ^ 3 * v - u * v ^ 3))) * ι_mul_ι

/-- **`E0` is the Weierstrass model of `C⁽⁻¹⁾`** at its rational point `s = −861/620`: with `w·(620s + 861) = 620`,
`(a₃w − e, a₃·Y·w²)` lies on `y² = x(x² + Ax + B)`. -/
theorem model_861 {F : Type*} [Field F] [CharZero F] {s w Y : F} (hw : w * (620 * s + 861) = 620)
    (hY : Y ^ 2 = -713842 * Q861 s) :
    ((209982612356735849013721 / 192200) * Y * w ^ 2) ^ 2 =
      ((209982612356735849013721 / 192200) * w - (506540744980400609661 / 310)) * (((209982612356735849013721 / 192200) * w - (506540744980400609661 / 310)) ^ 2 + 2289517201409088004 * ((209982612356735849013721 / 192200) * w - (506540744980400609661 / 310)) + 1384466520307932706250913766056326404) := by
  unfold Q861 at hY
  linear_combination (209982612356735849013721 / 192200) ^ 2 * w ^ 4 * hY + (-15253611786914537551466712896507555886014423946878103155418141 * s ^ 3 * w ^ 3/18470420000 - 655700094969660301605866729082221365822967312924519388115769 * s ^ 2 * w ^ 3/9235210000 - 15253611786914537551466712896507555886014423946878103155418141 * s ^ 2 * w ^ 2/18470420000 - 8288428389308722917350969672209091841994745908337162087493701 * s * w ^ 3/18470420000 + 12320291630771038057821565059831051124237939550235642775551465841 * s * w ^ 2/11451660400000 - 15253611786914537551466712896507555886014423946878103155418141 * s * w/18470420000 - 17716157708379253834456112539497742027891317011472825964481 * w ^ 3/29791000 - 13793842966944136857214080258511709922031646279917693536182390753501 * w ^ 2/7100029448000000 + 12726825689652227444817202431862028371048179284248844796183242621 * w/5725830200000 - 15253611786914537551466712896507555886014423946878103155418141/18470420000) * hw

/-- **The point of `core_861` is the image of the solution's point of `C⁽⁻¹⁾`**: for integers `u, v, a, b` with
`v ≠ 0` and `713842·v⁴·Q(−iu/v) = (a + ib)²`, the point `(s₀, Y₀) = (−iu/v, i(a + ib)/v²)` lies on `C⁽⁻¹⁾`, and its
image `(X, Y')` under the model map (`w = 620v/(861v − 620iu)`) is the point of `core_861` and lies on `E0` over
`ℚ(i)`. -/
theorem point_of_solution {u v a b : ℤ} (hv : v ≠ 0)
    (h1 : 713842 * (600932384220 * v ^ 4 - 398277838358 * u ^ 2 * v ^ 2 + 600932384220 * u ^ 4) = a ^ 2 - b ^ 2)
    (h2 : 713842 * (886184633401 * (u ^ 3 * v - u * v ^ 3)) = 2 * a * b) :
    ∃ s Yq w X Y' : K, s * v = -ι * u ∧ Yq ^ 2 = -713842 * Q861 s ∧ w * (620 * s + 861) = 620 ∧
      X = (209982612356735849013721 / 192200) * w - (506540744980400609661 / 310) ∧ Y' = (209982612356735849013721 / 192200) * Yq * w ^ 2 ∧
      X * (861 * (v : K) - 620 * ι * (u : K)) = -729512803456093793240 * (v : K) + 1013081489960801219322 * ι * (u : K) ∧
      Y' * (861 * (v : K) - 620 * ι * (u : K)) ^ 2 = 419965224713471698027442 * ι * ((a : K) + ι * (b : K)) ∧
      SecondDescent861.EK.Equation X Y' := by
  have h1K : (713842 : K) * (600932384220 * (v : K) ^ 4 - 398277838358 * (u : K) ^ 2 * (v : K) ^ 2
      + 600932384220 * (u : K) ^ 4) = (a : K) ^ 2 - (b : K) ^ 2 := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h1
  have h2K : (713842 : K) * (886184633401 * ((u : K) ^ 3 * (v : K) - (u : K) * (v : K) ^ 3))
      = 2 * (a : K) * (b : K) := by
    exact_mod_cast congrArg (Int.cast : ℤ → K) h2
  have hab := SecondDescent861.hab_of h1K h2K
  have hvK : (v : K) ≠ 0 := by exact_mod_cast hv
  -- `N = 861v − 620ιu ≠ 0`
  have hvu : 741321 * v ^ 2 + 384400 * u ^ 2 ≠ 0 := by
    intro h0
    have hv2 : v ^ 2 = 0 := by nlinarith [sq_nonneg u, sq_nonneg v]
    exact hv (pow_eq_zero_iff two_ne_zero |>.mp hv2)
  have hNN : (861 * (v : K) - 620 * ι * (u : K)) * (861 * (v : K) + 620 * ι * (u : K))
      = ((741321 * v ^ 2 + 384400 * u ^ 2 : ℤ) : K) := by
    push_cast
    linear_combination (-384400 * (u : K) ^ 2) * ι_mul_ι
  have hpos : ((741321 * v ^ 2 + 384400 * u ^ 2 : ℤ) : K) ≠ 0 := by exact_mod_cast hvu
  have hN : 861 * (v : K) - 620 * ι * (u : K) ≠ 0 := fun h0 => hpos (by rw [← hNN, h0, zero_mul])
  -- the point of `C⁽⁻¹⁾`
  obtain ⟨s, hs⟩ : ∃ s : K, s * (v : K) = -ι * (u : K) := ⟨-ι * (u : K) / (v : K), div_mul_cancel₀ _ hvK⟩
  obtain ⟨Yq, hYq⟩ : ∃ Yq : K, Yq * (v : K) ^ 2 = ι * ((a : K) + ι * (b : K)) :=
    ⟨ι * ((a : K) + ι * (b : K)) / (v : K) ^ 2, div_mul_cancel₀ _ (pow_ne_zero 2 hvK)⟩
  have htw := twist_point hs hYq hab
  have hYq2 : Yq ^ 2 = -713842 * Q861 s := by
    have e : (v : K) ^ 4 * (Yq ^ 2 - -713842 * Q861 s) = 0 := by linear_combination htw
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (pow_ne_zero 4 hvK))
  -- the model map
  obtain ⟨w, hw⟩ : ∃ w : K, w * (861 * (v : K) - 620 * ι * (u : K)) = 620 * (v : K) :=
    ⟨620 * (v : K) / (861 * (v : K) - 620 * ι * (u : K)), div_mul_cancel₀ _ hN⟩
  have hw1 : w * (620 * s + 861) = 620 := by
    have e : (v : K) * (w * (620 * s + 861) - 620) = 0 := by linear_combination 620 * w * hs + hw
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left hvK)
  refine ⟨s, Yq, w, (209982612356735849013721 / 192200) * w - (506540744980400609661 / 310), (209982612356735849013721 / 192200) * Yq * w ^ 2, hs, hYq2, hw1, rfl, rfl, ?_, ?_, ?_⟩
  · linear_combination (209982612356735849013721 / 192200) * hw
  · have e : (v : K) ^ 2 * ((209982612356735849013721 / 192200) * Yq * w ^ 2 * (861 * (v : K) - 620 * ι * (u : K)) ^ 2
        - 419965224713471698027442 * ι * ((a : K) + ι * (b : K))) = 0 := by
      linear_combination (209982612356735849013721 / 192200) * w ^ 2 * (861 * (v : K) - 620 * ι * (u : K)) ^ 2 * hYq
        + (209982612356735849013721 / 192200) * ι * ((a : K) + ι * (b : K)) * (w * (861 * (v : K) - 620 * ι * (u : K)) + 620 * (v : K)) * hw
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (pow_ne_zero 2 hvK))
  · exact SecondDescent861.EK_equation (model_861 hw1 hYq2)

end LeanRank.SecondDescent861Link

#print axioms LeanRank.SecondDescent861Link.quartic_value
#print axioms LeanRank.SecondDescent861Link.twist_point
#print axioms LeanRank.SecondDescent861Link.model_861
#print axioms LeanRank.SecondDescent861Link.point_of_solution
