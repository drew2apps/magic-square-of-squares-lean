# seven_cone_diagonal: the three diagonal cone supports of the seven-square residual (run 16, research round 14, sub-agent `conediag`)

Written with Claude (an AI model) for this project (agent I16c, the run-16 integrator).

**What.** `CONE_DIAGONAL.md` (statements 7H-D-0 … 7H-D-4) and `NOTES.md` (files, commands, run times). On the supports
`(k,−k),(k,k),(k−1,−(k−1))`, `k = 4, 5, 6` (12 sign patterns of the 34 cone supports left after rounds 12–13b and X7),
relation (E) gives a rational `t` with `1 + t²`, `P(t)`, `P(−t)` squares, hence a point on `D1: y² = H(x)`, `x = t²`,
of genus `k − 1`. A 2-descent bounds rank `J(D1)(ℚ)` by `k − 2` (class groups certified with `bnfcertify`, no GRH),
explicit classes reach the bound, and Chabauty–Coleman with the congruence conditions of the problem at two primes
per `k` (5, 7; 23, 19; 13, 11) leaves only the known points: no solution with two Gaussian blocks on these supports.
For `k = 4`, `D1(ℚ)` has exactly 11 points. Nothing here changes the census (425 closed, 0 open since the third decision of run 17).

**Tier.** D (computed): the reduction 7H-D-0 is a written argument with exact identity checks; the ranks and the
`p`-adic integrations are programs (PARI; the Chabauty scripts use passagemath's Coleman integration).

**Reviewer.** z50 (`reviews/review_z50.md`, scripts in `reviews/checks/z50/`, in CI): holds. Own 2-descent with
other models and other sets `S` reproduces all three Selmer bounds; the annihilating differentials, recomputed without
Frobenius and without passagemath from `p`-adic logarithms on the kernel of reduction, equal the agent's `ω̄` at all
six `(k, p)`. Gaps: PARI must be trusted; no Magma check exists.

**Prior art.** The agent's web searches (`CONE_DIAGONAL.md` §8; titles and snippets only) found nothing on these
curves; no novelty is claimed.

**Depends on.** Relation (E) of `seven_two_primes/SEVEN_TWO_PRIMES.md` §1 only (none of the eliminations of rounds
10–13, not (HC2)); which supports are open rests on rounds 10–13b and X7 (reviews z38, z41, z47, z49).

**Files.** As delivered (scripts end with `# matches`; outputs are their standard output). `7H-D-chabauty.py` and
`7H-D-firstorder.py` need Sage pieces (passagemath) and are not in CI; review z50's programs are.
