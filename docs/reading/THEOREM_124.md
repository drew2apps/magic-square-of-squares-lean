Written by an AI model (i17c), not read by a person. A draft cover page (run 17, 30 November 2026); nothing has been
sent to anyone. No new mathematics: it points to the existing proof.

# Reader packet (c): Theorem 124, nine squares with two primes in the centre

## The statement

`experiments/research-pairing/nine_two_primes/NINE_TWO_PRIMES.md` §0 (research agent N9, run 14, 28 November 2026),
tier C (a written proof whose computational steps are exact scripts that were run), not in a release:

> **Theorem 124.** Let `p ≠ q` be primes `≡ 1 (mod 4)` and `1 ≤ k, l ≤ 124`. There is no 3×3 magic square of nine
> distinct squares whose entries have no common factor and whose centre is `e²` with `e = p^k q^l`.

**Corollary** (the same section): no 3×3 magic square of nine distinct squares has a centre `e²` such that `e` has at
most two distinct prime factors `≡ 1 (mod 4)`, each to an exponent at most 124 (any power of 2 and any primes
`≡ 3 (mod 4)` allowed): scale to coprime entries; one prime or none is excluded by Lemma R1 (in Lean,
`FewSplitPrimes.lean`).

"Magic" means the three rows, the three columns and the two diagonals have the same sum; the square is not assumed
primitive in the corollary, and is in the theorem ("no common factor").

**Its place today.** The statement is implied by Theorem T2 with Lemma R1, which is kernel-checked since run 15
(`NineTwoPrimes.centre_three_split`, reader packet (d)): every exponent, no primitivity. Theorem 124 stays as a bounded
statement with its own proof, by a different method (a factor table of `2^n ± 1`); checking it checks that method,
not a new fact. Prior art: the two-prime case for all exponents was claimed earlier, with another written proof, in
the AI-generated, unrefereed archive github.com/uwe-schwarz/magic-squares-of-squares (20 August 2026 by its git
log); `NOVELTY.md`, row NSQ-05 and section 5.

## What a computer did, and what is left to the reader

**Two exact computations** (Python integers and PARI 2.17.4 through cypari2; each script ends with an assertion
against its committed output, `# matches`):

- `fs2_primes.py 248`: the complete factorisations of `2^n ± 1` for `n ≤ 248` (through `Φ_d(2)`), every factor proved
  prime by PARI's `isprime` (no certificate stored), and the list of primes `p ≡ 1 (mod 4)` with `p² | 2^n ± 1`:
  within this range only 5, 13, 17, 1093 occur (`fs2_primes_248.txt`).
- `direct90.py 124`: the pattern BB of §4 with `p, q` in that list, `g = h = 1`, all `k, l ≤ 124`: 187,392 exact
  evaluations in `ℚ(i)` of the two polynomials `P1`, `P2`, never both zero, with a positive control in every case
  (`direct124.txt`).

Neither full-size run is in a CI job (CI runs the table to `n = 180` and the BB step to `k, l ≤ 40`). Rerun on
30 November 2026 by agent i17c, in this tree: both end with `# matches` (see the run times in
`docs/reading/README.md`).

**Left to the reader: the written proof** (`NINE_TWO_PRIMES.md` §1, §3, §4), read so far only by AI agents (review z33,
"holds"): the reduction to coprime entries and to the deviations `a, b, a + b, a − b` (§1.1); the parametrisation
`x = ±e²·sin t_x` by Gaussian primes (§1.2); Step U (in every triple the largest exponent is attained twice, §1.3);
the support, four vectors `X1, X2, S1, S2` and `192(2k − 1)(2l − 1)` cases (§1.4); Lemma FS, Propositions FS2 and A
(§3); the assembly by patterns AA, AB, BA, BB (§4).

## Files to read, in order

| # | File | What | Time |
|---|---|---|---|
| 1 | `NINE_TWO_PRIMES.md` §0 | The results, what the proof uses, why 124 (`5⁴ \| 2^{250} + 1`) | 15 min |
| 2 | `NINE_TWO_PRIMES.md` §1 | The set-up: reduction, parametrisation, Step U, the support, the equations | 1 h |
| 3 | `NINE_TWO_PRIMES.md` §3 | The first step at both places: Lemma FS, Propositions FS2 and A (the heart of the method) | 1–2 h |
| 4 | `NINE_TWO_PRIMES.md` §4 | The proof of Theorem 124 from §1, §3 and the two computations | 30 min |
| 5 | `fs2_primes.py`, `direct90.py` (and their outputs) | The two computations; what is asserted | 45 min |
| 6 | `reviews/review_z33.md` | The review: the proof line by line, an independent re-implementation of both computational steps (no FS2 filter: 23,522,304 evaluations, none zero), mutations of the scripts | 45 min |
| 7 | `NOTES.md` (same folder) | Every script, its output and its time; the independent eliminations `nine2.py` (`k, l ≤ 5`) and `nine2fast.py` (`k, l ≤ 12`) | 15 min |

All files of items 1–5 and 7 are in `experiments/research-pairing/nine_two_primes/`; the reviewer's programs are in
`experiments/referee_z33/`.

## What to check first

1. §1.4, the support: that at least three of the four vectors have `α = k` and at least three have `|β| = l`, so that
   only `X1 = (k, l)`, `X2 = (k, −l)`, `S1 = (k, β)`, `S2 = (α, ±l)` remain. Everything after depends on it.
2. Proposition FS2 (§3): if `S2` has role `c` or `d`, then `p^{2g}` divides `2^n − 1` or `2^n + 1` for an explicit
   `1 ≤ n ≤ 2l`. This is what turns the problem into the factor table.
3. Pattern AB of §4 (the values `Re(σ²)`, `Im(σ²)` for `q = 5, 13, 17, 1093`): a short hand check.

## Known gaps (from `LEDGER.md`, `NOTES.md` and review z33)

- **Read by no person**; one AI review (z33). Not in Lean as stated (it is implied by the Lean theorem of packet (d)).
- The factor table rests on PARI's primality proofs, with no certificate stored; review z33 recomputed it
  independently, the 171 factors above `2^64` also by APRCL alone.
- Review z33 found that `direct90.py` had no positive control (a mutated evaluator still passed); since then it asserts
  one in every case. It also found that Proposition FS holds only in pattern B at `π`, which §0 now says.
- Theorem 124 does not reach `max(k, l) > 124`: from `l = 125` on, `g = 2` is possible for `p = 5`, and the table
  beyond `n = 248` was not computed.
