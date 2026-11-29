# L6: a sieve for an everywhere locally soluble tuple at a non-degenerate ratio (rounds 15 and 16)

Written by an AI model; not read by a person. Experiment (tier D), not counted. Nothing here changes the census.
Reviewed in run 15 by a separate AI agent (z36, part B, `reviews/review_z36.md`): the tables, the sieve and the
m ≤ 10⁷ result hold as computations (tier D); the 2/5 class rule is sampled, not proved; text and CI fixes applied. The design is GOOD_PRIME.md section 3.3.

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
- **The primes 2 and 5 appear to act as congruence conditions on this family (sampled, not proved)** (`l6_classes.py`;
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

## Extension to m ≤ 3·10⁷ (round 16; running)

- `l6_sieve.c` now takes a lower bound M0 (only m > M0; sha256 0de5842d…7f46; with M0 = 0 it is the program
  above). Checked: on the 113 table at H = 2500, the survivors with m > 1200 equal those of the full run with m > 1200
  (15 of 22) for wheels of 1, 3 and 5 primes. *(computed, exact)*
- The range 10⁷ < m ≤ 3·10⁷ is running in 8 parts (about 52,000 core-seconds expected); the exact stage follows.

## Status

- The bad-prime law of §3.2 at q ≡ 5 (mod 8) is (dL·dU/q) = 1 (the review's correction): (7/q) for τ⁺ and (7/q) for
  τ⁻ (dL·dU = 28). Not used by the sieve; the exact stage tests bad primes directly.

## Proposed CI lines

```
T=$(mktemp -d)    # every output and binary goes here, never into the tree (review z36)
python3 -I -B experiments/l6-els-sieve/l6_tables.py 2,1,1,7 1153 "$T/tab1153" --check 300 | grep -q '300 of 300'   # about 9 s
python3 -I -B experiments/l6-els-sieve/l6_tables.py 2,1,1,7 113 "$T/t113" && python3 -I -B experiments/l6-els-sieve/l6_brute.py "$T/t113" 2500
# then: gcc -O2 -Wall -o "$T/l6_sieve" experiments/l6-els-sieve/l6_sieve.c; "$T/l6_sieve" "$T/t113" 2500 0 1 3   (survivor hash equal; about 2 s)
python3 -I experiments/l6-els-sieve/l6_exact.py '2,1,1,7;2,1,14,2' runs/l6/sieve_part_0.txt runs/l6/sieve_part_1.txt   # about 14 min
python3 -I -B experiments/l6-els-sieve/l6_classes.py 2,1,1,7 --local 20                                      # about 4 s; exits 1 on a mismatch
```
(`$T` is a temporary directory, as in `.github/workflows/ci.yml`; `l6_sieve.c` sha256 in `runs/l6/source.sha256` and `runs/l6/ext3e7/source.sha256`.)
