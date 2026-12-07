# nine_two_primes: Theorem 124 (research agent N9, run 14)

Written with Claude (an AI model) for this project (agent i17c, run 17, 30 November 2026). Added in run 17 so that every folder of
`experiments/` has a README; the files of this folder are unchanged. Nothing here is counted in the census.

**What.** Theorem 124: for `1 ≤ k, l ≤ 124` no 3×3 magic square of nine distinct squares with coprime entries has centre root `p^k q^l` (`p ≠ q` primes `≡ 1 (mod 4)`); implied since run 15 by the Lean theorem `centre_three_split`, and kept as a bounded statement with its own proof. A cover page for a reader is `docs/reading/THEOREM_124.md`. **Read.** `NOTES.md`, then `NINE_TWO_PRIMES.md`. **Tier.** C (a written proof whose computational steps are exact scripts that were run). **LEDGER.** Tier C row "Theorem 124 (nine squares, two primes)". **Review.** z33 (holds; programs in `../../../reviews/checks/z33/`). **CI.** job `research` (the table to `n = 180`, the BB step to `k, l ≤ 40`; the full-size steps are in no job).
