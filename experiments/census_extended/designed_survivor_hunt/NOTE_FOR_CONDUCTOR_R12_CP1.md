> **Reading order (run 13): read the section "Round 12, checkpoints 1 and 2" of `NOTES.md`, the folders' notes
> `../../census/local_step_exhaustion/NOTES.md`, `../theta3_18313_120/NOTES.md`, `../../census/theta4_719_161/NOTES.md` and the reviews (`reviews/review_z21.md`,
> `review_z18.md`) first; this file is committed unchanged apart from this line.**

# Round 12 checkpoint: note

Written by an AI model (Claude, long-running session); not read by a person. **Experiment, not counted; tier D.**
Nothing here changes the census. No closure and no "first" is claimed.

## In this bundle

| folder | priority | status |
|---|---|---|
| `experiments/census/local_step_exhaustion/` | A | done: `REPORT_R12A.md` |
| `experiments/census_extended/theta3_18313_120/` | C | done, conditional on Fisher's Θ'₃: `NOTES_R12C.md`; `t11_r12.patch` against conductor-t11 |
| `experiments/census_extended/designed_survivor_hunt/i1/i1_negative.py` | z17 fix | `sys.path.insert(0, HERE)`; re-run prints `# matches` |
| I8 | B | interim; numbers below; the workers are still running |

**A.** The brute force was written from the prose alone, with primitive (u, v) mod p^N at every p ≤ 200 and every bad
prime.
- At all nine ratios and in both systems, exactly the two degenerate tuples survive.
- It agrees with tuple_descent.py (four classes, after a checked class map) and with indep_class.py (five classes,
  the same count after every prime): `local_bf_compare.txt` prints `# matches`.
- Nothing differs. No PARI is used.

**C.** On (18313,120) / (18433,18193):
- rank ≤ 1 by Θ'₃(2, 4300728497) = −1, from two lifts that agree, and Lemma 2.2;
- rank ≥ 1 from an exact height enclosure;
- an exact Demjanenko–Manin closure (`close_18313_exact.py`): ĥ ≥ 1/50 by CPS and a search, index bound 18,
  saturation at every prime ≤ 18, 108 candidates, none non-degenerate.
- Status: **conditional on Fisher's Lemma 2.2 / Θ'₃ as t11 implements them**. ellrank is no longer used, and the
  heights and saturation are exact.
- Reproduced under PARI 2.19.1 and 2.17.2 (`# matches` under both).
- Not done: the same exact closure for (20056,19825) through E of (39881,231). sigma_exact covers E± only, so it
  needs the x(P)·x(P′) = κ² relation.

**B (interim, 02:56 UTC).**
- The tier-A order is lines of `i2_needgood_list.txt` whose ratio and partner both pass tier A (`i8/i8_tierA.txt`):
  387 lines.
- 225 of the 387 are done (both tags, `i8_*` and `i8r12_*`). All 2,118 of their residual tuples fall to the pairing,
  and none is "neither".
- The 5 "neither" ratios so far are all outside the 387. They are listed in `i8/neither/neither_log.txt`, each
  closed (conditional) by a rank-1 curve.
- The final merge has to read both tags.

**D.** Not started: the three I8 workers and the watcher fill the 4 cores.

## The z17 corrections, for the next report

(The run-11 NOTES.md already has them; repeated here so that nothing goes back.)

- **G2's lines:**
  - G2's lines are 2,949–3,876 (928 lines);
  - 9 more G2 ratios are labelled `h2-hunt` among lines 2,808–2,948.
- **I1:**
  - 1,548 ratios (1,569 rounds);
  - the killing-set section is out of date (19 done, 10 over the memory cap);
  - `i1_negative.py` needed `sys.path.insert(0, HERE)`: fixed.
- **I3:** "recomputed", not "found independently".
- **I4:**
  - the exchange test is vacuous on the session's data;
  - on G3's outputs on main it gives 1,064 "no" and 1,501 trivial, with 0 failures.
- **I5:** (12703,2767) is "computed (exact), resting on H7's and F4's quoted statements and the partner step".
- **I8:**
  - (20056,19825) upgrades to an exact rank 1 on E of (39881,231): z17, through the two full-2-torsion curves;
  - (18313,120) was conditional on a rank being 1, now on Θ'₃ (C above).
- **CI:**
  - scripts that print `# matches` run through `hm`;
  - `i8_checkpoint.py 360 3` is not a CI line: it needs the session's worker files.

## Proposed CI lines (with `hm`; times on a 4-core machine at load about 5)

```
python3 -I experiments/census/local_step_exhaustion/local_bf.py --selftest              # 102 s
python3 -I experiments/census/local_step_exhaustion/local_bf.py four                    # 100 s
python3 -I experiments/census/local_step_exhaustion/local_bf.py five                    # 124 s
python3 -I experiments/census/local_step_exhaustion/local_bf_compare.py                 # 105 s (runs tuple_descent.py and indep_class.py)
python3 -I experiments/census_extended/theta3_18313_120/t11_theta.py "Sig+(18313,120)"     # 31-42 s
python3 -I experiments/census_extended/theta3_18313_120/close_18313_exact.py               # 9 s
python3 -I experiments/census_extended/theta3_18313_120/close_18313_exact.py --negative    # 35 s
python3 -I experiments/census_extended/designed_survivor_hunt/i1/i1_negative.py              # as before
```

These are not for CI: `local_bf.py --mutation` (114 s; its output is committed) and the explore/ finders (PARI).

## For conductor-t11

`explore/explore_models.py` has a wrong REPO path (one `'..'` short), so `sd_pari` does not import. The patch fixes
it.
