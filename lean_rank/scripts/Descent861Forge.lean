import LeanRank.Descent861

/-!
# Forged claims against `LeanRank.Descent861` (each must FAIL)

Written by an AI model (k8, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/Descent861Forge.lean` from `lean_rank/` (CI: `.lean-ci/run` line `rank:scripts/Descent861Forge.lean`).

**Expected: exactly 12 errors, one per forged claim F1–F12, and no other error.**

Stage 1 (the `x`-map classes): F1 the genuine class `92833·17755657` removed from `D1`; F2 the test `eulZ` at 241
removed; F3 the table modulo `32` removed; F4 the tests `eulC` at `3` and `41` removed.
Stage 2 (the Gaussian classes): F5 the torsion class `241·1481·i` removed from the survivors; F6 the identity class
removed; F7 the test at `17755657` removed; F8 the cluster test at `31` removed; F9 the test at `241` with a wrong
square root of `−1` (`176` instead of `177`: not a root of `x² + 1` modulo `241`, so `typeIV` cannot be applied, and
the check with it does not pass either).
Local witnesses and the final statement: F10 `2` claimed a residue modulo `13`; F11 a wrong Gaussian factor `η`
(`norm ≠ d`) for `d = 92833`; F12 the theorem claimed for a neighbouring curve (`B + 1`).
-/

open LeanRank.GaussDescent LeanRank.Descent861
open LeanRank.RankZeroGen (prods classesOf)
open LeanRank.RankZeroIsog (iexcl)

-- F1: a genuine class of the `x`-map Selmer group cannot be excluded.
example : ((classesOf S1).all fun d => 1384466520307932706250913766056326404 % d == 0 &&
    (decide (d ∈ ([1, 92833, 17755657] : List ℤ)) || s1excl d)) = true := by decide +kernel

-- F2: without `eulZ` at `241` the classes divisible by `241` survive.
example : ((classesOf S1).all fun d => 1384466520307932706250913766056326404 % d == 0 &&
    (decide (d ∈ D1) || (decide (d < 0) || eulCx 3 d || eulCx 41 d ||
      iexcl 2289517201409088004 (1384466520307932706250913766056326404 / d) d 2 ((32 : ℕ) : ℤ) sq32))) =
    true := by decide +kernel

-- F3: without the table modulo `32` the classes `≢ 1 (mod 8)` survive.
example : ((classesOf S1).all fun d => 1384466520307932706250913766056326404 % d == 0 &&
    (decide (d ∈ D1) || (decide (d < 0) || eulCx 3 d || eulCx 41 d || eulZx d))) = true := by
  decide +kernel

-- F4: without `eulC` at `3` and `41`.
example : ((classesOf S1).all fun d => 1384466520307932706250913766056326404 % d == 0 &&
    (decide (d ∈ D1) || (decide (d < 0) || eulZx d ||
      iexcl 2289517201409088004 (1384466520307932706250913766056326404 / d) d 2 ((32 : ℕ) : ℤ) sq32))) =
    true := by decide +kernel

-- F5: the class of the torsion point `(0, 0)` passes every test (so it cannot be dropped).
example : ((prods L2).all fun r => !ok2 1 1 (r : ℤ) || false) = true := by decide +kernel

-- F6: the trivial class passes every test.
example : ((prods L2).all fun r => !ok2 1 0 (r : ℤ) || false) = true := by decide +kernel

/-- `ok2` without the test at `17755657`. -/
def ok2no17 (d : ℤ) (t : ℕ) (r : ℤ) : Bool :=
  cl 5 d r && cl 7 d r && cl 31 d r && tI 13 5 8 d t r && tI 37 31 6 d t r &&
    tI 193 112 81 d t r && tIV 241 177 4750035687570722 d t r && tIV 1481 1016 772963268537842 d t r

-- F7: without the test at `17755657`, `(d, δ) = (92833, 105)` survives.
example : ((prods L2).all fun r => !ok2no17 92833 0 (r : ℤ) || surv 92833 0 (r : ℤ)) = true := by
  decide +kernel

/-- `ok2` without the cluster test at `31`. -/
def ok2no31 (d : ℤ) (t : ℕ) (r : ℤ) : Bool :=
  cl 5 d r && cl 7 d r && tI 13 5 8 d t r && tI 37 31 6 d t r &&
    tI 193 112 81 d t r && tI 17755657 2297342 15458315 d t r &&
    tIV 241 177 4750035687570722 d t r && tIV 1481 1016 772963268537842 d t r

-- F8: without the test at `31`, `(d, δ) = (1, 7471)` survives.
example : ((prods L2).all fun r => !ok2no31 1 0 (r : ℤ) || surv 1 0 (r : ℤ)) = true := by
  decide +kernel

-- F9: `176` is not a square root of `−1` modulo `241`.
example : (241 : ℤ) ∣ 176 * 176 + 1 := by norm_num

-- F10: `2` is not a residue modulo `13`.
example : qrI 13 2 = true := by decide +kernel

-- F11: a wrong Gaussian factor of norm `≠ 92833`.
example : (⟨297, 67⟩ : GI) * star (⟨297, 67⟩ : GI) = ((92833 : ℤ) : GI) := by decide

-- F12: the rank-0 theorem does not apply to the neighbouring curve `B + 1`.
example : Module.finrank ℤ
    (MagicSquareOfSquares.E1Rank.Wc (2289517201409088004 : ℚ) 1384466520307932706250913766056326405).Point = 0 :=
  finrank_E861
