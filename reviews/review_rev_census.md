Written with Claude (an AI model) for this project (integrator's note by PACKW, integration INT095, 24 December 2026 UTC; the report below is unedited except machine paths replaced by `<workspace>/`).

# Review rev_census: integrator's note

**Source.** `rev_census/rev_census.md` (sha256 `c87330c9e326cfe35574992b137d9d84749b3a3b0b10b101f248fe15594bd1f1`, 9683 bytes). A separate AI review, not peer review; nothing in it was read by a person.

**What it judged.** The single-prime census `Ge1_l` of census 1 (step 1): three windows of 20,000 values of `r`, the tables at the 80 primes, the count on `3*10^6 < r <= 10^7`, and the 58 fibres of the older route.

**Applied, and where.** Its sieve is the second step-1 program of census 1 (`experiments/exceptional_locus/surface_w/class_census/CLASS_CENSUS.md` §1) and of `check_window.py` (both programs on the window `3*10^6 < r <= 3.02*10^6`). Its remark that only the primes `l = 5 mod 8` filter: §1. Its "agreement of counts, not of sets" on the whole band is superseded: its full-range list (`rev_full_range_survivors_l_le_1000.txt`) and the research session's list are byte-identical (`cmp`, by PACKW).

**Not applied, and why.** Its finding C3 (926 of the 975 fibres that pass `l <= 20000` are removed by three further conditions that it did not check): not needed here. Census 1 applies the joint test to every one of the 8,934 fibres and does not use those conditions.

**Programs.** `reviews/checks/rev_census/`: `rev_census.c` (modes `tables`, `dump`, `sieve`, `plain`, `check`; run by `check_window.py`), `second_enum.py` (its control (i)).

---

<!-- report: rev_census.md -->

Written with Claude (an AI model)

# REV_CENSUS: hostile review of the Ge1_l census

Reviewer run of 2026-12-24, 03:58 to 04:31 UTC. All code was written from the prose definitions in the task; no census code was looked for or read. Nothing was pushed, published or sent anywhere.

## BOTTOM LINE

- **C2, window 3,000,000 < r <= 3,020,000: IDENTICAL** (8 fibres; my list and the file are the same set, and byte-identical).
- **C2, window 5,000,000 < r <= 5,020,000: IDENTICAL** (17 fibres; same set, byte-identical).
- **C2, window 9,000,000 < r <= 9,020,000: IDENTICAL** (23 fibres; same set, byte-identical).
- Fibres I find that the files lack: **none**. Fibres in the files that fail my test: **none**.
- How each window was covered: a wheel sieve (5, 13, 37, 53, 29), a second wheel (5, 13, 37, 53, 61), the bare wheel on 5 and 13 only, and a plain double loop over every s of admissible parity with no wheel at all. All four give the same sets in all three windows. The plain loop tested 30.1, 50.1 and 90.1 thousand million pairs (r, s) in the three windows.
- **C1 (8150): count reproduced.** Not asked for, but the wheel sieve was fast enough to redo the whole range 3,000,000 < r <= 10,000,000: my count is exactly **8150** fibres passing all 80 primes. The author's list of 8150 was not among the files I was pointed to, so this is agreement of counts, not of sets (apart from the three windows and the 49 listed fibres, all of which are in my list).
- **C3: only partly checkable.** All 58 listed fibres pass my Ge1_l for all 1125 primes l = 1 mod 4 up to 20000 (two implementations). But of my 8150 whole-range fibres, **975** pass every l up to 20000, and only 49 of those are in the list. So 926 fibres are removed by the "three further necessary conditions" alone. Those conditions were not given to me and are **not checked here**.
- Table shares (my tables): l = 5: 2 of 6 (classes 0 and infinity only); l = 13: 2 of 14 (classes 0 and infinity only); l = 29: 14 of 30; l = 37: 10 of 38. For l = 1 mod 8: **all l + 1 classes are true**, for each of the 37 such primes up to 1000 (and each of the 556 up to 20000). Only the primes l = 5 mod 8 filter anything.
- Controls: (i) second enumeration agrees with all 80 tables; (ii) every mutation changes the window lists; (iii) (5630393, 5152160) passes all 1125 primes up to 20000. All passed.

## 1. Tables

Program `rev_census.c`, mode `tables`: for each prime l = 1 mod 4 and each of the l + 1 classes of (r : s), a plain loop over all l + 1 points sigma (including (1 : 0) and (0 : 1)), stopping at the first sigma that satisfies the four conditions.

| l | true classes | of | which |
|---|---|---|---|
| 5 | 2 | 6 | 0 and infinity |
| 13 | 2 | 14 | 0 and infinity |
| 17 | 18 | 18 | all |
| 29 | 14 | 30 | |
| 37 | 10 | 38 | |
| 41 | 42 | 42 | all |
| 53 | 18 | 54 | |
| 61 | 22 | 62 | |

- l = 1 mod 8, l <= 1000: 37 primes, share 1 in every case. Up to 20000: 556 primes, share 1 in every case.
- l = 5 mod 8, l <= 1000: 43 primes, share rising from 0.143 (l = 13) to 0.928 (l = 997). The classes 0 and infinity are true for all 80 primes.
- l = 5 mod 8 up to 20000: every one of the 569 primes still has false classes. For 4861 < l <= 20000 the number of false classes is exactly 4 when l = 2 mod 3 and 12 when l = 1 mod 3 (an observation from the tables, not explained here).
- Product of the 80 shares up to 1000: 4.371e-10. Product of the shares for 1000 < l <= 20000: 0.1237.

Full tables: `rev_tables_l_le_1000.txt` (columns: l, l mod 8, true, total, flag for classes 0/infinity, share), `rev_tables_dump_l_le_1000.txt` (bit strings), `rev_tables_l_le_20000.txt`.

## 2. The three windows

Sieve (`rev_census.c`, mode `sieve`): for each r, the allowed residues of s for the wheel primes are read from the tables and combined by the Chinese remainder theorem; every s < r in those residue classes with r - s odd is then tested against the remaining primes (most selective first), and gcd(r, s) = 1 is checked last. Mode `plain` is a double loop over every r and every s of the opposite parity, each tested against the 80 primes, with no wheel.

| window | census file | wheel 5,13,37,53,29 | wheel 5,13,37,53,61 | wheel 5,13 | plain loop | verdict |
|---|---|---|---|---|---|---|
| 3,000,000 < r <= 3,020,000 | 8 | 8, same set | 8, same set | 8, same set | 8, same set (30,100,000,000 pairs tested) | IDENTICAL |
| 5,000,000 < r <= 5,020,000 | 17 | 17, same set | 17, same set | 17, same set | 17, same set (50,100,000,000 pairs tested) | IDENTICAL |
| 9,000,000 < r <= 9,020,000 | 23 | 23, same set | 23, same set | 23, same set | 23, same set (90,100,000,000 pairs tested) | IDENTICAL |

- For the bare 5/13 wheel, the number of candidates the program tested equals the exact combinatorial count of admissible s computed separately in Python: 1,367,971,242 (window 1) and 4,095,596,792 (window 3). So that enumeration skips no s.
- Wheel against plain loop on reduced prime sets (l <= 110, many survivors): identical sets on 3,000,000 < r <= 3,000,140 (19,107 fibres, four wheel sizes) and on 9,999,930 < r <= 10,000,000 (37,584 fibres).
- Soundness: the 48 window fibres were rechecked by direct sigma search in C (no tables) and by the Python implementation; all pass all 80 primes.
- My lists: `rev_window_3000000_3020000.txt`, `rev_window_5000000_5020000.txt`, `rev_window_9000000_9020000.txt`.

## 3. Whole range, and the list of 58

- Extrapolation from the windows alone: 48 fibres in 3.406e11 pairs gives 6412 +- 926 for the whole range (Poisson, 1 sigma), about 1.9 sigma below 8150. Density predicted from my tables, (4/pi^2) x product of shares x 4.55e13 pairs: 8061.
- Exact recount (wheel sieve only, 35 chunks of 200,000 in r, 04:02 to 04:26 UTC): **8150** fibres. By r in millions: 3: 596, 4: 769, 5: 989, 6: 1219, 7: 1382, 8: 1552, 9: 1643. Restricted to the three windows it reproduces the window lists. List: `rev_full_range_survivors_l_le_1000.txt`.
- The 49 listed fibres with r > 3,000,000 are all in my whole-range list.
- All 58 listed fibres pass Ge1_l for all 1125 primes l = 1 mod 4 up to 20000 (C direct search, and the Python implementation); all 58 satisfy r > s > 0, gcd = 1, r - s odd; 9 have r <= 3,000,000 and 49 have r > 3,000,000.
- Of my 8150 fibres, 975 pass every l up to 20000 (prediction from the shares: 1008). List: `rev_full_range_pass_l_le_20000.txt`. In the three windows 6 of the 48 pass up to 20000, all in the third window: (9003730, 622193), (9006829, 5870050), (9008285, 2208256), (9009650, 6945271), (9014145, 150748), (9015890, 1306171). None of the 6 is in the list of 58.
- Consequence for C3: the step from 975 to 49 rests entirely on the three further conditions. I could not test that step.

## 4. Controls

- (i) Second enumeration, `second_enum.py`, written separately. Part A (pure Python, l = 5, 13, 17, 29, 37): loops over all nonzero (r, s) and all nonzero (u, v) in F_l^2, squares by Euler's criterion, the other root of -1; the result is constant on each projective class and equals the C table. Part B (numpy, other representatives): equals the C table for all 80 primes. Disagreements: 0.
- (ii) Mutations (one condition dropped, tables rebuilt, windows rerun):
  - Z2 dropped: the tables lose most of their force (l = 5: 4 of 6 true, l = 13: 12 of 14). On 3,007,247 < r <= 3,007,250 the list goes from 1 fibre to 671,769. Same count with Z1 dropped instead. The full-window run of this mutation was stopped after 89 million fibres in window 1.
  - N(Z3) dropped: 1,236,069 / 2,057,624 / 3,698,449 fibres in the three windows instead of 8 / 17 / 23; same with N(Z4) dropped. The unmutated fibres are contained in each mutated list.
- (iii) (5630393, 5152160): passes all 1125 primes up to 20000 in C and in Python. Negative control: four nearby or arbitrary fibres all fail (first failing prime 5, 13 or 29).

## 5. Limits of this review

- The wheel sieve and the plain loop share one table builder (C). The tables are confirmed by the separate Python enumeration for all 80 primes up to 1000; for 1000 < l <= 20000 the Python check covers only the classes of the 58 listed fibres and the control fibre.
- The whole-range recount used the wheel sieve only. The plain loop covered the three windows only.
- Agreement of two programs on the same definitions says nothing about whether Ge1_l is the right necessary condition for the underlying problem. That was not in scope.

## Not done

- The three further necessary conditions of C3 (not specified to me): not checked. This is the largest open item: they account for 926 of the 975 removals after l <= 20000.
- No comparison of my 8150 fibres with the author's 8150 as sets (the author's full list was not among the files I was pointed to).
- The 9 listed fibres with r <= 3,000,000: checked for passing, but the range r <= 3,000,000 was not re-enumerated.
- Plain double loop outside the three windows: not run (the whole-range count of 8150 comes from the wheel sieve alone).

## Files (all in <workspace>/rev_census/)

- `rev_census.md` (this report)
- `rev_census.c` (tables, wheel sieve, plain loop, direct check; build: `gcc -O2 -march=native -o rc rev_census.c -lm`)
- `second_enum.py`, `second_check.py` (second implementation)
- `run_full.sh`, `run_plain.sh`, `run_alt.sh`, `aggregate.sh` (drivers; they point at the scratch folder used in this run)
- `rev_window_*.txt`, `rev_full_range_survivors_l_le_1000.txt`, `rev_full_range_pass_l_le_20000.txt`, `rev_full_range_chunk_logs.txt`
- `rev_tables_l_le_1000.txt`, `rev_tables_dump_l_le_1000.txt`, `rev_tables_l_le_20000.txt`
- `rev_check58_l_le_20000.txt`, `rev_check_window48_l_le_20000.txt`, `rev_plain_logs.txt`

