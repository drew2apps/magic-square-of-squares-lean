Written with Claude (an AI model) for this project (integrator's note by PACKW, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_b9: integrator's note

**Source.** `rev_b9/rev_b9.md` (sha256 `6f34c93ea3761b4a9b2e6ea11e04912da4ea772f50f0a40bc33663b9ec7712e0`, 9671 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** An independent re-run of the mixed census (census 2) in windows: 4,735,327 fibres in 11 windows, the 19 SURVIVOR fibres to `l < 3000`, and the fibre counts of all 119 chunks.

**Applied, and where.** Its bottom line, word for word in substance ("re-ran 4,735,327 fibres, about 0.13% ... reproduced all 19"; "99.87% ... only by fc3"), and its list "What remains one-program" (shared candidate set, digit rules, reduction to `0 < s < r`; its program reuses REV_MIX2's core): `experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §2 and the folder README. The primes at which the swap classes die (1,013 to 1,709): §2.

**Not applied, and why.** Its "Not done" items are limits, stated as such (§2); none is a finding against the census.

**Programs.** `reviews/checks/rev_b9/`: `rev_b9.c`, `core9.h`, `brute.c`, `runwin.sh` (an authorship line added to each, as they had none; paths replaced). Logs not copied.

---

<!-- report: rev_b9.md -->

Written with Claude (an AI model)

# REV_B9: an independent re-run of the fc3 mixed census on W (k = 1), r from 13,001 to 139,000

This is a hostile review run by an AI agent on 24 Dec 2026, from 17:11 to 17:35 UTC. No person checked it, and nothing was sent or published. I did not read or use fc3.c. My program is `rev_b9.c` plus `core9.h`. `core9.h` is REV_MIX2's `core.h` with bigger tables and one mutation switch. The brute-force control `brute.c` was written separately and shares no code with either. All runs were in the cloud container. On the Mac I only read the fc3 logs, the chunk table and the summary.

## BOTTOM LINE

**Trust-base line B9: HOLDS ON THE WINDOWS TESTED.**

- I re-ran 4,735,327 fibres, about 0.13% of the 3,536,323,687 fibres in the census, with a program that shares no code with fc3.
- At l < 1000 that program found no surviving mixed class on any of them.
- On every window my list of surviving non-degenerate classes is the same as fc3's SURVIVOR lines. That is 5 SWAPPED classes in the 5 survivor windows, and none in the 6 spread windows.
- On all 19 SURVIVOR fibres I find exactly two surviving classes at l < 1000:
  - the degenerate class (core|a|, core|b|, 1, 1);
  - the swapped class printed by fc3, (core|b|, core|a|, 1, 1).
  
  I found no mixed class there, with either candidate set. Each swapped class dies at a prime between 1013 and 1709. The degenerate class survives every l < 3000.
- The fibre counts of all 119 fc3 chunks agree exactly with the rule tau = r + s i, 0 < s < r, gcd(r, s) = 1, r - s odd.

## Conventions

Fibres are T = tau^2 with tau = r + s i, 0 < s < r, coprime, r - s odd. Primes are l = 1 (mod 4) with 5 <= l < 1000, which gives 80 primes.

The candidate set is the one in mix2.md:
- For d1 and d2: each prime of a = s1 + s2 and of b = s1 - s2 goes to d1, to d2 or to neither.
- For d3 and d4: each prime that is +-1 (mod 8) and divides s1 s2 goes to d3, to d4 or to neither. I call this m8 = 1.

The superset m8 = 0 allows every odd prime of s1 s2 for d3 and d4. I used it only where stated, because it is about 15 times slower.

Every candidate class is checked exactly at every l, including the degenerate class. fc3 does not exact-check the degenerate class (its log says "passed the masks, not exact-checked").

Sigma_l(T) is taken from a cache that uses one fact: Sigma_l depends only on T mod l, up to the scaling T -> cT, which flips every digit when (c/l) = -1. The cache was checked against the direct computation: 234,400 (fibre, l) comparisons for r <= 120, l < 1000, with 0 mismatches.

a and b are factored by a sieve over the primes = +-1 (mod 8) up to 290,000, with an exact division check on every prime. s, r - s, r + s and r are factored with a smallest-prime-factor table.

Speed, m8 = 1: about 45 microseconds per fibre near r = 13,000 and 140 to 150 microseconds near r = 1.2 * 10^5. With m8 = 0 it is about 2 ms per fibre near r = 6 * 10^4.

## fc3 output and the 19 SURVIVOR lines (task 1)

Each log covers 1000 values of r. It has one `SUMMARY` line (fibres, the prefilter and mask stages, the number of pairs exact-checked, and survivors), a `DEADAT` line, and `SURVIVOR k=1 tau=.. T=.. d=(..) f=1 deg=(..)` lines. All 19 SURVIVOR lines are on W and have d = deg with d1 and d2 swapped. The tau values are:

28843+24878i, 33781+19286i, 46154+7185i, 46945+25452i, 56017+17892i, 56516+55219i, 62517+19142i, 67926+40015i, 68302+8923i, 68837+63438i, 78611+55006i, 83524+80951i, 84799+50170i, 85301+23816i, 90312+56407i, 93561+92140i, 98285+18088i, 108419+36204i, 130478+51275i.

## Step 2: the 19 survivor fibres (`step2_fib.log`)

On all 19 fibres, with both m8 = 1 and m8 = 0, the surviving classes at l < 1000 are the degenerate class and fc3's swapped class: 2 classes per fibre, mixed = 0. The d printed for each swapped class is identical to fc3's.

Extending to l < 3000 (211 primes): the degenerate class survives on all 19 fibres. The first prime at which each swapped class dies:

| tau | dies at l | tau | dies at l |
|---|---|---|---|
| 28843+24878i | 1117 | 68837+63438i | 1061 |
| 33781+19286i | 1709 | 78611+55006i | 1013 |
| 46154+7185i | 1093 | 83524+80951i | 1021 |
| 46945+25452i | 1069 | 84799+50170i | 1117 |
| 56017+17892i | 1069 | 85301+23816i | 1277 |
| 56516+55219i | 1117 | 90312+56407i | 1069 |
| 62517+19142i | 1117 | 93561+92140i | 1229 |
| 67926+40015i | 1109 | 98285+18088i | 1069 |
| 68302+8923i | 1621 | 108419+36204i | 1381 |
| | | 130478+51275i | 1013 |

## Windows (task 3), l < 1000, m8 = 1; logs `win_*.log`

"Formula" is the exact fibre count from the enumeration rule: phi(r) for even r and phi(r)/2 for odd r, summed over the window. Applied to whole chunks, this formula reproduces the fibre count of all 119 fc3 chunks exactly, with 0 mismatches (`chunkcount.log`, `chunkcount.py`). So the comparison on every window is exact, not pro rata.

| window (r) | fibres (mine) | formula | surviving classes: degenerate / swapped / other non-mixed / MIXED | fc3 SURVIVOR lines in window | agree | CPU s |
|---|---|---|---|---|---|---|
| 13,001-13,085 | 450,578 | 450,578 | 450,578 / 0 / 0 / 0 | 0 | yes | 20 |
| 35,001-35,030 | 424,804 | 424,804 | 424,804 / 0 / 0 / 0 | 0 | yes | 31 |
| 60,001-60,018 | 436,894 | 436,894 | 436,894 / 0 / 0 / 0 | 0 | yes | 41 |
| 85,001-85,013 | 458,828 | 458,828 | 458,828 / 0 / 0 / 0 | 0 | yes | 53 |
| 117,988-118,000 | 622,093 | 622,093 | 622,093 / 0 / 0 / 0 | 0 | yes | 88 |
| 130,001-130,010 | 542,217 | 542,217 | 542,217 / 0 / 0 / 0 | 0 | yes | 80 |
| 28,833-28,853 (centred on 28843) | 246,101 | 246,101 | 246,101 / 1 / 0 / 0 | 1 (28843+24878i) | yes, same d | 16 |
| 33,771-33,791 (centred on 33781) | 288,115 | 288,115 | 288,115 / 1 / 0 / 0 | 1 (33781+19286i) | yes, same d | 21 |
| 46,144-46,164 (centred on 46154) | 392,115 | 392,115 | 392,115 / 1 / 0 / 0 | 1 (46154+7185i) | yes, same d | 33 |
| 46,935-46,955 (centred on 46945) | 395,366 | 395,366 | 395,366 / 1 / 0 / 0 | 1 (46945+25452i) | yes, same d | 32 |
| 56,007-56,027 (centred on 56017) | 478,216 | 478,216 | 478,216 / 1 / 0 / 0 | 1 (56017+17892i) | yes, same d | 44 |
| **total** | **4,735,327** | | 0 mixed | | | |

I ran the superset m8 = 0 on two slices (`superset_slice.log`): r = 60,001 (28,952 fibres) and r = 13,001-13,002 (10,420 fibres). Both gave degenerate classes only, with 0 mixed.

The spread windows are narrower than the brief's "about five minutes each": 20 to 90 s each. The 60-minute time box set this.

No counterexample was found.

## Controls (task 4)

| control | result |
|---|---|
| Brute force `brute.c` against `rev_b9`, r <= 60, full lists of surviving classes. Brute force loops over every sigma != 0 mod l with S = sigma^2 and applies the digit rules class by class, using Euler's criterion. | identical lists in all 8 configurations: l < 200 (737 classes, m8 = 1 and 0; mixed 0), l < 100 (751 / 757; mixed 2 / 8), l < 60 (800 / 976; mixed 16 / 192), l < 30 (1,558 / 6,756; mixed 354 / 5,512). 0 differing lines. |
| Mixed classes surviving at r <= 60, l < 200 | none, by both programs. l < 100 is the smallest bound in this test where mixed classes appear in both: 2 (m8 = 1) and 8 (m8 = 0), the same lists. |
| Reproducing MIX2's own numbers (`survL_check.log`), r <= 300 | 18,281 fibres, as in MIX2. Non-degenerate survivors: 2,423 at l <= 61, 401 at l <= 101, 9 at l < 200, 0 at l < 400. All four equal MIX2's table. |
| Mutations (`mut.log`), r <= 60, l < 60, m8 = 1; baseline 800 classes (16 mixed) | digit-0 rule dropped: 830 (22 mixed). One-sided zero made a wildcard: 955 (92 mixed). Both change the counts. At r <= 300, l < 400 the survivor count stays at the degenerate floor, but the number of pairs checked changes (37,212 -> 37,696 / 39,762). |
| Positive control: known non-mixed survivors | all 19 SWAPPED classes reproduced with the same d. The degenerate class is exact-checked and survives on every one of the 4,735,327 window fibres ("fibres_without_degenerate = 0"). |
| Cache against direct Sigma_l | 234,400 comparisons, 0 mismatches |

## What remains one-program

- 99.87% of the census fibres were run only by fc3, once. This review re-ran 0.13% of them, on 11 windows plus the 19 survivor fibres.
- The rules themselves are shared by both programs, so independent code does not test them:
  - the candidate set: primes of ab for d1 and d2, and primes = +-1 (mod 8) of s1 s2 for d3 and d4, which rests on Theorem S and MIX's laws;
  - the digit rules;
  - the reduction to the fibres 0 < s < r. On W, every other fibre is one of these up to T -> -T or conjugation; I did not re-check that reduction.
- The superset candidate set was run on only 39,372 fibres.
- My program reuses REV_MIX2's core (its Sigma_l and digit rule), so REV_MIX2 and REV_B9 are not independent of each other. `brute.c` is independent of both, but it was only run for r <= 60.

## Not done

- Spread windows of about 5 CPU minutes each. Mine took 20 to 90 s, because of the time box.
- Survivor windows were run around 5 of the 19 survivors. The other 14 were checked as single fibres only.
- The superset m8 = 0 beyond the two slices above.
- Any check of the r-range 118,001 to 125,000, which the census does not claim.
- Re-deriving Theorem S, the +-1 (mod 8) restriction, or the normalisation of fibres.

Files, all in `<workspace>/rev_b9/`:
- code: `rev_b9.c`, `core9.h`, `brute.c`, `chunkcount.py`, `runwin.sh`;
- logs: `win_*.log`, `step2_fib.log`, `brute_R60_L*_m*.log`, `rev_R60_L*_m*.log`, `mut.log`, `survL_check.log`, `chunkcount.log`, `superset_slice.log`;
- input: `surv19.txt`.

The binaries were built and run in <workspace>/b9, because the outputs folder is not executable.

