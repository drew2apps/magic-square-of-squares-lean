# L6: a sieve for an everywhere locally soluble tuple at a non-degenerate ratio (rounds 15 and 16)

> Integrator's note (run 17, z52): the round-20 section (`10⁸ < m ≤ 3·10⁸`) was reviewed by a separate hostile AI agent, z52 (`reviews/review_z52.md`, programs in `reviews/checks/z52/`): holds, conditional on LL-2 and LL-5 (tier D). z52 regenerated the 1153 table (sha256 `bea132bf…bbe5`, the bodies for τ⁺ and τ⁻ identical) and checked 24,000 of its exclusions (2,000 random rule pairs in the range) with its own local test, written from the definition of the four forms; it reran the 1277 line and `l6_exact.py` on 20 random survivors of the 423 (all excluded, 8 at good primes, 12 at bad primes), and its own test excludes each of these 21 pairs, for both tuples, at the same prime. It did not rerun the exact stage on all 423 or the sieve parts other than part 0 (see `reviews/review_z52.md`). Fixed: the tag of the result now says, as for the ranges before, that the tables and the exact stage rest on `good_model` and `exact_local`. Written by an AI model, not read by a person.
>
> Integrator's note (run 17, i17h): the exact stage on all 423 survivors was rerun once in run 17 (one core, 5525 s; output `data/exact_3e8_rule_i17h.txt`): `pairs [423, 0]`, `good [260, 0]`, `bad [0, 0]` for both tuples, and the first excluding primes are those of the round-20 section below (31 good primes from 1181 to 3373; bad primes 13 (182), 17 (26), 37 (18), 29 (17), 53 (5), 41, 61, 73 (2 each), 89, 97, 101, 109, 157, 829 (1 each)).

Written by an AI model; not read by a person. Experiment (tier D), not counted. Nothing here changes the census.
Reviewed in run 15 by a separate AI agent (z36, part B, `reviews/review_z36.md`): the tables, the sieve and the
m ≤ 10⁷ result hold as computations (tier D); the 2/5 class rule was then sampled, not proved; text and CI fixes applied. Run 16: the rule is LL-2/LL-5 of
`local_laws_and_pairings/local_law_2_5/LOCAL_LAW.md` (written proofs and exact enumerations; review z42: hold); rounds 17–18
reviewed by z42 (part B) and z48 (round 18 checkpoint 1): hold. The design is GOOD_PRIME.md section 3.3.

## What it does

- **Tuples.** Proposition N's τ⁺ = (2, 1, 1, 7) and τ⁻ = (2, 1, 14, 2) (entries in {1, 2, 7, 14}).
- **Tables** (`l6_tables.py`). For every prime 7 ≤ p ≤ 1153, the projective classes r = m/n mod p at which the tuple
  is not excluded at p: every bad residue (tested exactly later), and the good residues where the tuple's label is in
  the allowed set (p ≡ 1 mod 4: `good_model.allowed_masks`; p ≡ 3 mod 4: `good_model.all_or_nothing`). At 7 the
  support of 7 in dL or dU forces r = ±1. The sieve goes to 1153 (the conductor asked for 17 to about 400), because
  good p ≡ 3 (mod 4) can kill only below 1154.
  - Checked against the repository's exact local test (`g1/exact_local.allowed_at`) on 300 of 300 (ratio, prime)
    cases per tuple at good p ≡ 1 (mod 4) (about three ratios; review z36 compared every good
    residue of every prime 11..200 and 60 per prime up to 1153, both tuples, p = 1 and 3 (mod 4): 59,024 cases, no
    disagreement). *(computed, exact)*
  - **The two tuples have identical tables at every prime 7..1153** *(computed, exact)*, so one sieve serves both;
    they can differ only at the bad primes.
