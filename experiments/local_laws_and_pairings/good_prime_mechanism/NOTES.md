# good_prime_mechanism: notes

Written by an AI model, not read by a person. Sub-agent `good`, 27 November 2026. Tier D, experiment: no count of
the census changes, no existing file was edited, nothing was sent or published. Reviewed by z29 (run 14,
`reviews/review_z29.md`): Proposition N and Theorem E over ℤ hold (tier C; part (c) quotes Hasse–Weil); numbers
reproduce; text fixes applied.

## Files

| file | what |
|---|---|
| `GOOD_PRIME.md` | items 1 to 5 of the brief: the curve of a good-prime kill, the model against data, Proposition N, the heuristic count, the 25 uncovered ratios (8 of them with five-form tuples) |
| `THEOREM_E_LEAN_READY.md` | item 6: Theorem E over the integers, nine lemmas (L0 to L8) with proofs, what is awkward in Lean |
| `good_model.py` / `.txt` | own enumeration of the local images at good primes (all good residues, `p < 1300`; 120 sampled residues, `p < 6100`), three models, the Klein-group invariance, the products, the expected counts |
| `good_direct.py` / `.txt` | 120 ratios, 1,076 residual tuples: the repository's `exact_local.allowed_at` against `good_model`, kill frequency per prime, survival curve |
| `g2_dist.py` / `.txt` | the good primes in G2's kill sets (997 and 8,739 ratios) |
| `crt_check.py` / `.txt` | Proposition N checked at 20 ratios `(4,3) + M(a,b)`, `M` to the prime 61, with the repository's local code |
| `uncovered25.py` / `.txt` | the 25 uncovered ratios: `Cand`, radical, residual tuples, killing good primes, killing pair curves |
| `uncovered25_list.txt` | the 25 ratios (input of `run5.py`) |
| `uncovered25_pairings.jsonl` | stored output of another sub-agent's `five_form_pairing/run5.py` on that list (no banner line: one JSON record per line) |
| `theorem_e.py`, `theorem_e_t1.txt`, `_t2a.txt`, `_t2b.txt` | decision procedure for `Cand` (integers only) and its tests |

## Running (from the repository root; every output ends with `# matches`)

```
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/good_model.py     # 16 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/good_direct.py    # 12 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/g2_dist.py        # under 1 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/crt_check.py      # 6 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/uncovered25.py    # 2 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/theorem_e.py t1   # 3 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/theorem_e.py t2a  # 150 s
python3 -I experiments/local_laws_and_pairings/good_prime_mechanism/theorem_e.py t2b  # 25 s
```

Needs numpy, sympy, cypari2 (through `reviews/checks/z16/z16_five.py`; its line "PARI stack size set …" is
PARI's and may differ). `uncovered25_pairings.jsonl` was produced once, in the other sub-agent's copy of the
repository, by `python3 -I experiments/local_laws_and_pairings/five_form_pairing/run5.py <uncovered25_list.txt> 0 1 <out>`
(10 s); that folder is not in this copy, so `uncovered25.py` reads the stored file and recomputes only the residual
tuples (asserted equal to the stored ones).
After the last edit of `theorem_e.py` (which touched only test T1) T2a was not rerun by the session (review z29 reran it: identical, OUTPUTS.md); T2b, `good_direct.py`,
`crt_check.py`, `uncovered25.py`, `g2_dist.py` were rerun and gave identical outputs.

## Written proofs (tier C, read by no person; written out step by step in the two notes)

- Genus of the covers by Riemann–Hurwitz: four forms 17 and 129 (degree 8 over the fibre curve, `k = 3`); five forms
  49 and 769 (degree 16, `k = 4`). Depends on: the description of the tuple cover as the `(ℤ/2)⁷`- (resp. `(ℤ/2)⁹`-)
  cover of the line branched at 8 (resp. 10) points.
- The Klein four-group acting on the labels (GOOD_PRIME.md §2.2). Depends on four identities between the forms.
- Proposition N (a), (b). Depends on: Hensel for `1 + p·x` and `1 + 8x`. Part (c) **quotes** Hasse–Weil and Hensel on
  the genus-129 curve (review z8), not proved here.
- Theorem E over ℤ: lemmas L0 to L8 of THEOREM_E_LEAN_READY.md. New proofs, reviewed by z29 (hold; the boundary case
  `u = 0` added); the theorem itself is round 7's, for integer solutions.

## Tested (counts per distinct case)

- Local images: 49,764 good residues at the 91 primes `p ≡ 1 (4)`, `17 ≤ p ≤ 1153`: 17,224 lose a vector, 36 empty
  sets, last at 137: equal to the repository's h3 counts. Klein invariance: 1,416 of 1,416 distinct allowed sets.
- Repository local code against the enumeration: 27,266 of 27,266 (tuple, prime) decisions (120 ratios, 1,076 tuples).
- Proposition N: 720 of 720 (ratio, prime, tuple) cases (20 ratios, 18 primes, 2 tuples).
- `Cand`: 362 of 362 residual tuples at the ratios `m ≤ 150` (6,857 ratios), 50 of 50 at the 548 tier-A passers
  `m ≤ 2000`; lemma tests on 3,533 integer points (L1 162, L2 418, L4 82, L5 1,152, L6 8,664 cases), of which 3,303 are axis
  points `u = 0` or `v = 0` where every lemma is immediate (review z29, who tested L1, L2, L4, L5, L6 on 5,688
  non-axis points: no failure).
- The 25 uncovered ratios: 136 of 136 four-form tuples killed by a good prime below 200 and on a mixed curve;
  56 of 56 five-form tuples killed on a centre curve.

## Heuristic

- The expected number of everywhere locally soluble (ratio, tuple) pairs, GOOD_PRIME.md §4: first one expected for
  `m` between `3·10⁵` and `4·10⁶`. Assumes independence of primes; the calibration factor 0.79 is from 120 ratios.

## Failed or corrected

- The brief's model `1 − exp(−(p+1)/256)` and its product `10^−17`: the per-point count is `1/128`, a Klein group
  halves or quarters it, and no Poisson model fits the small primes; the computed product is `10^−10.3`.
- The brief's model `(15/16)^(p+1)` at `p ≡ 3 (4)`: wrong shape (`p ≡ 3 mod 8` never kills; 7 always does).
- An explicit everywhere locally soluble tuple at a non-degenerate ratio: not found. The construction with all
  primes below 67,583 needs numbers of 29,000 digits; with fewer primes the octic cannot be factored.
- A first draft of GOOD_PRIME.md claimed a reciprocity argument for the symbols `(14/q)`; it was wrong and removed.

## Not done

- The sieve search of GOOD_PRIME.md §3.3 (the feasible route to an everywhere locally soluble tuple).
- The bad-prime conditions of a fixed tuple at large primes (one hand-derived law; corrected and checked at five
  primes by review z29).
- Tables for the five-form cover; its Hasse–Weil window.
- A Theorem G on the mixed curve (it might cover all 25 uncovered ratios if it can be stated; not assured).
- Lean. (Review: z29, run 14.)
- Sources on the web: none were consulted.
