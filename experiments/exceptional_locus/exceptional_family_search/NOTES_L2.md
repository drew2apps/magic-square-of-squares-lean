# L2: the exceptional surface (m² + n² a square, U² + V² twice a square)

Written by an AI model; not read by a person. Experiment, not counted. Nothing here changes the census. Reviewed by a
separate AI agent (z31, run 14, `reviews/review_z31.md`): holds; text fixes applied.

## Bottom line

- **No nondegenerate square in the box m, n, U, V ≤ 10⁷.** *(computed, exact)* That is 2,255,542,052,716 pairs
  (m : n, U : V) of the family, both orientations (the system is symmetric under exchanging the two ratios, so the
  square box covers both). All 3,048,904 hits are the degenerate pairs ((m, n) = (1, 0) or (U, V) = (1, 1)), which
  are also the positive controls: each must pass the filter and be a hit, and the program stops otherwise.
- **No near miss.** No pair has 3 of the 4 corner forms F0, F8, L, U square, nor 2 of 4, at 10⁷. At 10⁶ (full
  counts) 5,665 pairs have exactly one square (F0 1,913, F8 944, L 1,881, U 927) and none has two or more. At 2·10⁵
  the count of one-square pairs was 2,375 (rerun by review z31; `l2_runs.txt`) and at 6000 it was 270.
- **The independent brute force agrees** (`exc_brute.py`: direct isqrt enumeration of both lists, no
  parametrisation): on the 6000 box, filtered, unfiltered (`--exact`), in 4 parts, as an annulus plus a smaller box,
  and with `--min2`, every count and every hit is the same (`exc_compare.txt`).
- **Height reached:** ratio height 10⁷ in the exceptional family. Measured by the centre root e = c·w, the box is
  complete only for e ≤ 35,357,344 (`exc_coverage.py`). Above that it is a sample of bounded ratio height: 99.99%
  of its pairs have e > 10⁹, and 3,722,786,035 (0.165%) have e > 10¹⁴ (up to 1.41·10¹⁴), roughly 10⁻⁴ of the
  family's pairs with e in that range (an estimate from the asymptotic count of primitive hypotenuses; on the 10⁴
  box the exact fraction is 2.4·10⁻⁴, review z31). It is not a search of any range of e above 3.5·10⁷.

## Comparison

- **seven.c** (centre root to 10⁹) and **Chaffin** (to 10¹⁴) cover every square up to their bound; this box is
  complete only up to e ≈ 3.5·10⁷. What it adds: every pair of the exceptional
  family to ratio height 10⁷ (ratio_pairs.c stops at 6000). The 3.7·10⁹ pairs with e > 10¹⁴ in the box are a thin
  sample of that range, so this does not extend Chaffin's search.
- **ratio_pairs.c** searched all pairs to ratio height 6000; its 1,074 exceptional hits there are the degenerate ones.
  This run takes the exceptional family alone to ratio height 10⁷.
- **Morgenstern's** parametric families: not compared pair by pair here (no list of them in the repository copy I
  have); the counts above are for the whole exceptional family in the box.

## Notes on the program

- The header of `exc_search.c` says the filter keeps a pair "only if F0 or F8 passes"; the code tests all four forms
  (4 bits per table entry) and keeps a pair while any one (or, with `--min2`, any two) can still be a square. The
  header line is stale; the source is left unchanged because the runs were made with it (sha256 a336bc6b…).
- Under `--min2` the label "the counts 0 and 1 below are together, as 0" is slightly off: the "1:" count it prints
  is the few pairs that passed the filter with two candidate forms and had only one exact square.
- Every form is below 2¹¹⁰ and is computed in exact unsigned 128-bit integers; a square is confirmed by an exact
  integer square root.
- "No pair with 2 of 4" at 10⁷ rests on each table bit being a necessary condition for its form (read in
  review z31; filtered = `--exact` on the 6000 and 3·10⁴ boxes for every one-square pattern). No nondegenerate
  pair with two squares exists to serve as a positive control; the degenerate pairs control the 4-square case.

## Files

- `exc_search.c`, `exc_brute.py`, `exc_compare.py` and `exc_compare.txt`, `exc_coverage.py`, `run_l2.sh`,
  `l2_runs.txt` (the SUMMARY lines of the 10⁶ and 10⁷ runs). The part files are in the hand-off tar.
- L2 is now stopped, as asked: no bigger box.

## Proposed CI lines

```
python3 -I experiments/exceptional_locus/exceptional_family_search/exc_compare.py     # about 10 s (compiles exc_search.c), prints '# exc_compare.txt matches'
python3 -I experiments/exceptional_locus/exceptional_family_search/exc_coverage.py 1000000 1000000   # about 2 s; output committed as exc_coverage_1e6.txt (run 14)
```