- **Sieve** (`l6_sieve.c`). Every pair 1 ≤ n < m ≤ H with gcd(m, n) = 1, by lattices over the CRT classes of the
  wheel 7, 17, 29, 37, 41, 53, 61 (86,486,400 lattices; Lagrange-reduced bases, exact integers), then the other
  primes of the table as filters. Per filter prime it records the points reaching it and kept, against the model
  (k(p − 1) + 1)/p².
  - Checked against `l6_brute.py` (direct lookup, no wheel): same survivors, same SHA-256, for wheels of 1, 3, 5 and
    7 primes and a 3-way split, on tables truncated at 113 (H = 2500: 22 survivors) and at 211 (H = 20,000: 10
    survivors) (22 survivors test the lattices at 22 points; review z36 repeated it with
    only the wheel primes restricted: 7,024 survivors, the same hash for NW = 1, 3, 5, 7 and the brute force). *(computed, exact)*
  - Model check on one thousandth of the H = 10⁷ run: observed kept fractions 0.66731, 0.50039, 0.83345, 0.45976,
    0.46693, 0.59209, 0.37326 at p = 23, 31, 47, 73, 89, 97, 101 against the model 0.66730, 0.50052, 0.83341,
    0.45956, 0.46673, 0.59188, 0.37261.
- **Exact stage** (`l6_exact.py`). For each survivor and each tuple: degenerate or not (both kept, reported apart);
  support; every good p ≡ 1 (mod 4) from 1153 to 67,583 (above that, and above 1153 for p ≡ 3 mod 4, Hasse–Weil
  allows every tuple: quoted from GOOD_PRIME.md section 1, not computed); then every bad prime by the repository's
  exact local test (the octic factored by PARI, each factor checked prime by PARI isprime). A tuple left is everywhere
  locally soluble by these tests; at a non-degenerate ratio the ten pairings of `five_form_pairing/run5.run`
  (unchanged, unreviewed) are applied. That would be the stop-and-report result.
  - Control: on the H = 20,000 test survivors it finds (4, 3), a degenerate ratio (m² + n² = 25), with both tuples
    everywhere locally soluble (they are classes of its trivial points); the 9 non-degenerate pairs are excluded,
    5 by good primes above 1153 and 4 at 2.

## Result for m ≤ 10⁷ (round 16)

- **No tuple τ⁺ or τ⁻ is everywhere locally soluble at a non-degenerate ratio m/n with 1 ≤ n < m ≤ 10⁷, gcd(m, n) = 1**,
  as far as these tests decide: the good primes above 67,583, and above 1153 for p ≡ 3 (mod 4), are quoted
  (Hasse–Weil window, GOOD_PRIME.md section 1), not computed. *(computed, exact, apart from that quoted window; the
  tables rest on good_model and exact_local, which this folder does not re-prove)* So the ten pairings were applied to
  nothing; there is no survivor to report.
- Sieve (`l6_sieve.c` sha256 83e06fae…499c, 2 parts, 3231 s and 3227 s; the m ≤ 10⁷ parts were made by l6_sieve.c
  83e06fae; the present file (0de5842d) adds only M0): 255,451,758,346 lattice points in the
  triangle, 85,139,429,616 of them skipped (m, n both even or both divisible by 3), 10,178,295 non-coprime pairs
  passing every table prime, **47 coprime survivors** (the model of §3.3 expected about 80).
- Exact stage (`l6_exact.py`, same counts for both tuples, since the tables agree and the survivors were killed
  before the tuples could differ):

  | step | non-degenerate | degenerate |
  |---|---|---|
  | survivors (coprime) | 46 | 1 |
  | support | 46 | 1 |
  | good primes 1153 < p < 67,583 | 32 | 1 |
  | bad primes | 0 | 1 |

  The 14 excluded at good primes: first at 1181 (6), 1237, 1249, 1289, 1613 (2), 1637, 2017, 2753. The 32 left:
  excluded at 2 (30) and at 5 (2). The one survivor of everything is the control (4, 3) (m² + n² = 25, degenerate:
  both tuples are classes of its trivial points).
