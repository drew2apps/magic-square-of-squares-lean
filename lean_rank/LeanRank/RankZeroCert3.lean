import LeanRank.RankZeroTwist

/-!
# Definitions of the cluster tests and of `Cert3` (no proofs)

Written by an AI model (k1, run 16); not read by a person.  Experiment; since run 17 also in the import closure of the end-to-end proof of
`NoMSS991Final.lean`, on which the census counts (991,263) and (627,364) as closed (`docs/DECISIONS.md`).

The executable part of `RankZeroTwist2`: the tests `m1E`, `m0E`, `x2`, `m2E`, the test list `LTest2` and the
certificate `Cert3` with its check.  Their soundness and `finrank_eq_zero_of₃` are in `RankZeroTwist2`; the kernel
checks of a certificate need only this file.
-/

open LeanRank.EulerCrit (qr)

namespace LeanRank.RankZeroGen

/-! ### 1. The tests (soundness: `RankZeroTwist2`) -/

/-- `e₂ = p·α`, `p ∤ α`, `p ∤ e₃`. -/
def m1EPass (p : ℕ) (e₃ d₁ d₂ : ℤ) : Bool :=
  if d₁ % (p : ℤ) = 0 then
    if d₂ % (p : ℤ) = 0 then
      d₁ % ((p : ℤ) * p) == 0 || d₂ % ((p : ℤ) * p) == 0 || qr p (-e₃ * (d₁ / p) * (d₂ / p))
    else d₁ % ((p : ℤ) * p) == 0
  else
    if d₂ % (p : ℤ) = 0 then d₂ % ((p : ℤ) * p) == 0
    else qr p (d₁ * d₂)

/-- `e₃ = p²·γ`, `p ∤ γ`, `p ∤ e₂`. -/
def m0EPass (p : ℕ) (e₂ d₁ d₂ : ℤ) : Bool :=
  if d₂ % (p : ℤ) = 0 then d₂ % ((p : ℤ) * p) == 0
  else if d₁ % (p : ℤ) = 0 then d₁ % ((p : ℤ) * p) == 0 || (qr p (-e₂ * d₂) && qr p d₂)
  else qr p d₂ || qr p (-e₂ * d₂)

/-- `e₂ = p²·α`, `e₃ = p·β`, `p ∤ α`, `p ∤ β`. -/
def x2Pass (p : ℕ) (α β d₁ d₂ : ℤ) : Bool :=
  if d₁ % (p : ℤ) = 0 then
    if d₂ % (p : ℤ) = 0 then
      d₁ % ((p : ℤ) * p) == 0 || d₂ % ((p : ℤ) * p) == 0 ||
        (qr p ((d₁ / p) * (d₂ / p)) && qr p (β * (d₁ / p)))
    else d₁ % ((p : ℤ) * p) == 0 || (qr p (-α * d₂) && qr p (-β * (d₁ / p) * d₂))
  else
    if d₂ % (p : ℤ) = 0 then
      d₂ % ((p : ℤ) * p) == 0 || (qr p (α * d₁) && qr p (-β * d₁ * (d₂ / p)))
    else qr p d₂ && qr p (d₁ * d₂)

/-- `e₂ − e₃ = p²·ζ`, `p ∤ ζ`, `p ∤ e₂`, `p ∤ e₃` (the roots `e₂, e₃` meet to order 2). -/
def m2EPass (p : ℕ) (e₂ d₁ d₂ : ℤ) : Bool :=
  if d₁ % (p : ℤ) = 0 then d₁ % ((p : ℤ) * p) == 0
  else if d₂ % (p : ℤ) = 0 then d₂ % ((p : ℤ) * p) == 0 || (qr p (d₁ * e₂) && qr p d₁)
  else true

/-! ### 2. Certificates with the new tests -/

inductive LTest2 where
  | base (T : LTest)
  | m1E (p : ℕ) (α : ℤ)
  | m0E (p : ℕ) (γ : ℤ)
  | x2 (p : ℕ) (α β : ℤ)
  | m2E (p : ℕ) (ζ : ℤ)

def LTest2.excl (e₂ e₃ d₁ d₂ : ℤ) : LTest2 → Bool
  | .base T => T.excl e₂ e₃ d₁ d₂
  | .m1E p _ => !(m1EPass p e₃ d₁ d₂)
  | .m0E p _ => !(m0EPass p e₂ d₁ d₂)
  | .x2 p α β => !(x2Pass p α β d₁ d₂)
  | .m2E p _ => !(m2EPass p e₂ d₁ d₂)

def LTest2.OK (e₂ e₃ : ℤ) : LTest2 → Prop
  | .base T => T.OK e₂ e₃
  | .m1E p α => p.Prime ∧ p ≠ 2 ∧ e₂ = (p : ℤ) * α ∧ ¬ (p : ℤ) ∣ α ∧ ¬ (p : ℤ) ∣ e₃
  | .m0E p γ => p.Prime ∧ p ≠ 2 ∧ e₃ = (p : ℤ) * p * γ ∧ ¬ (p : ℤ) ∣ γ ∧ ¬ (p : ℤ) ∣ e₂
  | .x2 p α β => p.Prime ∧ p ≠ 2 ∧ e₂ = (p : ℤ) * p * α ∧ e₃ = (p : ℤ) * β ∧ ¬ (p : ℤ) ∣ α ∧
      ¬ (p : ℤ) ∣ β
  | .m2E p ζ => p.Prime ∧ p ≠ 2 ∧ e₂ - e₃ = (p : ℤ) * p * ζ ∧ ¬ (p : ℤ) ∣ ζ ∧ ¬ (p : ℤ) ∣ e₂ ∧
      ¬ (p : ℤ) ∣ e₃

structure Cert3 where
  e₂ : ℤ
  e₃ : ℤ
  S₁ : List ℕ
  S₂ : List ℕ
  good : List (ℤ × ℤ)
  tests : List LTest2

def Cert3.classOK (c : Cert3) (d₁ d₂ : ℤ) : Bool :=
  decide ((d₁, d₂) ∈ c.good) || realExcluded c.e₂ c.e₃ d₁ d₂ ||
    c.tests.any fun T => T.excl c.e₂ c.e₃ d₁ d₂

def Cert3.check (c : Cert3) : Bool :=
  (classesOf c.S₁).all fun d₁ => (classesOf c.S₂).all fun d₂ => c.classOK d₁ d₂

def Cert3.TestsOK (c : Cert3) : Prop := ∀ T ∈ c.tests, T.OK c.e₂ c.e₃

def Cert3.row (c : Cert3) (d₁ : ℤ) : Bool := (classesOf c.S₂).all fun d₂ => c.classOK d₁ d₂

theorem Cert3.check_of_rows (c : Cert3) (h : ∀ d₁ ∈ classesOf c.S₁, c.row d₁ = true) :
    c.check = true := List.all_eq_true.mpr h

end LeanRank.RankZeroGen
