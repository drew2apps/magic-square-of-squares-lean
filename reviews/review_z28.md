Written by an AI model (z28), not read by a person.

# Review z28: sunit_r2 (two-prime classification), independent re-implementation

Started: Sat Nov 28 14:59:47 UTC 2026

## 1. Re-implementation from SUNIT_R2.md prose (before reading s2_patterns.py)

Script: /home/claude/conductor/z28/my_patterns.py (0.7 s). Only s2lib.py (shared helper, which shows `half_plane`)
and the .md files were read first.

Decision on "support" (from §0 and §1-§3 prose): a multiset (unordered, repetition allowed — rule C needs
repeats) of three non-zero vectors (alpha, beta) modulo sign, normalised alpha >= 0 (alpha = 0 => beta > 0), in the
box, *primitive* (max alpha = k and max |beta| = l), for each 1 <= k, l <= 6. Signs eps are not part of the
support: a support is "closed" iff every sign pattern is closed (only matters for 2a on an axis: P/Q/E are
type-dependent). sigma <-> sigma-bar images are counted separately; p <-> q mirrors are counted separately.
Of the candidate definitions I tried, only this one gives 102 228 (all multisets in the box: 483 280; sets: 432 894;
primitive sets: 95 244). The prose does not say "primitive" in the table section, nor "multiset"; it is
recoverable from §0 ("Primitive means ...") and rule C, but [nit] SUNIT_R2.md §3 should say it in one sentence.

Result (my code, first-closing-rule order C, L, F, I, then P/Q/E per type):
- total 102 228; U 96 306; C 2268; L 72; F 72; I 1712; P/Q/E (both types closed) 144
  (sin-cos by P & cos-sin by Q: 66; mirror Q+P: 66; P & E: 6; mirror E+P: 6); open 1654.
- per (k, l) open: (1,1) 0; (2,1) 2; (1,2) 2; (3,1) 6; (2,2) 8; (6,6) 162 — all as claimed.
- shape split of U-surviving non-C supports: 2a 1062, 2b 2592.
- Shape assertion (exactly one other alpha = k vector and one other |beta| = l vector, distinct) held for all.
So the prose is sufficient to reproduce every count stated in the table.

## 2. Case-by-case comparison with s2_patterns.py (read after §1)

