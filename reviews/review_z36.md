> Integrator's note (I15b, run 15): Theorems P and Q of `nine_three_primes/` are now called N3-P and N3-Q (in the notes and in LEDGER.md; the scripts keep the old names). Paths under `/home/claude/conductor/z36/` are the reviewer's working copy; `curves_z36.py`, `deep_z36.py` and `tabcheck_z36.py` are committed in `experiments/referee_z36/` with the integrator's edits (paths relative to the file, assertions and failing exits; outputs produced by the integrator); the lines of `z36/ci_lines.sh` are in `.github/workflows/ci.yml` (job `research`, run-15 block). Written by an AI model, not read by a person.

Written by an AI model (z36), not read by a person.

# z36 report: review of nine_three_primes (A) and round 15 checkpoint 1 (B)
Sat Nov 28 19:41:35 UTC 2026

## Progress (as I go)

### A. nine_three_primes (19:41-20:20)
- Read NINE_THREE_PRIMES.md, NOTES.md, classify_lib.py, classify.py, lemma_x3h3_check.py, curves111.py; N9 §1.1-1.3.
- Reran (from int15 root, nice 10): classify.py 3 -> identical to classify_3.txt (17.7 s); lemma_x3h3_check.py ->
  identical (5.4 s); curves111.py -> identical to curves111.txt (98 s, not 60 s). Nothing written into the tree.
