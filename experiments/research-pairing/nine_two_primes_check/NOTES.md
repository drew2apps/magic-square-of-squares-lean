# nine_two_primes_check: notes

Written by an AI model, not read by a person. Agent `chk`, 28 November 2026. Hostile review of
`NINE_TWO_PRIMES_ALL.md` ("Theorem T2": no 3×3 magic square of nine distinct coprime squares with centre root
`p^k q^l`, all `k, l`). Nothing here changes the census. The report is `CHECK_T2.md`.

## Files

| file | what it is | time here |
|---|---|---|
| `CHECK_T2.md` | the review, sections 1 to 7 | |
| `h_common.py` | helpers: Gaussian integers, N9's enumeration of cases, mirror, `T`, `U`, the Lemma H coefficients and numbers | |
| `check_x_h.py` / `.txt` | Lemma X and Lemma H on all 248,832 cases (`k, l ≤ 6`); identities on non-solutions (`k, l ≤ 4`); patterns; formal content of sections 5, 6 | 17 s |
| `check_endgame.py` / `.txt` | `p² | 2^n ± 1` for `n ≤ 26` (all primes to 8192); the two inequalities; the note's inequalities on the range of N9's Theorem 124 | < 1 s |
| `cross_n9.py` / `.txt` | case-by-case comparison with N9's code for `k, l ≤ 6`: pattern, `n`, `n'`, first-step resultants (PARI), the sign in BB | 16 s |
| `search_counter.py` / `.txt` | search for exact solutions of the relations with prime or composite `π`, `σ` | 10 s |
| `n9_copy/` | byte copies of N9's `nine2.py`, `uniform.py`, `fs2_primes_180.txt`, `fs2_primes_248.txt` (folder of agent N9, unreviewed when copied, since reviewed by z33; sha256 `9eca301c…`, `f4654d24…`, `c5451a4c…`, `d4e93199…`), imported by `cross_n9.py` and read by `check_endgame.py` | |

Run from the repository root, each ends with `# matches`:
```
python3 -I experiments/research-pairing/nine_two_primes_check/check_x_h.py
python3 -I experiments/research-pairing/nine_two_primes_check/check_endgame.py
python3 -I experiments/research-pairing/nine_two_primes_check/cross_n9.py      # needs cypari2
python3 -I experiments/research-pairing/nine_two_primes_check/search_counter.py
```
`cross_n9.txt` begins with one line printed by PARI about its stack size (from N9's `nine2.py`), not a result.

## Proved (re-derived by hand in CHECK_T2.md; depends on unique factorisation in ℤ[i] and N9 sections 1.1 to 1.4)
- N9 1.3, 1.4: Step U for the four triples, primitivity, the support, nothing lost by the normalisation.
- Lemma X (i), (ii); Lemma H (1), (2), `M`, `M2`, (b), with explicit cofactors (CHECK_T2 section 3).
- Sections 4, 5, 6 of the note, every inequality; `κ0 = ±2` (BB) and `±1` (mixed) hold identically.

## Tested (counts per distinct case)
- Lemma X identities: 49,152 cases (`k, l ≤ 4`), random primes below 150, none a solution: all hold.
- Lemma H coefficients: 248,832 cases (`k, l ≤ 6`), 145,152 (case, orientation) at each place: all claims hold;
  20 distinct `(pattern, κ0, κ1, e1e2)`; `|κ0| + |κ1| ≤ 3`.
- Lemma H divisibility identities: 61,440 tests, all hold; control with a wrong sign fails 36,864 of 36,864.
- Against N9: 248,832 cases, no difference (pattern, `n`, `n'`, resultants, sign in BB).
- Theorem 124 range: 366 BB tuples and 420 mixed tuples admitted by N9's first step; the note's inequalities reject all.
- `p² | 2^n ± 1`, `n ≤ 26`: all primes up to 8192; only 3, 5, 7; among `≡ 1 (mod 4)` only 5.
- Counter-example search: 1,589,552 `(π, σ, k, l)`, 3,453,376 + 3,453,376 relation tests: no solution of any single
  relation, so no test of Lemma H(b) on a solution.

## Failed / found
- No error found in the note that affects a conclusion. Eleven wording points: CHECK_T2 section 7.2.
- A first version of `check_endgame.py` computed full orders of 2 modulo `p²` and took 9 minutes; replaced by the
  direct test (orders at most 52 only). Same output.

## Not done
- Lean; a reader who is not this model; N9 sections 2 to 4 beyond what the cross-check uses; prior-art search (done
  later by reviews z34 and z35, run 15: see `../nine_two_primes_all/NINE_TWO_PRIMES_ALL.md` §7);
  the coefficient enumeration beyond `k, l ≤ 6` (by inspection it does not depend on `k, l`); any test of
  Lemma X / Lemma H(b) on a true solution (none exists in the search range).