- Per-prime sieve counts against the model (k(p − 1) + 1)/p² (both parts added; observed / model):
  23: 0.66728 / 0.66730; 31: 0.50051 / 0.50052; 47: 0.83342 / 0.83341; 73: 0.45962 / 0.45956; 79: 0.70015 / 0.70005;
  89: 0.46700 / 0.46673; 97: 0.59241 / 0.59188; 101: 0.37396 / 0.37261; 113: 0.37551 / 0.36847. From about p = 200 on,
  the observed fraction is about 1 (409: 0.99973 against 0.85366; above 600: 1.00000). This is not a failure of the
  model: from there on the points still in the sieve are almost all the 10,178,295 non-coprime pairs (of the 10,178,344
  points reaching the last prime, 1129, it keeps 10,178,342 = 10,178,295 non-coprime + 47 survivors), and a pair g·(m′, n′) with p | g is kept at p
  by construction (a bad class), while at the other primes it has the class of (m′, n′), a small survivor such as
  (4, 3); such pairs are not uniform mod the late primes, and they are dropped at the end (gcd > 1).
  The full FILTER lines are in `runs/l6/sieve_part_{0,1}.txt`.
- **The primes 2 and 5 act as congruence conditions on this family: LL-2 and LL-5 of
  `local_laws_and_pairings/local_law_2_5/LOCAL_LAW.md` (written proofs and exact enumerations; review z42)** (`l6_classes.py`;
  asked for in round 16).
  The exact stage tests the bad primes in order and stops at the first that excludes, so the 30 excluded at 2 were
  never tested at 5.
  - The 30 excluded at 2 all have 4 ∤ m (m odd, or m ≡ 2 mod 4); the 2 excluded at 5 (4,140,940/1,128,737 and
    7,463,924/7,431,285) both have 4 | m, and m/n ≡ 20 and n/m ≡ 15 (mod 25). The control (4, 3) has 4 | m and
    m/n ≡ 18 (mod 25). Classes mod 64 and mod 125 of all 33: `runs/l6/classes_1e7.txt`. *(computed, exact)*
  - For both tuples, on the classes and lifts sampled (not proved), the repository's exact local test
    (`exact_local.allowed_at`) passes **at 2 exactly when 4 | m** and **at 5 exactly when m/n ≡ 7 or 18 (mod 25)**, i.e. 25 | m² + n² (7² ≡ 18² ≡ −1 mod 25): on every class of
    P¹(ℤ/64) and P¹(ℤ/125) with 20 random coprime non-degenerate lifts each, and on every class of P¹(ℤ/4096) and
    P¹(ℤ/3125) with 3 lifts each, no class gave both outcomes, and the passing classes are exactly these
    (`runs/l6/classes_local.txt`). *(computed, exact, on those lifts; that the test depends only on these classes is
    sampled, not proved)*. At 2 the test is the repository's depth-12 test; review z36 also tested depths 1..10 at 5
    and 1..16 at 2 directly (684 cases, no exception); not proved. Using the rule in the wheel before it is proved could
    silently drop a survivor.
  - So among pairs not both even, about 1 in 6 passes at 2 and about 1 in 15 at 5, independently: about 1 in 90
    together. The sieve does not use either condition (both primes have no good residue, so they are left to the exact
    stage). If the two conditions were proved (for instance from the depth of the local test), putting them into the
    wheel as 4 | m and m ≡ 7n or 18n (mod 25) would cut the enumerated points about a hundredfold. Not done: the
    running extension is unchanged.

## Extension to m ≤ 3·10⁷ (rounds 16 and 17): no survivor

- `l6_sieve.c` now takes a lower bound M0 (only m > M0; sha256 0de5842d…7f46; with M0 = 0 it is the program
  above). Checked: on the 113 table at H = 2500, the survivors with m > 1200 equal those of the full run with m > 1200
  (15 of 22) for wheels of 1, 3 and 5 primes. *(computed, exact)*
- **No tuple τ⁺ or τ⁻ is everywhere locally soluble at a non-degenerate ratio m/n with 10⁷ < m ≤ 3·10⁷,
  1 ≤ n < m, gcd(m, n) = 1**, as far as these tests decide (the same quoted Hasse–Weil window as above).
  *(computed, exact, apart from that quoted window)* So, with the run above, none for every m ≤ 3·10⁷.