- Own script z36/curves_z36.py (0.9 s): the five distinct Jacobians are
  [0,0,0,-7,6] (N=80; Theorem P's quartic AND the Q80 (2,2) curves), [0,0,0,-19,30] (N=56), [0,0,0,-1,0] (N=32),
  [0,1,0,-4,-4] (N=48; quartics t^4+10t^2+9 and 9t^4+10t^2+1), [0,1,0,-24,36] (N=48; 9t^4-14t^2+9).
  All have full rational 2-torsion (torsion Z/2xZ/2, or Z/4xZ/2 for the last), so the 2-descent is over Q alone
  (no class groups): ellrank [0,0,0]; ell2cover returns 2 generators = dim E(Q)[2], i.e. Sel^2 = image of E(Q)[2],
  rank 0. Second, independent route: ellanalyticrank = 0 with L(E,1) = 1.00945, 0.87455, 0.65551, 0.84288, 0.84288
  (non-zero), so rank 0 by Kolyvagin (+ modularity). Torsion orders 4,4,4,4,8 (elltors, exact) = points found.

### B1. L4-3 three primes (20:00-20:25)
- Read l4_three.c, l4_check3.py, l4_brute3.py, NOTES_L4 "Three primes". sha256 of l4_three.c = 8bc03ed4... as stated.
- Hand case analysis: with N_i = set of primes dividing y_i (pairwise disjoint after Lemma 3), the shapes are
  (0,0,0), (1,0,0), (2,0,0), (1,1,0), (2,1,0) -> pattern B(t) (corner y3, y2 in S[t], y1 prime to t),
  (1,1,1) -> C, (3,0,0) -> A (CASEA congruences mod p, q, r exact, then l4_check3 exact). Complete.
- l4_brute3.py: 76.5 s, '# matches'. Compiled l4_three in z36/: full-mode checksums for (60,1,1,1), (30,2,2,1),
  (20,2,2,2) equal brute force; threep 300 3 3 3 (0.6 s) 62 CASEA flags, 2000 1 1 1 (2.1 s) 1 flag, SHA-256 equal.
  threepplant 300 2 2 2: plantB 3,273,984 x3, plantC 5,729,472 (= the formulas; "a = b = c = 2" means a, b, c <= 2).
- Mutation test of the pruning (mine): copies of l4_three.c with M = 2^13-1 and 2^11-1 and a print of every hit;
  over 7 ranges, the unpruned hits meeting "each prime divides at most one y" (1,121 of them, centres with COLL
  skipped) equal the pruned hits exactly (0 missed, 0 extra); all six non-A shapes occur
  ((2,1,0) 346, (1,0,0) 267, (1,1,1) 178, (1,1,0) 135, (2,0,0) 44, (0,0,0) 29 at R=300, exponents 1).

### B2. L6 sieve, L1, CP1 note numbers (done 19:55-20:05; session interrupted 20:05, resumed 22:51)
- Tables: `l6_tables.py 2,1,1,7 1153 <OUT> --check 300` 8.5 s, `2,1,14,2` 7.3 s, both "300 of 300"; outputs equal
  runs/l6/tab_plus.txt, tab_minus.txt byte for byte; the two tables identical at every prime (as claimed).
  OUT is the table file the script WRITES (368 KB); a relative OUT run from the repository root writes into the
  tree. The --check samples ~3 ratios (it loops over all primes of one ratio before the next), p = 1 (mod 4) only.
- My own check (z36/tabcheck_z36.py, exact_local.allowed_at via z16_five, both tuples): every good residue of every
  prime 11..200, 2 random lifts each: 15,888 comparisons, 0 disagreements (5.6 s); sampled to 1153 (60 good
  residues per prime, 2 lifts): 43,136 comparisons, 0 disagreements, including p = 3 (mod 4) (268 excluded both
  ways) (25.7 s). Bad residues are always kept (sound); at 7 only r = +-1 kept, by the support condition (dU = 7
  resp. dL = 14 needs 7 | m^2 - n^2), not by local solubility.
- Sieve vs brute (T113, H = 2500): 22 survivors, sha 7bf95490..., equal for NW = 1, 3, 5, 7 and a 3-way split
  (NW = 7: 24.5 s, as most of it is the 86,486,400-class recursion). Weakness: 22 survivors of 2,082,917 pairs test
  the lattice enumeration only at 22 points. Stronger test (mine): a table with only the wheel primes restricted
  (T113w): 7,024 survivors, sha bc084537..., equal for NW = 1, 3, 5, 7 and to l6_brute.py. T211, H = 20,000: sieve
  10 survivors, sha a06ef58e..., = l6_brute.py (43 s); l6_exact.py on them (100 s): (4, 3) degenerate ELS for both
  tuples; 9 non-degenerate excluded, 5 by good primes 1181 (2), 1237, 1973, 2017 and 4 at 2. As stated.
- Model check reproduced: `l6_sieve tab_plus 10^7 0 1000` (11 s): fractions at 23, 31, 47, 73, 89, 97, 101 =
  0.667309, 0.500390, 0.833454, 0.459762, 0.466926, 0.592085, 0.373255 = NOTES_L6's to the printed digits.
- Run outputs: twop1e6_6 32 parts: 767,320,725 pairs, 27,623,546,100 centres, 159 CASE3, times sum 66,660 s;
  l4_check.py decides the 159: none. three100_30: 165 triples, 4,455,000 centres, 56,721 CASEA, 432 s;
  three1e3_10: 82,160 triples, 82,160,000 centres, 9,370 CASEA, 1,509 s; l4_check3.py decides all (9 s, 1 s): none.
- Coverage numbers: least core left out after all four ranges 5*13*50,021 = 3,251,365 (next 5^2*13*10,009 =
  3,252,925); at checkpoint 1 (two ranges done) it is 5*13*1009 = 65,585. Two primes: 5*1,000,033 = 5,000,165. OK.
- L1 (s50_part0.jsonl): 455 per-m lines, m = 30,000..75,400, all = 0 mod 100 (part 0 of K = 2 of the step-50
  list); 10,420 ratios, 380 with residual; 8 four-form survivors at the 4 stated ratios, first killing good primes
  29, 29, 29, 41; no five-form survivor. The file also holds 2 residual records for m = 75,500 with no per-m line
  (the run was stopped inside that m): 382 records, not 380. Tier-A argument for m = 2 (mod 4) correct.

### B3. Round 16 checkpoint 2 (22:51-)
- int15 at 46526b7; CP2 repo copy equals the tree's experiments (diff: nothing outside the tree's extra files).
- L7 (read NOTES_L7, l7_find.c, l7_brute.py, l7_check.py, SUNIT_R2 §1-2):
  * Candidate generation is complete GIVEN S2(a), (b): (a) gives shapes 2a/2b; (b) gives p^{2g} | Re/Im sigma^{4l}
    (2a) or sigma^{2u}, u <= 2l-1 (2b), and q^{2h} | Re/Im pi^{4k} or pi^{2u'}, u' <= 2k-1, and p < 2q^l, q < 2p^k.
    A support is never a corner, so g >= 1 or h >= 1; for l = 1, g = 0 does not occur, so (k,1) always has
    p^2 | Re/Im of sigma^2 or sigma^4 (DEG 2), and (1,k) mirrors it. For (2,2): sigma^2..sigma^8 (DEG 4), from
    whichever of g, h is >= 1; max(p,q) < 10^8 covers both. I checked the ten-factor split (Re/Im of sigma^2,4,6,8;
    pairwise coprime away from 2, 3 within one power), the bound |F_j| <= 2r (DEG 2), <= 3r^2 (DEG 4), so the
    trial-division bound cbrt(fmax) and the "rest is 1, p, pq or p^2" step are right; no 64-bit overflow for the
    ranges run (DEG 4 at r < 10^9 would still fit: |F| <= 3*10^18); the filter 2t^3 > r follows from S2's sizes
    with k, l <= 3. Not used: S2(c), (d). If S2(a) or (b) failed, the whole L7 range claim would fail (L4's
    unconditional ranges, q < 10^6, k, l <= 6, are unaffected).
  * Ran the CI lines in z36/ci: F2 (r < 200,000) 56 pairs AGREE, 4.0 s; F4 (r < 30,000) 74 pairs AGREE, 2.3 s;
    plant 4 0 3000: 420 P lines = planted 420, l7_check --plant: 425 pairs, 2,550 centres, none, 0.19 s;
    --selftest 3 of 3, 0.02 s. The plant CI line does NOT compare the P-line count with `planted` (it only runs
    the exact stage on them): add the comparison. F2, F4, P4 and the l7_find binary are written to the CURRENT
    directory: from the repository root, into the tree.
  * runs/l7: SUMMARY lines 25,423,491 primes / 152,540,946 factors / 6,647 candidates (DEG 2, r < 10^9) and
    2,880,504 / 28,805,040 / 7,361 (DEG 4, r < 10^8); check_main.txt 14,008 lines, 12,189 pairs, 73,134 centres:
    = the note. I did not rerun the 10^9 finder (151 s) or the 95 s check.
- L4-3 last two ranges: 32 + 32 parts; 37,459,184 triples (= C(609,3)), 1,011,397,968 centres, 221 CASEA, 6,619 s;
  2,757,064,674 (= C(2549,3)), 1 CASEA, 15,353 s; l4_check3.py on both: 222 lines, 221 distinct centres (the
  R = 5*10^4 flag is also in the R = 10^4 range), no relation. = the note.
- L1 s97.jsonl: 722 m (all residues mod 4), 13,395 ratios, 254 residual, 1,666 four-form and 704 five-form
  residual tuples, 0 survivors; both samples 23,815 ratios. = the note.
- L6 m <= 10^7: sieve parts 23 + 24 = 47 survivors (times 3,231 + 3,227 s); exact_1e7.txt: [46,1] -> support
  [46,1] -> good [32,1] (14 by good primes 1181 (6), 1237, 1249, 1289, 1613 (2), 1637, 2017, 2753) -> bad [0,1]
  (30 at 2, 2 at 5); the one left is (4, 3), degenerate. = the note. The parts were made by l6_sieve.c 83e06fae
  (the CP1 source; runs/l6/source.sha256); the tree now has 0de5842d (adds M0). M0 tested by me: T113w, H = 2500,
  M0 = 1200: 5,399 survivors, hash = the full run's survivors with m > 1200, for NW = 1, 3, 5; with M0 = 0 the new
  binary gives the old hash bc084537.
  Per-prime fractions: model agreement to 3-4 decimals holds to p = 89 (0.467259 vs 0.466734); at 113 it is
  0.380137 vs 0.368471, so "up to about p = 113" should be "up to p = 89".
- l6_classes rule ("passes at 2 iff 4 | m; at 5 iff m/n = 7, 18 mod 25, i.e. 25 | m^2 + n^2"): SAMPLED, as the
  note says; not proved by me. Structure (mine): for coprime (m, n) exactly one of v5(m), v5(n), v5(m-n), v5(m+n),
  v5(m - iota n), v5(m + iota n) is positive (the six points of P^1(F_5)), so the 5-adic claim is about six
  one-parameter families indexed by the depth e >= 1: "passes iff the family is m = +-iota n and e >= 2"; at 2,
  "passes iff the family is 2 | m and e >= 2". Random lifts mod 3125 / 4096 rarely reach large e, so I tested
  deep valuations directly (z36/deep_z36.py): e = 1..10 at 5 for all six families (iota-families through one
  root), e = 1..16 at 2 for 2|m, 2|n, 2^e | m-n, 2^e | m+n, 3 lifts each, both tuples: 684 cases, 0 exceptions.
  Caveat: the test at 2 is the repository's depth-12 test (sound, possibly too large), not exact; the rule is
  about that test. A proof would need the image at depth e for every e (e.g. self-similarity of exact_local's
  disc descent in e); not done. Using the rule in the wheel before it is proved could silently drop a survivor.

## Verdicts, part A (nine_three_primes; agent `three`, round 9)

Restated with hypotheses: 3x3 magic square of nine distinct squares, primitive, centre e^2, e odd with all primes
= 1 (mod 4) (N9 §1.1), deviations a, b, c = a + b, d = a - b, each x = s_x e^2 sin(v_x . theta), v_x in Z^m,
|alpha_i| <= k_i, (v, s) ~ (-v, -s) (N9 §1.2 carried to m primes; I re-derived x = -+Im(G^2) and G^2 = e^2 z^v).

| claim | verdict | notes |
|---|---|---|
| Step U + primitivity <=> at most one non-extreme vector per coordinate; seven shapes (m = 3) | holds | proof read line by line (unique minimum of valuations; primitivity: p_i^2 | all four deviations => p_i | all nine roots); the shape list is the list of pairwise disjoint subsets of {1,2,3}; classify.py reproduced (632,920 subsets, 0 disagreements; counts 177/15/59 ... 10969/525/2899) |
| Lemma X3 | holds | line by line, incl. T != 0 (cube roots of unity not in Q(i); +-1/+-2 case gives a torsion monomial) and the content bound |
| Lemma H3 | holds with gaps | (i) checked by hand (A'_y = conj A'_x; p^{2g} | X or Y, resp. X^2+9Y^2, 9X^2+Y^2; sizes); (ii) only via the bookkeeping script (reproduced: 17,460 / 30,540 pairs); not used by P or Q |
| Theorem P (no +-v_a +-v_b +-v_c +-v_d = 0; any number of primes, any exponents) | holds | algebra re-derived by hand (both s_b); y^2 = T^4 - 3T^2 + 1 has exactly 4 rational points: Jacobian [0,0,0,-7,6], N = 80, torsion Z/2 x Z/2, rank 0 certified (below). Prior art: the all-vertex case for exactly three primes is §1 of uwe-schwarz `three-block-squarefree.md` (20 Aug 2026), same curve Y^2 = X(X+1)(X+5) (= [0,0,0,-7,6] after X = x - 2); the general signed-sum form was not seen there (z35) |
| Theorem Q (no +-v_x +-v_y +-v_z = 0, 2v_x +-v_y +-v_z = 0) | holds | reduction, rank-1 exclusion, tan(A/4) rationality, torsion test, point counting (P^1 x P^1 incl. infinity) read in curves111.py; reproduced (98 s); 64 patterns, 32 curves all excluded; brute force 66,852 points, 0. Latent bug, no effect: stage2's repeated-factor branch uses sympy's sqf_part (the radical), which is not a valid reduction of "Q = square"; never reached (every Q met is squarefree). Q's 111 part = S2 rules L, F; for the 211 part z35 found no earlier statement |
| rank 0 of the five curves | holds | [0,0,0,-7,6] (80), [0,0,0,-19,30] (56), [0,0,0,-1,0] (32), [0,1,0,-4,-4] (48), [0,1,0,-24,36] (48): full rational 2-torsion, so the 2-descent is over Q (no class groups): ellrank [0,0], ell2cover 2 generators = dim E(Q)[2]; second route L(E,1) = 1.00945, 0.87455, 0.65551, 0.84288, 0.84288 != 0 (Kolyvagin; numerical L-value); torsion 4,4,4,4,8 = points found |
| e = p1p2p3: 101 of 177 supports (9 of 15 orbits), 19,392 of 33,984 cases excluded; 76 supports, 6 orbits, 14,592 cases open | holds | counts reproduced (classify.py, curves111.py part 2). Overlap: uwe-schwarz `three-block-squarefree.md` and MagicNumbers claim the full pqr exclusion (unrefereed, unchecked); "not proved" must say "not proved here" |
| P, Q exclude 221/2717 (2,2,2), 389/10969 (3,3,3) | holds | reproduced |
| searches (search3.py) | see below | |

Tier: Theorems P, Q, the shape lemma, X3 and the squarefree reduction: tier C (written proof; every computational
step an exact script, rerun here; rank 0 from PARI's 2-descent with full 2-torsion and L(E,1) != 0). Not "new":
P's all-vertex case is in uwe-schwarz; no novelty for Q either.

Replacement text (NINE_THREE_PRIMES.md):
- line 6-7, "and on PARI's `ellrank` (2-descent, lower bound = upper bound = 0) for elliptic curves of conductor 32,
  48, 56 and 80." -> "and on rank 0 for five elliptic curves of conductor 32, 48 (two), 56 and 80, all with full
  rational 2-torsion: PARI's `ellrank` (a 2-descent over Q, bounds (0, 0); `ell2cover` gives no cover beyond
  E(Q)[2]) and, independently, L(E,1) != 0 (`ellanalyticrank`, numerical) with Kolyvagin (review z36)."
- §0 item 2, after "(Jacobian of conductor 80, rank 0, torsion 4)." add: "Its all-vertex case for exactly three
  primes is §1 of `research/prime-support/three-block-squarefree.md` of github.com/uwe-schwarz/magic-squares-of-squares
  (20 August 2026, AI-generated, unrefereed), by the same curve."
- §0 item 3, "so "the centre root is not a product of three distinct primes" is **not proved**." -> "so "the centre
  root is not a product of three distinct primes" is **not proved here**; the uwe-schwarz archive
  (`three-block-squarefree.md`, 20 August 2026) and MagicNumbers claim it (unrefereed; not checked here)."
- NOTES.md: "classify.py ... 12 s" -> "about 18 s"; "curves111.py ... 60 s" -> "about 100 s".
- curves111.py stage2, replace the branch `if Qs.degree() != Q.degree() or Q.degree() < 3:` by
  `if Qs.degree() != Q.degree(): return 'open', 'stage 2: f0^2 + f1^2 has a repeated factor (not handled)'` followed
  by `if Q.degree() < 3:` with the existing stage-3 body (output unchanged; I did not run the edited file).
- search3.py 3000 900 250 1000 2000000 rerun: output identical to search3_3000_900_250_1000.txt, 76 s (not 50 s).
- l6_exact.py on the 47 survivors of the m <= 10^7 run, rerun: output byte-identical to runs/l6/exact_1e7.txt, 499 s.

## Verdicts, part B (round 15 CP1 and round 16 CP2; tier D throughout)

| claim | verdict | notes |
|---|---|---|
| L4-3 pruning by "which prime divides which deviation" is complete | holds | hand case analysis (shapes (0,0,0) (1,0,0) (2,0,0) (1,1,0) (2,1,0) -> B(t), (1,1,1) -> C, (3,0,0) -> A); residue hits, COLL and CASEA all printed and decided exactly; my mutation test of the C code: 1,121 relations, 0 missed, 0 extra |
| "236,928 index triples matched by a loop of l4_three.c" | holds with gaps | it is a Python restatement of the loop conditions (l4_brute3 part 4), not the C; the C is now tested by the mutation test |
| L4-3 validation numbers, four ranges, flags decided, coverage 3,251,365 | holds | all recomputed from the run files; flags re-decided with l4_check3.py: none |
| L6 tables = exact_local's local solubility | holds | 59,024 own comparisons (all good residues to 200, 60 per prime to 1153, p = 1 and 3 mod 4, both tuples): 0 disagreements; bad residues kept (sound); 7 by the support condition |
| sieve = brute force for wheels 1, 3, 5, 7 | holds with gaps | true as stated, but 22 survivors test the lattices at 22 points; my wheel-only test (7,024 survivors) and T211/H = 20,000 (10) agree; M0 (new) agrees |
| l6_tables CI line | fails as written | OUT is the table file the script writes; relative OUT from the root writes into the tree |
| L6 m <= 10^7: 47 survivors -> 0 (30 at 2, 2 at 5), only (4,3) left | holds | exact stage reproduced byte for byte; sieve parts not rerun (6,458 core-s; old source 83e06fae); rests on the quoted Hasse-Weil window and, at 2, the depth-12 test (exclusion by a superset test is sound) |
| l6_classes rule at 2 and 5 | sampled, not proved | my deep-valuation test (684 cases) agrees; not proved; do not put it in the wheel unproved |
| L7 candidate generation complete for (2,1), (3,1), (1,2), (1,3) to 10^9 and (2,2) to 10^8 | holds, conditional on S2(a), (b) | as in B3; also on S2's sizes (2t^3 > r); not on S2(c), (d) |
| L7 CI lines | hold with gaps | F2/F4/P4 and the binaries go to the current directory (the tree, from the root); the plant line does not check the count |
| L1 numbers (both samples) | holds | s50 file has 2 extra records of the unfinished m = 75,500 |
| every other number of the CP1 and CP2 notes | holds | except "a = b = c = 2" (means <= 2) and "3-4 decimals up to about p = 113" (to 89) |

Replacement text:
- NOTES_L4, Validation: "are matched by a loop of `l4_three.c`" -> "are matched by one of the three loop conditions
  of `l4_three.c`, restated in Python (part 4 of `l4_brute3.py`); review z36 tested the C loops themselves with copies
  at moduli 2^13 - 1 and 2^11 - 1: all 1,121 unpruned residue relations meeting the pattern condition were found by
  the pruned mode, and no other". And "for R = 300, a = b = c = 2" -> "for R = 300, a, b, c <= 2".
- NOTES_L6, after "300 of 300 (ratio, prime) cases per tuple": "(about three ratios; review z36 compared every good
  residue of every prime 11..200 and 60 per prime up to 1153, both tuples, p = 1 and 3 (mod 4): 59,024 cases, no
  disagreement)". After the sieve check: "(22 survivors test the lattices at 22 points; review z36 repeated it with
  only the wheel primes restricted: 7,024 survivors, the same hash for NW = 1, 3, 5, 7 and the brute force)".
  "to 3-4 decimals up to about p = 113" -> "to 3-4 decimals up to p = 89 (at 113: 0.3801 against 0.3685)".
  Add: "The m <= 10^7 parts were made by l6_sieve.c 83e06fae; the present file (0de5842d) adds only M0."
