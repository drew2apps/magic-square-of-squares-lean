import MagicSquareOfSquares.GaussDescent
import MagicSquareOfSquares.G1Bridge

/-!
# Gaussian valuations of a form whose norm is `c · r²` (the second half of the Lemma of
`GAUSS_DESCENT.md` §1)

The Lemma "where `δ_j` can live" of `GAUSS_DESCENT.md` §1 has two halves. The resultant half (a
Gaussian prime dividing a form `ℓ` and its conjugate `ℓ̄` at a coprime pair divides the resultant
`R`) is `support_*` in `GaussDescent.lean`. This file proves the other half, over Mathlib's
`GaussianInt` (a Euclidean domain, so every irreducible is prime and valuations add), for a
Gaussian integer `z ≠ 0` whose norm `N(z) = z · z̄` satisfies `k² · N(z) = c · r²` with integers
`k ≠ 0`, `c`, `r` (so `N(z) ∈ c · ℚ²`; `k = 1` is the case `z · z̄ = c · r²`). Valuations are
Mathlib's `multiplicity` (in `ℕ`; finite because `z ≠ 0`).

* `multiplicity_norm_eq`: for every Gaussian prime `ϖ`,
  `v_ϖ(z) + v_ϖ̄(z) + 2 v_ϖ(k) = v_ϖ(c) + 2 v_ϖ(r)`; conjugation exchanges `v_ϖ` and `v_ϖ̄`
  (`multiplicity_star`).
* `dvd_star_of_odd`: if `v_ϖ(z)` is odd and `v_ϖ(c)` is even, then `ϖ` divides `z̄` as well
  (so, with `support_*`, `ϖ` divides the resultant).
* (a) `intCast_dvd_star`, `inert_multiplicity`, `inert_even`: a rational integer `q` dividing `z`
  divides `z̄`; if `q` is a Gaussian prime (an inert prime, `q ≡ 3 mod 4`:
  `prime_of_mod_four_eq_three`) then `2 v_q(z) + 2 v_q(k) = v_q(c) + 2 v_q(r)` with the
  rational valuations on the right, so `v_q(c)` is even.
* (b) `split_multiplicity`: for a split prime `p = π · π̄` with `π` a Gaussian prime not associated
  to `π̄`, `v_π(z) + v_π̄(z) + 2 v_p(k) = v_p(c) + 2 v_p(r)` (rational valuations on the right;
  `split_multiplicity_one` is the case `k = 1`;
  `multiplicity_intCast_of_split`: `v_π(n) = v_p(n)` for rational integers `n`). Hence
  `split_odd`: if `v_p(c)` is odd, exactly one of `v_π(z)`, `v_π̄(z)` is odd; `split_even`: if
  `v_p(c)` is even, both have the same parity; `dvd_and_dvd_star_of_odd_odd`: if both are odd, `π`
  divides `z` and `z̄`.
* (c) `multiplicity_onePlusI`: for `π = 1 + i`, `v_π(z) + 2 v_2(k) = v_2(c) + 2 v_2(r)`
  (`multiplicity_onePlusI_one`: `v_π(z) = v_2(c) + 2 v_2(r)` when `k = 1`)
  (`π̄ = −i π`, `2 = −i π²`, `multiplicity_onePlusI_intCast`: `v_π(n) = 2 v_2(n)`).
* (d) `sq_of_isUnit`, `isSquare_iff_of_isUnit`: the units are `±1, ±i` and the squares among
  them are `±1`.
* The squarefree part: `exists_squarefree_mul_sq` (`z = δ β²` with `δ` squarefree),
  `dvd_iff_odd_of_eq_mul_sq` (a Gaussian prime divides `δ` exactly when its exponent in `z` is
  odd), `associated_of_eq_mul_sq` (`δ` is unique up to a unit; with (d), up to sign once its unit
  class `1` or `i` is fixed).
* The Lemma for one form, given `R` with "a prime dividing `z` and `z̄` divides `R`":
  `delta_inert` (an inert `q ∣ δ` divides `R`), `delta_split_odd`, `delta_split_even`
  (`v_p(c)` odd: exactly one of `π`, `π̄` divides `δ`; even: both or neither), `delta_both`
  (both only if `π ∣ R`), `delta_two` (`1 + i ∣ δ` exactly when `v_2(c)` is odd), `delta_support`.