- Sieve (8 parts, H = 3·10⁷, M0 = 10⁷, the 1153 table; 51,505 s summed over the 8 parts (wall time), 5,683 to 7,792 s a part):
  2,043,847,965,563 lattice points, 681,252,370,366 skipped (both even or both divisible by 3), 20,005,150
  non-coprime pairs passing every table prime, **365 coprime survivors** (44, 35, 48, 43, 47, 51, 49, 48 by part).
  At the rate of m ≤ 10⁷ (47 in an area 8 times smaller) about 376 were to be expected.
- Exact stage (`l6_exact.py`, one run on parts 0–2 and one per part 3–7; the same counts for both tuples):

  | step | non-degenerate | degenerate |
  |---|---|---|
  | survivors (coprime) | 365 | 0 |
  | support | 365 | 0 |
  | good primes 1153 < p < 67,583 | 242 | 0 |
  | bad primes | 0 | 0 |

  The 123 excluded at good primes: first at 1181 (18), 1237 (15), 1289 (16), 1301 (9), 1613 (7) and 23 other primes
  up to 3089 (the per-run lists are in `runs/l6/ext3e7/exact_*.txt`). The 242 left: excluded at 2 (196),
  at 5 (44), at 13 (1) and at 17 (1). The ranges above found exclusions only at 2 and 5.
- **The 2/5 rule tested directly** (`l6_law_check.py`, round 17): on all 365 survivors, for both tuples, the exact
  local test at 2 and at 5 (no support or good-prime step) against the rule (passes at 2 iff 4 | m, at 5 iff
  25 | m² + n²): 0 of 730 (pair, tuple) cases differ at 2 and 0 of 730 at 5 (70 pairs pass at 2, 16 at 5). The same
  on the 47 survivors of m ≤ 10⁷ (0 of 94 at each prime) and on the 910 coprime survivors of the 113 table at
  H = 20,000 (0 of 1,820 at each prime).
  *(computed, exact, on these pairs; the rule itself is LL-2/LL-5, proved in tier C/D)* Consistent with this, the 196 excluded at
  2 have 4 ∤ m and the 44 excluded at 5 have 4 | m. The two exclusions at 13 and 17 are of pairs that pass at both 2
  and 5.
- **Extension to m ≤ 10⁸ (round 17; running).** Without the 2/5 rule, as asked: H = 10⁸, M0 = 3·10⁷, 64 parts, the same
  program and table; about 590,000 s (91 times the m ≤ 10⁷ run, by area). With the rule in the wheel it would be
  about one hundredth of that, the rule is LL-2/LL-5 (review z42); a run
  with it is sound under review z42's conditions (Part B).

## Extension to m ≤ 10⁸ with the 2/5 rule in the wheel (round 18): no survivor

- **Dependencies.** This range uses the 2/5 law in the wheel, so the result depends on **LL-2** (the exact local test
  at 2 passes for τ± exactly when 4 | m) and **LL-5** (at 5 exactly when 25 | m² + n²), as named in review z42. If
  either fails, survivors with m in this range may have been dropped. The rule is applied to τ⁺ = (2,1,1,7) and
  τ⁻ = (2,1,14,2) only. The round-17 run without the rule (64 parts, H = 10⁸) was stopped before any part finished
  and is not used.
- `l6_sieve.c` has a seventh argument RULE (sha256 232bcf7f…9683; with RULE = 0 it is the program above). RULE = 1
  keeps exactly the pairs with 4 | m and 25 | m² + n², where m is the larger entry, by two more wheel residues
  (m ≡ 7n or 18n mod 25, 4 | m). It only prunes the sieve: the exact stage still tests every bad prime, 2 and 5
  included.
- **Controls before the full run** (no rule vs rule, the same part, range and table):
  - part 1 of 640 at H = 10⁸, M0 = 3·10⁷ on the 1153 table: 0 survivors either way (612 s and 31 s). This one
    tests nothing, since no pair survives (review z48);
  - the same part on the 113 table: 356,601 survivors of the no-rule run satisfy the rule, and the rule run has the
    same 356,601 and no others (593 s without the rule);
  - the 113 table at H = 10⁵: 251 and the same 251;
  - review z42's control, the 113 table at H = 20,000: 13 of the 910 coprime no-rule survivors satisfy the rule,
    the rule run has the same 13, and the exact stage leaves only (4, 3), which is degenerate (rerun round 18).
  *(computed, exact)* `l6_rule_control.py` does the comparison.
