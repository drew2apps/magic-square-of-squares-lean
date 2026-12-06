> **Conductor's note (run 13, 28 November 2026; integrator I13; written by an AI model, not read by a person). Read
> the review first: `reviews/review_z20.md` (part 2; its checks in `../../../reviews/checks/z20/`). This folder is committed
> unchanged apart from this note and one line of `rank0.py`.**
>
> **Verdict (z20): holds.** Every correction of reviews z14, z15, z16 is applied in the corrected copies, with the
> reviewers' numbers quoted correctly. `rank0.py` reruns (15 s, output identical) and refuses a failed or an invalid
> pairing evaluation (forged engines, `../../../reviews/checks/z20/z20_rank0_negative.py`); it does not refuse a silently wrong
> sign (inherent: one point per place; review z14 matched these ratios with `rank_second`, so the committed numbers
> stand).
>
> **Fix (conductor).** `rank0.py` now prints `# matches` only if no factorisation was partial
> (`CS.STATS['partial_factor'] == 0`; it is 0 on the committed run); nothing else printed, output unchanged.
>
> **Corrections not applied to the copies.** `EXPLORATION_4_corrected.md` §2 and `EXPLORATION_5_corrected.md` §3 ("no
> tuple of another shape survives") are contradicted by `../five_form_pairing/`: (15409,11440) keeps two four-form
> tuples of another shape through all six old pairings (confirmed by review z19; the good prime 17 removes them). The
> case `mn ≡ 2 (mod 4)` of law (b), "tested only" in exploration 5, has a written proof in `../family_theorem/` (Lemma 3; review
> z19). Smaller points: the Stevenhagen remark of exploration 3 §1 is only part of review z14's argument; at the twist
> of (2279,1) the bound 1 of §4 is an upper bound from the other entries.

Written by an AI model, not read by a person.

# explore_rev: corrected copies of explorations 3, 4, 5 (27 November 2026, UTC)

Work of the sub-agent `r4`. The originals in `../explore3/`, `../explore4/`, `../explore5/` are not edited. No census
count changes.

## Files

| File | What it is |
|---|---|
| `EXPLORATION_3_corrected.md` | `../explore3/EXPLORATION_3.md` with the corrections of review z14. |
| `EXPLORATION_4_corrected.md` | `../explore4/EXPLORATION_4_2026-11-27.md` with the corrections of review z15 (sections 1 to 4, 6), z14 (section 5) and the context of z16. |
| `EXPLORATION_5_corrected.md` | `../explore5/EXPLORATION_5_2026-11-27.md` with the corrections of review z14 (section 1) and z16 (sections 2, 3). |
| `CHANGES.md` | Every change, with the paragraph of the review it answers; what was not applied and why. |
| `rank0.py`, `rank0.txt` | Corrected `../explore3/rank0.py`: a pairing entry the engine does not decide makes the ratio "undecided"; it is never counted as −1. Parameters fixed in the file. |

## How to run (from the repository root)

    python3 -I experiments/local_laws_and_pairings/explore_rev/rank0.py > experiments/local_laws_and_pairings/explore_rev/rank0.txt     # 7 s

Needs `cypari2` and `mpmath` (through `../explore3/cassels.py`, `sel.py`, loaded by explicit path). Deterministic
(seed 5 for the draw, 7 for the engine); last line `# matches`. The first line of `rank0.txt`, "PARI stack size
set to ...", is cypari2's.

## What is proved

Nothing new. The corrected notes report: Theorem B of exploration 5 is proved given Cassels' formula (derivation
checked line by line by reviewer z14); law (b) of exploration 5 is proved by reviewer z16 for `4 | mn` and for
`m, n` both odd, given Lemmas 1 and 2 of the pairing note.

## What is tested (here)

- `rank0.py`: 150 non-degenerate ratios (`m ≤ 3000`, seed 5, all distinct) and 80 square-type ratios (`H = 3000`):
  **0 undecided, 0 errors**. Non-degenerate: bound 0 on `E_08` for 37, on `E_LU` for 34, on at least one for 62;
  parities 36 / 47 / 41 / 26, the numbers of `../explore3/rank0.txt` and of review z14's rerun. Square type: 24, 26,
  40; parities 19 / 23 / 18 / 20, the numbers of z14's rerun (`reviews/checks/z14/e3_rank0_rerun.txt`), not the
  note's 38. So the fault z14 found in the code (a failed evaluation counted as −1) changed no number.

Everything else in the corrected notes is the sessions' or the reviewers' count, quoted, not rerun.

## What failed

Nothing failed. The square-type count 38 of the original note remains unreproduced.

## What was not done

- The reviewers' scripts were not rerun; their numbers are taken from the reviews and from their committed
  outputs.
- `ghost/GHOST_NOTE.md`, `kcurve/KCURVE_NOTE.md` and the scripts of explorations 3 to 5 other than `rank0.py` were
  not corrected (several name folders outside the repository and do not run as committed).
- Section 3 of exploration 3 and section 4 of exploration 5 were reviewed by none of z14 to z16 and are unchanged
  apart from one annotation.
- The corrected copies have not been reviewed.
