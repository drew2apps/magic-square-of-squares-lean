Written with Claude (an AI model) for this project.

# `experiments/centre_primes/`: nine squares: the primes of the centre root

Added in 0.9.0, when `experiments/` was regrouped by topic; the paths in this folder's notes and programs were updated to the new layout (the old paths: [docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Labels used here (tiers, result names such as G1E or M3-12, agent and review ids such as z15 or REV25-A, run numbers) are explained in [docs/GLOSSARY.md](../../docs/GLOSSARY.md).

Results on the primes `≡ 1 (mod 4)` of the centre root of a magic square of nine squares: Theorem S (a finiteness bound, given a quoted theorem), Lemma R1 again (Theorem S1), Theorem 124 and Theorem T2 (two primes; T2 also in Lean, `centre_three_split`), and three primes. Tier C (written proofs, not yet peer-reviewed; their computational steps are exact scripts), with A for the Lean statements. Not counted in the census.

| Folder | What (from its README) | Tier | Until 0.8.5 |
|---|---|---|---|
| [`nine_three_primes/`](nine_three_primes/README.md) | nine squares, three primes (research session, round 9) | C. | `experiments/research-pairing/nine_three_primes/` |
| [`nine_two_primes/`](nine_two_primes/README.md) | Theorem 124 (research agent N9, run 14) | C (a written proof whose computational steps are exact scripts that were run). | `experiments/research-pairing/nine_two_primes/` |
| [`nine_two_primes_all/`](nine_two_primes_all/README.md) | Theorem T2, all exponents (research session, round 9) | C (and A for the Lean proof). | `experiments/research-pairing/nine_two_primes_all/` |
| [`nine_two_primes_check/`](nine_two_primes_check/README.md) | the session's check of Theorem T2 (round 9) | a record of a check (the theorem is tier C). | `experiments/research-pairing/nine_two_primes_check/` |
| [`sunit_r1/`](sunit_r1/README.md) | Theorem S1, a second proof of Lemma R1 (research session, round 8) | C (A for Lemma R1 in Lean). | `experiments/research-pairing/sunit_r1/` |
| [`sunit_theorem/`](sunit_theorem/README.md) | Theorem S, a finiteness bound (research session, rounds 6–7) | C (Theorem S rests on a quoted theorem, tier E). | `experiments/research-pairing/sunit_theorem/` |