- **No tuple τ⁺ or τ⁻ is everywhere locally soluble at a non-degenerate ratio m/n with 3·10⁷ < m ≤ 10⁸,
  1 ≤ n < m, gcd(m, n) = 1**, as far as these tests decide (the same quoted Hasse–Weil window as above).
  *(conditional on LL-2 and LL-5; otherwise computed, exact, apart from that quoted window)* With the runs above,
  none for every m ≤ 10⁸ under the same condition (for m ≤ 3·10⁷ the condition is not needed).
- Sieve (64 parts, H = 10⁸, M0 = 3·10⁷, the 1153 table, wheel of 7 primes plus the rule; 7,693 core-seconds,
  100 to 130 s a part): 465,092,887,812 lattice points, 258,390,925,874 skipped (both even or both divisible by 3),
  73,276,837 non-coprime pairs passing every table prime, **45 coprime survivors** (all with 4 | m and
  25 | m² + n²; `data/survivors_1e8_rule.txt`). At the rate of 10⁷ < m ≤ 3·10⁷ (3 of 365 pass the rule, in an area
  about 11 times smaller) about 34 were to be expected.
- Exact stage (`l6_exact.py`, the same counts for both tuples; 398 s):

  | step | non-degenerate | degenerate |
  |---|---|---|
  | survivors (coprime) | 45 | 0 |
  | support | 45 | 0 |
  | good primes 1153 < p < 67,583 | 23 | 0 |
  | bad primes | 0 | 0 |

  The 22 excluded at good primes: first at 1181 (4), 1237 (3), 1289 (3), 1913 (3) and 9 other primes up to 2297.
  The 23 left: excluded at 13 (16), 17 (5) and 37 (2); every one passes at 2 and 5, as LL-2 and LL-5 say.
  Review z48: all 45 survivors also fail at a bad prime ≤ 37 by LG-C (13: 30, 17: 12, 37: 3; `z48_l6x.py`), so the
  conclusion does not need the good-prime window.
- **Wording fix (review z42).** The test at 2 used throughout is the repository's depth-12 test. Its exactness is not
  claimed here: review z42 tested it (840 + 412 + 1,322 ratios), and that is a test, not a proof.
- **Next:** 10⁸ < m ≤ 3·10⁸ with the rule, about 19 core-hours at the same rate (area about 8.8 times larger, about
  1,060 s a part over 64 parts).

## Extension to 10⁸ < m ≤ 3·10⁸ with the 2/5 rule in the wheel (round 20): no survivor

- **Sieve.** The same program as round 18 (`l6_sieve.c` sha256
  232bcf7f6d3b881c1b1d966639ec06509d009398a426e8d6d8cf7d15ee089683, built with `gcc -O2 -Wall -o l6_sieve l6_sieve.c`,
  gcc 13.3.0), the 1153 table of τ⁺ (the output of `l6_tables.py 2,1,1,7 1153`, sha256 bea132bf…bbe5), a wheel of 7 primes plus the rule, run in 64 parts as
  `l6_sieve tab_plus.txt 300000000 i 64 7 100000000 1`. This took 63,641 core-seconds, 1,000 to 1,160 s a part.
  - 4,088,139,145,727 lattice points, of which 2,271,203,650,816 were skipped (both even or both divisible by 3).
  - 214,238,121 non-coprime pairs pass every table prime.
  - **423 coprime survivors**, all with 4 | m and 25 | m² + n² (`data/survivors_3e8_rule.txt`, the "S m n" lines
    of the 64 parts in order).
  - At the rate of 3·10⁷ < m ≤ 10⁸ (45 survivors in an area about 8.8 times smaller), about 396 were to be expected.
