Written by an AI model (i17c; packet (e) by i17f, packet (f) by i17i), not read by a person.

# Reader packets: cover pages for a person asked to check one result

**For the owner: these are drafts. Nothing has been sent to anyone, and nobody has been asked to read them.** Each page
was written by an AI model (agent i17c, run 17, 30 November 2026) from the files it names; no person has read the
pages or the work they describe.

Each packet is a cover page of at most two pages for one result: the statement with every hypothesis; the files to
read, in order, with a time estimate; what the Lean kernel or a computer did and what is left to the reader; what to
check first; the known gaps, from `LEDGER.md` and the reviews. No packet adds mathematics: each points to proofs that
are already in the repository.

| Packet | Result | Tier | Where | Reading time (statements and proofs as described) |
|---|---|---|---|---|
| [(a)](CHAIN_195_223.md) | No 3×3 magic square of nine distinct squares has edge ratio 195:28 or 223:167 (the eleven-step second-descent chain, end to end); counted in the census by the owner's decision | A | `lean_rank/LeanRank/NoMSS195Final.lean` (`no_mss_195_28`, `no_mss_223_167`) | about a day for the statements of every step |
| [(b)](LOCAL_LAWS.md) | LL-2, LL-5, LL-S: when the tuples `τ⁺ = (2,1,1,7)`, `τ⁻ = (2,1,14,2)` pass the exact local test over `ℤ_2`, `ℤ_5` | A (written proofs C) | `MagicSquareOfSquares/LocalLaw*.lean`; `experiments/research-pairing/local_law_2_5/LOCAL_LAW.md` | about 5 hours |
| [(c)](THEOREM_124.md) | Theorem 124: no primitive 3×3 magic square of nine distinct squares has centre root `p^k q^l` with `k, l ≤ 124` | C (implied by (d), A) | `experiments/research-pairing/nine_two_primes/NINE_TWO_PRIMES.md` | about 5 hours |
| [(e)](FIVE_CLASS_STEP.md) (a stub) | The five-class local step (`cls_of_entryCls5`) and the exclusions of 991:263, 627:364, 719:161, 440:279 that use it (X9's case split, end to end); counted in the census by the owner's decision of 30 November 2026 | A | `MagicSquareOfSquares/CensusLocalStep5.lean`; `lean_rank/LeanRank/NoMSS991Census.lean`, `NoMSS719Census.lean` | not estimated |
| [(f)](FULL_DESCENTS_861_809.md) (a stub) | Rank 0 by a full 2-descent over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`, and the exclusions of 861:620, 809:409, 609:200 that use it, end to end; counted in the census by the owner's third decision of 30 November 2026 (with it no ratio of the census is open) | A | `lean_rank/LeanRank/Descent861.lean`, `Descent809.lean`; `NoMSS861Final.lean`, `NoMSS809Closed.lean` | not estimated |
| [(d)](THREE_CENTRE_PRIMES.md) | The centre root of a 3×3 magic square of nine distinct squares has three distinct prime factors `≡ 1 (mod 4)` (statement claimed earlier by github.com/uwe-schwarz/magic-squares-of-squares) | A | `MagicSquareOfSquares/NineTwoPrimesFinal.lean` (`centre_three_split`) | about 7 hours |

What a reader may assume in every packet: nothing has been read by a person; the reviews named are by separate AI
agents (`reviews/README.md`); the tiers are those of `LEDGER.md`; prior art is in `NOVELTY.md`. Where a packet says a
computation was rerun, it was rerun by agent i17c in this tree on 30 November 2026 (UTC):

- packet (c): `fs2_primes.py 248` (63 s) and `direct90.py 124` (136 s), in
  `experiments/research-pairing/nine_two_primes/`, with `python3 -I -B` (Python 3.13, PARI 2.17.4 through cypari2):
  both end with `# matches` against the committed `fs2_primes_248.txt` and `direct124.txt`; no file was written.

No Lean was built for these pages (the container has no Lean); the Lean results rest on CI's jobs `build` and `rank`
as `LEDGER.md` says.
