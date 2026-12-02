import LeanRank.M3Identities
import Mathlib.RingTheory.Polynomial.UniqueFactorization
import Mathlib.RingTheory.MvPolynomial.IrreducibleQuadratic
import Mathlib.RingTheory.UniqueFactorizationDomain.Multiplicity

/-!
# Theorem M3-12, second Lean pass (K14-J): the algebraic input of Lemma 2.2(1)

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea`.

**What this file checks.** [M3], proof of Lemma 2.2(1): "the eight polynomials `ℓ_c/E`, `c ≠ (0,0)`, are pairwise
non-associated irreducibles of `k[a,b]`, so no product of a non-empty subset of them is a square". Over any field
`K` of characteristic 0, in `K[a, b]` (Mathlib's `MvPolynomial (Fin 2) K`, `a = X 0`, `b = X 1`), with
`lpoly c = 1 + i a + j b` for `c = (i, j)`:

* `lpoly_totalDegree`, `lpoly_prime`: each of the eight is of total degree 1 and prime (irreducible in the unique
  factorisation domain `K[a, b]`);
* `lpoly_not_dvd`: for `c ≠ d`, `lpoly c` does not divide `lpoly d` (two integer points of the line `lpoly c = 0`, at
  least one of them off `lpoly d = 0`: `pts_spec`, by `decide`), so they are pairwise non-associated;
* `no_square`: for every non-empty set `T` of non-central cells and all `g`, `h ≠ 0`, `λ`,
  `h² ∏_{c∈T} lpoly c ≠ λ g²`: no product of a non-empty subset is a constant times a square in `K(a, b)` (the
  exponent of `lpoly c₀`, `c₀ ∈ T`, is odd on the left and even on the right).

**What it does not check.** The rest of Lemma 2.2: that the generic fibre of `π` is the field `k(a,b)(√(ℓ_c/E))` of
degree `2⁸` (Kummer theory), that the six quadrics define a reduced, normal complete intersection of degree 64, and
that `V` is irreducible.
-/

namespace LeanRank.M3K14

open MvPolynomial

/-- The eight non-central cells, as a finset. -/
def nonCentreF : Finset (ℤ × ℤ) := {(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)}

/-- An integer point of the affine line `1 + ia + jb = 0`, `c = (i, j)` non-central. -/
def ptP (c : ℤ × ℤ) : ℤ × ℤ := if c.2 ≠ 0 then (0, -c.2) else (-c.1, 0)

/-- A second integer point of the same line. -/
def ptQ (c : ℤ × ℤ) : ℤ × ℤ := if c.2 ≠ 0 then (1, -c.2 * (1 + c.1)) else (-c.1, 1)

/-- Integer facts: `ptP c`, `ptQ c` lie on `1 + ia + jb = 0`; every other non-central cell line misses one of them;
every non-central cell is non-zero. -/
theorem pts_spec :
    (∀ c ∈ nonCentreF, 1 + c.1 * (ptP c).1 + c.2 * (ptP c).2 = 0 ∧ 1 + c.1 * (ptQ c).1 + c.2 * (ptQ c).2 = 0) ∧
    (∀ c ∈ nonCentreF, ∀ d ∈ nonCentreF, d ≠ c →
      1 + d.1 * (ptP c).1 + d.2 * (ptP c).2 ≠ 0 ∨ 1 + d.1 * (ptQ c).1 + d.2 * (ptQ c).2 ≠ 0) ∧
    (∀ c ∈ nonCentreF, c.1 * c.1 + c.2 * c.2 ≠ 0) := by
  decide +kernel

section Square

variable {K : Type*} [Field K]

/-- The dehomogenised cell form `ℓ_c/E = 1 + ia + jb` in `K[a, b]`. -/
noncomputable def lpoly (c : ℤ × ℤ) : MvPolynomial (Fin 2) K := 1 + C (c.1 : K) * X 0 + C (c.2 : K) * X 1

theorem lpoly_eval (c : ℤ × ℤ) (x y : K) : eval ![x, y] (lpoly c) = 1 + (c.1 : K) * x + (c.2 : K) * y := by
  simp only [lpoly, map_add, map_one, map_mul, eval_C, eval_X, Matrix.cons_val_zero, Matrix.cons_val_one]

theorem lpoly_eval_int (c p : ℤ × ℤ) :
    eval ![(p.1 : K), (p.2 : K)] (lpoly c) = ((1 + c.1 * p.1 + c.2 * p.2 : ℤ) : K) := by
  rw [lpoly_eval]
  push_cast
  ring

/-- Each non-central `lpoly c` has total degree 1. -/
theorem lpoly_totalDegree [CharZero K] (c : ℤ × ℤ) (hc : c ∈ nonCentreF) : (lpoly (K := K) c).totalDegree = 1 := by
  have hle : (lpoly (K := K) c).totalDegree ≤ 1 := by
    have h1 := totalDegree_add (1 + C (c.1 : K) * X (0 : Fin 2)) (C (c.2 : K) * X (1 : Fin 2))
    have h2 := totalDegree_add (1 : MvPolynomial (Fin 2) K) (C (c.1 : K) * X (0 : Fin 2))
    have h3 := totalDegree_mul (C (c.1 : K)) (X (0 : Fin 2) : MvPolynomial (Fin 2) K)
    have h4 := totalDegree_mul (C (c.2 : K)) (X (1 : Fin 2) : MvPolynomial (Fin 2) K)
    rw [totalDegree_one] at h2
    rw [totalDegree_C, totalDegree_X] at h3 h4
    unfold lpoly
    omega
  have hne : (lpoly (K := K) c).totalDegree ≠ 0 := by
    intro h0
    have hC := totalDegree_eq_zero_iff_eq_C.mp h0
    have e1 := congrArg (eval ![(0 : K), 0]) hC
    have e2 := congrArg (eval ![-((c.1 : K)), -((c.2 : K))]) hC
    rw [eval_C, lpoly_eval] at e1 e2
    have hsq : ((c.1 * c.1 + c.2 * c.2 : ℤ) : K) ≠ 0 := Int.cast_ne_zero.2 (pts_spec.2.2 c hc)
    apply hsq
    push_cast
    linear_combination e1 - e2
  omega

/-- Each non-central `lpoly c` is prime in `K[a, b]` (irreducible of total degree 1 with constant term 1, in a
unique factorisation domain). -/
theorem lpoly_prime [CharZero K] (c : ℤ × ℤ) (hc : c ∈ nonCentreF) : Prime (lpoly (K := K) c) := by
  apply UniqueFactorizationMonoid.irreducible_iff_prime.1
  apply irreducible_of_totalDegree_eq_one (lpoly_totalDegree c hc)
  intro x hx
  have h0 := hx 0
  have hc0 : (lpoly (K := K) c).coeff 0 = 1 := by
    rw [← constantCoeff_eq]
    simp only [lpoly, map_add, map_one, map_mul, constantCoeff_C, constantCoeff_X]
    ring
  rw [hc0] at h0
  exact isUnit_of_dvd_one h0

/-- For distinct non-central cells, `lpoly c` does not divide `lpoly d`. -/
theorem lpoly_not_dvd [CharZero K] (c d : ℤ × ℤ) (hc : c ∈ nonCentreF) (hd : d ∈ nonCentreF) (hcd : d ≠ c) :
    ¬ lpoly (K := K) c ∣ lpoly d := by
  rintro ⟨q, hq⟩
  have hP := congrArg (eval ![((ptP c).1 : K), ((ptP c).2 : K)]) hq
  have hQ := congrArg (eval ![((ptQ c).1 : K), ((ptQ c).2 : K)]) hq
  simp only [map_mul, lpoly_eval_int] at hP hQ
  rw [(pts_spec.1 c hc).1, Int.cast_zero, zero_mul] at hP
  rw [(pts_spec.1 c hc).2, Int.cast_zero, zero_mul] at hQ
  rcases pts_spec.2.1 c hc d hd hcd with h | h
  · exact h (Int.cast_eq_zero.1 hP)
  · exact h (Int.cast_eq_zero.1 hQ)

/-- [M3], Lemma 2.2(1): no product of a non-empty set of the eight polynomials `1 + ia + jb` is a constant times a
square in `K(a, b)`: `h² ∏_{c∈T} lpoly c ≠ λ g²` for `h ≠ 0`. -/
theorem no_square [CharZero K] (T : Finset (ℤ × ℤ)) (hT : T ⊆ nonCentreF) (hne : T.Nonempty)
    (g h : MvPolynomial (Fin 2) K) (l : K) (hh : h ≠ 0) :
    h ^ 2 * ∏ c ∈ T, lpoly c ≠ C l * g ^ 2 := by
  intro heq
  obtain ⟨c0, hc0⟩ := hne
  have hp := lpoly_prime (K := K) c0 (hT hc0)
  have hprod : ∏ c ∈ T, lpoly (K := K) c = lpoly c0 * ∏ c ∈ T.erase c0, lpoly (K := K) c :=
    (Finset.mul_prod_erase T _ hc0).symm
  have hpQ : ¬ lpoly (K := K) c0 ∣ ∏ c ∈ T.erase c0, lpoly (K := K) c := by
    intro hdvd
    obtain ⟨d, hd, hpd⟩ := hp.exists_mem_finset_dvd hdvd
    rw [Finset.mem_erase] at hd
    exact lpoly_not_dvd c0 d (hT hc0) (hT hd.2) hd.1 hpd
  have hp0 : lpoly (K := K) c0 ≠ 0 := hp.ne_zero
  have hQ0 : ∏ c ∈ T.erase c0, lpoly (K := K) c ≠ 0 := by
    intro h0
    exact hpQ (by rw [h0]; exact dvd_zero _)
  rw [hprod] at heq
  have hlg : C l * g ^ 2 ≠ 0 := by
    rw [← heq]
    exact mul_ne_zero (pow_ne_zero 2 hh) (mul_ne_zero hp0 hQ0)
  have hg : g ≠ 0 := by
    rintro rfl
    simp at hlg
  have hl : l ≠ 0 := by
    rintro rfl
    simp at hlg
  have hCl : IsUnit (C l : MvPolynomial (Fin 2) K) := (isUnit_iff_ne_zero.2 hl).map C
  obtain ⟨m, h', hh', rfl⟩ := WfDvdMonoid.max_power_factor hh hp.irreducible
  obtain ⟨n, g', hg', rfl⟩ := WfDvdMonoid.max_power_factor hg hp.irreducible
  have e : lpoly c0 ^ (2 * m + 1) * (h' ^ 2 * ∏ c ∈ T.erase c0, lpoly (K := K) c)
      = lpoly c0 ^ (2 * n) * (C l * g' ^ 2) := by
    linear_combination heq
  rcases lt_trichotomy (2 * m + 1) (2 * n) with hlt | heq' | hgt
  · obtain ⟨k, hk⟩ : ∃ k, 2 * n = 2 * m + 1 + (k + 1) := ⟨2 * n - (2 * m + 1) - 1, by omega⟩
    have e3 : lpoly c0 ^ (2 * m + 1) * (h' ^ 2 * ∏ c ∈ T.erase c0, lpoly (K := K) c)
        = lpoly c0 ^ (2 * m + 1) * (lpoly c0 ^ (k + 1) * (C l * g' ^ 2)) := by
      rw [e, hk]
      ring
    have e2 := mul_left_cancel₀ (pow_ne_zero _ hp0) e3
    have hdvd : lpoly (K := K) c0 ∣ h' ^ 2 * ∏ c ∈ T.erase c0, lpoly (K := K) c := by
      rw [e2]
      exact dvd_mul_of_dvd_left (dvd_pow_self _ (Nat.succ_ne_zero k)) _
    rcases hp.dvd_or_dvd hdvd with h1 | h1
    · exact hh' (hp.dvd_of_dvd_pow h1)
    · exact hpQ h1
  · omega
  · obtain ⟨k, hk⟩ : ∃ k, 2 * m + 1 = 2 * n + (k + 1) := ⟨2 * m + 1 - 2 * n - 1, by omega⟩
    have e3 : lpoly c0 ^ (2 * n) * (lpoly c0 ^ (k + 1) * (h' ^ 2 * ∏ c ∈ T.erase c0, lpoly (K := K) c))
        = lpoly c0 ^ (2 * n) * (C l * g' ^ 2) := by
      rw [← e, hk]
      ring
    have e2 := mul_left_cancel₀ (pow_ne_zero _ hp0) e3
    have hdvd : lpoly (K := K) c0 ∣ C l * g' ^ 2 := by
      rw [← e2]
      exact dvd_mul_of_dvd_left (dvd_pow_self _ (Nat.succ_ne_zero k)) _
    rcases hp.dvd_or_dvd hdvd with h1 | h1
    · exact hp.not_isUnit (isUnit_of_dvd_unit h1 hCl)
    · exact hg' (hp.dvd_of_dvd_pow h1)

end Square

end LeanRank.M3K14

#print axioms LeanRank.M3K14.pts_spec
#print axioms LeanRank.M3K14.lpoly_eval
#print axioms LeanRank.M3K14.lpoly_eval_int
#print axioms LeanRank.M3K14.lpoly_totalDegree
#print axioms LeanRank.M3K14.lpoly_prime
#print axioms LeanRank.M3K14.lpoly_not_dvd
#print axioms LeanRank.M3K14.no_square