- **Exact stage** (`l6_exact.py`, four runs of 106, 106, 106 and 105 pairs; 1,288 to 1,531 s each, 5,741 s in all).
  The counts are the same for both tuples:

  | step | non-degenerate | degenerate |
  |---|---|---|
  | survivors (coprime) | 423 | 0 |
  | support | 423 | 0 |
  | good primes 1153 < p < 67,583 | 260 | 0 |
  | bad primes | 0 | 0 |

  - The 163 excluded at good primes were excluded first at 31 primes from 1181 to 3373: 1181 (24), 1237 (19),
    1289 (14), 1277 (12) and others.
  - The 260 left were excluded at a bad prime: 13 (182), 17 (26), 37 (18), 29 (17), 53 (5), 41, 61 and 73 (2 each),
    and 89, 97, 101, 109, 157 and 829 (1 each).
  - Every pair is excluded at a prime by an exact computation, so the quoted Hasse–Weil window is not needed for
    this range: it bears only on primes where a tuple passes.
- **Agreement with the research session** (`local_laws_and_pairings/weak_form_tau/LG.md` §11.3, `lg_sieve` to 3·10⁸, an
  independent sieve with 187 table primes):
  - Its one non-degenerate survivor, (224032728, 55281971), is among the 423 here (my sieve uses fewer table primes,
    so it keeps more).
  - `l6_exact.py` excludes that pair first at the good prime 1277. This is one of the primes at which §11.3 found
    it to fail; the others are the bad prime 3443893 and further primes of `Q1` and `Q2`.
  - Both sessions find no non-degenerate ratio with 10⁸ < m ≤ 3·10⁸ at which τ⁺ or τ⁻ is everywhere locally
    soluble. **The conclusions agree.**
- **No tuple τ⁺ or τ⁻ is everywhere locally soluble at a non-degenerate ratio m/n with 10⁸ < m ≤ 3·10⁸,
  1 ≤ n < m, gcd(m, n) = 1.** *(conditional on LL-2 and LL-5, which the rule in the wheel uses; otherwise computed,
  exact; the tables and the exact stage rest on `good_model` and `exact_local`, which this folder does not re-prove;
  review z52: holds)* With the runs above, none for every m ≤ 3·10⁸ under the same condition.

## Status