* The five forms. `alpha0_resultant` and the four others restate `support_*` of
  `GaussDescent.lean` for the forms as elements of `GaussianInt`
  (`α0 = ⟨mv, nu⟩`, `α8 = ⟨nv, mu⟩`, `γ4 = ⟨u, v⟩`, `γL = ⟨mu − nv, nu − mv⟩`,
  `γU = ⟨mu + nv, nu + mv⟩`) at a coprime pair (`au + bv = 1`). `alpha0_odd_dvd` and the four
  others: at a pair where the condition of the form holds (`N(α0)`, `N(α8)` squares; `C · N(γ4)` a
  square, `C = 2S` in the system; `2 N(γL)`, `2 N(γU)` squares), a Gaussian prime with odd
  exponent in the form divides `2mn` (`α0`, `α8`), `2` or `C` (`γ4`), `2(m² − n²)` (`γL`, `γU`).
  `alpha0_delta`, `alpha8_delta`, `gamma4_delta`, `gammaL_delta`, `gammaU_delta`: the same for
  `δ_j`, with the exponent of `1 + i` (never in `δ0`, `δ8`; always in `δL`, `δU`; in `δ4` exactly
  when `v_2(C)` is odd), the pairing of `π` and `π̄` at split primes, and, for `γ4`, that no inert
  prime divides `δ4` unless it divides `2`. This is step 2 of `SECOND_DESCENT_CHAIN.md` ("`δ_j` lies
  in `D_j`") with the sets `D_j` described by divisibility conditions.
* The three kinds of Gaussian prime (`prime_cases`): every Gaussian prime is associated to
  `1 + i`, or to a rational prime `q ≡ 3 mod 4`, or is a factor `π` of a rational prime
  `p = π π̄` with `π` not associated to `π̄` (`units_cases`, `exists_nat_prime_dvd`,
  `associated_onePlusI_of_associated_star`). With it, `alpha0_D`, `alpha8_D`, `gammaL_D`,
  `gammaU_D`, `gamma4_D` state the sets `D_j` of `GAUSS_DESCENT.md` §1 prime by prime, with
  rational divisibility: an inert prime dividing `δ0` divides `mn`, a split `p` whose factor divides
  `δ0` divides `mn` (and both factors divide `δ0`); likewise `m² − n²` for `δL`, `δU`; no inert
  prime divides `δ4`, and at a split `p` exactly one factor divides `δ4` when `v_p(C)` is odd and
  none when it is even.
* The sets themselves for four of the five forms: `alpha0_mem_D0`, `alpha8_mem_D8` (`δ0`, `δ8`
  are a unit times a squarefree odd rational `d ∣ mn`), `gammaL_mem_DL`, `gammaU_mem_DU` (`δL`,
  `δU` are a unit times `(1 + i) d` with `d` squarefree, odd, `d ∣ m² − n²`), through
  `associated_star_of_pairing` and `associated_intCast_or_of_associated_star`. With (d) the unit is
  `iᵃ` up to sign (one line by hand, not stated here), so these are the sets `D_0`, `D_8`, `D_L`,
  `D_U` of `GAUSS_DESCENT.md` §1. For
  `γ4` the statement stays prime by prime (`gamma4_D`): `D_4` is not made of rational integers.
* From step 1: `forms_of_fullSquares` turns `G1.FullSquares m n t` (which a magic square of
  squares gives, `IsMSS.fullSquares`) into a coprime pair `(u, V)` with the five norm conditions,
  the hypotheses of the `*_D` and `*_mem_*` theorems; `alpha0_D_of_isMSS` composes the steps for
  `α0`.

What is not here: the enumeration of the finite sets (the divisors `d`, the choices of `π_p` or
`π̄_p` in `D_4`, the unit exponent `a`), done by `indep_class.py`, and the local step (step 3).
Nothing here closes a ratio.

Written by an AI model (Claude); not read by a person.
-/

namespace MagicSquareOfSquares.GaussValuation

open MagicSquareOfSquares.GaussDescent

/-! ### Conjugation -/

theorem emultiplicity_star (a b : GaussianInt) :
    emultiplicity (star a) (star b) = emultiplicity a b :=
  emultiplicity_map_eq (starMulAut (R := GaussianInt))

theorem multiplicity_star (a b : GaussianInt) :
    multiplicity (star a) (star b) = multiplicity a b :=
  multiplicity_map_eq (starMulAut (R := GaussianInt))

theorem prime_star {π : GaussianInt} (hπ : Prime π) : Prime (star π) :=
  (MulEquiv.prime_iff (starMulAut (R := GaussianInt))).mpr hπ

theorem star_dvd_star {a b : GaussianInt} : star a ∣ star b ↔ a ∣ b :=
  ⟨fun h => by
    have h' := map_dvd (starRingEnd GaussianInt) h
    simp only [starRingEnd_apply, star_star] at h'
    exact h',
    fun h => map_dvd (starRingEnd GaussianInt) h⟩

/-! ### Rational integers in `ℤ[i]` -/

theorem pow_intCast_dvd_intCast_iff (q n : ℤ) (k : ℕ) :
    (q : GaussianInt) ^ k ∣ (n : GaussianInt) ↔ q ^ k ∣ n := by
  rw [← Int.cast_pow, Zsqrtd.intCast_dvd_intCast]

theorem emultiplicity_intCast (q n : ℤ) :
    emultiplicity (q : GaussianInt) (n : GaussianInt) = emultiplicity q n :=
  emultiplicity_eq_emultiplicity_iff.mpr (pow_intCast_dvd_intCast_iff q n)

theorem multiplicity_intCast (q n : ℤ) :
    multiplicity (q : GaussianInt) (n : GaussianInt) = multiplicity q n :=
  multiplicity_eq_of_emultiplicity_eq (emultiplicity_intCast q n)

/-! ### The norm equation -/

/-- `v_ϖ(z) + v_ϖ̄(z) = v_ϖ(z z̄)` for a Gaussian prime `ϖ`. -/
theorem emultiplicity_add_emultiplicity_star {ϖ : GaussianInt} (hϖ : Prime ϖ) (z : GaussianInt) :
    emultiplicity ϖ z + emultiplicity (star ϖ) z = emultiplicity ϖ (z * star z) := by
  have hs : emultiplicity ϖ (star z) = emultiplicity (star ϖ) z := by
    simpa using emultiplicity_star (star ϖ) z
  rw [emultiplicity_mul hϖ, hs]

/-- If `k² N(z) = c r²` (integers, `k ≠ 0`, `z ≠ 0`), then for every Gaussian prime `ϖ`:
`v_ϖ(z) + v_ϖ̄(z) + 2 v_ϖ(k) = v_ϖ(c) + 2 v_ϖ(r)`, valuations in `ℤ[i]`. -/
theorem multiplicity_norm_eq {ϖ z : GaussianInt} (hϖ : Prime ϖ) (hz : z ≠ 0) {k c r : ℤ}
    (hk : k ≠ 0) (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) :
    multiplicity ϖ z + multiplicity (star ϖ) z + 2 * multiplicity ϖ (k : GaussianInt) =
      multiplicity ϖ (c : GaussianInt) + 2 * multiplicity ϖ (r : GaussianInt) := by
  have hN' : (k : GaussianInt) ^ 2 * (z * star z) = (c : GaussianInt) * (r : GaussianInt) ^ 2 := by
    have h := congrArg (fun x : ℤ => (x : GaussianInt)) hN
    simp only [Int.cast_mul, Int.cast_pow, Zsqrtd.norm_eq_mul_conj] at h
    exact h
  have hk' : (k : GaussianInt) ≠ 0 := Int.cast_ne_zero.mpr hk
  have hzs : z * star z ≠ 0 := mul_ne_zero hz (star_ne_zero.mpr hz)
  have hL : (k : GaussianInt) ^ 2 * (z * star z) ≠ 0 := mul_ne_zero (pow_ne_zero 2 hk') hzs
  rw [hN'] at hL
  have hc : (c : GaussianInt) ≠ 0 := left_ne_zero_of_mul hL
  have hr : (r : GaussianInt) ≠ 0 := (pow_ne_zero_iff two_ne_zero).mp (right_ne_zero_of_mul hL)
  have E := congrArg (emultiplicity ϖ) hN'
  have hs : emultiplicity ϖ (star z) = emultiplicity (star ϖ) z := by
    simpa using emultiplicity_star (star ϖ) z
  simp only [emultiplicity_mul hϖ, emultiplicity_pow hϖ, hs] at E
  rw [(FiniteMultiplicity.of_prime_left hϖ hk').emultiplicity_eq_multiplicity,
    (FiniteMultiplicity.of_prime_left hϖ hz).emultiplicity_eq_multiplicity,
    (FiniteMultiplicity.of_prime_left (prime_star hϖ) hz).emultiplicity_eq_multiplicity,
    (FiniteMultiplicity.of_prime_left hϖ hc).emultiplicity_eq_multiplicity,
    (FiniteMultiplicity.of_prime_left hϖ hr).emultiplicity_eq_multiplicity] at E
  have E' : 2 * multiplicity ϖ (k : GaussianInt) +
      (multiplicity ϖ z + multiplicity (star ϖ) z) =
      multiplicity ϖ (c : GaussianInt) + 2 * multiplicity ϖ (r : GaussianInt) := by
    exact_mod_cast E
  omega

/-- **The conjugate is forced.** If `k² N(z) = c r²`, `v_ϖ(z)` is odd and `v_ϖ(c)` is even, then
`ϖ` divides `z̄`. -/
theorem dvd_star_of_odd {ϖ z : GaussianInt} (hϖ : Prime ϖ) (hz : z ≠ 0) {k c r : ℤ}
    (hk : k ≠ 0) (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hodd : Odd (multiplicity ϖ z))
    (hc : Even (multiplicity ϖ (c : GaussianInt))) : ϖ ∣ star z := by
  have E := multiplicity_norm_eq hϖ hz hk hN
  have hB : multiplicity (star ϖ) z ≠ 0 := by
    intro h0
    rw [h0] at E
    obtain ⟨a, ha⟩ := hodd
    obtain ⟨b, hb⟩ := hc
    omega
  rw [← star_dvd_star, star_star]
  exact dvd_of_multiplicity_pos (Nat.pos_of_ne_zero hB)

/-! ### (a) Rational integers and inert primes -/

/-- A rational integer dividing `z` divides `z̄`. -/
theorem intCast_dvd_star {q : ℤ} {z : GaussianInt} (h : (q : GaussianInt) ∣ z) :
    (q : GaussianInt) ∣ star z := by
  have h' := star_dvd_star.mpr h
  rwa [star_intCast] at h'

/-- A rational prime `q ≡ 3 mod 4` is a Gaussian prime (Mathlib). -/
theorem prime_of_mod_four_eq_three (q : ℕ) [Fact q.Prime] (hq : q % 4 = 3) :
    Prime (((q : ℤ)) : GaussianInt) := by
  rw [Int.cast_natCast]
  exact GaussianInt.prime_of_nat_prime_of_mod_four_eq_three q hq

/-- For a rational integer `q` that is a Gaussian prime (an inert prime):
`2 v_q(z) + 2 v_q(k) = v_q(c) + 2 v_q(r)`, valuations of `z` in `ℤ[i]` and of `k, c, r` in `ℤ`. -/
theorem inert_multiplicity {q : ℤ} (hq : Prime (q : GaussianInt)) {z : GaussianInt} (hz : z ≠ 0)
    {k c r : ℤ} (hk : k ≠ 0) (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) :
    2 * multiplicity (q : GaussianInt) z + 2 * multiplicity q k =
      multiplicity q c + 2 * multiplicity q r := by
  have E := multiplicity_norm_eq hq hz hk hN
  rw [star_intCast, multiplicity_intCast, multiplicity_intCast, multiplicity_intCast] at E
  omega

/-- For an inert prime `q`, `v_q(c)` is even. -/
theorem inert_even {q : ℤ} (hq : Prime (q : GaussianInt)) {z : GaussianInt} (hz : z ≠ 0)
    {k c r : ℤ} (hk : k ≠ 0) (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) :
    Even (multiplicity q c) := by
  have E := inert_multiplicity hq hz hk hN
  exact ⟨multiplicity (q : GaussianInt) z + multiplicity q k - multiplicity q r, by omega⟩

/-! ### (b) Split primes -/

theorem not_dvd_star_of_not_associated {π : GaussianInt} (hπ : Prime π)
    (hna : ¬Associated π (star π)) : ¬π ∣ star π :=
  fun h => hna (hπ.associated_of_dvd (prime_star hπ) h)

/-- For a split prime `p = π π̄` (`π` a Gaussian prime not associated to `π̄`) and a rational
integer `n`: `π^k ∣ n` in `ℤ[i]` if and only if `p^k ∣ n` in `ℤ`. -/
theorem pow_dvd_intCast_iff_of_split {π : GaussianInt} (hπ : Prime π)
    (hna : ¬Associated π (star π)) {p : ℤ} (hp : (p : GaussianInt) = π * star π) (n : ℤ)
    (k : ℕ) : π ^ k ∣ (n : GaussianInt) ↔ p ^ k ∣ n := by
  rw [← pow_intCast_dvd_intCast_iff, hp, mul_pow]
  constructor
  · intro h
    have h' : star π ^ k ∣ (n : GaussianInt) := by
      have h2 := star_dvd_star.mpr h
      rwa [star_pow, star_intCast] at h2
    have hcop : IsCoprime (π ^ k) (star π ^ k) :=
      ((hπ.coprime_iff_not_dvd).mpr (not_dvd_star_of_not_associated hπ hna)).pow
    exact hcop.mul_dvd h h'
  · intro h
    exact (dvd_mul_right _ _).trans h

/-- For a split prime `p = π π̄` and a rational integer `n`: `v_π(n) = v_p(n)`. -/
theorem multiplicity_intCast_of_split {π : GaussianInt} (hπ : Prime π)
    (hna : ¬Associated π (star π)) {p : ℤ} (hp : (p : GaussianInt) = π * star π) (n : ℤ) :
    multiplicity π (n : GaussianInt) = multiplicity p n :=
  multiplicity_eq_of_emultiplicity_eq
    (emultiplicity_eq_emultiplicity_iff.mpr (pow_dvd_intCast_iff_of_split hπ hna hp n))

theorem split_star {π : GaussianInt} (hna : ¬Associated π (star π)) {p : ℤ}
    (hp : (p : GaussianInt) = π * star π) :
    ¬Associated (star π) (star (star π)) ∧ (p : GaussianInt) = star π * star (star π) := by
  rw [star_star]
  exact ⟨fun h => hna h.symm, by rw [hp, mul_comm]⟩

/-- **(b)** For a split prime `p = π π̄`: `v_π(z) + v_π̄(z) + 2 v_p(k) = v_p(c) + 2 v_p(r)`, with
the rational valuations on the right. -/
theorem split_multiplicity {π z : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℤ} (hp : (p : GaussianInt) = π * star π) (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) :
    multiplicity π z + multiplicity (star π) z + 2 * multiplicity p k =
      multiplicity p c + 2 * multiplicity p r := by
  have E := multiplicity_norm_eq hπ hz hk hN
  rw [multiplicity_intCast_of_split hπ hna hp, multiplicity_intCast_of_split hπ hna hp,
    multiplicity_intCast_of_split hπ hna hp] at E
  exact E

/-- **(b)** with `k = 1`, as in `GAUSS_DESCENT.md` §1: if `N(z) = z z̄ = c r²` then
`v_π(z) + v_π̄(z) = v_p(c) + 2 v_p(r)`. -/
theorem split_multiplicity_one {π z : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℤ} (hp : (p : GaussianInt) = π * star π) (hz : z ≠ 0) {c r : ℤ}
    (hN : Zsqrtd.norm z = c * r ^ 2) :
    multiplicity π z + multiplicity (star π) z = multiplicity p c + 2 * multiplicity p r := by
  have E := split_multiplicity hπ hna hp hz one_ne_zero (k := 1) (c := c) (r := r)
    (by rw [hN]; ring)
  have h1 : multiplicity p (1 : ℤ) = 0 := by
    rw [← multiplicity_intCast_of_split hπ hna hp, Int.cast_one,
      multiplicity_of_one_right hπ.not_isUnit]
  omega

/-- **(b), odd case.** If `v_p(c)` is odd, exactly one of `v_π(z)`, `v_π̄(z)` is odd. -/
theorem split_odd {π z : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℤ} (hp : (p : GaussianInt) = π * star π) (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hc : Odd (multiplicity p c)) :
    (Odd (multiplicity π z) ↔ ¬Odd (multiplicity (star π) z)) := by
  have E := split_multiplicity hπ hna hp hz hk hN
  rw [Nat.odd_iff] at hc
  rw [Nat.odd_iff, Nat.odd_iff]
  omega

/-- **(b), even case.** If `v_p(c)` is even, `v_π(z)` and `v_π̄(z)` have the same parity. -/
theorem split_even {π z : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℤ} (hp : (p : GaussianInt) = π * star π) (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hc : Even (multiplicity p c)) :
    (Odd (multiplicity π z) ↔ Odd (multiplicity (star π) z)) := by
  have E := split_multiplicity hπ hna hp hz hk hN
  rw [Nat.even_iff] at hc
  rw [Nat.odd_iff, Nat.odd_iff]
  omega

/-- If both `v_π(z)` and `v_π̄(z)` are odd, `π` divides `z` and `z̄` (and so the resultant, by
`support_*`). -/
theorem dvd_and_dvd_star_of_odd_odd {π z : GaussianInt} (h1 : Odd (multiplicity π z))
    (h2 : Odd (multiplicity (star π) z)) : π ∣ z ∧ π ∣ star z := by
  refine ⟨dvd_of_multiplicity_pos h1.pos, ?_⟩
  rw [← star_dvd_star, star_star]
  exact dvd_of_multiplicity_pos h2.pos

/-- A Gaussian integer whose norm is a rational prime is a Gaussian prime. -/
theorem prime_of_norm_eq {z : GaussianInt} {p : ℕ} (hp : p.Prime) (hz : z.norm = p) : Prime z := by
  apply Irreducible.prime
  refine irreducible_iff.mpr ⟨?_, ?_⟩
  · rw [← Zsqrtd.norm_eq_one_iff, hz, Int.natAbs_natCast]
    exact hp.ne_one
  · intro a b hab
    have hn := congrArg (fun x : GaussianInt => x.norm.natAbs) hab
    simp only [Zsqrtd.norm_mul, Int.natAbs_mul, hz, Int.natAbs_natCast] at hn
    rw [← Zsqrtd.norm_eq_one_iff, ← Zsqrtd.norm_eq_one_iff]
    rw [hn] at hp
    rcases Nat.prime_mul_iff.mp hp with ⟨-, h⟩ | ⟨-, h⟩
    · right; exact h
    · left; exact h

/-- The hypotheses of (b) can be met: `5 = (2 + i)(2 − i)`, `2 + i` is a Gaussian prime, and it is
not associated to `2 − i`. -/
theorem split_five : Prime (⟨2, 1⟩ : GaussianInt) ∧
    ((5 : ℤ) : GaussianInt) = ⟨2, 1⟩ * star ⟨2, 1⟩ ∧
    ¬Associated (⟨2, 1⟩ : GaussianInt) (star ⟨2, 1⟩) := by
  refine ⟨prime_of_norm_eq (p := 5) (by norm_num) (by decide), by decide, ?_⟩
  intro h
  obtain ⟨w, hw⟩ : (⟨2, 1⟩ : GaussianInt) ∣ ⟨2, 1⟩ + star ⟨2, 1⟩ := dvd_add dvd_rfl h.dvd
  have hn := congrArg Zsqrtd.norm hw
  rw [Zsqrtd.norm_mul] at hn
  have h16 : Zsqrtd.norm ((⟨2, 1⟩ : GaussianInt) + star ⟨2, 1⟩) = 16 := by decide
  have h5 : Zsqrtd.norm (⟨2, 1⟩ : GaussianInt) = 5 := by decide
  rw [h16, h5] at hn
  omega

/-! ### (c) The prime `1 + i` -/

/-- `1 + i`. -/
def onePlusI : GaussianInt := ⟨1, 1⟩

/-- `-i`, a unit. -/
def negI : GaussianIntˣ := ⟨⟨0, -1⟩, ⟨0, 1⟩, by decide, by decide⟩

theorem norm_onePlusI : Zsqrtd.norm onePlusI = 2 := by decide

theorem prime_onePlusI : Prime onePlusI :=
  prime_of_norm_eq Nat.prime_two (by rw [norm_onePlusI]; rfl)

/-- `1 − i = −i (1 + i)`: the conjugate of `1 + i` is associated to it. -/
theorem associated_star_onePlusI : Associated onePlusI (star onePlusI) := ⟨negI, by decide⟩

/-- `2 = −i (1 + i)²`. -/
theorem associated_sq_onePlusI_two : Associated (onePlusI ^ 2) 2 := ⟨negI, by decide⟩

theorem onePlusI_ne_zero : onePlusI ≠ 0 := by decide

/-- `v_ϖ(2)` is even for every Gaussian prime `ϖ`. -/
theorem even_multiplicity_two {ϖ : GaussianInt} (hϖ : Prime ϖ) :
    Even (multiplicity ϖ (2 : GaussianInt)) := by
  rw [← multiplicity_eq_of_associated_right associated_sq_onePlusI_two]
  have h : emultiplicity ϖ (onePlusI ^ 2) = ((2 * multiplicity ϖ onePlusI : ℕ) : ℕ∞) := by
    rw [emultiplicity_pow hϖ,
      (FiniteMultiplicity.of_prime_left hϖ onePlusI_ne_zero).emultiplicity_eq_multiplicity]
    push_cast
    ring
  rw [multiplicity_eq_of_emultiplicity_eq_some h]
  exact even_two_mul _

/-- An odd rational integer is not divisible by `1 + i`. -/
theorem not_onePlusI_dvd_of_not_two_dvd {m : ℤ} (hm : ¬(2 : ℤ) ∣ m) :
    ¬onePlusI ∣ (m : GaussianInt) := by
  rintro ⟨w, hw⟩
  have hre := congrArg Zsqrtd.re hw
  have him := congrArg Zsqrtd.im hw
  simp [onePlusI] at hre him
  exact hm ⟨w.re, by linarith⟩

/-- `v_{1+i}(n) = 2 v_2(n)` for a nonzero rational integer `n`. -/
theorem multiplicity_onePlusI_intCast {n : ℤ} (hn : n ≠ 0) :
    multiplicity onePlusI (n : GaussianInt) = 2 * multiplicity (2 : ℤ) n := by
  have hfin : FiniteMultiplicity (2 : ℤ) n := Int.finiteMultiplicity_iff.mpr ⟨by norm_num, hn⟩
  obtain ⟨m, hm, hndvd⟩ := hfin.exists_eq_pow_mul_and_not_dvd
  have e1 : emultiplicity onePlusI (m : GaussianInt) = 0 :=
    emultiplicity_eq_zero.mpr (not_onePlusI_dvd_of_not_two_dvd hndvd)
  have e2 : emultiplicity onePlusI (2 : GaussianInt) = 2 := by
    rw [← emultiplicity_eq_of_associated_right associated_sq_onePlusI_two,
      emultiplicity_pow_self_of_prime prime_onePlusI]
    rfl
  have E : emultiplicity onePlusI (((2 : ℤ) ^ multiplicity (2 : ℤ) n * m : ℤ) : GaussianInt) =
      ((2 * multiplicity (2 : ℤ) n : ℕ) : ℕ∞) := by
    push_cast
    rw [emultiplicity_mul prime_onePlusI, emultiplicity_pow prime_onePlusI, e2, e1]
    ring
  rw [← hm] at E
  exact multiplicity_eq_of_emultiplicity_eq_some E

/-- **(c)** For `π = 1 + i`: `v_π(z) + 2 v_2(k) = v_2(c) + 2 v_2(r)`. With `k = 1`:
`v_π(z) = v_2(c) + 2 v_2(r)`, so `v_π(z)` is odd exactly when `v_2(c)` is odd. -/
theorem multiplicity_onePlusI {z : GaussianInt} (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) :
    multiplicity onePlusI z + 2 * multiplicity (2 : ℤ) k =
      multiplicity (2 : ℤ) c + 2 * multiplicity (2 : ℤ) r := by
  have hc : c ≠ 0 := by
    rintro rfl
    have h0 : k ^ 2 * Zsqrtd.norm z = 0 := by rw [hN]; ring
    rcases mul_eq_zero.mp h0 with h | h
    · exact hk (pow_eq_zero_iff two_ne_zero |>.mp h)
    · exact hz (GaussianInt.norm_eq_zero.mp h)
  have hr : r ≠ 0 := by
    rintro rfl
    have h0 : k ^ 2 * Zsqrtd.norm z = 0 := by rw [hN]; ring
    rcases mul_eq_zero.mp h0 with h | h
    · exact hk (pow_eq_zero_iff two_ne_zero |>.mp h)
    · exact hz (GaussianInt.norm_eq_zero.mp h)
  have E := multiplicity_norm_eq prime_onePlusI hz hk hN
  rw [multiplicity_eq_of_associated_left associated_star_onePlusI,
    multiplicity_onePlusI_intCast hk, multiplicity_onePlusI_intCast hc,
    multiplicity_onePlusI_intCast hr] at E
  omega

/-- **(c)** with `k = 1`, as in `GAUSS_DESCENT.md` §1: if `N(z) = c r²` then
`v_{1+i}(z) = v_2(c) + 2 v_2(r)`. -/
theorem multiplicity_onePlusI_one {z : GaussianInt} (hz : z ≠ 0) {c r : ℤ}
    (hN : Zsqrtd.norm z = c * r ^ 2) :
    multiplicity onePlusI z = multiplicity (2 : ℤ) c + 2 * multiplicity (2 : ℤ) r := by
  have E := multiplicity_onePlusI hz one_ne_zero (k := 1) (c := c) (r := r) (by rw [hN]; ring)
  have h1 : multiplicity (2 : ℤ) 1 = 0 := multiplicity_of_one_right Int.prime_two.not_isUnit
  omega

/-! ### (d) Units and their squares -/

/-- The square of a unit of `ℤ[i]` is `1` or `−1`. -/
theorem sq_of_isUnit {w : GaussianInt} (hw : IsUnit w) : w ^ 2 = 1 ∨ w ^ 2 = -1 := by
  have hn := (Zsqrtd.norm_eq_one_iff' (by norm_num) w).mpr hw
  obtain ⟨x, y⟩ := w
  rw [Zsqrtd.norm_def] at hn
  simp only at hn
  have h0 : x = 0 ∨ y = 0 := by
    by_contra h
    push Not at h
    nlinarith [mul_self_pos.mpr h.1, mul_self_pos.mpr h.2]
  rcases h0 with rfl | rfl
  · have hy : y * y = 1 := by linear_combination hn
    rcases mul_self_eq_one_iff.mp hy with rfl | rfl
    · right; decide
    · right; decide
  · have hx : x * x = 1 := by linear_combination hn
    rcases mul_self_eq_one_iff.mp hx with rfl | rfl
    · left; decide
    · left; decide

/-- **(d)** A unit of `ℤ[i]` is a square exactly when it is `1` or `−1`; so `i` and `−i` are not
squares, and the classes of units modulo squares are those of `1` and `i`. -/
theorem isSquare_iff_of_isUnit {x : GaussianInt} (hx : IsUnit x) :
    IsSquare x ↔ x = 1 ∨ x = -1 := by
  constructor
  · rintro ⟨w, rfl⟩
    rw [← sq]
    exact sq_of_isUnit (isUnit_of_mul_isUnit_left hx)
  · rintro (rfl | rfl)
    · exact ⟨1, by ring⟩
    · exact ⟨⟨0, 1⟩, by decide⟩

/-! ### The squarefree part `δ` -/

private theorem exists_sq_free_aux (N : ℕ) : ∀ z : GaussianInt, z ≠ 0 → z.norm.natAbs = N →
    ∃ δ β : GaussianInt, z = δ * β ^ 2 ∧ ∀ ϖ : GaussianInt, Prime ϖ → ¬ϖ ^ 2 ∣ δ := by
  induction N using Nat.strong_induction_on with
  | _ N ih =>
    intro z hz hN
    by_cases hex : ∃ ϖ : GaussianInt, Prime ϖ ∧ ϖ ^ 2 ∣ z
    · obtain ⟨ϖ, hϖ, w, hw⟩ := hex
      have hw0 : w ≠ 0 := by
        rintro rfl
        rw [mul_zero] at hw
        exact hz hw
      have hn1 : 2 ≤ ϖ.norm.natAbs := by
        have h0 : ϖ.norm.natAbs ≠ 0 := by
          rw [Ne, Int.natAbs_eq_zero, GaussianInt.norm_eq_zero]
          exact hϖ.ne_zero
        have h1 : ϖ.norm.natAbs ≠ 1 := fun h => hϖ.not_isUnit (Zsqrtd.norm_eq_one_iff.mp h)
        omega
      have hw1 : 1 ≤ w.norm.natAbs := by
        have h0 : w.norm.natAbs ≠ 0 := by
          rw [Ne, Int.natAbs_eq_zero, GaussianInt.norm_eq_zero]
          exact hw0
        omega
      have hNe : N = ϖ.norm.natAbs * ϖ.norm.natAbs * w.norm.natAbs := by
        rw [← hN, hw, sq, Zsqrtd.norm_mul, Zsqrtd.norm_mul, Int.natAbs_mul, Int.natAbs_mul]
      have hlt : w.norm.natAbs < N := by
        have h4 : 2 * 2 * w.norm.natAbs ≤
            ϖ.norm.natAbs * ϖ.norm.natAbs * w.norm.natAbs :=
          Nat.mul_le_mul (Nat.mul_le_mul hn1 hn1) le_rfl
        omega
      obtain ⟨δ, β, hδ, hsf⟩ := ih _ hlt w hw0 rfl
      exact ⟨δ, ϖ * β, by rw [hw, hδ]; ring, hsf⟩
    · push Not at hex
      exact ⟨z, 1, by ring, hex⟩

/-- Every `z ≠ 0` is `δ β²` with `δ` squarefree. -/
theorem exists_squarefree_mul_sq {z : GaussianInt} (hz : z ≠ 0) :
    ∃ δ β : GaussianInt, z = δ * β ^ 2 ∧ Squarefree δ := by
  obtain ⟨δ, β, h, hsf⟩ := exists_sq_free_aux _ z hz rfl
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at h
    exact hz h
  refine ⟨δ, β, h, (squarefree_iff_irreducible_sq_not_dvd_of_ne_zero hδ).mpr ?_⟩
  intro x hx hxx
  exact hsf x hx.prime (by rw [sq]; exact hxx)

theorem not_sq_dvd_of_squarefree {δ ϖ : GaussianInt} (hsf : Squarefree δ) (hϖ : Prime ϖ) :
    ¬ϖ ^ 2 ∣ δ :=
  fun h => hϖ.not_isUnit (hsf ϖ (by rw [← sq]; exact h))

theorem multiplicity_mul_eq {ϖ a b : GaussianInt} (hϖ : Prime ϖ) (ha : a ≠ 0) (hb : b ≠ 0) :
    multiplicity ϖ (a * b) = multiplicity ϖ a + multiplicity ϖ b :=
  multiplicity_mul hϖ (FiniteMultiplicity.of_prime_left hϖ (mul_ne_zero ha hb))

theorem multiplicity_pow_eq {ϖ a : GaussianInt} (hϖ : Prime ϖ) (ha : a ≠ 0) (k : ℕ) :
    multiplicity ϖ (a ^ k) = k * multiplicity ϖ a := by
  apply multiplicity_eq_of_emultiplicity_eq_some
  rw [Nat.cast_mul, emultiplicity_pow hϖ,
    (FiniteMultiplicity.of_prime_left hϖ ha).emultiplicity_eq_multiplicity]

/-- In `z = δ β²` with `δ` squarefree, a Gaussian prime divides `δ` exactly when its exponent in
`z` is odd. -/
theorem dvd_iff_odd_of_eq_mul_sq {z δ β ϖ : GaussianInt} (hz : z ≠ 0) (hzδ : z = δ * β ^ 2)
    (hsf : Squarefree δ) (hϖ : Prime ϖ) : ϖ ∣ δ ↔ Odd (multiplicity ϖ z) := by
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hzδ
    exact hz hzδ
  have hβ : β ≠ 0 := by
    rintro rfl
    rw [zero_pow two_ne_zero, mul_zero] at hzδ
    exact hz hzδ
  have hE : multiplicity ϖ z = multiplicity ϖ δ + 2 * multiplicity ϖ β := by
    rw [hzδ, multiplicity_mul_eq hϖ hδ (pow_ne_zero 2 hβ), multiplicity_pow_eq hϖ hβ]
  have hlt : multiplicity ϖ δ < 2 :=
    (FiniteMultiplicity.of_prime_left hϖ hδ).multiplicity_lt_iff_not_dvd.mpr
      (not_sq_dvd_of_squarefree hsf hϖ)
  rw [← dvd_iff_multiplicity_pos, hE, Nat.odd_iff]
  omega

/-- `δ` is determined by `z` up to a unit: two decompositions `z = δ β² = δ' β'²` with `δ`, `δ'`
squarefree have `δ`, `δ'` associated. With (d), `δ` is determined up to sign once its unit class
(`1` or `i`) is fixed. -/
theorem associated_of_eq_mul_sq {z δ β δ' β' : GaussianInt} (hz : z ≠ 0) (h : z = δ * β ^ 2)
    (hsf : Squarefree δ) (h' : z = δ' * β' ^ 2) (hsf' : Squarefree δ') : Associated δ δ' := by
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at h
    exact hz h
  have hδ' : δ' ≠ 0 := by
    rintro rfl
    rw [zero_mul] at h'
    exact hz h'
  have key : ∀ ϖ : GaussianInt, Prime ϖ → emultiplicity ϖ δ = emultiplicity ϖ δ' := by
    intro ϖ hϖ
    have e := (dvd_iff_odd_of_eq_mul_sq hz h hsf hϖ).trans
      (dvd_iff_odd_of_eq_mul_sq hz h' hsf' hϖ).symm
    have l1 : multiplicity ϖ δ < 2 :=
      (FiniteMultiplicity.of_prime_left hϖ hδ).multiplicity_lt_iff_not_dvd.mpr
        (not_sq_dvd_of_squarefree hsf hϖ)
    have l2 : multiplicity ϖ δ' < 2 :=
      (FiniteMultiplicity.of_prime_left hϖ hδ').multiplicity_lt_iff_not_dvd.mpr
        (not_sq_dvd_of_squarefree hsf' hϖ)
    rw [← dvd_iff_multiplicity_pos, ← dvd_iff_multiplicity_pos] at e
    rw [(FiniteMultiplicity.of_prime_left hϖ hδ).emultiplicity_eq_multiplicity,
      (FiniteMultiplicity.of_prime_left hϖ hδ').emultiplicity_eq_multiplicity]
    have heq : multiplicity ϖ δ = multiplicity ϖ δ' := by
      rcases Nat.eq_zero_or_pos (multiplicity ϖ δ) with h0 | h0
      · have h0' : ¬0 < multiplicity ϖ δ' := fun hp => by
          have := e.mpr hp
          omega
        omega
      · have := e.mp h0
        omega
    rw [heq]
  apply associated_of_dvd_dvd
  · exact (UniqueFactorizationMonoid.dvd_iff_emultiplicity_le hδ).mpr fun ϖ hϖ => (key ϖ hϖ).le
  · exact (UniqueFactorizationMonoid.dvd_iff_emultiplicity_le hδ').mpr fun ϖ hϖ => (key ϖ hϖ).ge

/-! ### The Lemma of `GAUSS_DESCENT.md` §1 for one form

Hypotheses common to the five theorems below: `z ≠ 0`, `k² N(z) = c r²` (`k ≠ 0`), `z = δ β²`
with `δ` squarefree, and `R` such that every Gaussian prime dividing both `z` and `z̄` divides
`R` (the resultant step; for the five forms this is `support_*`, restated below as
`alpha0_resultant` and the four others). -/

/-- Inert primes: a rational integer `q` that is a Gaussian prime divides `δ` only if it divides
`R`. -/
theorem delta_inert {z δ β R : GaussianInt} (hzδ : z = δ * β ^ 2)
    (hR : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ϖ ∣ star z → ϖ ∣ R) {q : ℤ}
    (hq : Prime (q : GaussianInt)) (hd : (q : GaussianInt) ∣ δ) : (q : GaussianInt) ∣ R := by
  have h1 : (q : GaussianInt) ∣ z := hd.trans ⟨β ^ 2, hzδ⟩
  exact hR _ hq h1 (intCast_dvd_star h1)

/-- Split primes, `v_p(c)` odd: exactly one of `π`, `π̄` divides `δ`. -/
theorem delta_split_odd {π z δ β : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℤ} (hp : (p : GaussianInt) = π * star π) (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hzδ : z = δ * β ^ 2) (hsf : Squarefree δ)
    (hc : Odd (multiplicity p c)) : (π ∣ δ ↔ ¬star π ∣ δ) := by
  rw [dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hπ, dvd_iff_odd_of_eq_mul_sq hz hzδ hsf (prime_star hπ)]
  exact split_odd hπ hna hp hz hk hN hc

/-- Split primes, `v_p(c)` even: `π` divides `δ` exactly when `π̄` does. -/
theorem delta_split_even {π z δ β : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π))
    {p : ℤ} (hp : (p : GaussianInt) = π * star π) (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hzδ : z = δ * β ^ 2) (hsf : Squarefree δ)
    (hc : Even (multiplicity p c)) : (π ∣ δ ↔ star π ∣ δ) := by
  rw [dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hπ, dvd_iff_odd_of_eq_mul_sq hz hzδ hsf (prime_star hπ)]
  exact split_even hπ hna hp hz hk hN hc

/-- If `π` and `π̄` both divide `δ`, then `π` divides `R`. -/
theorem delta_both {π z δ β R : GaussianInt} (hπ : Prime π) (hz : z ≠ 0) (hzδ : z = δ * β ^ 2)
    (hsf : Squarefree δ) (hR : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ϖ ∣ star z → ϖ ∣ R)
    (h1 : π ∣ δ) (h2 : star π ∣ δ) : π ∣ R := by
  rw [dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hπ] at h1
  rw [dvd_iff_odd_of_eq_mul_sq hz hzδ hsf (prime_star hπ)] at h2
  obtain ⟨d1, d2⟩ := dvd_and_dvd_star_of_odd_odd h1 h2
  exact hR π hπ d1 d2

/-- The prime above 2: `1 + i` divides `δ` exactly when `v_2(c)` is odd. -/
theorem delta_two {z δ β : GaussianInt} (hz : z ≠ 0) {k c r : ℤ} (hk : k ≠ 0)
    (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hzδ : z = δ * β ^ 2) (hsf : Squarefree δ) :
    onePlusI ∣ δ ↔ Odd (multiplicity (2 : ℤ) c) := by
  rw [dvd_iff_odd_of_eq_mul_sq hz hzδ hsf prime_onePlusI, Nat.odd_iff, Nat.odd_iff]
  have E := multiplicity_onePlusI hz hk hN
  omega

/-- A Gaussian prime dividing `δ` divides `R`, or has odd exponent in `c` (in `ℤ[i]`). -/
theorem delta_support {ϖ z δ β R : GaussianInt} (hϖ : Prime ϖ) (hz : z ≠ 0) {k c r : ℤ}
    (hk : k ≠ 0) (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hzδ : z = δ * β ^ 2)
    (hsf : Squarefree δ) (hR : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ z → ϖ ∣ star z → ϖ ∣ R)
    (hd : ϖ ∣ δ) : ϖ ∣ R ∨ Odd (multiplicity ϖ (c : GaussianInt)) := by
  rw [dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hϖ] at hd
  rcases Nat.even_or_odd (multiplicity ϖ (c : GaussianInt)) with hc | hc
  · left
    exact hR ϖ hϖ (dvd_of_multiplicity_pos hd.pos) (dvd_star_of_odd hϖ hz hk hN hd hc)
  · right
    exact hc

/-! ### The five forms: both halves together -/

/-- `i`. -/
def gi : GaussianInt := ⟨0, 1⟩

theorem gi_mul_gi : gi * gi = -1 := by decide

private theorem cast_hab {a b u v : ℤ} (hab : a * u + b * v = 1) :
    (a : GaussianInt) * u + (b : GaussianInt) * v = 1 := by
  have h := congrArg (fun x : ℤ => (x : GaussianInt)) hab
  push_cast at h
  exact h

/-- If `k² N(z) = c r²` and `v_ϖ(c)` is even, a Gaussian prime with odd exponent in `z` divides
both `z` and `z̄`. -/
theorem dvd_and_dvd_star {ϖ z : GaussianInt} (hϖ : Prime ϖ) (hz : z ≠ 0) {k c r : ℤ}
    (hk : k ≠ 0) (hN : k ^ 2 * Zsqrtd.norm z = c * r ^ 2) (hodd : Odd (multiplicity ϖ z))
    (hc : Even (multiplicity ϖ (c : GaussianInt))) : ϖ ∣ z ∧ ϖ ∣ star z :=
  ⟨dvd_of_multiplicity_pos hodd.pos, dvd_star_of_odd hϖ hz hk hN hodd hc⟩

theorem even_multiplicity_one {ϖ : GaussianInt} (hϖ : Prime ϖ) :
    Even (multiplicity ϖ ((1 : ℤ) : GaussianInt)) := by
  rw [Int.cast_one, multiplicity_of_one_right hϖ.not_isUnit]
  exact ⟨0, rfl⟩

theorem even_multiplicity_two' {ϖ : GaussianInt} (hϖ : Prime ϖ) :
    Even (multiplicity ϖ ((2 : ℤ) : GaussianInt)) := by
  rw [Int.cast_ofNat]
  exact even_multiplicity_two hϖ

theorem multiplicity_two_one : multiplicity (2 : ℤ) 1 = 0 :=
  multiplicity_of_one_right Int.prime_two.not_isUnit

theorem multiplicity_two_two : multiplicity (2 : ℤ) 2 = 1 := by
  apply multiplicity_eq_of_emultiplicity_eq_some
  have := emultiplicity_pow_self_of_prime Int.prime_two 1
  rw [pow_one] at this
  exact_mod_cast this

/-- At a split prime `p = π π̄`, the parity of `v_p(c)` is that of `v_π(c)` in `ℤ[i]`. -/
theorem even_multiplicity_of_split {π : GaussianInt} (hπ : Prime π)
    (hna : ¬Associated π (star π)) {p : ℤ} (hp : (p : GaussianInt) = π * star π) {c : ℤ}
    (hc : Even (multiplicity π (c : GaussianInt))) : Even (multiplicity p c) := by
  rwa [← multiplicity_intCast_of_split hπ hna hp]

/-- The resultant step for `α0 = mv + inu` at a coprime pair (`support_alpha0`). -/
theorem alpha0_resultant {m n u v a b : ℤ} (hab : a * u + b * v = 1) {ϖ : GaussianInt}
    (h1 : ϖ ∣ (⟨m * v, n * u⟩ : GaussianInt)) (h2 : ϖ ∣ star (⟨m * v, n * u⟩ : GaussianInt)) :
    ϖ ∣ ((2 * m * n : ℤ) : GaussianInt) := by
  have ez : (⟨m * v, n * u⟩ : GaussianInt) = (m : GaussianInt) * v + gi * n * u := by
    ext <;> simp [gi]
  have es : star (⟨m * v, n * u⟩ : GaussianInt) = (m : GaussianInt) * v - gi * n * u := by
    ext <;> simp [gi]
  rw [ez] at h1
  rw [es] at h2
  have := support_alpha0 gi (m : GaussianInt) n u v a b ϖ gi_mul_gi (cast_hab hab) h1 h2
  push_cast
  exact this

/-- The resultant step for `α8 = nv + imu` (`support_alpha8`). -/
theorem alpha8_resultant {m n u v a b : ℤ} (hab : a * u + b * v = 1) {ϖ : GaussianInt}
    (h1 : ϖ ∣ (⟨n * v, m * u⟩ : GaussianInt)) (h2 : ϖ ∣ star (⟨n * v, m * u⟩ : GaussianInt)) :
    ϖ ∣ ((2 * m * n : ℤ) : GaussianInt) := by
  have ez : (⟨n * v, m * u⟩ : GaussianInt) = (n : GaussianInt) * v + gi * m * u := by
    ext <;> simp [gi]
  have es : star (⟨n * v, m * u⟩ : GaussianInt) = (n : GaussianInt) * v - gi * m * u := by
    ext <;> simp [gi]
  rw [ez] at h1
  rw [es] at h2
  have := support_alpha8 gi (m : GaussianInt) n u v a b ϖ gi_mul_gi (cast_hab hab) h1 h2
  push_cast
  exact this

/-- The resultant step for `γ4 = u + iv` (`support_gamma4`). -/
theorem gamma4_resultant {u v a b : ℤ} (hab : a * u + b * v = 1) {ϖ : GaussianInt}
    (h1 : ϖ ∣ (⟨u, v⟩ : GaussianInt)) (h2 : ϖ ∣ star (⟨u, v⟩ : GaussianInt)) : ϖ ∣ 2 := by
  have ez : (⟨u, v⟩ : GaussianInt) = (u : GaussianInt) + gi * v := by
    ext <;> simp [gi]
  have es : star (⟨u, v⟩ : GaussianInt) = (u : GaussianInt) - gi * v := by
    ext <;> simp [gi]
  rw [ez] at h1
  rw [es] at h2
  exact support_gamma4 gi (u : GaussianInt) v a b ϖ gi_mul_gi (cast_hab hab) h1 h2

/-- The resultant step for `γL = (m + in)u − i(m − in)v = (mu − nv) + i(nu − mv)`
(`support_gammaL`). -/
theorem gammaL_resultant {m n u v a b : ℤ} (hab : a * u + b * v = 1) {ϖ : GaussianInt}
    (h1 : ϖ ∣ (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt))
    (h2 : ϖ ∣ star (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt)) :
    ϖ ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) := by
  have ez : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) =
      ((m : GaussianInt) + gi * n) * u - gi * ((m : GaussianInt) - gi * n) * v := by
    ext <;> simp [gi]
  have es : star (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) =
      ((m : GaussianInt) - gi * n) * u + gi * ((m : GaussianInt) + gi * n) * v := by
    ext <;> simp [gi] <;> ring
  rw [ez] at h1
  rw [es] at h2
  have := support_gammaL gi (m : GaussianInt) n u v a b ϖ gi_mul_gi (cast_hab hab) h1 h2
  push_cast
  exact this

/-- The resultant step for `γU = (m + in)u + i(m − in)v = (mu + nv) + i(nu + mv)`
(`support_gammaU`). -/
theorem gammaU_resultant {m n u v a b : ℤ} (hab : a * u + b * v = 1) {ϖ : GaussianInt}
    (h1 : ϖ ∣ (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt))
    (h2 : ϖ ∣ star (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt)) :
    ϖ ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) := by
  have ez : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) =
      ((m : GaussianInt) + gi * n) * u + gi * ((m : GaussianInt) - gi * n) * v := by
    ext <;> simp [gi]
  have es : star (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) =
      ((m : GaussianInt) - gi * n) * u - gi * ((m : GaussianInt) + gi * n) * v := by
    ext
    · simp [gi]
    · simp [gi]
      ring
  rw [ez] at h1
  rw [es] at h2
  have := support_gammaU gi (m : GaussianInt) n u v a b ϖ gi_mul_gi (cast_hab hab) h1 h2
  push_cast
  exact this

/-- `α0 = mv + inu`. At a coprime pair (`au + bv = 1`) with `N(α0) = m²v² + n²u²` a square, a
Gaussian prime with odd exponent in `α0` divides `2mn`. -/
theorem alpha0_odd_dvd {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * v, n * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨m * v, n * u⟩ : GaussianInt) = r ^ 2) {ϖ : GaussianInt} (hϖ : Prime ϖ)
    (hodd : Odd (multiplicity ϖ (⟨m * v, n * u⟩ : GaussianInt))) :
    ϖ ∣ ((2 * m * n : ℤ) : GaussianInt) := by
  have hN1 : (1 : ℤ) ^ 2 * Zsqrtd.norm (⟨m * v, n * u⟩ : GaussianInt) = 1 * r ^ 2 := by
    rw [hN]; ring
  obtain ⟨h1, h2⟩ := dvd_and_dvd_star hϖ hz one_ne_zero hN1 hodd (even_multiplicity_one hϖ)
  exact alpha0_resultant hab h1 h2

/-- `α8 = nv + imu`. At a coprime pair with `N(α8)` a square, a Gaussian prime with odd exponent
in `α8` divides `2mn`. -/
theorem alpha8_odd_dvd {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨n * v, m * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨n * v, m * u⟩ : GaussianInt) = r ^ 2) {ϖ : GaussianInt} (hϖ : Prime ϖ)
    (hodd : Odd (multiplicity ϖ (⟨n * v, m * u⟩ : GaussianInt))) :
    ϖ ∣ ((2 * m * n : ℤ) : GaussianInt) := by
  have hN1 : (1 : ℤ) ^ 2 * Zsqrtd.norm (⟨n * v, m * u⟩ : GaussianInt) = 1 * r ^ 2 := by
    rw [hN]; ring
  obtain ⟨h1, h2⟩ := dvd_and_dvd_star hϖ hz one_ne_zero hN1 hodd (even_multiplicity_one hϖ)
  exact alpha8_resultant hab h1 h2

/-- `γ4 = u + iv`. At a coprime pair with `C · N(γ4)` a square (`C = 2S`, `S = m² + n²`, in the
system), a Gaussian prime with odd exponent in `γ4` divides `2` or `C`. -/
theorem gamma4_odd_dvd {u v a b C s : ℤ} (hab : a * u + b * v = 1) (hC : C ≠ 0)
    (hz : (⟨u, v⟩ : GaussianInt) ≠ 0) (hN : C * Zsqrtd.norm (⟨u, v⟩ : GaussianInt) = s ^ 2)
    {ϖ : GaussianInt} (hϖ : Prime ϖ) (hodd : Odd (multiplicity ϖ (⟨u, v⟩ : GaussianInt))) :
    ϖ ∣ 2 ∨ ϖ ∣ (C : GaussianInt) := by
  have hN1 : C ^ 2 * Zsqrtd.norm (⟨u, v⟩ : GaussianInt) = C * s ^ 2 := by
    rw [← hN]; ring
  rcases Nat.even_or_odd (multiplicity ϖ (C : GaussianInt)) with hc | hc
  · left
    obtain ⟨h1, h2⟩ := dvd_and_dvd_star hϖ hz hC hN1 hodd hc
    exact gamma4_resultant hab h1 h2
  · right
    exact dvd_of_multiplicity_pos hc.pos

/-- `γL`. At a coprime pair with `2 N(γL)` a square, a Gaussian prime with odd exponent in `γL`
divides `2(m² − n²)`. -/
theorem gammaL_odd_dvd {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = s ^ 2)
    {ϖ : GaussianInt} (hϖ : Prime ϖ)
    (hodd : Odd (multiplicity ϖ (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt))) :
    ϖ ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) := by
  have hN1 : (2 : ℤ) ^ 2 * Zsqrtd.norm (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) =
      2 * s ^ 2 := by
    rw [← hN]; ring
  obtain ⟨h1, h2⟩ := dvd_and_dvd_star hϖ hz two_ne_zero hN1 hodd (even_multiplicity_two' hϖ)
  exact gammaL_resultant hab h1 h2

/-- `γU`. At a coprime pair with `2 N(γU)` a square, a Gaussian prime with odd exponent in `γU`
divides `2(m² − n²)`. -/
theorem gammaU_odd_dvd {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = s ^ 2)
    {ϖ : GaussianInt} (hϖ : Prime ϖ)
    (hodd : Odd (multiplicity ϖ (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt))) :
    ϖ ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) := by
  have hN1 : (2 : ℤ) ^ 2 * Zsqrtd.norm (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) =
      2 * s ^ 2 := by
    rw [← hN]; ring
  obtain ⟨h1, h2⟩ := dvd_and_dvd_star hϖ hz two_ne_zero hN1 hodd (even_multiplicity_two' hϖ)
  exact gammaU_resultant hab h1 h2

/-! ### Step 2 of `SECOND_DESCENT_CHAIN.md`, form by form, in terms of `δ` -/

/-- **Step 2 for `α0`.** At a coprime pair with `N(α0)` a square, write `α0 = δ0 β0²` with `δ0`
squarefree. Every Gaussian prime dividing `δ0` divides `2mn`, `1 + i` does not divide `δ0`, and at a
split prime `p = π π̄`, `π` divides `δ0` exactly when `π̄` does. -/
theorem alpha0_delta {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * v, n * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨m * v, n * u⟩ : GaussianInt) = r ^ 2) {δ β : GaussianInt}
    (hzδ : (⟨m * v, n * u⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ δ → ϖ ∣ ((2 * m * n : ℤ) : GaussianInt)) ∧
      ¬onePlusI ∣ δ ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ)) := by
  have hN1 : (1 : ℤ) ^ 2 * Zsqrtd.norm (⟨m * v, n * u⟩ : GaussianInt) = 1 * r ^ 2 := by
    rw [hN]; ring
  refine ⟨fun ϖ hϖ hd => ?_, ?_, fun π hπ hna p hp => ?_⟩
  · exact alpha0_odd_dvd hab hz hN hϖ ((dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hϖ).mp hd)
  · rw [delta_two hz one_ne_zero hN1 hzδ hsf, multiplicity_two_one]
    decide
  · exact delta_split_even hπ hna hp hz one_ne_zero hN1 hzδ hsf
      (even_multiplicity_of_split hπ hna hp (even_multiplicity_one hπ))

/-- **Step 2 for `α8`.** As for `α0`. -/
theorem alpha8_delta {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨n * v, m * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨n * v, m * u⟩ : GaussianInt) = r ^ 2) {δ β : GaussianInt}
    (hzδ : (⟨n * v, m * u⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ δ → ϖ ∣ ((2 * m * n : ℤ) : GaussianInt)) ∧
      ¬onePlusI ∣ δ ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ)) := by
  have hN1 : (1 : ℤ) ^ 2 * Zsqrtd.norm (⟨n * v, m * u⟩ : GaussianInt) = 1 * r ^ 2 := by
    rw [hN]; ring
  refine ⟨fun ϖ hϖ hd => ?_, ?_, fun π hπ hna p hp => ?_⟩
  · exact alpha8_odd_dvd hab hz hN hϖ ((dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hϖ).mp hd)
  · rw [delta_two hz one_ne_zero hN1 hzδ hsf, multiplicity_two_one]
    decide
  · exact delta_split_even hπ hna hp hz one_ne_zero hN1 hzδ hsf
      (even_multiplicity_of_split hπ hna hp (even_multiplicity_one hπ))

