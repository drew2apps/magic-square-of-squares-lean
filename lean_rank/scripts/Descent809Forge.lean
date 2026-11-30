import LeanRank.Descent809

/-!
# Forged claims against `LeanRank.Descent809` (each must FAIL)

Written by an AI model (k8, run 17); not read by a person. Not part of the library. Run with
`lake env lean scripts/Descent809Forge.lean` from `lean_rank/` (CI: `.lean-ci/run` line `rank:scripts/Descent809Forge.lean`).

**Expected: exactly 13 errors, one per forged claim F1–F13, and no other error.**

Stage 1 (the `x`-map classes): F1 the genuine class `818 = 2·409` removed from `D1`; F2 the test `eulC` at `29`
removed (`809, 409, 2, 2·409·809` survive); F3 the table modulo `16` removed (`−1, −409·809, −2·809, −2·409`
survive).
Stage 2 (the classes in `ℚ(√2)`): F4 the torsion class `r = 809` removed from the survivors; F5 the identity class
removed; F6 the residue test modulo `64` removed (`(409·809, 21)` survives); F7 the real place removed (`(1, −1)`
survives); F8 the test at `809` removed (`(818, 13461)` survives); F9 the cluster test at `641` removed
(`(1618, 29)` survives).
Local witnesses and the final statement: F10 `98` claimed a square root of `2` modulo `409`; F11 `2` claimed a
residue modulo `29`; F12 a wrong factor `η` (norm `≠ d`) for `d = 409·809`; F13 the theorem claimed for a
neighbouring curve (`b + 1`).
-/

open LeanRank.Sqrt2Descent LeanRank.Descent809
open LeanRank.GaussDescent (qrI)
open LeanRank.RankZeroGen (prods classesOf)
open LeanRank.RankZeroIsog (iexcl)

-- F1: a genuine class of the `x`-map Selmer group cannot be excluded.
example : ((classesOf S1).all fun d => 286616173619549764 % d == 0 &&
    (decide (d ∈ ([1, 330881, 1618] : List ℤ)) || s1excl d)) = true := by decide +kernel

-- F2: without `eulC` at `29`.
example : ((classesOf S1).all fun d => 286616173619549764 % d == 0 &&
    (decide (d ∈ D1) || iexcl 3729952748 (286616173619549764 / d) d 2 ((16 : ℕ) : ℤ) sq16)) = true := by
  decide +kernel

-- F3: without the table modulo `16`.
example : ((classesOf S1).all fun d => 286616173619549764 % d == 0 &&
    (decide (d ∈ D1) || eulCx 29 d)) = true := by decide +kernel

-- F4: the class of the torsion point `(0, 0)` passes every test (so it cannot be dropped).
example : ((classesOf L2).all fun r => !ok2 1 r || (r == 1)) = true := by decide +kernel

-- F5: the trivial class passes every test.
example : ((classesOf L2).all fun r => !ok2 1 r || (r == 809)) = true := by decide +kernel

/-- `ok2` without the residue test modulo `64`. -/
def ok2no64 (d r : ℤ) : Bool :=
  decide (0 < r) && cl 3 d r && cl 7 d r && cl 641 d r && tI 409 97 312 d r &&
    tIV 809 614 2305286 1561476 d r

-- F6
example : ((classesOf L2).all fun r => !ok2no64 330881 r || surv 330881 r) = true := by decide +kernel

/-- `ok2` without the real place. -/
def ok2noR (d r : ℤ) : Bool :=
  cl 3 d r && cl 7 d r && cl 641 d r && tI 409 97 312 d r &&
    tIV 809 614 2305286 1561476 d r && t64 1864976374 1263234084 d (eta d) r

-- F7
example : ((classesOf L2).all fun r => !ok2noR 1 r || surv 1 r) = true := by decide +kernel

/-- `ok2` without the test at `809`. -/
def ok2no809 (d r : ℤ) : Bool :=
  decide (0 < r) && cl 3 d r && cl 7 d r && cl 641 d r && tI 409 97 312 d r &&
    t64 1864976374 1263234084 d (eta d) r

-- F8
example : ((classesOf L2).all fun r => !ok2no809 818 r || surv 818 r) = true := by decide +kernel

/-- `ok2` without the cluster test at `641`. -/
def ok2no641 (d r : ℤ) : Bool :=
  decide (0 < r) && cl 3 d r && cl 7 d r && tI 409 97 312 d r &&
    tIV 809 614 2305286 1561476 d r && t64 1864976374 1263234084 d (eta d) r

-- F9
example : ((classesOf L2).all fun r => !ok2no641 1618 r || surv 1618 r) = true := by decide +kernel

-- F10: `98` is not a square root of `2` modulo `409`.
example : (409 : ℤ) ∣ 98 * 98 - 2 := by norm_num

-- F11: `2` is not a residue modulo `29`.
example : qrI 29 2 = true := by decide +kernel

-- F12: a wrong factor of norm `≠ 330881`.
example : (⟨641, 201⟩ : Z2) * star (⟨641, 201⟩ : Z2) = ((330881 : ℤ) : Z2) := by decide

-- F13: the rank-0 theorem does not apply to the neighbouring curve `b + 1`.
example : Module.finrank ℤ
    (MagicSquareOfSquares.E1Rank.Wc (3729952748 : ℚ) 286616173619549765).Point = 0 :=
  finrank_E809
