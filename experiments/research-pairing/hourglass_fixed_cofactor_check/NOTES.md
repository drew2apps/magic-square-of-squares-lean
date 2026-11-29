Written by an AI model, not read by a person.

# NOTES: hourglass_fixed_cofactor_check

Review session "chkfc", 28 November 2026. Tier D when written (a record of the check of revision 1; after review z37,
run 15, Theorem HC is tier C; Theorem FC here is Theorem HC of `FIXED_COFACTOR.md` revision 3). Nothing committed,
pushed, posted or sent. No priority claim; no prior-art search was done here (none of this is offered as new). The
reviewed folders `../hourglass_fixed_cofactor/` and `../hourglass_fixed_prime_power/` were read and run, not modified.

## Files

| file | what it is | CPU time |
|---|---|---|
| `CHECK_FC.md` | the review: verdict per item, list of fixes with locations | |
| `brute_lines.c` → `brute_lines.txt` | all `u > v > 0`, `u² + v² = (M q^l)²`, direct walk, 88 cofactors `M ≤ 700`, 6 primes, `l ≤ 3` (1525 cases, 15 963 lines) | 3 s |
| `brute_all.c` → `brute_all_100000.txt` | every centre root `e ≤ 10⁵`: no relation; reduction for `r = 2, 3 mod 4`; Lemma 1 | 4 s |
| `bf_common.py`, `fx_common.py` | helpers (loading, expected sets, comparisons); definitions of the expected sets are in their docstrings | |
| `check_brute_vs_solveM.py` (`.txt`) | data integrity; weight 1; 138 small weights × 88 cofactors against `hgm.solve_M` | 11 s |
| `check_stepB_shapes.py` (`.txt`) | 937 Step-B-shaped weighted configurations against `hgm.solve_M` | 4 s |
| `check_hgfix_small_weights.py` (`.txt`) | `hgfix.solve_fixed` on 64 prime powers × 138 weights against brute force and `solve_M` | 18 s |
| `check_hgfix_shapes.py` (`.txt`) | `solve_fixed` on 6840 shape weights; default candidate list on shape 2a | 24 s |
| `c_event_harness.py` (`.txt`) | weighted copies of `hgm_sweep.c` and `verify_flags.py` (made in a temporary directory): are event lines printed and confirmed | 4 s |
| `check_c_window.py` (`.txt`) | unmodified `hgm_sweep.c` against `solve_M` on two windows near `10⁶` and `10⁷` | 8 s |
| `check_counters.py` (`.txt`) | sieve counters; stored sweep file against the rerun | 1 s |
| `sweep_rerun_0_1000000.txt` | `./hgm_sweep 0 1000000` built from the current source | 81 s |

## How to run (repository root)

    gcc -O2 -o brute_lines experiments/research-pairing/hourglass_fixed_cofactor_check/brute_lines.c
    ./brute_lines 700 > experiments/research-pairing/hourglass_fixed_cofactor_check/brute_lines.txt
    gcc -O2 -o brute_all experiments/research-pairing/hourglass_fixed_cofactor_check/brute_all.c
    ./brute_all 100000
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_brute_vs_solveM.py
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_stepB_shapes.py
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_hgfix_small_weights.py
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_hgfix_shapes.py
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/c_event_harness.py      # needs gcc
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_c_window.py       # needs gcc
    python3 -I experiments/research-pairing/hourglass_fixed_cofactor_check/check_counters.py

The Python scripts read `brute_lines.txt` from this folder, are deterministic (no random numbers) and end with
`# matches`. The two C programs are compiled programs, not `python3 -I` scripts; `brute_all` prints `# matches` itself.
The binaries are not part of the folder.

## Proved / tested / failed

- Proved (argument re-derived step by step in the review, depends only on unique factorisation in `ℤ[i]`): §1 to §3 of
  `FIXED_COFACTOR.md` with the corrections F1, F2 of `CHECK_FC.md`. Re-derived since by review z37 (run 15: holds;
  tier C).
- Tested, all with 0 mismatches: weight 1 on 1525 cases (128 378 pairs) and on all `e ≤ 10⁵` (351 000 pairs);
  `solve_M` on 12 144 + 937 (cofactor, weight) pairs, 89 + 937 expected configurations; `solve_fixed` on
  8832 + 6840 calls, 2 + 6778 expected configurations, 1340 compared with `solve_M`; C event path on 9 + 5 weights
  (70 + 7 event lines); C against Python on 99 cofactors near `10⁶` and `10⁷`; reduction on 174 924 pairs, Lemma 1 on
  91 476 pairs.
- Failed: nothing differed. What was found is in the text, not in the programs: one false sentence (finiteness),
  two unwritten reductions, one stale output file, wording.
- Weak points of these tests: positives exist only for the weakened (weighted) problem; with small weights Step B
  occurs once, so Step B rests on the 937 unrestricted weights; shape 2b of `solve_fixed` was sampled (every third
  weight); identities of Gaussian squares are excluded from the expected sets by a test on real parts.

## Not done

Prior art (§6) and web searches; the `10⁸`/`10⁹` runs of `sweep.py`; sweeps of `hgm_sweep` above `10⁶`; the default
candidate list of `solve_fixed` for shape 2b against brute force; other platforms; Lean; review by a person.
