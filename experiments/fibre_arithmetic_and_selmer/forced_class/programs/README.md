Written with Claude (an AI model), 6 December 2026 (UTC), by the integrator INT31 for release 0.9.1, from research round r27 (5 December 2026). Not checked by a person.

# `programs/`: a second implementation of Cassels' pairing on `E′`, and how it was checked

Tier D (programs). [ITEM2_NOTE.md](ITEM2_NOTE.md) is round 27's note (item 2).

| File | What |
|---|---|
| `cassels_own.py` | an implementation of Cassels' pairing `⟨(1, 2b, 2b), s⟩` on `E′` by the conic method, written without the repository's code: PARI only for `qfsolve` (a rational point on each conic); Hilbert symbols, p-adic square roots and local points computed here. `pairing(m, n, s, seed)` |
| `witness.py` | explicit local points of the covering `D` (imported by `cassels_own.py`; it uses `../local_law/els_D2.py`) |
| `normform.py`, `check_normform.py`, `normform_check.out` | the pairing reduced to one norm equation `V² − dU² = a`: 60 ratios, 320 pairings, all agree with `cassels_own.py` (`python3 -I -B check_normform.py <repo> m:n ...`, 3 min 52 s) |
| `compare.py`, `summarize.py`, `compare_summary.txt` | `cassels_own.py` against the repository's `DFull` (`scripts/census/g1_full/rank_second.py`) on every 2-Selmer basis element, two seeds each. compare.py replaces `rank_second.sqrt_mod_p` (sympy's `sqrt_mod`) by its own Tonelli–Shanks square root (round 27 saw the former loop on some input; not reproduced in release 0.9.1's referee run); every script here that imports compare.py runs `DFull` with that one helper replaced. REV-B's `cmp_prog.py` does not, and agrees on 943 pairings. |
| `crosstab15000.py`, `crosstab15000.txt` | the forced class on the 5,685 law ratios of `class_selmer_15000_list.txt` that `DFull` could run (68% closed by some pairing); 104 rows `FAILED` where `DFull` found no local point |
| `flag20_compare.txt` | the comparison on 20 flagged ratios |
| `census425.txt` | round 27's list of the 425 census pairs (read by `../theorem_b/corollary.py` and `../theorem_b/beyond_F/census_E.py`) |

## How the pairing programs were checked (separate programs agreeing; no proof that either is right)

- **r27, `compare.py`:** 312 ratios (census pairs, the B3000 and A15000 sets, controls), **3,726 pairings, 0
  differences** with `DFull` (`compare_summary.txt`: 1,133 of them −1; 155 ratios closed). `DFull` found no 2-adic local
  point on 4 further ratios (2021 : 640, 2176 : 1025, 13225 : 5248, 13489 : 13056).
- **r28, `prime_check.py`:** 2,384 primes `p ≡ 1 (mod 8)` below 10⁵: `DFull` and `cassels_own.py` (two seeds each),
  `(2/p)₄` and `(−1)^{s/4}` all equal ([../theorem_b/](../theorem_b/README.md)).
- **r28, `patched_compare.py`; r30, `test_dfull_patch.py`:** on the 106 ratios of round 28 where `DFull` found no local point
  (`local_xs_reproducers.tsv` has 107 ratios: 106 at p = 2, one at p = 17; which 106 round 28 compared is not recorded),
  `DFull` with round 30's fix agrees with `cassels_own.py` on every Selmer basis element (108 of 108 comparison lines in
  round 28; 60 of 60 ratios in round 30 before it was stopped). The fix is in the repository since 0.9.1 as an opt-in
  (`rank_second.WIDE_LOCAL_XS`; `scripts/census/g1_full/local_xs_wide_test.py`).
- **REV-B's own code** (`reviews/checks/revb/cas.py`, written before it read either program; [reviews/review_revb.md](../../../../reviews/review_revb.md) §2):
  320 of 320 family ratios and 623 of 623 other pairings, **its code = `DFull` = `cassels_own.py`**; with the wrong
  assignment of tangents to components its pairing is asymmetric and point-dependent (229 pairings), with the right one
  it is not. REV-B also read both programs: both use the assignment of its tangent lemma.

`<repo>` is the repository root. `compare.py` and `check_normform.py` import `rank_second.py` from
`<repo>/scripts/census/g1_full`. The raw comparison outputs of round 27 (`cmp_*.txt`, about 250 KB, with machine paths in
their tracebacks) are not in the repository; `compare_summary.txt` is their tally by `summarize.py`.

[INT31b, release 0.9.1] Not in the repository: `patched_compare.py` (round 28) and `test_dfull_patch.py` (round 30),
named above (named in the round's notes). `normform_check.out` ends with the shell's `time` lines (`real`, `user`,
`sys`), which `check_normform.py` does not print; the rest of the file is the program's output as delivered.
