# seven_cone_symmetric: the three symmetric cone supports of the seven-square residual (run 16, research round 14, sub-agent `conesym`)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `CONE_SYMMETRIC.md` (statements 7H-S-1 … 7H-S-9) and `NOTES.md`. On the supports `(k,k),(k,−(k−1)),(k−1,−k)`,
`k = 4, 5, 6` (12 sign patterns), a non-degenerate solution of relation (E) gives `x ∈ ℚ` with `f1(x)`, `−x`, `x + 4`
squares, hence points on four curves C1–C4 of genus `k − 1, k − 1, k − 1, k`. `k = 4`: `J(C2)(ℚ) = 0` (2-Selmer group
trivial, no torsion), so `C2(ℚ) = {(0,0)}`; `k = 5`: `C1` has rank 2 and Chabauty–Coleman at 11 and 13 gives
`C1(ℚ) = {∞, (−3,±1), (0,±2)}`; `k = 6`: `C2` has rank 1, `C2(ℚ) = {(0,0), (−1,±2)}`. None of these points is a
configuration: no solution with two Gaussian blocks of coprime norms on these supports. No census count changes.

**Tier.** D (computed), as `seven_cone_diagonal/`.

**Reviewer.** z50 (`reviews/review_z50.md`, `reviews/checks/z50/`, in CI): holds. `k = 4` fully re-checked (Selmer
group 0 for four choices of `S`, `#J(𝔽_p)` by naive point counts). `k = 5`: rank 2 re-checked; `C1(ℚ)` re-derived at
both of the agent's primes, 11 and 13, with z50's own constants of integration (no passagemath), and the closure also
at 11 from the problem's congruences alone (refined by dividing out the degenerate factor). `k = 6`: re-derived at a
new prime, 3; the agent's 11 and 13 not re-checked. Correction applied: "`πσ ∈ (1 ± i)ℚ`".

**Prior art.** The agent's searches (`CONE_SYMMETRIC.md` §7; Auel–Singer's abstract read): nothing on these curves;
no novelty is claimed.

**Depends on.** Relation (E) only, as `seven_cone_diagonal/`; PARI/cypari2; `7H-S_chabauty.py` needs passagemath and
an empty stand-in for `sage.misc.profiler` (see `NOTES.md`); not in CI.

**Files.** As delivered.
