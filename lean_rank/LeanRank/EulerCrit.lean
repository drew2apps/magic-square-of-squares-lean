import LeanRank.RankZero

/-!
# Euler's criterion, the direction used by the rank-0 certificates

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proofs of
`NoMSS991Final.lean` and `NoMSS719.lean`, on which the census counts (991,263), (627,364), (719,161) and (440,279)
as closed (`docs/DECISIONS.md`).

`euler_of_sq`: if `z·w² ≡ m²` modulo an odd prime `p` with `p ∤ m`, then `z^((p−1)/2) ≡ 1 (mod p)`
(from Fermat's little theorem, `Int.ModEq.pow_card_sub_one_eq_one`).  `qr p z` is the Boolean test
evaluated by the kernel; `qr_of`: the test passes when `p ∣ m² − z·w²` and `p ∤ m`.  Mathlib comes in through
`LeanRank.RankZero` (Stoll's library), so that this file does not import Mathlib directly.
-/

namespace LeanRank.EulerCrit

theorem intCop {p : ℕ} (hp : p.Prime) {v : ℤ} (hv : ¬ (p : ℤ) ∣ v) : IsCoprime v (p : ℤ) := by
  have h : Nat.Coprime p v.natAbs :=
    (Nat.Prime.coprime_iff_not_dvd hp).mpr (fun h => hv (Int.natCast_dvd.mpr h))
  apply Int.isCoprime_iff_gcd_eq_one.mpr
  show Nat.gcd v.natAbs ((p : ℤ).natAbs) = 1
  rw [Int.natAbs_natCast]
  exact Nat.Coprime.symm h

/-- **Euler's criterion, the direction used**: if `z·w² ≡ m²` modulo an odd prime `p ∤ m`, then
`z^((p−1)/2) ≡ 1`. -/
theorem euler_of_sq {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {z w m : ℤ}
    (h : z * w ^ 2 ≡ m ^ 2 [ZMOD (p : ℤ)]) (hm : ¬ (p : ℤ) ∣ m) :
    (z % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) = 1 := by
  have hP : Prime (p : ℤ) := Nat.prime_iff_prime_int.mp hp
  have hw : ¬ (p : ℤ) ∣ w := by
    intro hw
    apply hm
    apply hP.dvd_of_dvd_pow (n := 2)
    have : (p : ℤ) ∣ z * w ^ 2 := Dvd.dvd.mul_left (dvd_pow hw two_ne_zero) _
    have h2 := dvd_add (Int.ModEq.dvd h) this
    rwa [sub_add_cancel] at h2
  have cop : ∀ v : ℤ, ¬ (p : ℤ) ∣ v → IsCoprime v (p : ℤ) := fun v hv => intCop hp hv
  have hodd : p % 2 = 1 := Nat.odd_iff.mp (hp.odd_of_ne_two hp2)
  set k := (p - 1) / 2 with hk
  have hk2 : p - 1 = 2 * k := by omega
  have fw := Int.ModEq.pow_card_sub_one_eq_one hp (cop w hw)
  have fm := Int.ModEq.pow_card_sub_one_eq_one hp (cop m hm)
  rw [hk2] at fw fm
  have h1 : z ^ k * (w ^ (2 * k)) ≡ 1 [ZMOD (p : ℤ)] := by
    have := h.pow k
    rw [mul_pow, ← pow_mul, ← pow_mul] at this
    exact this.trans fm
  have h2 : z ^ k ≡ 1 [ZMOD (p : ℤ)] := by
    have := (fw.mul_left (z ^ k)).symm.trans h1
    rwa [mul_one] at this
  have h3 : (z % (p : ℤ)) ^ k ≡ 1 [ZMOD (p : ℤ)] := ((Int.mod_modEq z _).pow k).trans h2
  have h4 : (1 : ℤ) % (p : ℤ) = 1 := Int.emod_eq_of_lt (by norm_num) (by exact_mod_cast hp.one_lt)
  rw [← h4]
  exact h3

/-- The Boolean residue test `z^((p−1)/2) ≡ 1 (mod p)`. -/
def qr (p : ℕ) (z : ℤ) : Bool := (z % (p : ℤ)) ^ ((p - 1) / 2) % (p : ℤ) == 1

theorem qr_of {p : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) {z w m : ℤ} (h : (p : ℤ) ∣ m ^ 2 - z * w ^ 2)
    (hm : ¬ (p : ℤ) ∣ m) : qr p z = true := by
  unfold qr
  rw [beq_iff_eq]
  exact euler_of_sq hp hp2 (Int.modEq_iff_dvd.mpr h) hm

end LeanRank.EulerCrit

#print axioms LeanRank.EulerCrit.intCop
#print axioms LeanRank.EulerCrit.euler_of_sq
#print axioms LeanRank.EulerCrit.qr_of
