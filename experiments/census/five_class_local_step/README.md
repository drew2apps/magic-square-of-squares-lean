# l12-five-class-step3: the five-class step 3 at the three twice-square ratios, once more (long-running session, round 20)

Written with Claude (an AI model) for this project (agent z52, run 17, 30 November 2026). Added by the integrator z52 so that every
folder of `experiments/` has a README; the other files of this folder are the long-running session's, as delivered
(round-20 checkpoint), apart from the integrator's note and the wording fixes in `NOTES_L12.md`. Nothing here is counted
in the census.

**What.** L12: step 3 of `docs/SECOND_DESCENT_CHAIN.md` (the five-class local step) at (719,161), (991,263), (809,409),
by a program written from the prose (`l12_step3.py`; discs of `P¹(ℤ_p)`, wildcards, unit scaling, labels modulo `π⁵` at
2, the same method as `scripts/census/second_descent/indep_class.py`): only the tuples of `t = 0` and `t = ∞` survive at each,
with the same count after every prime as `indep_class.txt`. The chain already had five implementations of this step;
this is one more, not a new method. **Read.** `NOTES_L12.md`. **Tier.** D (computed, exact). **LEDGER.** None of its
own: it re-checks step 3 of the chain (tier D row "The local step of the second descent by exhaustion" and the
`indep_class.py` row). **Review.** z52 (run 17): holds; the survivors equal `indep_class.txt`'s at all three ratios and, at
(719,161) and (991,263), the boxes left by the five-class Lean certificates of the run-17 builders K5
(`CensusLocalStep5At719.lean`) and K6 (`CensusLocalStep5At991.lean`), a different method (residue lines), after the
class map `PL = (1+i)·conj(γL)`, `PU = (1+i)·γU`. **CI.** The two lines of `NOTES_L12.md` (about 15 s and 1.5 min);
not yet in a job.