cmp_patterns.py (imports a copy of s2_patterns.py's functions, main loop cut) classifies all 102 228 supports with
both implementations: **0 differences** in shape (U / 2c / 2a / 2b), open-or-closed, and closing rule letter.
Split: U 96 306; 2c:C 2268; 2b:I 1712; 2b:L 72; 2a:F 72; 2a P+Q 66, Q+P 66, P+E 6, E+P 6; open 2a 846, open 2b 808.
(L only ever closes 2b supports, F only 2a, within k, l <= 6.)
Code vs prose, rule by rule:
- P: `axis_status` returns "O" iff 2k/alpha = N/D lowest terms, N, D odd, N = +-D mod 32 — as stated. Never fires
  for k <= 6 (my check: the smallest k with an exception is 23, alpha = 18, as stated), so the exception branch is
  untested by the table.
- Q: alpha/gcd(k, alpha) odd — as stated. E: (k, alpha) = (3, 2), cos-sin only (elif after Q) — as stated.
- Mirror: `cross, same = axis_status(l, c[1])` puts P on the cos-sin type and Q/E on the sin-cos type — correct.
- I: u = |beta_a - beta_b| with the corner unflipped, u' = |alpha_a - (+-alpha_c)| with c flipped to the corner's
  beta sign — equal to the prose's u = l - beta_b, u' = g or 2k - g after the sigma flip (identical classification).
- F: i < j only, but s and t range over +-1, +-2, so all of v_i +- v_j = +-2v_k are covered.
[fix] s2_patterns.py's only self-check is `(k, l) == (1, 1) and n_open != 0` (line ~134) plus the shape asserts:
the 102 228 / 96 306 / 2268 / 1654 totals are printed, not asserted. "# matches" therefore certifies only that
e = pq has no open support. CI must `diff` the whole output against s2_patterns.txt (the `d` helper), not use `hm`.

## Re-runs (in place, python3 -I, tree left clean)
All five scripts reproduce their committed .txt exactly. Wall times here (2 shared cores, nice 10):
s2_search 36.3 s, s2_patterns 0.47 s, s2_setup_check 0.10 s, s2_rule_checks 5.0 s, s2_p2q 3.5 s.
[nit] s2_search.py docstring says "a few minutes", s2_p2q.py docstring "about 1 minute"; NOTES says 27 s and 3 s.

## 3. Independent exact search (own code)

(a) my_search.py (PARI `qfbsolve(x^2+y^2, 2e^2, 3)`: all representations, imprimitive included — no use of the
§0 formula or s2lib): all 406 pairs p < q < 300 (29 primes = 1 mod 4), all 16 (k, l) with k, l <= 4, 6496 centre
roots e = p^k q^l. Deviations listed in /home/claude/conductor/z28/deviations_300_k4.txt.gz (one line per (p,q,k,l)).
- Number of x per e equals 2kl + k + l in all 6496 (no x outside the box of §0); the sets equal the §0 formula
  sets (my own Gaussian powers) in all 6496 (cmp_search.py) — an independent check of the set-up, much larger than
  s2_setup_check part 1 (12 roots).
- x1 + x2 = x3 (x1 = x2 allowed): **0 hits**. Smallest nonzero |x1+x2-x3|/e^2 = 1.231477e-09 at (197, 277),
  (k, l) = (3, 4) (the same relative value at (4, 4)). s2_search.py's own `search()` with K = L = 4 on the same 406
  pairs gives the same nearest miss, 1.231477e-09 at (197, 277), exactly the same fraction. Per (k, l) minima are in
  the run log (e.g. (1,1): 4.70e-05 at (241, 269); (2,1): 1.26e-05; (2,2): 1.48e-06). Run time 3.3 s.
(b) open_residuals.py: every one of the 1654 open supports (my list), 4 sign patterns each, at every ordered
  pair of distinct primes = 1 mod 4 below 200 (420 pairs): 2 778 720 evaluations of
  f = sum eps sin(alpha theta + beta phi) in floats and of R = sum eps Im(G_x^2) exactly (R = e^2 f).
  Exact R = 0: never. Float and exact agree to 1e-9 everywhere. Smallest |f| = 6.27e-08 at (k,l) = (4,6),
  support (3,-2),(4,-6),(4,6), eps (1,-1,-1), (p,q) = (13,101). (35 s.)
  Below 100 (110 pairs): smallest |f| 4.61e-06. Consistent with s2_search's tier-1 nearest miss being far smaller
  (4.0e-14): that is over all ~10^5 triples per pair, not only the open supports at small primes.
(c) The committed nearest misses recomputed from PARI x-sets (nearest_check.py, 2 s): (401,1949,6,6) 3.9944e-14,
  (241,269,14,14) 5.7361e-17, (5,37,30,30) 1.9948e-16, 0 hits — all three equal s2_search.txt.
(d) Conditional sieve beyond the committed range (sieve_l1.py, 28 s). Using S2's first step (which I re-derived:
  for l = 1 every open support has g >= 1 and u in {1, 2}, so p^2 | Re sigma^2, Im sigma^2 or Re sigma^4), for every
  prime q = 1 mod 4 below 10^6 I factored those three numbers, took every p = 1 mod 4 with p^2 dividing one, and
  tested the FULL deviation set of e = p^k q, k <= 12, for x1 + x2 = x3: 39 175 q, 10 201 candidate (p, q),
  122 412 centre roots, 0 hits. This is conditional on Theorem S2(b), not an unconditional search.

## 4. Data that is not a solution: Bremner's square and the ultrametric mechanism