- The bad-prime law of §3.2 at q ≡ 5 (mod 8) is (dL·dU/q) = 1 (the review's correction): (7/q) for τ⁺ and (7/q) for
  τ⁻ (dL·dU = 28). Not used by the sieve; the exact stage tests bad primes directly.

## Proposed CI lines

```
T=$(mktemp -d)    # every output and binary goes here, never into the tree (review z36)
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_tables.py 2,1,1,7 1153 "$T/tab1153" --check 300 | grep -q '300 of 300'   # about 9 s
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_tables.py 2,1,1,7 113 "$T/t113" && python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_brute.py "$T/t113" 2500
gcc -O2 -Wall -o "$T/l6_sieve" experiments/local_laws_and_pairings/tau_els_sieve/l6_sieve.c                                                # about 1 s
"$T/l6_sieve" "$T/t113" 2500 0 1 3                                                                                 # survivor hash equal to l6_brute's; about 2 s
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_classes.py 2,1,1,7 --local 20                                           # about 4 s; exits 1 on a mismatch
"$T/l6_sieve" "$T/t113" 20000 0 1 3 > "$T/s20k" && python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_law_check.py "$T/s20k"   # about 1 s; exits 1 if the rule fails on a pair
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_law_check.py experiments/local_laws_and_pairings/tau_els_sieve/data/survivors_3e7.txt           # about 1 s; exits 1 if the rule fails on a pair
"$T/l6_sieve" "$T/t113" 100000 0 1 3 0 0 > "$T/r0" && "$T/l6_sieve" "$T/t113" 100000 0 1 3 0 1 > "$T/r1" && python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_rule_control.py "$T/r0" "$T/r1"   # about 6 s; exits 1 on a difference
"$T/l6_sieve" "$T/t113" 20000 0 1 3 0 0 > "$T/z0" && "$T/l6_sieve" "$T/t113" 20000 0 1 3 0 1 > "$T/z1" && python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_rule_control.py "$T/z0" "$T/z1" && test "$(grep -c '^S ' "$T/z0")" = 910 && test "$(grep -c '^S ' "$T/z1")" = 13   # about 2 s; review z42's control
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py '2,1,1,7;2,1,14,2' "$T/z1" > "$T/ez" && test "$(grep -c 'EVERYWHERE LOCALLY SOLUBLE: m=4 n=3 degenerate' "$T/ez")" = 2 && test "$(grep -c 'EVERYWHERE LOCALLY SOLUBLE' "$T/ez")" = 2   # about 4 min; only (4, 3) is left
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py '2,1,1,7;2,1,14,2' experiments/local_laws_and_pairings/tau_els_sieve/data/pass25_3e7.txt > "$T/e_pass25_3e7" && test "$(grep -cF '  pairs    [3, 0]' "$T/e_pass25_3e7")" = 2 && test "$(grep -c '^  bad      \[0, ' "$T/e_pass25_3e7")" = 2   # about 34 s; exits 1 unless all 3+0 pairs are read and no non-degenerate pair is left
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py '2,1,1,7;2,1,14,2' experiments/local_laws_and_pairings/tau_els_sieve/data/survivors_1e8_rule.txt > "$T/e_survivors_1e8_rule" && test "$(grep -cF '  pairs    [45, 0]' "$T/e_survivors_1e8_rule")" = 2 && test "$(grep -c '^  bad      \[0, ' "$T/e_survivors_1e8_rule")" = 2   # 6.5 to 9 min (539 s in review z48); exits 1 unless all 45+0 pairs are read and no non-degenerate pair is left
printf 'S 224032728 55281971\n' > "$T/lg1" && python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py '2,1,1,7;2,1,14,2' "$T/lg1" | grep -cF 'first good prime above 1153 that excludes it: [(1277, 1)]' | grep -qx 2   # about 3 s; the research session's survivor to 3*10^8 is excluded
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py '2,1,1,7;2,1,14,2' experiments/local_laws_and_pairings/tau_els_sieve/data/survivors_3e8_rule.txt > "$T/e_survivors_3e8_rule" && test "$(grep -cF '  pairs    [423, 0]' "$T/e_survivors_3e8_rule")" = 2 && test "$(grep -c '^  bad      \[0, ' "$T/e_survivors_3e8_rule")" = 2   # about 95 min on one core (5,741 core-s in four parts here); exits 1 unless all 423+0 pairs are read and no non-degenerate pair is left
head -9 experiments/local_laws_and_pairings/tau_els_sieve/data/survivors_3e8_rule.txt | grep '^S ' > "$T/p0" && "$T/l6_sieve" "$T/tab1153" 300000000 0 64 7 100000000 1 | grep '^S ' | cmp - "$T/p0"   # about 20 min; part 0 of the 64 reproduces its 8 survivors ("$T/tab1153" from the first line)
python3 -I -B experiments/local_laws_and_pairings/tau_els_sieve/l6_exact.py '2,1,1,7;2,1,14,2' experiments/local_laws_and_pairings/tau_els_sieve/data/survivors_1e7.txt > "$T/e_survivors_1e7" && test "$(grep -cF '  pairs    [46, 1]' "$T/e_survivors_1e7")" = 2 && test "$(grep -c '^  bad      \[0, ' "$T/e_survivors_1e7")" = 2   # about 9 min; exits 1 unless all 46+1 pairs are read and no non-degenerate pair is left
```
(`$T` is a temporary directory, as in `.github/workflows/ci.yml`. Each `l6_exact.py` line on a `data/` file checks the
pair count of both tables and that the "bad" row starts with 0, i.e. no non-degenerate pair is left; for `survivors_1e7.txt` the row reads [0, 1], the
one left being the degenerate ratio 4/3. Times are from one run on this machine. The survivor files in `data/` are the
"S m n" lines of the runs, a few KB each, so these lines need no `runs/` directory. `l6_sieve.c` sha256 in the runs'
`source.sha256` files.)