- NOTES_L1: after "`runs/l1/s50_part0.jsonl`": "(it also holds two residual records of m = 75,500, where the run
  was stopped; they are not counted)".
- NOTES_L6 (l6_classes): keep "sampled, not proved"; add "at 2 the test is the repository's depth-12 test; review
  z36 also tested depths 1..10 at 5 and 1..16 at 2 directly (684 cases, no exception); not proved".

## CI lines (run here from the int15 root, nice 10; nothing written into the tree)

    T=$(mktemp -d)
    python3 -I -B experiments/research-pairing/nine_three_primes/classify.py 3            # 18 s, '# matches'
    python3 -I -B experiments/research-pairing/nine_three_primes/lemma_x3h3_check.py      # 5 s, '# matches'
    python3 -I -B experiments/research-pairing/nine_three_primes/curves111.py             # 98 s, '# matches'
    python3 -I -B experiments/research-pairing/nine_three_primes/search3.py 3000 900 250 1000 2000000   # 76 s
    python3 -I -B experiments/l4-few-primes/l4_brute3.py                                  # 64-77 s, '# matches'
    python3 -I -B experiments/l6-els-sieve/l6_tables.py 2,1,1,7 1153 "$T/tab1153" --check 300 | grep -q '300 of 300'   # 9 s
    then the lines of z36/ci_lines.sh (sieve vs brute for NW = 1, 3, 5 with the pinned hash
    7bf95490...4127; l7 F2, F4, plant with the count check, selftest; l6_classes --local 20): all pass, 67 s in
    total with l4_brute3 and the tables line; l6_classes 3.6 s (it prints True/False but always exits 0: add a grep
    for ': True' twice). -B stops Python writing __pycache__ into the tree (my runs did create gitignored
    __pycache__ folders in int15, e.g. l6-els-sieve/; no tracked file changed).

## Final

Written 23:08 UTC. Bottom line: A holds — the shape lemma, Theorems P and Q, X3 and the squarefree reduction
(101/177 supports, 6 orbits open) hold (tier C); the five Jacobians have full 2-torsion, rank 0 by a 2-descent over Q
and by L(E,1) != 0; H3 (ii) only by script. P's all-vertex case for three primes is uwe-schwarz's
three-block-squarefree §1 (same curve); that archive and MagicNumbers claim pqr, which is open here. B: the L4-3
pruning is complete (case analysis plus a mutation test of the C); L6's tables match exact_local (59,024 cases);
the sieve matches brute force (stronger test added); 47 -> 0 at m <= 10^7 reproduced in the exact stage; L7 is
complete conditional on S2(a), (b); the 2/5 class rule is sampled, not proved. Fix: CI outputs (OUT, F2, F4, P4,
binaries) into a temp dir, plant count check, three wording fixes. No memory items.
