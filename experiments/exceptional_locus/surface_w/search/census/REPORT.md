> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push3_search.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 d09780b3f3cba6a7…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Push 3, prompt 4 (push3_search): smart search for a magic square of squares, and a larger census

Written with Claude (an AI model). Tier D: nothing here has been read by a person. No novelty claimed. Nothing sent,
pushed or committed. Work folder: `<workspace>/next/push3/search/`. Times UTC (`date -u`), appended as work
proceeds.

## VERDICT (final, 06:37 UTC)
**No magic square of squares found. No non-degenerate point of W found anywhere** (so the three-way verification
rule was never triggered).
- **Box census (conditional on Proposition L, the normalisation argument and the gcd form; step 5, Census A):** W
  has no non-degenerate point whose normalised pair has max(r, p) <= 1600 (previously 300 unconditional by box
  search; 1000 with these dependencies). All 5,766,258 ordered pairs passing the joint test (of 2.69e11) were
  exact-checked: 0 W-points, and **not one has even a single corner N(Zj) a square**. jenum's completeness was
  re-verified by an independent all-pairs brute force on all 2.58e9 ordered pairs with r, p <= 500.
- **Lattice census (Census B, C):** 1,085 fibre-classes (tau, g) searched along their Mordell-Weil lattices
  (E_{n0}(Q(i)), 4.89e9 lattice points, box heights up to 6.6e7: sigma of up to ~1e7 digits at the box corners,
  estimate), including 563 of the 1,721 both_odd classes of push3_cong's survivors and the degenerate class on every
  rank-1 fibre r <= 40 (K = 500): **the only sigma with Z1 Z2 in g Q(i)^2 in any box are the degenerate sigma ~ 1, 1+i
  on g = core|ab| (1,360 hits, all exact-checked); 0 others.**
- Open: 1,099 both_odd rank-1 classes have no Mordell-Weil generator from PARI here (generators, not boxes, are the
  bottleneck); classes of rank 3 or with open rank bounds were not searched; step 4 (V_5233) skipped.

## 04:08 Start
Read prompt_4.md, push2_joint.md (all), jenum.py, fibdata.py, jtest.py, brute.py, jenum_big.txt, scratch/exact_enum.py,
cong_viol.py, cong_viol_156.txt, ntau_rank.py. Machine: 2 cores, 7 GB RAM. Hard stop 06:10.

## 04:14 Step 1: exact check of the stored survivors, own code
- `search/exact1.py`: Z1..Z4 built from the definitions (Gaussian multiplication of s1 sigma^2 + s2 conj(sigma)^2 etc.),
  norms taken, perfect squares tested with isqrt; the brief's closed formulas for N(Z1..Z4) asserted equal on every pair.
  Controls: (2+i, 3) (sigma real, degenerate) has all 4 corners square; (2+i, 3+2i) has exactly N(Z1) square.
- enum_1000.json + viol_1500.json: **1,105,631 pairs, 0 degenerate, 0 W-points; not one pair has even ONE of its four
  corners N(Z1..Z4) a square** (histogram of #square corners: [1105631, 0, 0, 0, 0]); 8.7 s (`search/exact1_out.txt`).
  Agrees with (and is stronger than) the ideation lead's exact_enum.py (0 pairs with >= 2).
- Completeness of jenum.py, independent brute force (`search/brute2.py`): own fibre data (PARI factorisation of ab,
  s1 s2, N and of W through 4W = (N^4 + J1^2)(N^4 + J2^2), every prime certified by isprime), own test written from
  the definitions of push2_joint Step 1 (c1: core(ab_T)/g in K_A(T) and g in K_B(S); c2: g' in K_B(T) and
  core(ab_S)/g' in K_A(S); g = core gcd(ab_T, s1s2_S), g' = core gcd(s1s2_T, ab_S)), applied to ALL ordered pairs:
  R = 60: 737 fibres, 60 passing pairs = enum_1000.json restricted (0 / 0 differences);
  R = 200: 8,1xx fibres, all ~66M ordered pairs, **5,140 passing = enum_1000.json restricted to r, p <= 200, 0
  differences either way** (14 s). R = 500 running.
  (R = 200 has 8,156 normalised fibres, 66.5M ordered pairs.)

## 04:23 Step 2: every passing pair with r, p <= 1500 exact-checked
- `search/jenum_x.py` = push2's jenum_big.py (same complete candidate generation, same fibre data: push_lawAB json for
  r <= 1000, fib_1001_1500_{0,1}.json for 1001..1500; data-vs-own-PARI agreement checked in push2 on all r <= 300 and
  400 random r <= 1000) with every passing ordered pair exact-checked inline (exact1.corners, Gaussian definitions).
  Counts reproduce jenum_big.txt exactly (1,105,475 at 1000; 4,555,915 at 1500; 156 of type (c)).
