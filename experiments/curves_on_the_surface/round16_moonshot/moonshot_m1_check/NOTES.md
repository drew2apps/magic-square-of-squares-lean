# NOTES: moonshot_m1_check (sub-agent `m1check`, round 16, 29 November 2026)

Written by an AI model, not read by a person. Tier D: a hostile review, by an AI agent, of
`experiments/research-pairing/moonshot_m1_local/MOONSHOT_M1.md` (Theorem M1-H and its lemmas), with the reviewer's own
computations. Nothing was sent or published; no existing file was edited; no census count changes; no novelty or
priority claim. Finding names carry the prefix "CK-". The review itself is `REVIEW_M1.md`.

**Verdict.** Theorem M1-H was not broken: (i), (ii) hold given Weil's bound and the computation LG-6 (redone here),
(iii) given Schinzel's Hypothesis H, as stated. M1-X, M1-N, M1-B, M1-U1, M1-U3, M1-Z (given its quoted row at 2),
M1-7, M1-E′, M1-P hold. Holds with fixes: M1-C5 (one wrong cell at `q = 13`; status of sufficiency), M1-U2 (wording:
unconditional only in a Jacobi-symbol form), the tail factor of the heuristic model M1-D.

## Files

| file | what it is | run time (two cores shared with other agents, load 5 to 7) |
|---|---|---|
| `REVIEW_M1.md` | the review: verdict per statement, findings CK-1 to CK-8, proofs re-read line by line, the general closed forms CK-C, the numerical attack, what was not checked | |
| `ck_lib.py` | the reviewer's local test for the five forms: exact recursion on discs of `ℙ¹(ℤ_p)` for each scaling class of the vector `(u, v)` (returns an integer witness); a naive enumeration modulo `p^K`; a third criterion in `ℚ_p` only. Imports nothing from `m1_lib.py`, `tuple_descent.py`, `exact_local` | no output |
| `ck_selftest.py`, `.txt` | three-way cross-check of `ck_lib` at `p = 2, 3, 5, 7, 11, 13, 17`; the tuples of four degenerate points recomputed | 10 s |
| `ck_pseudo.py`, `.txt` | pseudo-instances `(m0 + Nk : n0)` and `(m0 + N(300+7k) : n0 + Nk)`, `P = 43`, bases `(4,3)`, `(12,5)`, `(7,1)`, both degenerate points, every prime `≤ 3000`: M1-N, closed forms at bad primes (M1-C5 and CK-C), M1-B, pass counts at good primes | 5 min |
| `ck_pseudo_more.py`, `.txt` | the same on six more bases: `(15,8)`, `(21,20)`, `(120,119)`, `(17,7)`, `(23,7)`, `(41,1)`, 100 ratios each | 4 min |
| `ck_small.py`, `.txt` | the table of M1-C5 at the small primes `11 ≤ q ≤ 199`, valuations 1, 2, 3 | 4 s |
| `ck_octic.py`, `.txt` | resultants and discriminants (sympy); the bounds of M1-X; LG-6 redone in `ℚ(ζ12)` (PARI `nfroots`); the octic primes below 3000 modulo `q`; M1-B at every prime `q ≡ 1 (mod 8)` below 3000 and at four large primes. Needs sympy, cypari2 | 1 to 3 min |
| `ck_family.py`, `.txt` | part (i) of M1-H for `k ≤ 50`; the bad-prime step at 108 (probable) prime values of the six polynomials, one polynomial at a time, bases `(4,3)`, `(12,5)`, `(7,1)`, `(17,7)` | 2 min |
| `ck_seven.py`, `.txt` | M1-7 modulo 7 and modulo 49 and by the exact test; M1-E′ at 7 primes `≡ ±3 (mod 8)` and 5 controls; the two local steps of M1-Z and its step at 2; M1-P | 75 s |
| `ck_density.py`, `.txt` | own local densities of `τ^+`, `τ5^+` at every prime `11 ≤ p ≤ 3000`, against the numbers printed in `m1_density.txt`; the tail `(1153, 3000]` exactly | 9 min |
| `ck_tail.py`, `.txt` | sample of the good primes `≡ 1 (mod 4)` in `(3000, 20000]`, 300 residues each | 15 min (run with nohup) |
| `ck_window.py`, `.txt` | spot checks just above the windows 9602, 67,583, 2,370,560 | 2 min |
| `ck_survivor.py`, `.txt` | the exact stage of M1-S1 redone: the survivor `(376037264, 192464677)` at every prime below 70,000 and at its bad primes | 3 min |
| `ck_single.py`, `.txt` | the first example of M1-A, `(291, 224)`, `d = 1442`: its 12 printed points; the 1,024 tuples of the M1-E′ group | 2 s |

Run each script from the repository root: `python3 -I experiments/research-pairing/moonshot_m1_check/<script>.py`.
All are deterministic (fixed seeds) and end with `# matches`. Needs numpy, sympy; `ck_octic.py` also cypari2. No
Sage. `ck_pseudo.py` accepts base indices (`0`, `1`, `2`) as arguments; without arguments it runs all (the saved
output). The run times were measured loosely on a loaded machine.

## Proved here (written out in REVIEW_M1.md; read by nobody)

- CK-C, section 3: closed forms at the odd bad primes `q ≥ 29` dividing `mn(m² − n²)` and at `q | S` for an arbitrary
  tuple with entries prime to `q`, four and five forms (necessity for every such `q`; sufficiency given Lemma M1-X
  with `r = 4`, i.e. given the Hasse–Weil bound for genus 1; at `q | S`, five forms, odd valuation, an explicit
  point). The table of M1-C5 is the case of the two tuples of `(4, 3)`.
