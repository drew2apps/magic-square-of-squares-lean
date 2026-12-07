# x7_side_chabauty: the seven-square side supports with twist ±3 (run 16, agent X7)

Written with Claude (an AI model) for this project (agent I16a, the run-16 integrator).

**What.** `X7_SIDE_MOD8.md` (X7's note, with review z49's replacement texts applied) and `X7_REPORT.md` (X7's log).
Lemma X7-M8 (`μ ≡ 1 + e₁ + e₃ (mod 8)`; the same statement as round 13's 7G-M-1, found independently; it closes the
20 open side sign patterns with `e₃ = −1`, which 7G-M-1a closed earlier). Theorems X7-C54, X7-C65: the side families
`(K, m) = (5, 4)` and `(6, 5)` with `e₁ = e₃ = +1` have no configuration, for every `p, q, μ` and exponent of the other
prime: every configuration gives a rational point with `x_C ≠ ±2` on `C₊: y² = (x + 2)D̃(x)` (genus 5, resp. 6), and
`C₊(ℚ) = {∞, (−2, 0), (2, ±6)}` by a 2-descent (rank of the Jacobian 1, resp. 2; class groups and units certified by
`bnfcertify`) and Chabauty–Coleman at 3. With these, all 20 side supports of the round-12 list (`k, l ≤ 6`) are closed:
residual 86 → 66; with rounds 13/13b, **34 supports** (since round 14 the current list is 28: `../seven_cone_residual/README.md`; 9 interior, 25 of shape 2b; 112 sign patterns; none with
`k + l ≤ 6`). The seven-square two-prime case stays open. No census count changes.

**Tier.** D (computed): the 2-descents and the `p`-adic integrations are programs, PARI and (for the review) Sage must be
trusted; no written proof with every step in exact arithmetic. Lemma X7-M8: a written proof checked by script (tier C).
The extension to every `l` outside the `k, l ≤ 6` list rests on the round-10 assignment of sign patterns (not checked).

**Reviewer.** z49 (`reviews/review_z49.md`, scripts in `reviews/checks/z49/`): holds (tier D). Both Selmer
dimensions reproduced by an own 2-descent (Hilbert-symbol local classes); `C₊(ℚ)` re-proved by Chabauty at other primes
with Sage's Coleman integrals, given the ranks (p = 5 for (5,4), with 7, 11, 13 consistent but not decisive; p = 11 and 19 for (6,5)); X7's repaired pair integration equals
Sage's to `O(3^58)`. Prior art: none found (bounded search: uwe-schwarz, Auel–Singer, one web search).

**Depends on.** Theorems HgSide (b), (d) and Lemma HgT (tier C, rounds 10–11, review z38) for `μ = ±3` (so for the corollary that `e₃ = +1` forces `μ = +3`); X7-M8 is the same lemma as 7G-M-1, not a separate closure; Lemma X's
side identity; the round-12 residual list (`../seven_cyclotomic/residual_k6_l6_round12.txt`) and, for the combined count,
round 13b's list (review z47); PARI/cypari2.

**Files.** Scripts (`ROOT` lines changed to paths inside the tree) and outputs as delivered. Not committed: the caches
`cache_R512_Q0.txt`, `cache_R512_Q1.txt` (24 MB) that `x7_chabauty65.py` reads; without them it recomputes the
multiples and writes the caches next to itself (run it on a copy). Not in CI (PARI/Sage runs of minutes).