ultra_test.py. For e = 425 (pi = 2+i, sigma = 4+i) my x -> (alpha, beta) map: 54600 (1,1), 72384 (2,-1),
97104 (2,0), 138600 (1,-1), 150000 (0,1), 173400 (1,0), 180576 (2,1); Bremner's full lines 97104 -> (2,0),
138600 -> (1,-1); 41496 and 180096 are not deviations of any full line — all as in s2_setup_check part 3.
Smallest |x1 + x2 - x3| = 1704 at (54600, 97104, 150000) = support (0,1),(1,1),(2,0): it FAILS step U at 5
(one vector with alpha = 2) and v_5(R) = 0 as the mechanism predicts.
Test of the mechanism on non-solutions: for every multiset of three vectors and every sign pattern, R is a nonzero
integer; predict v_p(R) (unique top alpha: exactly 2(k - A); two top alphas: min(2(k-A) + v_p(Re/Im sigma^{2u}),
2(k - alpha_c)) when these differ) and v_q(R) the same way with the coordinates exchanged (this is where shape 2b's
u' = g or 2k - g comes from). e = 425: 336 cases, 192 p-predictions, 140 q-predictions, 0 wrong. All ordered pairs
of primes below 40 with k, l <= 4 (and below 60 with k, l <= 3): 2 630 400 (929 040) cases, 2 194 400 (700 776)
predictions on each side, 0 wrong, R never 0. So step U and the quantitative first step behave as stated on data.
[nit] SUNIT_R2.md §5 last sentence ("Note that its support (2, 0), (1, −1) has only one vector on each side of the
box, as step U predicts for a non-solution") is not something step U predicts: step U says nothing about a pair.
Replacement: "Its two full lines have exponents (2, 0) and (1, −1), one on each side of the box. By step U a third
full line completing them would have to be a corner (2, ±1); both supports (2, 1), (2, 0), (1, ±1) (after
σ ↔ σ̄) are shape 2b and closed by rule I (4gh = 4 ≥ uu' = 1, resp. 3). For e = 425 the corner deviations are
72384 and 180576, not the needed 41496."
(e) p^2 q square-norm condition re-implemented from the prose (my_p2q.py, via c = 2d^2 - 1, d = (m^2-n^2)/(m^2+n^2),
  homogeneous E21a/E21b forms, both signs): m <= 1500: 456 137 xi, 0 square values (as s2_p2q.txt; 5 s);
  m <= 3000: 1 824 231 xi, 0 square values (21 s).
(f) Sieve (d) extended: q < 10^7, k <= 8: 332 180 q, 90 013 candidate (p, q), 720 104 centre roots p^k q, 0 hits
  (89 s). Conditional on S2(b) as in (d).
(g) PARI, own models via ellfromeqn: rule E's curve: minimal model [1,0,0,-43,105], conductor 34, ellrank [0,0],
  analytic rank 0 with L(E,1) = 0.7493 (nonzero, so rank 0 independently of 2-descent), torsion 6. E21a, E21b (both
  sign choices): conductors 1132, 1832, ellrank [2,2], analytic rank 2, torsion 1. The quartics of E21a/E21b and
  the identity c^2 + (1-c^2)(4c -+ 1)^2, (2(2c^2-1) -+ c)^2 + 1 - c^2 checked with sympy.

## 5. Vacuous or forged checks; mutation tests (copies in /home/claude/conductor/z28/mut/)

s2_patterns.py, one mutation at a time (mutate.py):
| mutation | last line | output = committed .txt | open count |
|---|---|---|---|
| I: `>=` -> `>` | # matches | no | 1746 |
| I: u' = g always (no flip) | # matches | no | 1206 |
| Q: any alpha / even alpha | # matches | no | 1618 / 1750 |
| P: mod 32 -> mod 4 | # matches | no | 1666 |
| E removed | # matches | no | 1666 |
| U: two at |beta| = l -> one | AssertionError | no | — |
| P exception removed | # matches | **yes** | 1654 |
| L removed | # matches | **yes** | 1654 |
| F removed | # matches | **yes** | 1654 |
| mirror: P/Q types swapped for v_c = (0, beta) | # matches | **yes** | 1654 |
[fix] "# matches" survives every rule mutation (only e = pq is checked), so `hm` in CI would certify nothing;
`diff` against s2_patterns.txt catches six of the ten. [nit] Four are invisible even to the diff: within k, l <= 6
every L-closed support (72, all 2b) is also closed by I, every F-closed one (72, v_c = (k,0) or (0,l)) is closed
by P+Q applied at alpha = k (outside axis_status's stated 0 < alpha < k, though both proofs work there), the P
exception needs k >= 23, and the per-type status is never printed beyond k + l <= 4 where no axis case is
half open. So the table does not test rules L, F, the P exception or the mirror's type assignment; their
correctness rests on the written proofs (which I checked, §6). Suggest printing per-rule counts and the
half-open supports with their open type, and asserting the totals.
s2_setup_check.py (mutate2.py): part 2 detects Re/Im swapped, u = |beta_a + beta_b|, g + 1 ("# DIFFERS"); g - 1 still
matches — correct, the equivalence holds for every g' <= g, so it is not a defect. Part 1 detects a wrong
valuation rule. Part 3's `ok` test (the two full lines are in the table) is trivially true and removing it changes
nothing: part 3 is a printout, not a check. [nit]
s2_search.py: no positive control in the script, but a planted x1 + x2 = x3 (monkeypatched table at (5, 13)) is
found in tiers 1 and 4 ("solutions: 1", "# DIFFERS"); the detection logic works. [nit] add a planted control.
"First step as an equivalence: 28 512 cases": the count is right (my formula: 9 prime pairs x sum over the 7 (k, l)
of C(2l+1, 2)(2kl+k+l-2l-1)·4 = 9 x 3168), both sides of the equivalence occur (224 true), and it is a genuine,
non-vacuous test of the π-side first step. It does not test the σ-side (u' = g / 2k - g) — my ultra_test.py does.
Tier 4: 63 primitive xi give 1953 pairs; 5 are skipped for coincident values (all multiplicatively dependent:
(2+i, 4+3i), (2+i, 11+2i), (3+2i, 12+5i), (4+i, 15+8i), (4+3i, 11+2i)), leaving the stated 1948. [nit] say so.

## 6. Proofs read line by line (SUNIT_R2.md §0-§2)

I re-derived each step on paper before/while implementing; no error found.
- §0: y_x = g_x^2/(2e^2) = +-i z^alpha w^beta, x/e^2 = -+sin t_x; primitive => A = k, B = l (p | all seven => p^2 | all).
  Confirmed on data: PARI's full representation sets equal the box formula in 6496 centre roots.
- Step U: the valuation argument is right (A > 0 automatic for primitive supports, so the "A = 0 or B = 0 ... S1"
  parenthesis is only needed after rescaling). Shape: pigeonhole, correct.
- First step: pi-unit factor and Re/Im choice correct; for 2b the sigma-side u' = k - alpha' (alpha' = +-alpha_c after
  flipping c to beta = +l) gives u' = g or 2k - g as stated. Rule I's exponent chain p^{4gh} < q^{2hu} < p^{uu'} correct.
- Sizes: 2a g = 0 case: X_1 | 2Y_1 -+ q^{2h}b_1 (nonzero), X_2 | q^{2h}b_2, |X_1| < 3q^{2l}, |X_2| < q^{2l}, p^k < 10^{1/4} q^l — correct.
- C (four squares in AP), L (four product formulas; factors vanish only at v_x = 0), F (cos d = +-1/2 impossible;
  else x_1 = +-n_2^2 and n_2^4 + x_2^2 = n_1^4) — correct.
- P: x_1 = p^2 - 8a^2b^2 = p^2 mod 32; ratio of the j-th to first term has v_2 >= lambda(j-1) >= 2 lambda (j odd); Re(sigma^{4l})
  = y_1^l mod 64; hence 2k/alpha in +-1 + 32 Z_2. Correct; smallest exception (k, alpha) = (23, 18) confirmed.
- Q: order of rho divides gcd(m, 2n) = 1 for m odd; then Re(pi^{4k}) = +-q^{2l}, Fermat. Correct (also valid at alpha = k).
- E: sin(l phi) = +-sin(theta)/(4c^2 - 3), so 16c^4 - 23c^2 + 8 = square. Jacobian conductor 34, torsion 6; rank 0 by
  ellrank, by analytic rank (L(E,1) = 0.749) and because every curve over Q of conductor < 37 has rank 0.
  [nit] the dependency on PARI's descent can be replaced by that classical fact.
- p^2 q algebra (x_1 | r, x_2 | Y_2, r' = +-1; tan phi for the cos-sin type) and the E21a/E21b quartics: correct (sympy).
- Mirror conventions (sin-cos <-> cos-sin under p <-> q) correct; the code agrees (but nothing tests it, §5).

## 7. Verdicts

1. §0 set-up and primitivity: **holds**.
2. Step U and the shapes 2a/2b (S2(a)): **holds**. Proof correct; shape assertion holds on all 102 228 supports; the
   ultrametric mechanism behind it predicted v_p(R), v_q(R) correctly in 4.39 million cases of non-solutions.
3. S2(b) divisibilities and size bounds: **holds** (proof checked; both first steps tested on data).
4. Rules C, L, F, I, P, Q, E: **hold** (proofs checked). Gap: the committed table does not exercise L, F, the P
   exception or the mirror's type assignment (deleting them leaves s2_patterns.txt byte-identical).
5. Corollary e = pq: **holds** for p, q = 1 mod 4. Gap: the magic-square phrasing "a product of two distinct primes"
   needs Theorem S1 when a prime is 2 or 3 mod 4; the dependency is not listed.
6. Corollaries l = 1 and e = p^2 q (one support up to sigma <-> sigma-bar): **hold** (my enumeration gives the same lists
   and counts 2, 6, 8, 12, 15 for k = 2..6).
7. Table counts (102 228 / 96 306 / 2268 / 1654; per (k,l) 0, 2, 2, 6, 8, 162): **hold exactly**, reproduced from the
   prose alone and support by support against s2_patterns.py. Not per distinct case: sigma <-> sigma-bar images and
   p <-> q mirrors are counted separately (25 927 classes, 435 open).
8. s2_search: 0 solutions in four tiers: **holds** (rerun identical; my PARI-based search agrees below 300 for
   k, l <= 4 with the same nearest miss; the three tier nearest misses recomputed). Extended conditionally on S2(b)
   for l = 1 to q < 10^7 (k <= 8) and q < 10^6 (k <= 12): 0 solutions.
9. s2_p2q (0 square norms, m <= 1500): **holds**; my re-implementation extends it to m <= 3000 (1 824 231 xi), 0.
10. "First step as an equivalence: 28 512 cases": **holds**, genuine (not vacuous), pi side only.
11. §5 Bremner sentence: **fails as worded** (step U predicts nothing about a pair); replacement in §4.
12. §4.4 "covered by the search, tier 4": status word too strong.

## 8. Replacement text

- SUNIT_R2.md §3, after the table: replace "Counts for `k, l ≤ 6`: 1654 supports are not closed (per `(k, l)` in
  `s2_patterns.txt`): 0 for `(1, 1)`; 2 for `(2, 1)` and `(1, 2)` (mirror images of one support); 6 for `(3, 1)`;
  8 for `(2, 2)`; 162 for `(6, 6)`." by:
  "Counts for `k, l ≤ 6`. A support is a multiset of three vectors modulo sign with `max α = k`, `max |β| = l`;
  images under `σ ↔ σ̄` and under `p ↔ q` are counted separately (102 228 supports, 25 927 up to these symmetries).
  Step U excludes 96 306, rule C 2268; of the remaining 3654, rule L closes 72 (all of shape 2b), F 72 (shape 2a,
  `v_c = (k, 0)` or `(0, l)`), I 1712, and P, Q, E together 144 (both types closed). Within this range L and F are
  redundant: every support they close is also closed by I, resp. by P and Q. 1654 supports are not closed
  (435 up to `σ ↔ σ̄` and `p ↔ q`): 846 of shape 2a (36 with one type closed) and 808 of shape 2b; per `(k, l)`:
  0 for `(1, 1)`; 2 for each of `(2, 1)` and `(1, 2)` (one support up to `σ ↔ σ̄` and `p ↔ q`); 6 for `(3, 1)`;
  8 for `(2, 2)`; 162 for `(6, 6)`."
- SUNIT_R2.md §1(d), first bullet: "**`e = pq` is impossible** (`p ≠ q` primes `≡ 1 (mod 4)`): no seven-square
  configuration, hence no 3×3 magic square of nine distinct squares, has centre root `pq`; with Theorem S1 (only one
  prime `≡ 1 (mod 4)` in `e`) this holds for every product of two distinct primes."
  and in §2 "Corollary `e = pq`": "Depends on: unique factorisation and Fermat's `X⁴ − Y⁴ = Z²` (and Theorem S1 if a
  prime is 2 or `≡ 3 (mod 4)`)."
- SUNIT_R2.md §5, last sentence: the replacement given in §4 of this report.
- SUNIT_R2.md §4.4: "it is covered by the search, tier 4" -> "it is only sampled by the search (tier 4: 275 pairs
  with non-coprime norms)".
- SUNIT_R2.md §5 tier 4: "1948 pairs" -> "1948 of the 1953 pairs (5 pairs with coincident values, i.e. multiplicatively
  dependent `z, w`, are skipped)".
- NOTES.md "Tested": add "s2_patterns.py's '# matches' checks only e = pq; the counts are checked by comparing its
  output with s2_patterns.txt."
- s2_search.py docstring "a few minutes" -> "about 30 s"; s2_p2q.py docstring "about 1 minute" -> "a few seconds".

## 9. CI (research job; times here, 2 shared cores)

```
          # run 14: round 8, sub-agent s2 (sunit_r2: Theorem S2, the two-prime classification) and review z28
          S=$RP/sunit_r2
          d $S s2_patterns.txt -I s2_patterns.py          # 0.5 s ('# matches' there checks only e = pq, so the file is compared)
          d $S s2_setup_check.txt -I s2_setup_check.py    # 0.1 s
          dp $S s2_rule_checks.txt -I s2_rule_checks.py   # 5 s (cypari2)
          d $S s2_p2q.txt -I s2_p2q.py                    # 3.5 s
          d $S s2_search.txt -I s2_search.py              # 36 s
          Z=experiments/referee_z28
          for s in z28_patterns z28_search z28_ultra z28_sieve; do d $Z $s.txt -I $s.py; done   # 1, 4, 22, 27 s
```
About 100 s in all. The referee_z28 scripts and outputs are in /home/claude/conductor/z28/ci/ (z28_rules.py,
z28_patterns.py, z28_search.py, z28_ultra.py, z28_sieve.py and their .txt), tested in a mock layout
(/home/claude/conductor/z28/fakerepo/experiments/referee_z28, with research-pairing/sunit_r2 beside it): each ends
"# matches", diffs clean; negative controls (rule I mutated in z28_rules, u mis-computed in z28_ultra) give
"# DIFFERS". They import s2_patterns.py / s2_search.py functions by exec of the part before `ok = True`.

## Not checked
PRIOR_ART_S.md; §4.3's 2-adic inequality; §4.2's genus remarks; the round-8 summary file; seven.c itself (only its
output and header). No human reading; nothing in Lean.

## Final
(15:30 UTC.) Bottom line: SUNIT_R2.md §1-§3 is correct as far as I can check. From the prose alone I reproduced
every count exactly (102 228 / 96 306 / 2268 / 1654, and the per-(k, l) values). My classification matches
s2_patterns.py on every one of the 102 228 supports, and every proof I re-derived holds. My own PARI-based search
(p < q < 300, k, l <= 4) finds no solutions and gives the same nearest misses. Findings: [fix] s2_patterns' '# matches'
checks only e = pq, so CI must diff the file. [nit] L, F, the P exception and the mirror's type assignment are
not tested by the table (deleting them changes nothing). [fix] the e = pq / magic-square corollary needs
Theorem S1 for primes 2 or 3 mod 4, and that dependency is not listed. [nit] counts are not per distinct case
(435 open classes). [nit] the §5 Bremner sentence and §4.4's "covered" are worded too strongly. Replacement text
is in §8, CI lines in §9 (about 100 s).