- The unconditional form of M1-U2 (Jacobi symbols), section 2.6.
- The direct proof of M1-E′ at `q | m − n`, section 2.8; the two one-line steps of CK-5.
- If a prime `q ≡ 5 (mod 8)` divides `m² + n²` to an odd power, the five norms have no `q`-adic point (section 3;
  elementary; not searched in the literature or the repository, no claim that it is new).

## Tested (counts per distinct case; all in the saved outputs)

- `ck_lib`: 59,264 (ratio, tuple) cases, 7 primes: every naive witness is found by the recursion; 715 soluble
  tuples, all 715 witnesses pass the third criterion; 144 are deeper than the naive precision.
- M1-N: 30,800 (ratio, prime) cases on 2,000 (ratio, tuple) pairs of three bases, and 9,185 on 599 ratios of six
  further bases: all 39,985 soluble with five forms.
- Closed forms at bad primes `47 ≤ q ≤ 3000` on the pseudo-instances: 6,926 five-class and 6,936 four-class cases
  (three bases), 0 disagreements; 1,790 and 1,791 more on the six further bases, 0 disagreements. Table of M1-C5 at `11 ≤ q ≤ 199`: 9,728 cases, 8
  disagreements, all at `13 ‖ S`, four classes.
- M1-B: every prime `q ≡ 1 (mod 8)`, `17 ≤ q < 3000` (101 primes), 8 kinds, 3 ratios, four and five forms: 4,188
  cases, 0 failures; 84 of 84 at four primes from `2.4·10⁶` to `10¹⁵`; 108 of 108 at prime values of the `f_i`
  (34 to 191 digits).
- LG-6 (exact, PARI): 8 roots, 4 pairs each, types and square classes as quoted. Modulo `q`: 792 roots at 99 primes.
- M1-7: 192 vectors modulo 7; 2,765,952 (ratio, vector) cases modulo 49; 552 + 549 ratios by the exact test.
- M1-E′: 1,023 ratios, 2,218 soluble tuples, none with an entry divisible by `q`; controls 1,302 with one.
- M1-Z: 4,140 soluble unit tuples at four primes, 0 against the two conditions; at 2: 1,259 ratios, 2,520 soluble
  tuples, product class always 2.
- Density tables: 12 printed values of `f4, f5` and the two products over 187 primes reproduced to all printed
  digits. Tail `(1153, 3000]`, exact: 491,592 good residues, 692 (four classes) and 17,566 (five classes) fail;
  factors 0.640 and `3.54·10⁻⁵`. Sample of `(3000, 20000]` (914 primes, 274,200 residues): four classes 1 failure
  (at 3089), five classes 799 failures (the last seen at 15761), factor 0.066. To 20000: 0.64 (the note: 0.60) and
  `2.3·10⁻⁶` (the note: `1.0·10⁻⁵`).
- Survivor of M1-S1: 6,935 primes below 70,000: fails at 1949 only (four classes); 125221 fails; reproduced.
- M1-A, first example: 12 of 12 printed points have class 1442; none of the 1,024 tuples of the M1-E′ group passes
  the bad primes below `10⁶`. Two of the note's ten ratios are one case under `(m, n) ↦ (m + n, m − n)` (CK-8).
- Windows: no failure at the three primes `≡ 3 (mod 4)` from 9619 (28,864 residues, all), at three primes above
  67,583 (900 residues, four forms) and two above 2,370,560 (80 residues, five forms).

## Failed / errors of the reviewer

- First `ck_lib.py` treated `(u, v)` as a point of `ℙ¹` (it is a primitive vector; scaling by a non-square unit
  changes all classes at once): 8 false disagreements with the closed forms in the first 84 cases. Corrected
  (`scalings`); the self-test was rebuilt to compare whole sets of soluble tuples. Recorded as CK-7.
- `ck_octic.py`: my ratios for "`q ‖ S`" had `q² | S` (an endless loop, then "0 of 3" in part 5); corrected. A
  brute-force square root modulo a large prime replaced by Tonelli–Shanks.
- No attempt to break M1-H succeeded.

## Not done

- No person read anything. Nothing in Lean. No prior-art search (a review; nothing is claimed new).
- No `k` with all six `f_i(k)` prime (expected one in about `10⁸` for `P = 43`); `P = 43` throughout, the theorem
  needs `P ≥ 2,370,560`. Good primes between 3000 and the windows: sampled only (`ck_tail`, `ck_window`).
- Weil's bound, connectedness of complete intersections, Hypothesis H: used or named, not checked.
- CK-C: five forms at even `v_q(S)`; entries divisible by `q`; the primes 3, 5, 7; octic primes for other tuples.
- Not reviewed: M1-A beyond its first example, M1-R, the sieve run of M1-S1, M1-D beyond its inputs, M1-Q, the
  note's sections 7.2, 7.3, 8, 9.
- The completeness of `ck_lib` (that it misses no deep witness) is supported by the agreements above, not proved.

## Coordinator's note (round 16 hand-off)

Written by an AI model, not read by a person. The line "Written by an AI model, not read by a person." was added by the
coordinator as the first line of the `.txt` script outputs of this folder that did not carry it. A re-run
reproduces such an output from its second line on: `python3 -I <script> | diff - <(tail -n +2 <output>)`.
Files read by scripts as data (`.json`, `.jsonl`, `.gz`, basis files, `sieve_out/`) are unchanged.