/-- **Step 2 for `γL`.** At a coprime pair with `2 N(γL)` a square, write `γL = δL βL²` with `δL`
squarefree. Every Gaussian prime dividing `δL` divides `2(m² − n²)`, `1 + i` divides `δL`, and at a
split prime `p = π π̄`, `π` divides `δL` exactly when `π̄` does. -/
theorem gammaL_delta {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = δ * β ^ 2)
    (hsf : Squarefree δ) :
    (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ δ → ϖ ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt)) ∧
      onePlusI ∣ δ ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ)) := by
  have hN1 : (2 : ℤ) ^ 2 * Zsqrtd.norm (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) =
      2 * s ^ 2 := by
    rw [← hN]; ring
  refine ⟨fun ϖ hϖ hd => ?_, ?_, fun π hπ hna p hp => ?_⟩
  · exact gammaL_odd_dvd hab hz hN hϖ ((dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hϖ).mp hd)
  · rw [delta_two hz two_ne_zero hN1 hzδ hsf, multiplicity_two_two]
    exact odd_one
  · exact delta_split_even hπ hna hp hz two_ne_zero hN1 hzδ hsf
      (even_multiplicity_of_split hπ hna hp (even_multiplicity_two' hπ))

/-- **Step 2 for `γU`.** As for `γL`. -/
theorem gammaU_delta {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = δ * β ^ 2)
    (hsf : Squarefree δ) :
    (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ δ → ϖ ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt)) ∧
      onePlusI ∣ δ ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ)) := by
  have hN1 : (2 : ℤ) ^ 2 * Zsqrtd.norm (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) =
      2 * s ^ 2 := by
    rw [← hN]; ring
  refine ⟨fun ϖ hϖ hd => ?_, ?_, fun π hπ hna p hp => ?_⟩
  · exact gammaU_odd_dvd hab hz hN hϖ ((dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hϖ).mp hd)
  · rw [delta_two hz two_ne_zero hN1 hzδ hsf, multiplicity_two_two]
    exact odd_one
  · exact delta_split_even hπ hna hp hz two_ne_zero hN1 hzδ hsf
      (even_multiplicity_of_split hπ hna hp (even_multiplicity_two' hπ))

/-- **Step 2 for `γ4`.** At a coprime pair with `C · N(γ4)` a square (`C ≠ 0`; in the system
`C = 2S`), write `γ4 = δ4 β4²` with `δ4` squarefree. Every Gaussian prime dividing `δ4` divides
`2` or `C`; a rational integer that is a Gaussian prime (an inert prime) divides `δ4` only if it
divides `2`; `1 + i` divides `δ4` exactly when `v_2(C)` is odd; for a split prime `p = π π̄`,
exactly one of `π`, `π̄` divides `δ4` when `v_p(C)` is odd, and neither or both when it is even,
both only if `π ∣ 2`. -/
theorem gamma4_delta {u v a b C s : ℤ} (hab : a * u + b * v = 1) (hC : C ≠ 0)
    (hz : (⟨u, v⟩ : GaussianInt) ≠ 0) (hN : C * Zsqrtd.norm (⟨u, v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨u, v⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    (∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ δ → ϖ ∣ 2 ∨ ϖ ∣ (C : GaussianInt)) ∧
      (∀ q : ℤ, Prime (q : GaussianInt) → (q : GaussianInt) ∣ δ → (q : GaussianInt) ∣ 2) ∧
      (onePlusI ∣ δ ↔ Odd (multiplicity (2 : ℤ) C)) ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π →
        (Odd (multiplicity p C) → (π ∣ δ ↔ ¬star π ∣ δ)) ∧
        (Even (multiplicity p C) → (π ∣ δ ↔ star π ∣ δ)) ∧
        (π ∣ δ → star π ∣ δ → π ∣ 2)) := by
  have hN1 : C ^ 2 * Zsqrtd.norm (⟨u, v⟩ : GaussianInt) = C * s ^ 2 := by
    rw [← hN]; ring
  refine ⟨fun ϖ hϖ hd => ?_,
    fun q hq hd => delta_inert hzδ (fun ϖ _ h1 h2 => gamma4_resultant hab h1 h2) hq hd,
    delta_two hz hC hN1 hzδ hsf, fun π hπ hna p hp => ⟨?_, ?_, ?_⟩⟩
  · exact gamma4_odd_dvd hab hC hz hN hϖ ((dvd_iff_odd_of_eq_mul_sq hz hzδ hsf hϖ).mp hd)
  · exact delta_split_odd hπ hna hp hz hC hN1 hzδ hsf
  · exact delta_split_even hπ hna hp hz hC hN1 hzδ hsf
  · exact delta_both hπ hz hzδ hsf (fun ϖ _ h1 h2 => gamma4_resultant hab h1 h2)

/-! ### The three kinds of Gaussian prime, and the sets `D_j` prime by prime -/

/-- `i`, a unit. -/
def posI : GaussianIntˣ := ⟨⟨0, 1⟩, ⟨0, -1⟩, by decide, by decide⟩

/-- The units of `ℤ[i]` are `±1, ±i`. -/
theorem units_cases {w : GaussianInt} (hw : IsUnit w) : w = 1 ∨ w = -1 ∨ w = gi ∨ w = -gi := by
  have hn := (Zsqrtd.norm_eq_one_iff' (by norm_num) w).mpr hw
  obtain ⟨x, y⟩ := w
  rw [Zsqrtd.norm_def] at hn
  simp only at hn
  have h0 : x = 0 ∨ y = 0 := by
    by_contra h
    push Not at h
    nlinarith [mul_self_pos.mpr h.1, mul_self_pos.mpr h.2]
  rcases h0 with rfl | rfl
  · have hy : y * y = 1 := by linear_combination hn
    rcases mul_self_eq_one_iff.mp hy with rfl | rfl
    · right; right; left; decide
    · right; right; right; decide
  · have hx : x * x = 1 := by linear_combination hn
    rcases mul_self_eq_one_iff.mp hx with rfl | rfl
    · left; decide
    · right; left; decide

/-- A Gaussian prime divides a rational prime. -/
theorem exists_nat_prime_dvd {ϖ : GaussianInt} (hϖ : Prime ϖ) :
    ∃ p : ℕ, p.Prime ∧ ϖ ∣ (p : GaussianInt) := by
  have key : ∀ N : ℕ, ϖ ∣ (N : GaussianInt) → N ≠ 0 →
      ∃ p : ℕ, p.Prime ∧ ϖ ∣ (p : GaussianInt) := by
    intro N
    induction N using Nat.strong_induction_on with
    | _ N ih =>
      intro hd hN
      by_cases h1 : N = 1
      · subst h1
        rw [Nat.cast_one] at hd
        exact absurd (isUnit_of_dvd_one hd) hϖ.not_isUnit
      · have hp := Nat.minFac_prime h1
        obtain ⟨M, hM⟩ := Nat.minFac_dvd N
        have hM0 : M ≠ 0 := by
          rintro rfl
          rw [mul_zero] at hM
          exact hN hM
        have hlt : M < N := by
          have h2 := hp.two_le
          have h3 := Nat.pos_of_ne_zero hM0
          rw [hM]
          nlinarith
        rw [hM, Nat.cast_mul] at hd
        rcases hϖ.dvd_or_dvd hd with h | h
        · exact ⟨_, hp, h⟩
        · exact ih M hlt h hM0
  have hn : (ϖ.norm.natAbs : GaussianInt) = ϖ * star ϖ := by
    rw [GaussianInt.natCast_natAbs_norm, Zsqrtd.norm_eq_mul_conj]
  apply key ϖ.norm.natAbs ⟨star ϖ, hn⟩
  rw [Ne, Int.natAbs_eq_zero, GaussianInt.norm_eq_zero]
  exact hϖ.ne_zero

private theorem not_prime_mul_self (x : ℤ) {p : ℕ} (hp : p.Prime) (h : x * x = p) : False := by
  have h' : x.natAbs * x.natAbs = p := by
    have := congrArg Int.natAbs h
    rwa [Int.natAbs_mul, Int.natAbs_natCast] at this
  rw [← h'] at hp
  rcases Nat.prime_mul_iff.mp hp with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [h2] at h1
    exact Nat.not_prime_one h1
  · rw [h2] at h1
    exact Nat.not_prime_one h1

private theorem eq_one_of_two_mul_self (x : ℤ) {p : ℕ} (hp : p.Prime) (h : 2 * (x * x) = p) :
    x = 1 ∨ x = -1 := by
  have h' : 2 * (x.natAbs * x.natAbs) = p := by
    have := congrArg Int.natAbs h
    rwa [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast] at this
  rw [← h'] at hp
  rcases Nat.prime_mul_iff.mp hp with ⟨-, h2⟩ | ⟨-, h2⟩
  · have h1 : x.natAbs = 1 := Nat.eq_one_of_mul_eq_one_right h2
    rcases Int.natAbs_eq x with hx | hx
    · left; rw [hx, h1]; rfl
    · right; rw [hx, h1]; rfl
  · omega

/-- A Gaussian prime of prime norm associated to its conjugate is associated to `1 + i`. -/
theorem associated_onePlusI_of_associated_star {ϖ : GaussianInt} {p : ℕ} (hp : p.Prime)
    (hn : ϖ.norm = p) (ha : Associated ϖ (star ϖ)) : Associated ϖ onePlusI := by
  obtain ⟨u, hu⟩ := ha
  obtain ⟨x, y⟩ := ϖ
  rw [Zsqrtd.norm_def] at hn
  simp only at hn
  have hre := congrArg Zsqrtd.re hu
  have him := congrArg Zsqrtd.im hu
  rcases units_cases u.isUnit with h | h | h | h <;> rw [h] at hre him <;>
    simp [gi] at hre him
  · -- `u = 1`: `y = 0`
    have hy : y = 0 := by linarith
    subst hy
    exact absurd (by linear_combination hn) (fun h => not_prime_mul_self x hp h)
  · -- `u = −1`: `x = 0`
    have hx : x = 0 := by linarith
    subst hx
    exact absurd (by linear_combination hn) (fun h => not_prime_mul_self y hp h)
  · -- `u = i`: `y = −x`
    have hy : y = -x := by linarith
    subst hy
    rcases eq_one_of_two_mul_self x hp (by linear_combination hn) with rfl | rfl
    · exact ⟨posI, by decide⟩
    · exact ⟨negI, by decide⟩
  · -- `u = −i`: `y = x`
    have hy : x = y := by linarith
    subst hy
    rcases eq_one_of_two_mul_self x hp (by linear_combination hn) with rfl | rfl
    · exact Associated.refl _
    · exact ⟨-1, by decide⟩

/-- **The three kinds of Gaussian prime.** Every Gaussian prime `ϖ` is associated to `1 + i`, or
to a rational prime `q ≡ 3 mod 4` (inert), or satisfies `p = ϖ ϖ̄` for a rational prime `p` with
`ϖ` not associated to `ϖ̄` (split). -/
theorem prime_cases {ϖ : GaussianInt} (hϖ : Prime ϖ) :
    Associated ϖ onePlusI ∨
      (∃ q : ℕ, q.Prime ∧ q % 4 = 3 ∧ Associated ϖ ((q : ℤ) : GaussianInt)) ∨
      (∃ p : ℕ, p.Prime ∧ ((p : ℤ) : GaussianInt) = ϖ * star ϖ ∧ ¬Associated ϖ (star ϖ)) := by
  obtain ⟨p, hp, w, hw⟩ := exists_nat_prime_dvd hϖ
  have hn := congrArg Zsqrtd.norm hw
  rw [Zsqrtd.norm_mul, Zsqrtd.norm_natCast] at hn
  have hn' : p * p = ϖ.norm.natAbs * w.norm.natAbs := by
    have := congrArg Int.natAbs hn
    rwa [Int.natAbs_mul, Int.natAbs_mul, Int.natAbs_natCast] at this
  have hϖ1 : ϖ.norm.natAbs ≠ 1 := fun h => hϖ.not_isUnit (Zsqrtd.norm_eq_one_iff.mp h)
  have hdvd : ϖ.norm.natAbs ∣ p ^ 2 := ⟨w.norm.natAbs, by rw [sq, hn']⟩
  obtain ⟨j, hj, hje⟩ := (Nat.dvd_prime_pow hp).mp hdvd
  interval_cases j
  · rw [pow_zero] at hje
    exact absurd hje hϖ1
  · rw [pow_one] at hje
    have hnorm : ϖ.norm = p := by
      rw [← GaussianInt.abs_natCast_norm ϖ, hje]
    have hpn : ((p : ℤ) : GaussianInt) = ϖ * star ϖ := by
      rw [← hnorm, Zsqrtd.norm_eq_mul_conj]
    by_cases ha : Associated ϖ (star ϖ)
    · exact Or.inl (associated_onePlusI_of_associated_star hp hnorm ha)
    · exact Or.inr (Or.inr ⟨p, hp, hpn, ha⟩)
  · have hw1 : w.norm.natAbs = 1 := by
      rw [hje, sq] at hn'
      have hp0 : 0 < p * p := Nat.mul_pos hp.pos hp.pos
      have h2 : p * p * 1 = p * p * w.norm.natAbs := by rw [mul_one]; exact hn'
      exact (Nat.eq_of_mul_eq_mul_left hp0 h2).symm
    have hwu : IsUnit w := Zsqrtd.norm_eq_one_iff.mp hw1
    have hass : Associated ϖ (p : GaussianInt) := ⟨hwu.unit, by rw [IsUnit.unit_spec, hw]⟩
    have hpp : Prime (p : GaussianInt) := hass.prime hϖ
    have : Fact p.Prime := ⟨hp⟩
    have h3 := GaussianInt.mod_four_eq_three_of_nat_prime_of_prime p hpp
    exact Or.inr (Or.inl ⟨p, hp, h3, by rw [Int.cast_natCast]; exact hass⟩)

/-- A factor `π` of a split prime does not divide `2`. -/
theorem split_not_dvd_two {π : GaussianInt} (hπ : Prime π) (hna : ¬Associated π (star π)) :
    ¬π ∣ 2 := by
  intro h
  have h1 : π ∣ onePlusI := hπ.dvd_of_dvd_pow (h.trans associated_sq_onePlusI_two.symm.dvd)
  have h2 : Associated π onePlusI := hπ.associated_of_dvd prime_onePlusI h1
  have h3 : Associated (star π) (star onePlusI) := h2.map (starMulAut (R := GaussianInt))
  exact hna (h2.trans (associated_star_onePlusI.trans h3.symm))

/-- An inert rational prime does not divide `2` in `ℤ[i]`. -/
theorem inert_not_dvd_two {q : ℕ} (hq3 : q % 4 = 3) : ¬((q : ℤ) : GaussianInt) ∣ 2 := by
  intro h
  have h' : ((q : ℤ) : GaussianInt) ∣ ((2 : ℤ) : GaussianInt) := by
    rw [Int.cast_ofNat]; exact h
  rw [Zsqrtd.intCast_dvd_intCast] at h'
  have := Int.le_of_dvd (by norm_num) h'
  omega

/-- If an inert prime `q` divides `2 n` in `ℤ[i]`, then `q ∣ n` in `ℤ`. -/
theorem inert_dvd_of_dvd_two_mul {q : ℕ} (hq : q.Prime) (hq3 : q % 4 = 3) {n : ℤ}
    (h : ((q : ℤ) : GaussianInt) ∣ ((2 * n : ℤ) : GaussianInt)) : (q : ℤ) ∣ n := by
  rw [Zsqrtd.intCast_dvd_intCast] at h
  rcases (Nat.prime_iff_prime_int.mp hq).dvd_or_dvd h with h2 | h2
  · have := Int.le_of_dvd (by norm_num) h2
    omega
  · exact h2

/-- If a factor `π` of a split prime `p = π π̄` divides `2 n` in `ℤ[i]`, then `p ∣ n` in `ℤ`. -/
theorem split_dvd_of_dvd_two_mul {π : GaussianInt} (hπ : Prime π)
    (hna : ¬Associated π (star π)) {p : ℤ} (hp : (p : GaussianInt) = π * star π) {n : ℤ}
    (h : π ∣ ((2 * n : ℤ) : GaussianInt)) : p ∣ n := by
  rw [Int.cast_mul, Int.cast_ofNat] at h
  rcases hπ.dvd_or_dvd h with h2 | h2
  · exact absurd h2 (split_not_dvd_two hπ hna)
  · have := (pow_dvd_intCast_iff_of_split hπ hna hp n 1).mp (by rw [pow_one]; exact h2)
    rwa [pow_one] at this

/-- **`D_0` prime by prime.** At a coprime pair with `N(α0)` a square and `α0 = δ0 β0²`, `δ0`
squarefree: `1 + i ∤ δ0`; an inert prime dividing `δ0` divides `mn`; at a split prime `p = π π̄`,
`π ∣ δ0 ↔ π̄ ∣ δ0`, and then `p ∣ mn`. By `prime_cases` these are all the Gaussian primes, so
`δ0` is a unit times a squarefree rational divisor of the odd part of `mn`, as `D_0` of
`GAUSS_DESCENT.md` §1 says. -/
theorem alpha0_D {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * v, n * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨m * v, n * u⟩ : GaussianInt) = r ^ 2) {δ β : GaussianInt}
    (hzδ : (⟨m * v, n * u⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    ¬onePlusI ∣ δ ∧
      (∀ q : ℕ, q.Prime → q % 4 = 3 → ((q : ℤ) : GaussianInt) ∣ δ → (q : ℤ) ∣ m * n) ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ) ∧ (π ∣ δ → p ∣ m * n)) := by
  obtain ⟨h1, h2, h3⟩ := alpha0_delta hab hz hN hzδ hsf
  refine ⟨h2, fun q hq hq3 hd => ?_, fun π hπ hna p hp => ⟨h3 π hπ hna p hp, fun hd => ?_⟩⟩
  · have hqp : Prime ((q : ℤ) : GaussianInt) := by
      have : Fact q.Prime := ⟨hq⟩
      exact prime_of_mod_four_eq_three q hq3
    have := h1 _ hqp hd
    rw [mul_assoc] at this
    exact inert_dvd_of_dvd_two_mul hq hq3 this
  · have := h1 π hπ hd
    rw [mul_assoc] at this
    exact split_dvd_of_dvd_two_mul hπ hna hp this

/-- **`D_8` prime by prime.** At a coprime pair with `N(α8)` a square and `α8 = δ8 β8²`, `δ8`
squarefree: as for `α0` (`alpha0_D`), with `δ8` in place of `δ0`. -/
theorem alpha8_D {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨n * v, m * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨n * v, m * u⟩ : GaussianInt) = r ^ 2) {δ β : GaussianInt}
    (hzδ : (⟨n * v, m * u⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    ¬onePlusI ∣ δ ∧
      (∀ q : ℕ, q.Prime → q % 4 = 3 → ((q : ℤ) : GaussianInt) ∣ δ → (q : ℤ) ∣ m * n) ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ) ∧ (π ∣ δ → p ∣ m * n)) := by
  obtain ⟨h1, h2, h3⟩ := alpha8_delta hab hz hN hzδ hsf
  refine ⟨h2, fun q hq hq3 hd => ?_, fun π hπ hna p hp => ⟨h3 π hπ hna p hp, fun hd => ?_⟩⟩
  · have hqp : Prime ((q : ℤ) : GaussianInt) := by
      have : Fact q.Prime := ⟨hq⟩
      exact prime_of_mod_four_eq_three q hq3
    have := h1 _ hqp hd
    rw [mul_assoc] at this
    exact inert_dvd_of_dvd_two_mul hq hq3 this
  · have := h1 π hπ hd
    rw [mul_assoc] at this
    exact split_dvd_of_dvd_two_mul hπ hna hp this

/-- **`D_L` prime by prime.** At a coprime pair with `2 N(γL)` a
square and `γL = δL βL²`, `δL` squarefree: `1 + i ∣ δL`; an inert prime dividing `δL` divides
`m² − n²`; at a split prime `p = π π̄`, `π ∣ δL ↔ π̄ ∣ δL`, and then `p ∣ m² − n²`. -/
theorem gammaL_D {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = δ * β ^ 2)
    (hsf : Squarefree δ) :
    onePlusI ∣ δ ∧
      (∀ q : ℕ, q.Prime → q % 4 = 3 → ((q : ℤ) : GaussianInt) ∣ δ → (q : ℤ) ∣ m ^ 2 - n ^ 2) ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π →
        (π ∣ δ ↔ star π ∣ δ) ∧ (π ∣ δ → p ∣ m ^ 2 - n ^ 2)) := by
  obtain ⟨h1, h2, h3⟩ := gammaL_delta hab hz hN hzδ hsf
  refine ⟨h2, fun q hq hq3 hd => ?_, fun π hπ hna p hp => ⟨h3 π hπ hna p hp, fun hd => ?_⟩⟩
  · have hqp : Prime ((q : ℤ) : GaussianInt) := by
      have : Fact q.Prime := ⟨hq⟩
      exact prime_of_mod_four_eq_three q hq3
    exact inert_dvd_of_dvd_two_mul hq hq3 (h1 _ hqp hd)
  · exact split_dvd_of_dvd_two_mul hπ hna hp (h1 π hπ hd)

/-- **`D_U` prime by prime**: as for `γL` (`gammaL_D`), with `γU = δU βU²` in place of `γL`. -/
theorem gammaU_D {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = δ * β ^ 2)
    (hsf : Squarefree δ) :
    onePlusI ∣ δ ∧
      (∀ q : ℕ, q.Prime → q % 4 = 3 → ((q : ℤ) : GaussianInt) ∣ δ → (q : ℤ) ∣ m ^ 2 - n ^ 2) ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π →
        (π ∣ δ ↔ star π ∣ δ) ∧ (π ∣ δ → p ∣ m ^ 2 - n ^ 2)) := by
  obtain ⟨h1, h2, h3⟩ := gammaU_delta hab hz hN hzδ hsf
  refine ⟨h2, fun q hq hq3 hd => ?_, fun π hπ hna p hp => ⟨h3 π hπ hna p hp, fun hd => ?_⟩⟩
  · have hqp : Prime ((q : ℤ) : GaussianInt) := by
      have : Fact q.Prime := ⟨hq⟩
      exact prime_of_mod_four_eq_three q hq3
    exact inert_dvd_of_dvd_two_mul hq hq3 (h1 _ hqp hd)
  · exact split_dvd_of_dvd_two_mul hπ hna hp (h1 π hπ hd)

/-- **`D_4` prime by prime.** At a coprime pair with `C · N(γ4)` a square (`C ≠ 0`; `C = 2S` in
the system) and `γ4 = δ4 β4²`, `δ4` squarefree: no inert prime divides `δ4`; `1 + i ∣ δ4` exactly
when `v_2(C)` is odd; at a split prime `p = π π̄`, exactly one of `π`, `π̄` divides `δ4` when
`v_p(C)` is odd, and neither does when `v_p(C)` is even. This is `D_4` of `GAUSS_DESCENT.md` §1
(`i^a (1 + i)^b ∏ (π_p or π̄_p)` over the primes `p ∣ S` with odd exponent,
`b ≡ 1 + v_2(S) mod 2`) prime by prime. -/
theorem gamma4_D {u v a b C s : ℤ} (hab : a * u + b * v = 1) (hC : C ≠ 0)
    (hz : (⟨u, v⟩ : GaussianInt) ≠ 0) (hN : C * Zsqrtd.norm (⟨u, v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨u, v⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    (∀ q : ℕ, q.Prime → q % 4 = 3 → ¬((q : ℤ) : GaussianInt) ∣ δ) ∧
      (onePlusI ∣ δ ↔ Odd (multiplicity (2 : ℤ) C)) ∧
      (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
        (p : GaussianInt) = π * star π →
        (Odd (multiplicity p C) → (π ∣ δ ↔ ¬star π ∣ δ)) ∧
        (Even (multiplicity p C) → ¬π ∣ δ ∧ ¬star π ∣ δ)) := by
  obtain ⟨-, h2, h3, h4⟩ := gamma4_delta hab hC hz hN hzδ hsf
  refine ⟨fun q hq hq3 hd => ?_, h3, fun π hπ hna p hp => ⟨(h4 π hπ hna p hp).1, fun he => ?_⟩⟩
  · have hqp : Prime ((q : ℤ) : GaussianInt) := by
      have : Fact q.Prime := ⟨hq⟩
      exact prime_of_mod_four_eq_three q hq3
    exact inert_not_dvd_two hq3 (h2 _ hqp hd)
  · obtain ⟨-, hev, hboth⟩ := h4 π hπ hna p hp
    have hiff := hev he
    have hnot : ¬π ∣ δ := fun hd => split_not_dvd_two hπ hna (hboth hd (hiff.mp hd))
    exact ⟨hnot, fun hd => hnot (hiff.mpr hd)⟩

/-! ### `δ0`, `δ8`, `δL`, `δU` as a unit times a rational integer: the sets `D_j` themselves -/

/-- Two nonzero squarefree Gaussian integers with the same prime divisors are associated. -/
theorem associated_of_squarefree_of_dvd_iff {x y : GaussianInt} (hx : x ≠ 0) (hy : y ≠ 0)
    (hsx : Squarefree x) (hsy : Squarefree y)
    (h : ∀ ϖ : GaussianInt, Prime ϖ → (ϖ ∣ x ↔ ϖ ∣ y)) : Associated x y := by
  have key : ∀ ϖ : GaussianInt, Prime ϖ → emultiplicity ϖ x = emultiplicity ϖ y := by
    intro ϖ hϖ
    have e := h ϖ hϖ
    have l1 : multiplicity ϖ x < 2 :=
      (FiniteMultiplicity.of_prime_left hϖ hx).multiplicity_lt_iff_not_dvd.mpr
        (not_sq_dvd_of_squarefree hsx hϖ)
    have l2 : multiplicity ϖ y < 2 :=
      (FiniteMultiplicity.of_prime_left hϖ hy).multiplicity_lt_iff_not_dvd.mpr
        (not_sq_dvd_of_squarefree hsy hϖ)
    rw [← dvd_iff_multiplicity_pos, ← dvd_iff_multiplicity_pos] at e
    rw [(FiniteMultiplicity.of_prime_left hϖ hx).emultiplicity_eq_multiplicity,
      (FiniteMultiplicity.of_prime_left hϖ hy).emultiplicity_eq_multiplicity]
    have heq : multiplicity ϖ x = multiplicity ϖ y := by
      rcases Nat.eq_zero_or_pos (multiplicity ϖ x) with h0 | h0
      · have h0' : ¬0 < multiplicity ϖ y := fun hp => by
          have := e.mpr hp
          omega
        omega
      · have := e.mp h0
        omega
    rw [heq]
  apply associated_of_dvd_dvd
  · exact (UniqueFactorizationMonoid.dvd_iff_emultiplicity_le hx).mpr fun ϖ hϖ => (key ϖ hϖ).le
  · exact (UniqueFactorizationMonoid.dvd_iff_emultiplicity_le hy).mpr fun ϖ hϖ => (key ϖ hϖ).ge

/-- A nonzero squarefree Gaussian integer divides every `y` divisible by all its prime factors. -/
theorem dvd_of_squarefree_of_forall {x y : GaussianInt} (hx : x ≠ 0) (hsx : Squarefree x)
    (h : ∀ ϖ : GaussianInt, Prime ϖ → ϖ ∣ x → ϖ ∣ y) : x ∣ y := by
  refine (UniqueFactorizationMonoid.dvd_iff_emultiplicity_le hx).mpr fun ϖ hϖ => ?_
  by_cases hd : ϖ ∣ x
  · have l1 : multiplicity ϖ x < 2 :=
      (FiniteMultiplicity.of_prime_left hϖ hx).multiplicity_lt_iff_not_dvd.mpr
        (not_sq_dvd_of_squarefree hsx hϖ)
    rw [(FiniteMultiplicity.of_prime_left hϖ hx).emultiplicity_eq_multiplicity]
    have h1 : ((1 : ℕ) : ℕ∞) ≤ emultiplicity ϖ y :=
      le_emultiplicity_of_pow_dvd (by rw [pow_one]; exact h ϖ hϖ hd)
    have h2 : multiplicity ϖ x ≤ 1 := by omega
    exact le_trans (by exact_mod_cast h2) h1
  · rw [emultiplicity_eq_zero.mpr hd]
    exact zero_le

theorem squarefree_star {x : GaussianInt} (h : Squarefree x) : Squarefree (star x) := by
  intro r hr
  have h1 : star r * star r ∣ x := by
    have := star_dvd_star.mpr hr
    rwa [star_star, star_mul] at this
  have h2 := (h _ h1).map (starMulAut (R := GaussianInt))
  simpa using h2

/-- If `π ∣ δ ↔ π̄ ∣ δ` at every split prime, then `δ` is associated to its conjugate. -/
theorem associated_star_of_pairing {δ : GaussianInt} (hδ : δ ≠ 0) (hsf : Squarefree δ)
    (hpair : ∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
      (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ)) :
    Associated δ (star δ) := by
  apply associated_of_squarefree_of_dvd_iff hδ (star_ne_zero.mpr hδ) hsf (squarefree_star hsf)
  intro ϖ hϖ
  have hs : ϖ ∣ star δ ↔ star ϖ ∣ δ :=
    ⟨fun h => by simpa using star_dvd_star.mpr h, fun h => by simpa using star_dvd_star.mpr h⟩
  rw [hs]
  by_cases ha : Associated ϖ (star ϖ)
  · exact ha.dvd_iff_dvd_left
  · rcases prime_cases hϖ with h1 | ⟨q, -, -, h2⟩ | ⟨p, -, hpe, hna⟩
    · exfalso
      apply ha
      have h3 : Associated (star ϖ) (star onePlusI) := h1.map (starMulAut (R := GaussianInt))
      exact h1.trans (associated_star_onePlusI.trans h3.symm)
    · exfalso
      apply ha
      have h3 : Associated (star ϖ) (star ((q : ℤ) : GaussianInt)) :=
        h2.map (starMulAut (R := GaussianInt))
      rw [star_intCast] at h3
      exact h2.trans h3.symm
    · exact hpair ϖ hϖ hna p hpe

/-- A Gaussian integer associated to its conjugate is associated to a rational integer, or is
divisible by `1 + i`. -/
theorem associated_intCast_or_of_associated_star {δ : GaussianInt}
    (h : Associated δ (star δ)) : (∃ d : ℤ, Associated δ (d : GaussianInt)) ∨ onePlusI ∣ δ := by
  obtain ⟨u, hu⟩ := h
  obtain ⟨x, y⟩ := δ
  have hre := congrArg Zsqrtd.re hu
  have him := congrArg Zsqrtd.im hu
  rcases units_cases u.isUnit with hu' | hu' | hu' | hu' <;> rw [hu'] at hre him <;>
    simp [gi] at hre him
  · -- `y = 0`
    have hy : y = 0 := by linarith
    subst hy
    exact Or.inl ⟨x, Associated.of_eq (by ext <;> simp)⟩
  · -- `x = 0`
    have hx : x = 0 := by linarith
    subst hx
    exact Or.inl ⟨y, ⟨negI, by ext <;> simp [negI]⟩⟩
  · -- `y = −x`
    have hy : y = -x := by linarith
    subst hy
    exact Or.inr ⟨⟨0, -x⟩, by ext <;> simp [onePlusI]⟩
  · -- `y = x`
    have hy : x = y := by linarith
    subst hy
    exact Or.inr ⟨(x : GaussianInt), by ext <;> simp [onePlusI]⟩

/-- Under the pairing at split primes and `1 + i ∤ δ`, a nonzero squarefree `δ` is a unit times a
rational integer. -/
theorem associated_intCast_of_pairing {δ : GaussianInt} (hδ : δ ≠ 0) (hsf : Squarefree δ)
    (h2 : ¬onePlusI ∣ δ)
    (hpair : ∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
      (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ)) :
    ∃ d : ℤ, Associated δ (d : GaussianInt) :=
  (associated_intCast_or_of_associated_star (associated_star_of_pairing hδ hsf hpair)).resolve_right
    h2

theorem squarefree_of_intCast {d : ℤ} (h : Squarefree (d : GaussianInt)) : Squarefree d := by
  intro k hk
  have h1 : (k : GaussianInt) * k ∣ (d : GaussianInt) := by
    have := (Zsqrtd.intCast_dvd_intCast (d := -1) (k * k) d).mpr hk
    rwa [Int.cast_mul] at this
  have hu := h _ h1
  rw [Zsqrtd.isUnit_iff_norm_isUnit, Zsqrtd.norm_intCast] at hu
  exact isUnit_of_mul_isUnit_left hu

theorem squarefree_of_associated {x y : GaussianInt} (h : Associated x y) (hx : Squarefree x) :
    Squarefree y :=
  fun r hr => hx r (hr.trans h.symm.dvd)

theorem onePlusI_dvd_two : onePlusI ∣ 2 :=
  (dvd_pow_self onePlusI two_ne_zero).trans associated_sq_onePlusI_two.dvd

private theorem odd_of_not_onePlusI_dvd {δ : GaussianInt} {d : ℤ}
    (h : Associated δ (d : GaussianInt)) (h2 : ¬onePlusI ∣ δ) : Odd d := by
  rw [← Int.not_even_iff_odd, even_iff_two_dvd]
  intro hd
  apply h2
  have h3 : (2 : GaussianInt) ∣ (d : GaussianInt) := by
    have := (Zsqrtd.intCast_dvd_intCast (d := -1) 2 d).mpr hd
    rwa [Int.cast_ofNat] at this
  exact onePlusI_dvd_two.trans (h3.trans h.symm.dvd)

private theorem dvd_of_odd_of_dvd_two_mul {d n : ℤ} (hd : Odd d) (h : d ∣ 2 * n) : d ∣ n := by
  obtain ⟨k, hk⟩ := hd
  have hc : IsCoprime d 2 := ⟨1, -k, by rw [hk]; ring⟩
  exact hc.dvd_of_dvd_mul_left h

/-- **`δ0 ∈ D_0`.** At a coprime pair with `N(α0)` a square and `α0 = δ0 β0²`, `δ0` squarefree,
`δ0` is a unit (`±1`, `±i`) times a squarefree odd rational integer `d` dividing `mn`: the set
`D_0 = { iᵃ·d : d | odd part of mn, squarefree }` of `GAUSS_DESCENT.md` §1 (up to the sign of
`d`, which the unit absorbs). -/
theorem alpha0_mem_D0 {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * v, n * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨m * v, n * u⟩ : GaussianInt) = r ^ 2) {δ β : GaussianInt}
    (hzδ : (⟨m * v, n * u⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    ∃ d : ℤ, Associated δ (d : GaussianInt) ∧ Squarefree d ∧ Odd d ∧ d ∣ m * n := by
  obtain ⟨h1, h2, h3⟩ := alpha0_delta hab hz hN hzδ hsf
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hzδ
    exact hz hzδ
  obtain ⟨d, hd⟩ := associated_intCast_of_pairing hδ hsf h2 h3
  have hodd := odd_of_not_onePlusI_dvd hd h2
  refine ⟨d, hd, squarefree_of_intCast (squarefree_of_associated hd hsf), hodd, ?_⟩
  have hdiv : δ ∣ ((2 * m * n : ℤ) : GaussianInt) := dvd_of_squarefree_of_forall hδ hsf h1
  have hdiv' : (d : GaussianInt) ∣ ((2 * (m * n) : ℤ) : GaussianInt) := by
    rw [← mul_assoc]
    exact hd.symm.dvd.trans hdiv
  rw [Zsqrtd.intCast_dvd_intCast] at hdiv'
  exact dvd_of_odd_of_dvd_two_mul hodd hdiv'

/-- **`δ8 ∈ D_8`**, as `alpha0_mem_D0`. -/
theorem alpha8_mem_D8 {m n u v a b r : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨n * v, m * u⟩ : GaussianInt) ≠ 0)
    (hN : Zsqrtd.norm (⟨n * v, m * u⟩ : GaussianInt) = r ^ 2) {δ β : GaussianInt}
    (hzδ : (⟨n * v, m * u⟩ : GaussianInt) = δ * β ^ 2) (hsf : Squarefree δ) :
    ∃ d : ℤ, Associated δ (d : GaussianInt) ∧ Squarefree d ∧ Odd d ∧ d ∣ m * n := by
  obtain ⟨h1, h2, h3⟩ := alpha8_delta hab hz hN hzδ hsf
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hzδ
    exact hz hzδ
  obtain ⟨d, hd⟩ := associated_intCast_of_pairing hδ hsf h2 h3
  have hodd := odd_of_not_onePlusI_dvd hd h2
  refine ⟨d, hd, squarefree_of_intCast (squarefree_of_associated hd hsf), hodd, ?_⟩
  have hdiv : δ ∣ ((2 * m * n : ℤ) : GaussianInt) := dvd_of_squarefree_of_forall hδ hsf h1
  have hdiv' : (d : GaussianInt) ∣ ((2 * (m * n) : ℤ) : GaussianInt) := by
    rw [← mul_assoc]
    exact hd.symm.dvd.trans hdiv
  rw [Zsqrtd.intCast_dvd_intCast] at hdiv'
  exact dvd_of_odd_of_dvd_two_mul hodd hdiv'

/-- Dividing a squarefree `δ` by `1 + i` keeps the pairing at split primes. -/
private theorem pairing_of_onePlusI_mul {δ' : GaussianInt}
    (hpair : ∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
      (p : GaussianInt) = π * star π → (π ∣ onePlusI * δ' ↔ star π ∣ onePlusI * δ')) :
    ∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
      (p : GaussianInt) = π * star π → (π ∣ δ' ↔ star π ∣ δ') := by
  intro π hπ hna p hp
  have hnd : ∀ ρ : GaussianInt, Prime ρ → ¬Associated ρ (star ρ) → ¬ρ ∣ onePlusI :=
    fun ρ hρ hρa hd => split_not_dvd_two hρ hρa (hd.trans onePlusI_dvd_two)
  obtain ⟨hna', -⟩ := split_star hna hp
  have e1 : π ∣ onePlusI * δ' ↔ π ∣ δ' :=
    ⟨fun h => (hπ.dvd_or_dvd h).resolve_left (hnd π hπ hna), fun h => h.mul_left _⟩
  have e2 : star π ∣ onePlusI * δ' ↔ star π ∣ δ' :=
    ⟨fun h => ((prime_star hπ).dvd_or_dvd h).resolve_left (hnd _ (prime_star hπ) hna'),
      fun h => h.mul_left _⟩
  rw [← e1, ← e2]
  exact hpair π hπ hna p hp

/-- **`δL ∈ D_L`.** At a coprime pair with `2 N(γL)` a square and `γL = δL βL²`, `δL` squarefree,
`δL` is a unit times `(1 + i) d` with `d` a squarefree odd rational integer dividing `m² − n²`:
the set `D_L = { iᵃ·(1 + i)·d : d | odd part of m² − n², squarefree }` of `GAUSS_DESCENT.md` §1. -/
theorem gammaL_mem_DL {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨m * u - n * v, n * u - m * v⟩ : GaussianInt) = δ * β ^ 2)
    (hsf : Squarefree δ) :
    ∃ d : ℤ, Associated δ (onePlusI * d) ∧ Squarefree d ∧ Odd d ∧ d ∣ m ^ 2 - n ^ 2 := by
  obtain ⟨h1, h2, h3⟩ := gammaL_delta hab hz hN hzδ hsf
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hzδ
    exact hz hzδ
  obtain ⟨δ', rfl⟩ := h2
  have hδ' : δ' ≠ 0 := by
    rintro rfl
    exact hδ (mul_zero _)
  have hsf' : Squarefree δ' := hsf.of_mul_right
  have h2' : ¬onePlusI ∣ δ' := by
    rintro ⟨w, rfl⟩
    have := hsf onePlusI ⟨w, by ring⟩
    exact prime_onePlusI.not_isUnit this
  obtain ⟨d, hd⟩ := associated_intCast_of_pairing hδ' hsf' h2' (pairing_of_onePlusI_mul h3)
  have hodd := odd_of_not_onePlusI_dvd hd h2'
  refine ⟨d, hd.mul_left onePlusI, squarefree_of_intCast (squarefree_of_associated hd hsf'), hodd,
    ?_⟩
  have hdiv : onePlusI * δ' ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) :=
    dvd_of_squarefree_of_forall hδ hsf h1
  have hdiv' : (d : GaussianInt) ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) :=
    hd.symm.dvd.trans ((dvd_mul_left δ' onePlusI).trans hdiv)
  rw [Zsqrtd.intCast_dvd_intCast] at hdiv'
  exact dvd_of_odd_of_dvd_two_mul hodd hdiv'

/-- **`δU ∈ D_U`**, as `gammaL_mem_DL`. -/
theorem gammaU_mem_DU {m n u v a b s : ℤ} (hab : a * u + b * v = 1)
    (hz : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) ≠ 0)
    (hN : 2 * Zsqrtd.norm (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = s ^ 2)
    {δ β : GaussianInt} (hzδ : (⟨m * u + n * v, n * u + m * v⟩ : GaussianInt) = δ * β ^ 2)
    (hsf : Squarefree δ) :
    ∃ d : ℤ, Associated δ (onePlusI * d) ∧ Squarefree d ∧ Odd d ∧ d ∣ m ^ 2 - n ^ 2 := by
  obtain ⟨h1, h2, h3⟩ := gammaU_delta hab hz hN hzδ hsf
  have hδ : δ ≠ 0 := by
    rintro rfl
    rw [zero_mul] at hzδ
    exact hz hzδ
  obtain ⟨δ', rfl⟩ := h2
  have hδ' : δ' ≠ 0 := by
    rintro rfl
    exact hδ (mul_zero _)
  have hsf' : Squarefree δ' := hsf.of_mul_right
  have h2' : ¬onePlusI ∣ δ' := by
    rintro ⟨w, rfl⟩
    have := hsf onePlusI ⟨w, by ring⟩
    exact prime_onePlusI.not_isUnit this
  obtain ⟨d, hd⟩ := associated_intCast_of_pairing hδ' hsf' h2' (pairing_of_onePlusI_mul h3)
  have hodd := odd_of_not_onePlusI_dvd hd h2'
  refine ⟨d, hd.mul_left onePlusI, squarefree_of_intCast (squarefree_of_associated hd hsf'), hodd,
    ?_⟩
  have hdiv : onePlusI * δ' ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) :=
    dvd_of_squarefree_of_forall hδ hsf h1
  have hdiv' : (d : GaussianInt) ∣ ((2 * (m ^ 2 - n ^ 2) : ℤ) : GaussianInt) :=
    hd.symm.dvd.trans ((dvd_mul_left δ' onePlusI).trans hdiv)
  rw [Zsqrtd.intCast_dvd_intCast] at hdiv'
  exact dvd_of_odd_of_dvd_two_mul hodd hdiv'

/-! ### From a magic square of squares to the hypotheses of step 2 -/

/-- **From the five-form system to the five Gaussian forms.** If the five cells of the G1 family
are rational squares at `t` (`G1.FullSquares m n t`), there are integers `u`, `V > 0`, `a`, `b`
with `a u + b V = 1` (`t = ±u/V` in lowest terms, `G1.exists_coprime_squares_full`) at which
`N(α0)`, `N(α8)`, `2(m² + n²) N(γ4)`, `2 N(γL)`, `2 N(γU)` are squares: the hypotheses `hab`, `hN`
of `alpha0_D`, `alpha8_D`, `gamma4_D` (with `C = 2(m² + n²)`), `gammaL_D`, `gammaU_D`. -/
theorem forms_of_fullSquares {m n : ℕ} {t : ℚ} (h : G1.FullSquares m n t) :
    ∃ u V a b r0 r8 s4 sL sU : ℤ, 0 < V ∧ a * u + b * V = 1 ∧
      Zsqrtd.norm (⟨m * V, n * u⟩ : GaussianInt) = r0 ^ 2 ∧
      Zsqrtd.norm (⟨n * V, m * u⟩ : GaussianInt) = r8 ^ 2 ∧
      (2 * ((m : ℤ) ^ 2 + (n : ℤ) ^ 2)) * Zsqrtd.norm (⟨u, V⟩ : GaussianInt) = s4 ^ 2 ∧
      2 * Zsqrtd.norm (⟨m * u - n * V, n * u - m * V⟩ : GaussianInt) = sL ^ 2 ∧
      2 * Zsqrtd.norm (⟨m * u + n * V, n * u + m * V⟩ : GaussianInt) = sU ^ 2 := by
  obtain ⟨u, V, hV, hcop, ⟨r0, h0⟩, ⟨s4, h4⟩, ⟨r8, h8⟩, ⟨sL, hL⟩, ⟨sU, hU⟩⟩ :=
    G1.exists_coprime_squares_full h
  obtain ⟨a, b, hab⟩ := Nat.isCoprime_iff_coprime.mpr hcop
  refine ⟨u, V, a, b, r0, r8, s4, sL, sU, by exact_mod_cast hV, hab, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [Zsqrtd.norm_def]
    linear_combination h0
  · simp only [Zsqrtd.norm_def]
    linear_combination h8
  · simp only [Zsqrtd.norm_def]
    linear_combination h4
  · simp only [Zsqrtd.norm_def]
    linear_combination hL
  · simp only [Zsqrtd.norm_def]
    linear_combination hU

/-- **Steps 1 and 2 together, for `α0`.** A magic square of squares (`IsMSS`, no distinctness
assumed) with ratio `m : n = (b + d) : (h + f)`, `n > 0`, `m ≠ 0`, `h + f ≠ 0`, `b ≠ d` gives a
coprime pair `(u, V)` such that for every decomposition `α0 = ⟨mV, nu⟩ = δ0 β0²` with `δ0`
squarefree (one exists, `exists_squarefree_mul_sq`), the conclusions of `alpha0_D` hold. The other
four forms are not composed here; the same composition of `IsMSS.fullSquares`,
`forms_of_fullSquares` and `alpha8_D`, `gamma4_D` works for `α8` and `γ4` (nonzero because `n > 0`,
`V > 0`) and, when `m ≠ n`, with `gammaL_D`, `gammaU_D` for `γL` and `γU` (review z25, run 13). -/
theorem alpha0_D_of_isMSS {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) {m n : ℕ}
    (hm : m ≠ 0) (hn : 0 < n) (hmn : (b + d) * n = (h + f) * m) (hne : h + f ≠ 0) (hbd : b ≠ d) :
    ∃ u V : ℤ, 0 < V ∧ IsCoprime u V ∧
      ∀ δ β : GaussianInt, (⟨m * V, n * u⟩ : GaussianInt) = δ * β ^ 2 → Squarefree δ →
        ¬onePlusI ∣ δ ∧
        (∀ q : ℕ, q.Prime → q % 4 = 3 → ((q : ℤ) : GaussianInt) ∣ δ → (q : ℤ) ∣ m * n) ∧
        (∀ π : GaussianInt, Prime π → ¬Associated π (star π) → ∀ p : ℤ,
          (p : GaussianInt) = π * star π → (π ∣ δ ↔ star π ∣ δ) ∧ (π ∣ δ → p ∣ m * n)) := by
  obtain ⟨u, V, a', b', r0, -, -, -, -, hV, hab, h0, -, -, -, -⟩ :=
    forms_of_fullSquares (hs.fullSquares hn hmn hne hbd)
  refine ⟨u, V, hV, ⟨a', b', hab⟩, fun δ β hzδ hsf => ?_⟩
  have hz : (⟨m * V, n * u⟩ : GaussianInt) ≠ 0 := by
    intro h0'
    have hre := congrArg Zsqrtd.re h0'
    simp only [Zsqrtd.re_zero] at hre
    rcases mul_eq_zero.mp hre with h1 | h1
    · exact hm (by exact_mod_cast h1)
    · exact (ne_of_gt hV) h1
  exact alpha0_D hab hz h0 hzδ hsf

/-! ### A non-vacuity check

The hypotheses of `alpha0_mem_D0` hold with a nontrivial `δ0`: for `m = 9`, `n = 12`, `u = v = 1`,
`α0 = 9 + 12i = 3 (2 + i)²`, `N(α0) = 15²`, and `δ0 = 3` (an inert prime, so squarefree); from
these, `alpha0_mem_D0` gives an odd squarefree `d ∣ 108` associated to `3`. -/

example : ∃ d : ℤ, Associated (3 : GaussianInt) (d : GaussianInt) ∧ Squarefree d ∧ Odd d ∧
    d ∣ 9 * 12 := by
  have h3 : Prime ((3 : ℤ) : GaussianInt) := by
    have : Fact (Nat.Prime 3) := ⟨by norm_num⟩
    exact prime_of_mod_four_eq_three 3 (by norm_num)
  have hsf : Squarefree (3 : GaussianInt) := by
    have h := h3.irreducible.squarefree
    rwa [Int.cast_ofNat] at h
  exact alpha0_mem_D0 (m := 9) (n := 12) (u := 1) (v := 1) (a := 1) (b := 0) (r := 15)
    (by norm_num) (by decide) (by decide) (β := ⟨2, 1⟩) (by decide) hsf

end MagicSquareOfSquares.GaussValuation