- **Result: 4,555,915 passing ordered pairs with r, p <= 1500 (456,137 fibres per side, 2.08e11 ordered pairs);
  0 W-points; not one pair has even one corner N(Zj) a square** (histogram [4555915, 0, 0, 0, 0]); 345 s.
  Survivors stored compactly: `search/surv_1500.npy` (int16 r, s, p, q, [g != 1], [g' != 1]);
  classes of every pair with g or g' != 1: `search/surv_1500_classes.json` (211,190 pairs).
- Test used: the full joint test (Prop. L with the primes of N and of the octic W), no weakening.

## 04:26 Step 3: Mordell-Weil lattice search (method, validation, first results)
**Method** (`search/mwsearch.py`, driver `search/mwdrive.py`, results one json line per fibre-class in
`search/mw_results.jsonl`). D_g: g y^2 = s1^2 U^4 - s2^2 V^4 over Q(i). With z = V/U, d = g s1^2, w = g y/U^2 it is
literally the 2-isogeny covering d w^2 = d^2 - n^2 z^4 of E_n: Y^2 = X^3 - n^2 X (n = g s1 s2), with covering map
(X, Y) = (d/z^2, d w/z^3) (Silverman X.4.9 with a = 0). So D_g(Q(i)) = the points of E_n(Q(i)) with X in g s1^2 Q(i)*^2,
and no base point on D_g is needed (this replaces "find a point of D_g, build D_g -> E_n"). (U : V) = (sigma : conj
sigma) iff |U/V| = 1 iff |X| = g s1^2; on E_{n0}, n0 = core(n), n = n0 m^2, X = m^2 X0, this is **|X0| = n0 s1/s2**.
Check of the map: the degenerate class g = core|ab| has the predicted points sigma = 1, 1+i (X = +-g s1^2).
E_{n0}(Q(i)) is enumerated as R_h + sum_j beta_j P_j + T: P_j = ellrank generators of E_{n0}(Q) saturated by
ellsaturation (bound 200), beta_j in Z[i] acting by [i](x, y) = (-x, iy), |Re beta_j|, |Im beta_j| <= K, T in E[2],
R_h the halves of the 2-saturation over Q(i) (ellisdivisible(., 2) over nfinit(t^2+1) on all 4^r * 4 classes of
L/2L; E(Q(i))/(E(Q) + [i]E(Q)) is killed by 2, so this saturates at 2); torsion over Q(i) checked = E[2] by elltors.
Prefilter: u = z/omega in C/Z[i] (calibrated: [i] is u -> iu), |X0| = n0 |p(omega u)| with a numpy p-function of the
square lattice (`search/wp.py`, agrees with PARI's ellztopoint to 1e-15), flag | |X0|/(n0 s1/s2) - 1 | < 1e-9. Every
flagged point is recomputed EXACTLY over Q(i) in PARI: |X0|^2 = (n0 s1/s2)^2, the class (X0 s2/(n0 s1) a square in
Q(i)), U/V = its root, sigma = 1 + U/V made a primitive Gaussian integer, the point on D_g re-checked
((s1^2 sigma^4 - s2^2 conj sigma^4)/g a square in Q(i)), degeneracy, and the four corners N(Z1..Z4) (exact1.corners).
**Validation at height** (`search/validate_hi.py`): on E_21 (tau = 2+i) the exact point Q = beta P + T with beta =
250 + 173i (X0 has 533,551 characters as an exact Q(i) number), and two others with |Re|, |Im| up to 299, used as a
synthetic target: the prefilter over the whole box K = 300 flags exactly Q and its 7 symmetric images (rel. error
2e-14 to 3e-13), nothing else. So the double-precision prefilter is reliable at least to K = 300 for rank 1.
**First results (04:25):**
- Degenerate class g = core|ab| on all 331 normalised fibres r <= 40 (ranks by ellrank effort 1): 108 have rank
  exactly 1 with a generator: lattice box K = 100 (161,604 points each): 432 circle points = exactly 4 per fibre, all
  degenerate (sigma ~ 1, 1+i), all exact-checked; **no non-degenerate circle point**. The other 223: rank 2 (145),
  3 (39), 4 (1), or bounds open (38): not searched in this class (brief: rank-1 fibres).
- Case-(c) fibre-classes (85 distinct (fibre, class) from the 156 pairs of viol_1500.json, both sides): ellrank
  bounds: (0,0) 34, (1,1) 38, (2,2) 5, (0,2) 5, (1,3) 3. Searched (generators found): 9 (6 of rank 1, K = 100; 3 of
  rank 2, K = 19 to 23, ~1.9e7 points each): circle points only the degenerate ones of the two classes that are
  core|ab| (8 points). **32 classes have ellrank bounds (1,1) but no generator found** (effort 1; effort 4 tried
  on two, no point): not searchable here.

## 04:29 Step 1 completeness at R = 500 (independent brute force)
`search/brute2.py 500`: 50,765 normalised fibres, **all 2,577,085,225 ordered pairs** run through the independent test:
**103,049 passing = enum_1000.json restricted to r, p <= 500, 0 differences either way** (fibre data 41 s, pairs
797 s, shared CPU). So jenum.py's candidate generation (and push_lawAB's fibre data, via my own PARI factorisations
with every prime certified) are confirmed on all pairs with r, p <= 500.
Generator hunt for the case-(c) classes with ellrank bounds (1,1) and no point: n0 = 9770997 (tau = 75+38i, g = 41):
ellrank effort 6 and 10 find no point (35 s); stopped there (`search/gen_hunt.py`).

## 04:38 Step 3 progress (lattice census so far; `search/summary_0437.txt`)
- Theorem 1(d) filter on the 156 case-(c) pairs (ellrank effort 1 on both classes, my own run): 108 have a class
  with ellrank bounds (0,0) -- **same count as the ideation lead's 108** --, 30 have both classes with bounds in
  [1,2] (mostly (1,1)), 18 have open bounds ((0,2), (1,3)). List: `search/dangerous.json` (pairs_bc, type c).
- Root numbers of the class curves (w = -1 iff n0 = 5,6,7 mod 8) split every survivor type ~50/50
  (`search/parity_counts.json`): e.g. type (a) 1,093,449 / 1,086,545 / 1,086,545 / 1,078,186 for (w_tau, w_sigma) =
  (-,-), (-,+), (+,-), (+,+); type (c) 36 / 35 / 35 / 50. No structure; ranking only.
- Bulk run (`jobs_bulk.json`: all 9,935 fibre-classes occurring in a survivor with r, p <= 1500 -- 6,610 non-trivial
  classes of types (b)/(c) incl. 96 degenerate ones, plus (fibre, 1) for the 3,325 T' fibres -- in increasing n0):
  536 classes done (n0 <= 2.1e7): 237 searched (174 rank 1 at K = 300, 1,444,804 points each; 63 rank 2 at K = 8..15,
  ~3.7e6 points each; 34 needed halves from the 2-saturation over Q(i)); 4.96e8 lattice points in all; **92 circle
  points, all degenerate (sigma ~ 1, 1+i on classes g = core|ab|); 0 non-degenerate; 0 circle points of a wrong
  class; 0 false alarms.** Unsearched: 182 rank (0,0), 69 rank (1,1) without generator, 17 rank 3, 18 (0,2), 10 rank
  2 with one generator found.
- Degenerate class, r <= 40, rank 1, K = 500 (4,008,004 points per fibre): 72 of 108 done so far, 288 circle points =
  4 per fibre, all degenerate.
- Heights reached: box corners have Q-normalised canonical height up to 9.7e6 (bulk), 3.8e6 (degenerate, K = 500),
  1.0e6 (case c). Calibrated on E_21: an exact point of height h has X0 components of ~0.87 h digits, so sigma of
  ~0.22 h digits: the boxes contain sigma of up to ~10^5 - 10^6 digits (box corners; estimate), against 4 digits for
  the box census.
- Rank-2 validation (`search/validate_r2.py`): on E_2730 (tau = 20+7i, class 1, rank 2) two exact points
  b1 P1 + b2 P2 + T with |Re|, |Im| up to 15 used as synthetic targets: the rank-2 box enumeration (K = 15) flags each
  (rel. error 2e-14, 3e-14) together with its 7 symmetric images, nothing else.
- 04:37: started the fibre data for 1501 <= r <= 1600 (push2's mkfib.py, copied unmodified to
  `search/mkfib_copy.py`, every prime certified) for a step-2 extension to 1600 (`search/jenum_x2.py`).

## 04:43 Step 4 (optional, corner side): skipped
The twist V_T (T = (5233,1,1,1)) is defined through the four-circle descent classes (t_a, t_b, t_d, t_e) of
push_corner/push2_vt2; reusing their samplers for a global point search would need their circle charts and class maps,
which I could not set up and validate within the 15 minutes (CPU shared with four other jobs). A plain (u, v) search
with 1 +- u, 1 +- v, 1 +- (u+v), 1 +- (u-v) all squares at modest height is the classical magic-square-of-squares
search and is dominated by the published searches; not run. Nothing to report on V_5233.

## 04:43 Step 5 (draft; final version below at the end): census statements
**Census A (box, conditional).** *No rational point (tau, sigma) of W with tau, sigma both non-special has normalised
representatives with max(r, p) <= 1500.* Dependencies: (i) Proposition L of push_lawAB for normalised tau (hand proof
by an AI model, Tier D); (ii) the normalisation argument of push2_joint Step 1 (classes e, f and the gcds are invariant
under units, conjugation, r <-> s and the factor 1+i); (iii) the gcd form g = e_tau = f_sigma, g' = f_tau = e_sigma
(joint trichotomy lemma, push2_joint); (iv) completeness of jenum.py's candidate generation: checked against an
independent all-pairs brute force on every ordered pair with r, p <= 500 (2.58e9 pairs, identical survivors; push2
did 100), and by the disjoint-loops argument beyond; (v) fibre data: push_lawAB json (r <= 1000) and push2's mkfib
(1001-1500), every prime certified; independently re-derived here for r <= 500 (brute2); (vi) the exact check of all
4,555,915 survivors (this report). Unconditionally (no (i)-(v)) the box statement remains run_300's (r, p <= 300).
**Census A' (empirical, stronger).** Among the 4,555,915 survivors not one has a single corner N(Zj) a square.
**Census B (lattice, per fibre-class).** For every fibre-class (tau, g) listed in `search/mw_results.jsonl` with
field `hits` (rank 1 or 2 by ellrank bounds r1 = r2, generators found, saturated at p <= 200 over Q and at 2 over
Q(i)): every sigma in P^1(Q) with Z1 Z2 in g Q(i)^2 (i.e. (sigma, conj sigma) on D_g) whose image in E_{n0}(Q(i)) lies
in the box {R_h + sum beta_j P_j + T : |Re beta_j|, |Im beta_j| <= K} is degenerate (sigma ~ 1, 1+i; occurs exactly
for g = core|ab|). Hence no W-point (tau, sigma) with e_tau = g has its D_g-point in that box. Dependencies: the
2-isogeny covering identification (standard; checked on the degenerate points); PARI's ellrank bounds and generators,
ellsaturation (primes <= 200 only), ellisdivisible and elltors over Q(i); the numerical prefilter (validated at
rank 1, K = 300 and rank 2, K = 15); the identification "at a W-point Z1 Z2 is in e_tau Q(i)^2" (Theorem 1(d) setting).

## 04:49 Step 2 extension to 1600 started; a numerical near-miss
- fib_1501_1600.json: 62,849 fibres (push2's mkfib, primes certified); 400 random fibres re-derived with this folder's
  independent brute2.fibre: same primes of ab, same B-unknowns, same kernel dimensions dim K_A, dim K_B (0 mismatches,
  `search/verify_fib1600.py`). jenum_x2.py (r, p <= 1600) running.
- Degenerate class, rank 2 (r <= 40, K = 15): on tau = 10+9i (g = 32039, n0 = 3043705) the prefilter flagged 8 points
  at relative distance 2.04e-10 from the circle (one symmetry orbit, beta = (+-1 +- 5i, +-11i) with T = (n0,0), and
  images): the exact recheck shows |X0|^2 != (n0 s1/s2)^2 (X0 of ~6,300 characters). A genuine false alarm of the
  1e-9 prefilter, correctly discarded; the other 4 hits there are the degenerate ones.

## 04:57 Step 3 status (`search/summary_0456.txt`)
| run | classes | searched (rank 1 / 2) | lattice points | circle points | non-degenerate | max box height (sigma digits, est.) |
|---|---|---|---|---|---|---|
| case (c), both sides, K = 100 / 19-23 | 85 | 9 (6 / 3) | 5.85e7 | 8 (all degenerate) | 0 | 1.0e6 (~2e5) |
| degenerate class r <= 40, rank 1, K = 100 | 331 | 108 (108 / 0) | 1.75e7 | 432 (4 per fibre) | 0 | 1.6e5 (~3e4) |
| degenerate class r <= 40, rank 1, K = 500 | 331 | 108 (108 / 0) | 4.33e8 | 432 (4 per fibre) | 0 | 4.0e6 (~9e5) |
| degenerate class r <= 40, rank 2, K = 10-15 | 331 | 62 (0 / 62) | 2.22e8 | 248 (4 per fibre) + 8 false alarms | 0 | 2.7e4 (~6e3) |
| bulk (all classes of survivors, by n0), K = 300 / 8-15 | 1,167 of 9,935 so far (n0 <= 2.1e8) | 447 (313 / 134) | 9.64e8 | 148 (all degenerate) | 0 | 9.8e6 (~2e6) |
Not searchable (bulk so far): 400 rank (0,0) [these classes are killed by the Theorem 1(d) filter], 216 rank (1,1)
without a generator, 26 rank 2 with one generator, 24+2 rank 3, 45 (0,2), 7 (1,3).

## 05:05 Step 2 extended to r, p <= 1600: 5,766,258 survivors, 0 W-points, 0 square corners
`search/jenum_x2.py` (fibre data 1501-1600 as above): 518,986 fibres per side (2.69e11 ordered pairs); survivors
1,105,475 (<= 1000), 4,555,915 (<= 1500, identical to before), 5,079,213 (<= 1550), **5,766,258 (<= 1600)**
(type a 5,510,450; b 127,812 + 127,812; c 184). **Exact check of all 5,766,258: 0 W-points, not one corner square**
(histogram [5766258, 0, 0, 0, 0]); 734 s on shared CPU. Survivors: `search/surv_1600.npy`, classes
`search/surv_1600_classes.json`.

## 05:05 Coordinator message received
Hard stop extended to 07:00 UTC; prioritise the lattice search on the pairs of
`next/push3/shared/survivors_after_cong.txt` (push3_cong; 344,637 pair lines), especially both_odd = 1. Re-queued.

## 05:22 Step 3 on push3_cong's survivors (`search/summary_0522.txt`, `search/dangerous_cong.json`)
- survivors_after_cong.txt: 344,637 pair lines (both orientations), 2,331 distinct fibre-classes, 1,721 of them in a
  both_odd pair (221,859 both_odd pair lines). Queue `search/jobs_cong.json`: both_odd classes first, by n0
  (n0 quartiles 3.5e8 / 8.8e9 / 2.6e11), ellrank effort 2; classes already done in the bulk run are not repeated.
- So far: 652 both_odd classes run, 191 searched (rank 1, K = 300, 1,444,804 points each, 2.9e8 points; box
  heights up to 1.3e7, sigma up to ~3e6 digits at the corners, est.); circle points: 8, all degenerate; **0
  non-degenerate**. 448 rank-(1,1) classes have no generator at effort 2.
- Generator second pass (`search/genpass.py`, ellrank effort 5): 13 of 77 generator-less rank-1 classes got a
  generator (heights up to ~64) and were searched (0 circle points). ellheegner is out of reach here: on n0 = 1802487
  (conductor 1.04e14) it overflows a 2 GB PARI stack. Generators are the bottleneck of the lattice census.

## 05:37 All 1,721 both_odd classes of push3_cong's survivors have been run
- Status of the 1,721 both_odd fibre-classes (`search/dangerous_cong.json`, `search/summary_0537.txt`):
  **548 searched** (rank 1 at K = 300, or rank 2 at K = 8..23 where they came from the bulk run), **1,114 rank 1
  with no generator found** (ellrank effort 2; a further 141 of them re-tried at effort 5: 20 recovered), 31 rank 3,
  28 with bounds (1,3). In the searched boxes: circle points only degenerate ones; **0 non-degenerate**.
- Pair coverage (both orientations, 344,637 lines): both_odd pairs with both classes searched 50,894, one class
  searched 106,778, none 64,187; non-both_odd: 25,351 / 61,578 / 35,849. A class "searched" means: no sigma' at all
  (not only the partner in the pair) with Z1 Z2 in g Q(i)^2 has its D_g-point in the box, apart from the degenerate ones.
- 05:37: deeper boxes started on the 548 searched both_odd classes (`search/jobs_deep.json`: rank 1 K = 700,
  7.85e6 points per class; rank 2 K = 20), tag cong_deep.
- Cross-check with push3_cong: for every class we both ran, n0 = core(g s1 s2) agrees (2,123 runs); ellrank bounds
  agree in 2,103, and in the other 20 push3_cong has (0,2) where my runs found two independent points (2,2) (those
  classes were searched at rank 2). No conflict.

## 06:34 Runs stopped; final lattice totals (`search/final_totals.json`, `search/summary_final.txt`)
- 1,085 distinct fibre-classes searched (783 rank 1, 302 rank 2; 1,496 runs), 4.89e9 lattice points of
  E_{n0}(Q(i)) in all; largest box height 6.6e7 (Q-normalised canonical height at a box corner; sigma of ~1e7 digits
  there, estimate from the E_21 calibration). **1,360 circle points, every one on a class g = core|ab| and every one
  sigma ~ 1 or 1+i (degenerate); 0 non-degenerate; 0 circle points of a wrong class**; 8 numerical false alarms
  (one orbit, rel. 2e-10), rejected exactly.
- push3_cong's 1,721 both_odd classes: **563 searched** (302 to K = 300 only, 258 also to K = 700, 3 degenerate ones
  at K = 100/500), 1,099 rank 1 without generator (effort 2; 411 rank-1 classes re-tried at effort 5, 38 recovered and searched),
  31 rank 3, 28 bounds (1,3). All 2,331 classes of the cong survivors: 771 searched.
- Pairs of the cong survivor file (both orientations): both_odd with both classes searched 53,580, one 107,114, none
  61,165; non-both_odd 36,098 / 61,248 / 25,432 (`search/dangerous_cong.json`, field both_odd_pairs, sorted with the
  least-covered first; field classes = per-class status, rank, box, circle points).
- Theorem 1(d)-ranked list over all survivors r, p <= 1500 (`search/dangerous.json`, ranks only where computed):
  type (c): 30 pairs with both classes of rank in [1,2], 108 killed by a rank-0 class, 18 open; type (b): 21,026 both
  in [1,2], 15,096 killed, 8,120 open, 166,792 with a class not ranked; type (a) (classes (tau,1), (sigma,1)):
  497,102 of the 1,071,029 pairs with both ranks known have both in [1,2].

## 06:36 Step 5 (final): census statements, each with its dependencies
**Census A (box, conditional).** *No rational point (tau, sigma) of W with tau, sigma non-special has normalised
representatives with max(r, p) <= 1600.* (Normalised: r > s > 0, gcd 1, r - s odd; likewise p, q.)
Dependencies: (i) Proposition L of push_lawAB for normalised tau (hand proof by an AI model, Tier D); (ii) the
normalisation argument of push2_joint Step 1 (classes e, f and the gcds invariant under units, conjugation, r <-> s,
the factor 1+i); (iii) the gcd form g = e_tau = f_sigma, g' = f_tau = e_sigma (joint trichotomy lemma, push2_joint);
(iv) completeness of jenum.py's candidate generation: re-verified by an independent all-pairs brute force for
r, p <= 500 (2.58e9 ordered pairs, identical survivors), beyond that by the disjoint-loops argument in jenum.py;
(v) fibre data: push_lawAB json (r <= 1000; push2 checked r <= 300 fully and 400 random), push2's mkfib
(1001-1600, primes certified; 1501-1600 run here, 400 random fibres re-derived independently, 0 mismatches), and
independently re-derived for all r <= 500 by brute2; (vi) the exact check of all 5,766,258 survivors (two codes:
Gaussian definitions, asserted equal to the closed formulas). Without (i)-(iii) the unconditional statement remains
run_300's (0 <= s <= r <= 300, 0 <= q <= p <= 300).
**Census A' (empirical, stronger).** Among the 5,766,258 survivors with r, p <= 1600 not one has a single corner
N(Zj) a perfect square.
**Census B (lattice, per fibre-class; unconditional given PARI's outputs).** For each of the 1,085 fibre-classes
(tau, g) with field `hits` in `search/mw_results.jsonl`: let P_j be the ellrank points of E_{n0}(Q), n0 = core(g s1 s2),
r = #P_j = rank bounds r1 = r2 in {1,2}, saturated at all primes <= 200 (ellsaturation) and at 2 over Q(i)
(ellisdivisible on all of L/2L); then every sigma in P^1(Q) with Z1 Z2 in g Q(i)^2 whose point of E_{n0}(Q(i)) lies in
{R_h + sum_j beta_j P_j + T : |Re beta_j|, |Im beta_j| <= K} is sigma ~ 1 or 1+i (degenerate), and these occur
exactly for g = core|ab|. Hence no non-degenerate W-point (tau, sigma) with e_tau = g has its D_g-point in that box.
Dependencies: the 2-isogeny covering identification D_g -> E_n (standard; reproduces the predicted degenerate points
on every degenerate class); PARI's ellrank (bounds and points), ellsaturation (only primes <= 200: an index divisible
only by primes > 200 would leave points out of the box), ellisdivisible and elltors over Q(i); the double-precision
prefilter at 1e-9 (validated with exact synthetic targets at rank 1, K = 300, X0 of 5e5 characters, and rank 2,
K = 15; every flag rechecked exactly); the reading "at a W-point Z1 Z2 is in e_tau Q(i)^2" (brief; push3_cong
setting). Rank-(1,1) classes without a generator (1,099 of the both_odd ones) are NOT covered.
**Census C (degenerate class, for prompt 3).** For each of the 108 normalised fibres r <= 40 whose degenerate class
g = core|ab| has E_{n0} of rank 1 (n0 = core(s1 s2 (s1^2 - s2^2)), generator a translate of the triangle point), the
only circle points in the box K = 500 (4,008,004 points of E_{n0}(Q(i)) each) are sigma ~ 1, 1+i; for the 62 rank-2
ones, the same in the box K = 10..15. No non-degenerate point of D_g on the circle.

## What a bigger machine could do
- Box census: fibre data costs ~9 ms per fibre (factoring the octic W through 4W = (N^4 + J1^2)(N^4 + J2^2)) and the
  survivors grow ~R^3.4; r, p <= 3000 needs ~1.8e6 fibres (~4.5 CPU-hours of factoring) and ~5e7 survivors (exact
  check trivial); a C port of jenum's loops would make r, p <= 5000 routine.
- Lattice census: the bottleneck is generators, not the boxes. 1,099 both_odd rank-1 classes (n0 mostly 1e9-1e16)
  have none from ellrank (effort 5 recovered 38 of 411); a 4-descent / 8-descent (Magma FourDescent, EightDescent) or
  Heegner points with more memory (ellheegner overflowed a 2 GB stack at conductor 1e14) would open most of them;
  each then costs seconds. Rank-2 boxes are limited by (2K+1)^4 (K <= 23 here); a GPU p-function would reach K ~ 60.
- Saturation at primes > 200 (ellsaturation with a larger bound, or a height-bound argument) would make Census B
  independent of the saturation caveat.

## Files (all in `next/push3/search/`, each labelled "Written with Claude (an AI model)")
exact1.py (exact corner check), brute2.py (independent fibre data + all-pairs joint test; brute2_60/200.json),
jenum_x.py / jenum_x2.py (survivors with inline exact check; surv_1500.npy, surv_1600.npy, *_classes.json),
mkfib_copy.py + verify_fib1600.py (fibre data 1501-1600), wp.py (p-function), mwsearch.py / mwdrive.py / genpass.py /
mk_deep.py (lattice search), validate_hi.py, validate_r2.py (validations), mw_results.jsonl (one line per run),
summarize.py + summary_*.txt, dangerous.py -> dangerous.json, dangerous2.py -> dangerous_cong.json (dangerous
configurations), parity_rank.py -> parity_counts.json, final_write.py -> final_totals.json; logs *.log.
