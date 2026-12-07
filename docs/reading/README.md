Written with Claude (an AI model) for this project.

# Reader packets: cover pages for a person asked to check one result

**These are drafts: none has been sent or published.** Each page
was written by an AI model (agent i17c, run 17, 30 November 2026; later packets as their rows say, (h) by POL in 0.9.1) from the files it names; neither the
pages nor the work they describe has been peer-reviewed.

Each packet is a cover page of at most two pages for one result: the statement with every hypothesis; the files to
read, in order, with a time estimate; what the Lean kernel or a computer did and what is left to the reader; what to
check first; the known gaps, from `LEDGER.md` and the reviews. No packet adds mathematics: each points to proofs that
are already in the repository.

| Packet | Result | Tier | Where | Reading time (statements and proofs as described) |
|---|---|---|---|---|
| [(a)](CHAIN_195_223.md) | No 3×3 magic square of nine distinct squares has edge ratio 195:28 or 223:167 (the eleven-step second-descent chain, end to end); counted in the census by the owner's decision | A | `lean_rank/LeanRank/NoMSS195Final.lean` (`no_mss_195_28`, `no_mss_223_167`) | about a day for the statements of every step |
| [(b)](LOCAL_LAWS.md) | LL-2, LL-5, LL-S: when the tuples `τ⁺ = (2,1,1,7)`, `τ⁻ = (2,1,14,2)` pass the exact local test over `ℤ_2`, `ℤ_5` | A (written proofs C) | `MagicSquareOfSquares/LocalLaw*.lean`; `experiments/local_laws_and_pairings/local_law_2_5/LOCAL_LAW.md` | about 5 hours |
| [(c)](THEOREM_124.md) | Theorem 124: no primitive 3×3 magic square of nine distinct squares has centre root `p^k q^l` with `k, l ≤ 124` | C (implied by (d), A) | `experiments/centre_primes/nine_two_primes/NINE_TWO_PRIMES.md` | about 5 hours |
| [(d)](THREE_CENTRE_PRIMES.md) | The centre root of a 3×3 magic square of nine distinct squares has three distinct prime factors `≡ 1 (mod 4)` (statement claimed earlier by github.com/uwe-schwarz/magic-squares-of-squares) | A | `MagicSquareOfSquares/NineTwoPrimesFinal.lean` (`centre_three_split`) | about 7 hours |
| [(e)](FIVE_CLASS_STEP.md) (a stub) | The five-class local step (`cls_of_entryCls5`) and the exclusions of 991:263, 627:364, 719:161, 440:279 that use it (X9's case split, end to end); counted in the census by the owner's decision of 30 November 2026 | A | `MagicSquareOfSquares/CensusLocalStep5.lean`; `lean_rank/LeanRank/NoMSS991Census.lean`, `NoMSS719Census.lean` | not estimated |
| [(f)](FULL_DESCENTS_861_809.md) (a stub) | Rank 0 by a full 2-descent over `ℚ × ℚ(i)` and `ℚ × ℚ(√2)`, and the exclusions of 861:620, 809:409, 609:200 that use it, end to end; counted in the census by the owner's third decision of 30 November 2026 (with it no ratio of the census is open) | A | `lean_rank/LeanRank/Descent861.lean`, `Descent809.lean`; `NoMSS861Final.lean`, `NoMSS809Closed.lean` | not estimated |
| [(g)](M3_12_referee_packet.md) (a referee packet, up to eight pages; p18, run 18) | M3-12: the curves of geometric genus 0 on the minimal resolution of the surface of 3×3 magic squares of squares are the 256 exceptional curves and the 128 conics of the locus with three distinct entries (stated first by Dzoba, 24 October 2026, unrefereed, and checked by Jandhyala; no priority claim; the conic case was proved earlier by MagicNumbers, by another route) | C | `experiments/curves_on_the_surface/round16_moonshot/moonshot_m3_bombieri_lang/MOONSHOT_M3.md` §10 with `ERRATUM_M3.md`; `reviews/review_m3v.md` | not estimated |
| [(h)](THEOREM_B.md) (0.9.1; POL) | Theorem B (forced class): on an explicit family of odd edge ratios the Cassels–Tate pairing of the forced class is `(−1)^{s/4}`; so, when `s ≡ 4 (mod 8)`, neither the ratio nor its opposite-parity partner is the edge ratio of a magic square of squares, and infinitely many such ratios pass every congruence test of the census | C | `experiments/fibre_arithmetic_and_selmer/forced_class/theorem_b/PROOF.md` | about a day |
| [(i)](G1E_READER.md) (0.9.0; DOCS) | G1E: every curve of geometric genus ≤ 1 on the minimal resolution of the surface of 3×3 magic squares of squares maps to a point or one of 13 special lines; so the 16 curves over the centre line are the only curves of genus 1, and the 256 exceptional curves and 128 conics the only curves of genus 0 (no degree bound) | C | `experiments/curves_on_the_surface/genus1_classification/G1E.md`, `h1/H1.md`; `reviews/review_refg1e.md`, `reviews/review_rev25a.md` | about 7 pages and 300 lines of code |

## One page per counted Lean closure (run 18)

The nine census ratios counted closed on Lean proofs, one page each (written by agent d18, run 18, 30 November 2026,
from the Lean files, `docs/SECOND_DESCENT_CHAIN.md`, `LEDGER.md` and the reviews R17L, R17M, R17N): the statement (Lean
name, words, hypotheses), the chain in at most twelve steps with the Lean name and file of each, the curves with their
Weierstrass coefficients and how rank 0 is proved, what is trusted, the separate review, and what to check first. Every
census pair, with its method and the tier of its closure, is in [`docs/CENSUS_TABLE.md`](../CENSUS_TABLE.md).

| Ratio | Counted since | Rank-0 curve, and how | Separate review |
|---|---|---|---|
| [195 : 28](ratio_195_28.md) | run 16 | `y² = x(x − 77618)(x − 49729)`; full 2-descent certificate | R17L |
| [223 : 167](ratio_223_167.md) | run 16 | through its partner 195 : 28 | R17L |
| [991 : 263](ratio_991_263.md) | run 17 (second decision) | `C991 : y² = x(x − 42978642333)(x + 43697445792)`; full 2-descent certificate | R17M |
| [627 : 364](ratio_627_364.md) | run 17 (second decision) | through its partner 991 : 263 | R17M |
| [719 : 161](ratio_719_161.md) | run 17 (second decision) | two curves carried into `y² = x(x² − 179676x + 408405464644)`; 2-isogeny descent | R17M |
| [440 : 279](ratio_440_279.md) | run 17 (second decision) | through its partner 719 : 161 | R17M |
| [861 : 620](ratio_861_620.md) | run 17 (third decision) | `y² = x(x² + 2289517201409088004x + 1384466520307932706250913766056326404)`; full 2-descent over `ℚ × ℚ(i)` | R17M, R17N |
| [809 : 409](ratio_809_409.md) | run 17 (third decision) | `y² = x(x² + 3729952748x + 286616173619549764)`; full 2-descent over `ℚ × ℚ(√2)` | R17M, R17N |
| [609 : 200](ratio_609_200.md) | run 17 (third decision) | through its partner 809 : 409 | R17M, R17N |

What a reader may assume in every packet: nothing has been independently refereed; the reviews named are by separate AI
agents (`reviews/README.md`); the tiers are those of `LEDGER.md`; prior art is in `docs/NOVELTY.md`. Where a packet says a
computation was rerun, it was rerun by agent i17c in this tree on 30 November 2026 (UTC):

- packet (c): `fs2_primes.py 248` (63 s) and `direct90.py 124` (136 s), in
  `experiments/centre_primes/nine_two_primes/`, with `python3 -I -B` (Python 3.13, PARI 2.17.4 through cypari2):
  both end with `# matches` against the committed `fs2_primes_248.txt` and `direct124.txt`; no file was written.

No Lean was built for these pages (the container has no Lean); the Lean results rest on CI's jobs `build` and `rank`
as `LEDGER.md` says.
