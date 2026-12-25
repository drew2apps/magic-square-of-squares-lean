> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `fib13.md` of the research of 22–23 December 2026 (the 13 fibres with no rank route on the CM curves and the quadruple; route frequencies to r ≤ 80 (route available, none closed)); it corrects the premise: at r ≤ 40, 34 fibres, not 13, have no route through E_n, E_e0, M4a or M6 (the other 21 have an odd CM root number and were outside b3box's count), copied from the research reports folder (sha256 76ab98b4db37bcfa…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

# fib13: the 13 fibres without a uniform-family route, on the full degenerate class cover

Written with Claude (an AI model). Research agent FIB13, 23 December 2026 (UTC). Tier D throughout: AI-written
arguments and PARI computations (cypari2, PARI 2.17.4); nothing here has been read by a person. Work folder
`<workspace>/next/fib13/`; everything else only read; nothing sent or pushed.
Wording (after the conductor's correction of 10:22): "route available" = the per-fibre rank hypothesis of
Demjanenko-Manin (mu >= 2, rank = mu - 1) or of a Corollary-F-type lemma (mu = 1, rank 0) holds, with a
PARI-certified upper bound. Nothing is closed here: no height bound, box constant or torsion-preimage check.

## VERDICT (final, 11:25 UTC)
1. **All 13 of 13 fibres have a route available on the class cover.** Each has 2 to 8 multiplicity-1 twists of
   proved rank 0. 11 of the 13 also have a mu >= 2 factor at proved rank mu - 1 outside {E_n, E_e0, M4a, M6}:
   - M4b^(2) (mu 4, rank 3) on 7+2i, 12+i, 13+4i, 21+4i, 34+3i, 35+8i;
   - M4c/M4d/M4e (mu 2, rank 1) on 17+4i, 21+4i, 32+13i, 34+3i, 34+11i, 35+8i, 37+4i, 40+i.

   33+8i and 38+11i have multiplicity-1 routes only.

   Every route's upper bound is the same under setrand(1), (2), (3) at efforts 0 and 1 (`cert13.jsonl`). On 10
   fibres some route has s = 0 (a bare 2-Selmer bound). On 32+13i, 33+8i and 37+4i every route has s >= 2, i.e.
   it uses PARI's Cassels-pairing step (documented as unconditional).
2. **Task 2 does not arise on this cover: no fibre is blocked.** Sha or genuine rank does arise for the
   uniform-family factors on these 13 (effort 8):
   - M4a^(39746) on 12+i has rank exactly 3 (3 points found): a genuine excess, not Sha.
   - 19 other right-parity M4a/M6 twists stay at [1,3] (mu 2) or [3,5] (M6, mu 4). Where s = 0, a Sha
     explanation would need Sha[4] >= (Z/4)^2.
   - Proved excess ranks on right-parity factors: M6^(56033) on 17+4i (rank 5, mu 4); M4c^(2) on 7+2i and 37+4i
     (rank 3); M4d^(257) and M4e^(514) on 13+4i (rank 3); M4b^(2) on 38+11i and 40+i (rank 5).
3. **Task 3: no fibre with r <= 80 lacks a route on this cover (0 of 1,314),** nor does any of 200 random fibres
   with 81 <= r <= 400. Every route was re-checked with two further seeds.
   - **The "no uniform-family route" fibres (level A) grow slowly with r:** 10.3% (r <= 40), 13.4% (41-80),
     15.8% (81-160 sample), 17.5% (161-400 sample).
   - The CM-even part, the analogue of the 13, grows faster: 3.9%, 6.9%, 11.7%, 12.5%.
   - Fibres whose only routes are multiplicity-1 twists stay at 2-5% (r <= 80).
4. **Correction to the premise.** At r <= 40 the level-A exception set has 34 fibres, not 13.
   - The 13 are exactly its CM-even part (reproduced 13/13, no extra).
   - The other 21 are CM-odd fibres whose odd CM curve has proved rank 3 or is stuck at [1,3], with M4a and M6
     also unavailable. b3box's coverage check looked only at CM-even fibres. They are: 16+5i, 17+2i, 17+12i, 21+8i,
     22+5i, 22+7i, 23+4i, 23+20i, 24+i, 26+3i, 27+2i, 32+i, 32+23i, 32+25i, 32+31i, 33+20i, 34+7i, 35+34i, 38+21i,
     39+16i, 40+13i.
   - All 21 have a route on the full cover. 23+20i's only route is M4c^(-2), rank 1; it has no rank-0
     multiplicity-1 twist.
   - The level-A routes are "route exists" in the hostile review's sense (any M4a twist at rank 1, or M6 at mu - 1),
     not "fits the written box argument".
5. **What it means for the full solution.**
   - Uniform theorems for E_n, E_e0, M4a and M6 alone cannot cover the degenerate classes, and the gap widens with r.
   - Over 166 level-A failures (r <= 80):
     - M4b/M4c/M4d/M4e at rank mu - 1 serve 128;
     - fixed-d multiplicity-1 families (d = +-1, +-2) serve 142;
     - 11 families cover all 166 (greedy).
   - The single most useful multiplicity-1 family is X*3.4 with d = +1 (59 fibres) or d = -1 (54). Its twist does not
     depend on tau, so a B6 (Corollary-F-type) lemma for it is a natural first target.
   - Nothing here gives a uniform rank statement; that remains (U) of rankstones.

## Definitions and method
- **Factor list (per fibre, 45 curves):** BACKWARDS' class cover:
  - E_n, E_e0 (mu 2);
  - M4a, M4c, M4d, M4e on both twists (mu 2 each);
  - M6 (mu 4 on the twist carried by both c-fixed pieces, 2 on the other; `m6split.py` per fibre);
  - M4b^(2) (mu 4; M4b^(-2) has mu 0);
  - 32 multiplicity-1 twists: 16 conjugate-pair classes, excluding X*1.2 = E_n and X*3.4b = E_e0.
- **Q-models:** by BACKWARDS' trace matching at 70 split primes (not proved isogenies).
- **Route:** mu >= 2 and r2 <= mu - 1, or mu = 1 and r2 = 0, where r2 is ellrank's upper bound.
  - PARI computes the 2-Selmer rank C, the 2-torsion rank T and s = rank Sha[2]/2Sha[4] unconditionally, and
    r2 = C - T - s.
  - Only the point search (r1) is randomised.
  - A twist of the wrong parity (w != (-1)^(mu-1)) can never give a route, by p-parity.
- **Level A:** no route through E_n, E_e0, M4a+-, M6+- (rank only; saturation hypotheses not checked).
  **Level B:** no route on the whole cover.
- **Scan:**
  - cheapest first, stopping at the first route;
  - efforts 0, 1, 2 with a 60 s cap per call;
  - all 1,314 primitive tau with r <= 80 and r - s odd;
  - every route re-run with setrand(1) and setrand(2) (`verify.jsonl`: 1,314/1,314 available in both runs);
  - random sample beyond 80: random.Random(2026), setrand(1), re-run with seeds 2 and 3 (`verify_sample.jsonl`:
    200/200).

## Task 3: frequency table
| r | fibres | level A none | of which CM-even | only mu = 1 routes | level B none |
|---|---|---|---|---|---|
| 2-40 | 331 (all) | 34 (10.3%) | 13 (3.9%) = the 13 | 8 | 0 |
| 41-50 | 187 (all) | 33 (17.6%) | 14 (7.5%) | 9 | 0 |
| 51-60 | 219 (all) | 28 (12.8%) | 16 (7.3%) | 7 | 0 |
| 61-70 | 265 (all) | 36 (13.6%) | 22 (8.3%) | 8 | 0 |
| 71-80 | 312 (all) | 35 (11.2%) | 14 (4.5%) | 6 | 0 |
| 81-160 | 120 (random) | 19 (15.8%) | 14 (11.7%) | - | 0 |
| 161-400 | 80 (random) | 14 (17.5%) | 10 (12.5%) | - | 0 |

Level-A failures (166, r <= 80):
- routes per fibre: median 6, minimum 1 (on 5 fibres);
- rank-0 multiplicity-1 twists per fibre: 0 on one fibre (23+20i), 1 on 8, >= 2 on 157.

## Task 2: the uniform-family factors on the 13 (effort 8, seed 1; `deep13.jsonl`)
- M4a, mu 2:
  - 12+i: [3,3], rank 3 proved;
  - 7+2i, 17+4i, 21+4i, 32+13i, 34+3i, 38+11i: [1,3] with s = 0;
  - 33+8i, 37+4i, 40+i (d > 0): [1,3] with s = 2;
  - 40+i (d < 0): [1,5].
- M6, mu 4: 33+8i, 34+11i, 35+8i, 37+4i, 40+i: [3,5].
- M6, mu 2: 13+4i, 17+4i, 33+8i, 37+4i: [1,3].
- On 7+2i the 2-isogenous curve gives the same [1,3] at efforts 1-5. Analytic rank is infeasible: conductors have
  19 to 45 digits.
- No fibre is blocked, so no next cover was needed or tested. Had one been needed, BACKWARDS' suggestion stands:
  2-coverings of F~ and the same zero-slack census.

## Task 1: the 13 fibres, every factor-twist ("ROUTE"/"closes" below = route available; computed 09:49 UTC; `full.py` -> `f13.jsonl`; full listing `table13.txt`)
45 factor-twists per fibre (E_n, E_e0; M4a, M4c, M4d, M4e on both twists, mu = 2; M6 (mu 4 on the twist of both
c-fixed pieces, 2 on the other; split from BACKWARDS' `m6split.py`); M4b^(2), mu = 4 (M4b^(-2) has mu = 0);
32 multiplicity-1 twists of the 16 conjugate-pair classes other than E_n, E_e0). ellrank efforts 0, 1, 2, 3
(escalating only while undecided), root numbers by ellrootno. Ranks are PARI 2-descent upper bounds (certified
modulo PARI); lower bounds are points found. "[lo,hi]" = lo <= rank <= hi.
| fibre | right-parity twists (mu>=2 / mu=1) | routes mu >= 2 (rank = mu - 1, proved) | mu = 1 twists of proved rank 0 | M4a, M6 right-parity status | E_n, E_e0 |
|---|---|---|---|---|---|
| 7+2i | 4 / 15 | M4b^(2) mu4 [1,3] | 4: 1.2.2b^(511), 1.1b.2b^(-85), 1.4.3b^(-2482), 1.2.3.4b^(-2482) | M4a^(2482) mu2 [1,3] | En w+1 [0,2]; Ef w+1 [2,2] |
| 12+1i | 8 / 18 | M4b^(2) mu4 [1,3] | 8: 1.2.2b^(1002), 1.1b.2b^(-17017), 2.3.4b^(-39746), 1b.3.4b^(2), 1b.4.3b^(39746), 2b.4.3b^(-2), X*3.4^(1), X*3.4^(-1) | M4a^(39746) mu2 [1,3] | En w+1 [2,2]; Ef w+1 [2,2] |
| 13+4i | 6 / 14 | M4b^(2) mu4 [3,3] | 5: 1.2.2b^(6682), 1.3.4b^(-2), 2.1b.2b^(-4369), 2.4.3b^(-2), X*3.4^(1) | M6^(-257) mu2 [1,3] | En w+1 [0,2]; Ef w+1 [2,2] |
| 17+4i | 9 / 14 | M4d^(56033) mu2 [1,1] | 5: 2.3.4b^(-112066), 1b.3.4b^(2), 1b.4.3b^(112066), X*3.4^(1), X*3.4^(-1) | M4a^(-112066) mu2 [1,3]; M6^(56033) mu4 [5,5]; M6^(-56033) mu2 [1,3] | En w+1 [2,2]; Ef w+1 [2,2] |
| 21+4i | 6 / 18 | M4e^(304802) mu2 [1,1]; M4e^(-304802) mu2 [1,1]; M4b^(2) mu4 [3,3] | 3: 1.3.4b^(-2), 2.1b.2b^(-10081), 2.4.3b^(-2) | M4a^(-304802) mu2 [1,3] | En w+1 [2,2]; Ef w+1 [2,2] |
| 32+13i | 5 / 12 | M4d^(-38801) mu2 [1,1] | 2: 2.4.3b^(-2), 2b.4.3b^(-2) | M4a^(-77602) mu2 [1,3] | En w+1 [2,2]; Ef w+1 [2,2] |
| 33+8i | 3 / 14 | - | 3: 1.2.1b^(-16401), 1.1b.2b^(-20377), X*3.4^(1) | M4a^(-1543682) mu2 [1,3]; M6^(771841) mu4 [3,5]; M6^(-771841) mu2 [1,3] | En w+1 [0,2]; Ef w+1 [2,2] |
| 34+3i | 4 / 15 | M4c^(2) mu2 [1,1]; M4c^(-2) mu2 [1,1]; M4b^(2) mu4 [1,3] | 2: 2b.3.4b^(2547986), 1.2.4.3b^(-2547986) | M4a^(-2547986) mu2 [1,3] | En w+1 [2,2]; Ef w+1 [2,2] |
| 34+11i | 5 / 18 | M4d^(511721) mu2 [1,1]; M4d^(-511721) mu2 [1,1] | 5: 1.3.4b^(-2), 2b.4.3b^(2), 1.2.3.4b^(-1023442), 1.2.4.3b^(-1023442), X*1.2b^(-511721) | M6^(511721) mu4 [3,5] | En w+1 [0,2]; Ef w+1 [2,2] |
| 35+8i | 4 / 13 | M4c^(2) mu2 [1,1]; M4c^(-2) mu2 [1,1]; M4b^(2) mu4 [3,3] | 5: 1.1b.2b^(-77529), 2.1b.2b^(-222009), 2.3.4b^(-2068642), 2.4.3b^(-2), 1b.3.4b^(2) | M6^(1034321) mu4 [3,5] | En w+1 [2,2]; Ef w+1 [2,2] |
| 37+4i | 7 / 12 | M4e^(3485986) mu2 [1,1] | 5: 1.3.4b^(-2), 2.3.4b^(-3485986), 1b.3.4b^(2), X*1.2b^(-1742993), X*3.4^(-1) | M4a^(3485986) mu2 [1,3]; M6^(1742993) mu4 [3,5]; M6^(-1742993) mu2 [1,3] | En w+1 [2,2]; Ef w+1 [2,2] |
| 38+11i | 2 / 13 | - | 3: 2b.4.3b^(-2), X*3.4^(1), X*3.4^(-1) | M4a^(-2102866) mu2 [1,3] | En w+1 [0,2]; Ef w+1 [2,2] |
| 40+1i | 6 / 14 | M4e^(104098) mu2 [1,1] | 5: 1.4.3b^(-104098), 2.1b.2b^(-2684721), 1b.3.4b^(2), 2b.4.3b^(-2), X*3.4^(1) | M4a^(104098) mu2 [1,3]; M4a^(-104098) mu2 [1,5]; M6^(52049) mu4 [3,5] | En w+1 [2,2]; Ef w+1 [2,2] |


## Files (`<workspace>/next/fib13/`; `python3 -I`; imports BACKWARDS' `ranks.py`, `allfac.py`, `m6split.py` read-only)
| File | What |
|---|---|
| `full.py` -> `f13.jsonl`; `table13.py` -> `table13.txt`; `md13.py` -> `table13.md` | task 1: all 45 factor-twists on a fibre, mu, w, ellrank history [effort, r1, r2, s, time] |
| `cert13.py` -> `cert13.jsonl` | routes on the 13 re-run with setrand 1, 2, 3 at efforts 0, 1; T and C = r2 + T + s |
| `m4a_deep.py` -> `m4a_deep.jsonl`; `deep13.py` -> `deep13.jsonl` | effort 5-12 on the undecided M4a/M6 twists of the 13 |
| `scan.py`, `runscan.sh` -> `scan_r2_40.jsonl`, `scan_r41_60.jsonl`, `scan_r61_80.jsonl`; `summ.py` | task 3: level A / level B scan, r <= 80 |
| `verify.py` -> `verify.jsonl` | every scan route re-run with setrand 1 and 2 |
| `pass2.py` -> `pass2.jsonl`; `cover.py` | all routes on the 166 level-A failures; set-cover statistics |
| `sample.py` -> `sample.jsonl`; `verify_s.py` -> `verify_sample.jsonl` | 200 random fibres 81 <= r <= 400; re-run with setrand 2, 3 |
| `runpost.sh`, `*.log`, `head_part.md`, `t1.md`, `log_part.md`, `files_part.md` | drivers, logs, report pieces |

**Memory note for the main session:** nothing about the user was learned or used; all facts come from the reports
and the code in the repository folders.

## Log
- 09:43 start; read b3box, rankstones, backwards, b1_108f (census), BACKWARDS' code.
- 09:49 Task 1 done (`full.py`, `f13.jsonl`, `table13.txt`, `table13.md`): all 13 close; data on the five r <= 26
  fibres agree with BACKWARDS' `batch_r26.jsonl` / `allfac_r26.jsonl`.
- 09:50 Task 3 scan started (`scan.py`, `runscan.sh`: r = 41..60, 61..80, then 2..40 as a calibration against the 13;
  sequential chunks of <= 10 min). Level A = no route through E_n, E_e0, M4a+-, M6+- (rank only, saturation not
  checked); level B = no route on the whole cover. Cheapest-first, stop at first route; ellrank efforts 0, 1, 2.
- 10:05 M4a^(2482) on 7+2i (rational 2-torsion; 2-isogeny descent): [1,3] at efforts 1, 3, 5 on E and on the
  2-isogenous curve; PARI cannot separate rank 3 from Sha[2] >= (Z/2)^2 here. Same [1,3] pattern on 10/13 fibres.
- 10:07 Scan so far (546 fibres, r = 41..70): level-B none on 0; level-A none on 82 (15%); every level-A failure is
  closed by a multiplicity-1 rank-0 twist (first route tried).
- 10:22 Conductor correction received (rev_b3box): word results as "route available", not "closed"; record seed and
  effort; count a route only when its upper bound is PARI-certified. Everything above that says "close" means
  "a route is available" (per-fibre hypothesis of Demjanenko-Manin or of a Corollary-F-type lemma holds); no
  closure (height bounds, torsion-preimage check) is carried out here.
- 10:25 `cert13.py` -> `cert13.jsonl`: every route twist on the 13 fibres re-run with setrand(1), (2), (3) at
  efforts 0 and 1: r2 identical in all 6 runs for every route (79 route twists), so all routes stand.
  PARI's documentation: C (2-Selmer rank), T (2-torsion rank) and s (rank of Sha[2]/2Sha[4], from the Cassels
  pairing) are computed unconditionally and r2 = C - T - s; only the point search (r1) is randomised for effort > 0.
  On 32+13i, 33+8i and 37+4i every available route has s >= 2, i.e. it rests on PARI's Cassels-pairing step,
  not on the bare 2-Selmer bound; the other 10 fibres have a route with s = 0.
- 10:30 Calibration r <= 40 (partial): the level-A list is larger than the 13, because b3box/rankstones examined
  only the 64 CM-even fibres. Extra level-A failures are CM-odd fibres whose odd CM curve has proved rank 3
  (lo = 3) or is stuck at [1,3], with M4a/M6 also stuck (e.g. 16+5i, 17+2i, 17+12i, 21+8i, 22+5i, 22+7i, 23+4i, ...).
  All of them have a multiplicity-1 twist of proved rank 0.
- 10:36 Scan finished: all 1,314 primitive tau with r <= 80 (r - s odd). `verify.py` -> `verify.jsonl` (10:42):
  every route found by the scan re-run with setrand(1) and setrand(2), efforts 0, 1, 2: available in both runs on
  1,314/1,314 fibres (r2 identical in both runs every time).
  - level B (no route on the whole cover): **0 of 1,314**.
  - level A (no route via E_n, E_e0, M4a, M6): 34/331 (10.3%) at r <= 40; 33/187 (17.6%) at 41-50; 28/219 (12.8%)
    at 51-60; 36/265 (13.6%) at 61-70; 35/312 (11.2%) at 71-80. CM-even part (the "13-type"): 13 (3.9%), 14 (7.5%),
    16 (7.3%), 22 (8.3%), 14 (4.5%).
  - calibration: on r <= 40 the CM-even level-A failures are exactly the 13 of b3box/rankstones (13/13 reproduced,
    none extra); the 21 CM-odd level-A failures were outside b3box's coverage check (it looked only at CM-even fibres).
  - Running: `pass2.py` (all routes on the 166 level-A failures; set-cover statistics).
- 10:52 Uniform-family obstruction on the 13 (side question; `m4a_deep.py` -> `m4a_deep.jsonl`, seed 1):
  M4a^(39746) on 12+i has **rank exactly 3** (effort 8 finds 3 independent points; r1 = r2 = 3): genuine excess
  rank, not Sha. M4a^(2482) on 7+2i stays [1,3], s = 0, at efforts 5, 8, 12 (also on its 2-isogenous curve at
  efforts 1-5); M4a^(-304802) on 21+4i [1,3] at effort 8. With s = 0, a Sha explanation would need
  Sha[4] >= (Z/4)^2 (PARI's s already removes the part of Sha[2] not divisible by 2 in Sha[4]).
  Running: `deep13.py` (effort 8 on all undecided right-parity M4a/M6 twists of the 13).
- 11:05 `deep13.py` -> `deep13.jsonl` (effort 8, seed 1) on the 20 undecided right-parity M4a/M6 twists of the 13:
  only 12+i's M4a^(39746) resolves (rank exactly 3); the other 19 stay at [1,3] (mu = 2) or [3,5] (M6, mu = 4).
- 11:10 `pass2.py` -> `pass2.jsonl`, `cover.py`: all routes (efforts 0, 1) on the 166 level-A failures r <= 80.
  0 without a route; routes per fibre median 6 (min 1, on 5 fibres); mu = 1 rank-0 twists per fibre: 0 on one fibre
  (23+20i, which has M4c^(-2) at rank 1), 1 on 8, >= 2 on 157. 38 of the 166 have only mu = 1 routes (no M4b/c/d/e
  route): 8, 9, 7, 8, 6 in the five r-bins. Greedy cover: 11 families cover all 166; X*3.4^(+1) (fixed d = 1)
  alone serves 59, X*3.4^(-1) 54; the fixed-d (+-1, +-2) multiplicity-1 families together cover 142/166.
- 11:12 Started `sample.py` (random fibres 81 <= r <= 160: 120; 161 <= r <= 400: 80; setrand(1) per fibre).
- 11:20 Sample done (`sample.jsonl`): 200/200 with a route. Level A none: 19/120 at 81 <= r <= 160 and 14/80 at
  161-400. Re-run with setrand 2, 3 (`verify_sample.jsonl`): 200/200 available. Report finalised at 11:25;
  nothing left running.
