# x9_plain_descent_routes: rank-0 routes by a plain 2-descent for three pairs open in run 16 (run 16, agent X9)

Written with Claude (an AI model) for this project (agent I16a, the run-16 integrator).

**What.** `LEANABLE_ROUTES.md` (X9's note, with review z46's corrections applied) and `X9_REPORT.md` (X9's log). For the
twice-square member of each open pair, the two tuples left by step 3 of `SECOND_DESCENT_CHAIN.md` are those of `t = 0` and
`t = ∞`; splitting the cases gives quartics with a rational class in each case and, for each pair, a summand of rank 0
by a plain 2-descent: (991,263) (and (627,364) by `partner_forms`): full 2-descent, `dim Sel² = 2`; (719,161) (and
(440,279)): 2-isogeny descent, bound 0; also (440,279) directly by a sextic quotient; (809,409) (and (609,200)): a
full 2-descent over `ℚ × ℚ(√2)` on a 2-isogenous ℤ/2 curve, `dim Sel² = 1`. Step 8 returns only degenerate `t`.
Nothing here changes the census by itself: these are candidate routes (tier D). Since run 17 the routes of (991,263), (627,364) and of (719,161), (440,279) are in Lean end to end (`lean_rank/LeanRank/NoMSS991Census.lean`, `NoMSS719Census.lean`; build agents K6 and K5), and on those Lean proofs, not on this folder, the census counts the four as closed (`docs/DECISIONS.md` §2). Since the third decision of run 17 the route of (809,409), (609,200) is in Lean end to end too (`lean_rank/LeanRank/NoMSS809Closed.lean`, build agent K9, with the rank 0 of its ℤ/2 curve by build agent K8's full 2-descent over `ℚ × ℚ(√2)`, `Descent809.lean`), and on that Lean proof, not on this folder, the census counts the two as closed (`docs/DECISIONS.md` §3): 425 listed, 425 closed, 0 open (integrator's note, i17i).

**Tier.** D (computed), with the chain's tier-C steps, as the chain's closures ("second descent, counted apart"): step 3 (five AI implementations of one
specification), identities (sympy; Lean only for the factors of step 4), rank 0 by PARI plus own exact descents (X9 two
programs, z46 one), step 8 (X9 `verify_eq.py`, z46 `step8.py`). Not "proved".

**Reviewer.** z46 (`reviews/review_z46.md`, scripts in `reviews/checks/z46/`): holds, with gaps that are stated: the
case split needs the five-class step 3; the partner direction is `partner_forms` (not `partner_forms_half`); the Lean
certificate `RankZeroGen.Cert.check` as written leaves 109 of the 2¹⁷ classes at (991,263). Beyond the census, of X9's
extension 11 of 18 twice-square ratios are closed by z46's own code, 7 by PARI only.

**Prior art.** Not in the repository before (`SECOND_DESCENT.md` §2 discarded these quartics; review z46). External
sources of z35 not searched for the case split; no novelty is claimed.

**Depends on.** `SECOND_DESCENT_CHAIN.md` steps 1–11, the step-3 programs named above, the Lean lemmas `partner_forms`,
`G1.fullSquares_inv`, PARI/cypari2.

**Files.** Scripts (`sys.path` lines changed to paths relative to the file), JSON/JSONL outputs and run logs (`*.log`),
as delivered. `lean_sem_991.json`: X9's emulation of `RankZeroGen.Cert.check` (109 survivors).
