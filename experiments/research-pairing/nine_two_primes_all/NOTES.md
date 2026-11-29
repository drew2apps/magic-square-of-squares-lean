Written by an AI model, not read by a person.

# nine_two_primes_all

- `NINE_TWO_PRIMES_ALL.md` (revision 3): Theorem T2, nine squares with centre root p^k q^l impossible for all k, l (tier C; the statement was claimed earlier, by a different method, in the AI-generated, unrefereed uwe-schwarz archive, 20 Aug 2026); Lemma X (exact relations; also in that archive), Lemma H (precision pi^(4k-2g)); sections 4 to 6 close the patterns BB, mixed, AA. Research session; checked by a hostile sub-agent (`../nine_two_primes_check/`); reviewed by a separate AI agent, z34 (run 15; `reviews/review_z34.md`): holds, fixes R1 to R10 applied.
- `lemma_h_check.py` -> `lemma_h_check.txt`: congruence (1) on 400 random cases, the non-vanishing cases, the table n <= 26, the two end games. Run from the repository root with `python3 -I experiments/research-pairing/nine_two_primes_all/lemma_h_check.py`; a few seconds; ends `# matches`.
- Rests on agent N9's sections 1.1 to 1.4 (support) and on unique factorisation in Z[i]. In Lean since run 15 (`MagicSquareOfSquares/NineTwoPrimes*.lean`, with Lemma R1, without primitivity; review z40; `LEDGER.md`, tier A).
