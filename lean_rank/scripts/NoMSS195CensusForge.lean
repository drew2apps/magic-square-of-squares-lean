import LeanRank.NoMSS195Census

/-!
# Forged claims against `LeanRank.NoMSS195Census` (each must FAIL, at its own line)

Written by an AI model (i17d, run 17), not read by a person. Not part of the library. Run with
`lake env lean scripts/NoMSS195CensusForge.lean` from `lean_rank/`.

**Expected: exactly 8 errors, one per forged claim F1–F8, and no other error.** Each forged claim is false; its
negation is a theorem of `NoMSS195Census.lean` (named after each claim). Each proof attempt applies the true
theorem with the dropped hypothesis supplied by `assumption`, which fails.

F1: the census form at `195 : 28` without distinctness (false: `need_nodup_abs`). F2: the census form at
`195 : 28` with only `b² ≠ d²` (false: `need_bf_abs`). F3: with only `b² ≠ f²` (false: `need_bd_abs`). F4: the
reversed census form `28 : 195` without distinctness (false: `need_nodup_abs_rev`). F5: the census form at
`223 : 167` without `b² ≠ d²` (false: `need_bd_223_abs`). F6: the reversed census form `167 : 223` without
distinctness (false: `need_nodup_abs_rev_223`). F7: the signed form at `195 : 28` with only `b² ≠ d²` (false:
`need_bf`). F8: the signed form at `195 : 28` with only `b² ≠ f²` (false: `need_bd`).
-/

open MagicSquareOfSquares LeanRank.NoMSS195Census

-- F1: the census form at 195 : 28 without distinctness.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    |b + d| * 28 ≠ |h + f| * 195 :=
  no_mss_195_28_abs hs (by assumption)

-- F2: the census form at 195 : 28 with only b² ≠ d².
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbd2 : b ^ 2 ≠ d ^ 2) :
    |b + d| * 28 ≠ |h + f| * 195 :=
  no_mss_195_28_abs_weak hs hbd2 (by assumption)

-- F3: the census form at 195 : 28 with only b² ≠ f².
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbf2 : b ^ 2 ≠ f ^ 2) :
    |b + d| * 28 ≠ |h + f| * 195 :=
  no_mss_195_28_abs_weak hs (by assumption) hbf2

-- F4: the reversed census form 28 : 195 without distinctness.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    |h + f| * 28 ≠ |b + d| * 195 :=
  no_mss_195_28_abs_rev hs (by assumption)

-- F5: the census form at 223 : 167 without b² ≠ d².
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    |b + d| * 167 ≠ |h + f| * 223 :=
  no_mss_223_167_abs_weak hs (by assumption)

-- F6: the reversed census form 167 : 223 without distinctness.
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) :
    |h + f| * 167 ≠ |b + d| * 223 :=
  no_mss_223_167_abs_rev hs (by assumption)

-- F7: the signed form at 195 : 28 with only b² ≠ d².
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbd2 : b ^ 2 ≠ d ^ 2) :
    (b + d) * 28 ≠ (h + f) * 195 :=
  no_mss_195_28_weak hs hbd2 (by assumption)

-- F8: the signed form at 195 : 28 with only b² ≠ f².
example {a b c d e f g h i T : ℤ} (hs : IsMSS a b c d e f g h i T) (hbf2 : b ^ 2 ≠ f ^ 2) :
    (b + d) * 28 ≠ (h + f) * 195 :=
  no_mss_195_28_weak hs (by assumption) hbf2
