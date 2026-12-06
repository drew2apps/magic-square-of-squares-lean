# Round 9 (28 November 2026): nine squares and two primes, all exponents; three primes

Written by an AI model, not read by a person. Tier D when written; after review in run 15 (z34, z35, z36) Theorem T2,
the three-prime shapes and Theorems N3-P, N3-Q are tier C (written proofs, reviewed by separate AI agents); no counts change.
Each folder is meant to sit under `experiments/research-pairing/` of the repository (main at 016bd8f) and has its own
NOTES.md with run commands and run times. `../../centre_primes/nine_two_primes_all/` is the research session's; `../../centre_primes/nine_two_primes_check/`
and `../../centre_primes/nine_three_primes/` were written by sub-agents (other instances of the same AI model). "Re-run" means the
research session ran the script from the repository root with `python3 -I` and saw `# matches`.

| folder | what | re-run |
|---|---|---|
| `../../centre_primes/nine_two_primes_all/` | priority 1: Theorem T2 (no nine squares with centre root `p^k q^l`, all `k, l`), Lemma X, Lemma H | `lemma_h_check.py` (seconds) |
| `../../centre_primes/nine_two_primes_check/` | hostile check of that proof: every step re-derived; identities tested on non-solutions; cross-check with N9 | `check_endgame.py`, `check_x_h.py` (17 s) |
| `../../centre_primes/nine_three_primes/` | priority 2: seven shapes, exact relations, Theorems N3-P and N3-Q (P and Q when written), the squarefree case, searches | `lemma_x3h3_check.py` (4 s), `classify.py` (11 s) |

Priority 3 was not started (1 and 2 did not stall).

## 1. Two primes, all exponents (`../../centre_primes/nine_two_primes_all/`, `../../centre_primes/nine_two_primes_check/`)

**Theorem T2.** For all `k, l ≥ 1` and primes `p ≠ q`, both `≡ 1 (mod 4)`, there is no 3×3 magic square whose nine entries
are distinct squares without a common factor and whose centre is `(p^k q^l)²`. With Lemma R1 (Lean) and N9 §1.1:
**in any 3×3 magic square of nine distinct squares at least three distinct primes `≡ 1 (mod 4)` divide the centre
root.** This statement is not this repository's: github.com/uwe-schwarz/magic-squares-of-squares
(`research/prime-support/two-block-exponent-one.md`, first committed 20 August 2026; AI-generated, unrefereed, not
checked here) states it with a written proof for all exponents (nine squares; the two edge relations coupled; two
2-isogeny descents by hand); MagicNumbers (labs.ofertiber.com, September 2026) restates it; MathPages kmath417
states it in outline. Lemma H and the end game through `2^n ± 1` differ from that proof; Lemma X's exact
identities have a counterpart there (its (34); `block-balance.md` §7, review z34) (review z35).

The second ingredient the conductor asked for is "a higher-order term at `π`", in this form:
- **Lemma X.** Each relation among three deviations that are all extreme at `π` is an exact identity
  `T = λ·π̄^{4k}` with `λ` a non-zero rational integer and `T` a trinomial in `σ, σ̄`; likewise `U = μ·σ^{4l}` at `σ`.
- **Lemma H.** Because of the exact identity `U = μσ^{4l}`, the relation at `π` holds modulo `π^{4k−2g}`, not only
  modulo `π^{2g}`. This produces a non-zero Gaussian integer of absolute value at most `7q^h p^g` divisible by
  `π^{4k−2g}`, hence `p^{2k−2g} ≤ 7q^h` (the checker shows the constant 5 suffices).
- **Pattern BB** (the open one): with N9's first step `p^{2g} | 2^n ± 1` (`n ≤ 2l`) and the sizes `q^{2l} ≤ 3p^{2k}`:
  `q^l ≤ 21(4^l + 1)`, so `l ≤ 13`, likewise `k ≤ 13`; then `n, n' ≤ 26`, and the only prime `≡ 1 (mod 4)` whose square
  divides some `2^n ± 1` with `n ≤ 26` is 5, so `p = q = 5`: impossible.
