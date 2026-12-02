import LeanRank.M3K14Kummer

/-!
# REFK14: is K14's forge F25 diagnostic? A control: must COMPILE (it does: REFK14's lean-ci run 46800034025)

Written by an AI model (refk14, run 20); not read by a person. Not part of the library. Title line corrected by the
integrator i20 (run 20; it read "expected: ONE error, at the line of D1", REFK14's suspicion before the run withdrew it).
K14's F25 claims `r = 3` for the row `α = 0` and is refused by `have h := table1_r.1; omega`, with the message
"omega could not prove the goal: No usable constraints found". D1 applies the same mechanism to the TRUE value `r = 2`.
If D1 were refused too, F25's refusal would not depend on the claim being false; D1 compiles, so it does.
-/

set_option autoImplicit false

open LeanRank.M3Finite LeanRank.M3Rank LeanRank.M3K14

-- D1: the true statement, by F25's mechanism
example : Module.finrank (ZMod 2) ((Submodule.span (ZMod 2) (vecSet (mask cells :: [[(-1, -1), (0, -1), (1, -1)], [(-1, 1), (0, 1), (1, 1)], [(-1, 0), (0, 0), (1, 0)]].map mask))).map (Submodule.span (ZMod 2) {toVec (mask cells)}).mkQ) = 2 := by have h := table1_r.1; omega
