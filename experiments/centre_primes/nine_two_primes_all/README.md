# nine_two_primes_all: Theorem T2, all exponents (research session, round 9)

Written with Claude (an AI model) for this project (agent i17c, run 17, 30 November 2026). Added in run 17 so that every folder of
`experiments/` has a README; the files of this folder are unchanged. Nothing here is counted in the census.

**What.** Theorem T2: for all `k, l ≥ 1` no 3×3 magic square of nine distinct squares with coprime entries has centre root `p^k q^l`; with Lemma R1, the centre root has three distinct primes `≡ 1 (mod 4)`. Not new as a statement (claimed earlier in the AI-generated, unrefereed uwe-schwarz archive, by another method). In Lean since run 15 (`NineTwoPrimes*.lean`, `centre_three_split`); a cover page is `docs/reading/THREE_CENTRE_PRIMES.md`. **Read.** `NOTES.md`, then `NINE_TWO_PRIMES_ALL.md` (revision 3). **Tier.** C (and A for the Lean proof). **LEDGER.** Tier C row "Theorem T2 (nine squares, two primes, all exponents)"; tier A row "Theorem T2 with Lemma R1 in Lean". **Review.** the session's own check (`../nine_two_primes_check/`) and z34 (holds; programs in `../../../reviews/checks/z34/`). **CI.** job `research`.