- **Mixed patterns**: `p^{2g} < q^h` (N9's Lemma S) times Lemma H gives `p^{2k} < 7q^{2h}`; at the other prime
  `q^{2h} | 2^{n'} ± 1` with `n' ≤ 2k − 1`; so `25^k < 7(4^k + 1)`, only `k = 1`, where `n' = 1`: impossible.
- **Pattern AA**: N9's Proposition A (re-proved in two lines).

No factor table beyond `n ≤ 26` and no enumeration of cases is logically needed. What the conductor's sketch left
(`p ≤ 2l`, Wieferich primes) does not arise: the exponents are bounded first.

**Status.** A written proof, checked the same day by a hostile sub-agent that was told to break it: every step
re-derived; Lemma X and the divisibility in Lemma H tested as identities on non-solutions (a deliberate sign error
is detected in 36,864 of 36,864 tests); all 24 role assignments and 8 signs enumerated for `k, l ≤ 6`; N9's resultants
reproduced (82,944 cases per pattern); a search for exact solutions of either relation with non-prime Gaussian
integers found none, so it tests nothing. Verdict: holds, with eleven wording fixes (applied; revision 2).
It rests on N9's §1.1 to §1.4 (parametrisation, Step U, support), which the checker also re-derived, and on unique
factorisation in `ℤ[i]`. **Reviewed in run 15 by a separate hostile AI agent (z34, `reviews/review_z34.md`): holds,
tier C, with statement and wording fixes (applied, revision 3); kernel-checked since run 15 with Lemma R1 and without
primitivity (`MagicSquareOfSquares/NineTwoPrimes*.lean`, build agent L3, review z40; `LEDGER.md`, tier A); not read by
a person.**

## 2. Three primes (`../../centre_primes/nine_three_primes/`)

- **Shapes (proved by the sub-agent).** Step U holds exactly when each coordinate has at most one non-extreme
  vector. Seven shapes by position of the four vectors in the box (V vertex, E edge, F face, I interior):
  VVVV, EVVV, FVVV, IVVV, EEVV, EFVV, EEEV. Tested against the literal condition on 632,920 subsets.
- **Exact relations.** Lemma X generalises: the cofactor is still a rational integer. The sizes give only
  `P_i ≤ 2·P_j·P_l` for the three prime powers. The first step no longer gives `2^n ± 1`: it gives two congruences
  on two units. So the two-prime argument (one free unit at each place, then sizes) stops exactly here.
- **Theorem N3-P (Theorem P when written; written proof; any number of primes).** No solution has `±v_a ± v_b ± v_c ± v_d = 0`. In particular the
  all-vertex shape is impossible: with three primes in the centre root, one of them divides a deviation. Rests on
  a rank-0 curve of conductor 80 (PARI `ellrank`; and L(E,1) ≠ 0, review z36). Its all-vertex case for exactly three
  primes is §1 of the uwe-schwarz archive's `three-block-squarefree.md` (20 August 2026), by the same curve.
- **Theorem N3-Q (Theorem Q when written; written proof; any number of primes).** No three of the four vectors satisfy `±v_x ± v_y ± v_z = 0` or
  `2v_x ± v_y ± v_z = 0`. Rests on rank 0 for curves of conductor 32, 48, 56, 80.
- **Squarefree centre root `p1·p2·p3`: not proved here** (the uwe-schwarz archive, `three-block-squarefree.md`,
  20 August 2026, and MagicNumbers claim a proof; not checked). N3-P and N3-Q exclude 101 of 177 supports; 76 supports in 6 orbits
  remain, each a curve. In the first orbit 96 cases project to genus 2 or 3, so finiteness holds case by case
  (Faltings), but all 18 elliptic quotients have rank 1 or 2, so nothing is decided.
- **Structure.** With three primes the solutions lie on curves `C_n` on one surface in `𝔾_m⁴`, with unboundedly many
  supports. Finiteness per support follows from Faltings where the genus is at least 2; nothing known gives a
  bound across supports or across primes.
- **Searches (exact).** 1,543,465 prime triples below 3000 with exponents (1,1,1), 194,472 with (2,1,1), 417,008
  triples of Gaussian integers: no configuration with three full lines through the centre. Controls reproduce
  the multiples of Bremner's square.

## 3. What I would do next

1. Have Theorem T2 reviewed by the conductor's reviewers together with N9's §1 (done in run 15: z33 for N9 §1, z34
   for T2; both hold); then Lean (Lemma X is unique
   factorisation; Lemma H is a congruence computation; the end game is arithmetic).
2. Three primes, squarefree: the 6 remaining orbits. Lemma H's idea (use the exact identity at one prime to raise
   the precision at another) has not been tried there; with exponents 1 the precision is `π^{4−2g}`, small, so the
   likely tool is instead Chabauty or a descent on the genus-2 and genus-3 projections.
3. Seven squares with two primes stay open: Lemma H needs the two relations of the nine-square system.
