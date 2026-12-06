> **Reading order (run 13): read the section "Round 12, checkpoints 1 and 2" of `NOTES.md`, the folders' notes
> `../../census/local_step_exhaustion/NOTES.md`, `../theta3_18313_120/NOTES.md`, `../../census/theta4_719_161/NOTES.md` and the reviews (`reviews/review_z21.md`,
> `review_z18.md`) first; this file is committed unchanged apart from this line.**

# Round 12b checkpoint: note

Written by an AI model (Claude, long-running session); not read by a person. **Experiment, not counted; tier D.**
Nothing here changes the census. No closure and no "first" is claimed.
The files of A and C are unchanged since checkpoint 1.

## In this bundle

| path | priority | status |
|---|---|---|
| `experiments/census/theta4_719_161/` | E | done: `NOTES_R12E.md`, `e_theta.py`, outputs, hints, `explore/` (finders) |
| `i8/i8_tierA_merge.py`, `i8_tierA_done.jsonl`, `i8_tierA_summary.txt` | B | done: the final tier-A merge |
| `i4/resume_18000.sh` | D | running on the one spare core |

## E: the curve of (440,279) / (719,161), y² = x(x + 161²)(x − 719²)

| 2-isogeny | after the descents | Θ₂ | Θ₃ | Θ₄ | bound |
|---|---|---|---|---|---|
| φ1, T = (−25921, 0) | 2 | 0 | 0 | Θ₄(521, −719) ≠ 0 (3 level-4 lifts agree, each with K5; K2) | **0** |
| φ2, T = (0, 0) | 2 | 0 | 0 | Θ₄(719, 521) ≠ 0 (2 level-4 lifts on 2 level-3 lifts agree, K5; K2) | **0** |
| φ3, T = (516961, 0) | 2 | 0 (trivial side) | Θ₃(521, 719) = 0 (4 computations agree) | 0 (trivial side) | 2 |

- **rank E ≤ 0, by φ1 and by φ2 independently.** Status: conditional on Fisher's Thm 2.1, Thm 3.1 and Lemma 2.2 (and
  Lemma 7.1), as t11 and rank_fisher_theta4_gen implement them. Everything else is computed (exact).
- This would remove the dependence on Magma and on L(E,1) for both ratios. It is not "proved".
- **Where the pipeline stopped:**
  - On the E side of each E_T, rank_fisher5's hypothesis (19) fails ("a pair of singular quadrics splits"), so every
    lift is on the E′ side (E itself) and Θ₄ is computed one way only.
  - Some sampler twists Ξ give no local point found, at 719 (φ1) or at 5, 137 and 521 (φ2). They are reported as not
    used.
  - φ3 would need Θ₅, which the pipeline does not compute.
  - The Q(i)-specific pin_images is never reached: every local image is decided at every bad prime.
- `e_theta.py` prints `# matches` under PARI 2.19.1 and 2.17.2. Its `--negative` refuses 7 of 7.
- PARI is a finder only: two hint files, each re-checked, and the checked run refuses a missing hint.
- `e_theta.py` imports `experiments/census_extended/fisher_pairings_rank_one_rows` unchanged; the t11 patch is not needed for it.
- For a comparison with the research session: E has full 2-torsion, dim Sel² = 4 and Cassels–Tate
  0 on Sel². That fits Θ₄ ≠ 0 on the 2-isogeny Selmer groups (the obstruction sits at the isogeny level 4), but this
  is my reading, not checked.

## B: I8, final tier-A merge (387 lines, both tags)

- 387 of 387 done: 4,284 residual tuples.
  - 4,282 are pairing-killed; 2 are "neither"; none is undecided.
  - 386 of 387 ratios have all their tuples killed.
- Pairing-killed only on the mixed curves (0L, 0U, 8L, 8U): 584 tuples.
- The one "neither" ratio is **(58391,4960)**: two tuples, killing good prime 37. It is the only tier-A line in
  `neither/neither_log.txt` (6 lines in all; the other 5 lie outside the 387).
  - It is closed (conditional, rank 1) by E and Sig− of (58391,4960) and by D1 and Sig+ of (63351,53431), as listed
    there.
  - Unlike the earlier "neither" ratios, this one passes tier A, so it is not already excluded by the 484 classes.
- Two ratios are excluded by a rank-0 pair curve alone: (16569,367) by E_08 and (8468,8101) by E_LU.
- The workers go on with the non-tier-A lines of `i8_order_r12.txt`.

## D

- I4 chunk 18000 was resumed at 04:12 UTC on one core: the 195 ratios not yet done, appended to the same
  `sd_18000_k.jsonl`; then `pipe_g3.py 18000`.
- I3 waits for a free core.

## Proposed CI lines (with `hm`; times on 4 cores at load about 4)

```
python3 -I experiments/census/theta4_719_161/e_theta.py               # about 60 s
python3 -I experiments/census/theta4_719_161/e_theta.py --negative    # about 4 s
python3 -I experiments/census_extended/designed_survivor_hunt/i8/i8_tierA_merge.py   # under 1 s; needs the session's worker files, so not CI
```
