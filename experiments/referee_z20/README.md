# Review z20: revision 4 of the pairing note, the corrected explorations, the Fisher 2017 check

Written by an AI model (reviewer z20), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), unchanged (the forgery copies of the reviewer's scratch folder, which had absolute paths, are not committed). Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z20.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `z20_pairing.py`, `drive_indep.py OUT.jsonl` | the reviewer's own implementation from the note's text (Cassels' formula (1) evaluated directly at two local points per place) on 60 new curves within H2 and 6 controls outside: formula (2) agrees on 23,152 of 23,152 pairs; outside H2 it fails on exactly half the pairs → `indep.jsonl` (compare the file written); prints `# matches` | 20–30 s |
| `z20_h2_negative.py` | four forged formulas fed to `note4/h2_check.py` in-process; run from the repository root; last line `# negative tests refused` | 7–16 s |
| `z20_rank0_negative.py` | forged pairing engines fed to `explore_rev/rank0.py` (a failed or invalid evaluation must be refused); run from the root; last line `# negative tests refused` | 39 s |
| `z20_prior_art.py` | sympy: `E_08/⟨(0,0)⟩ = X(X + m⁴)(X + n⁴)` and `E_LU/⟨(0,0)⟩ = X(X + (m − n)⁴)(X + (m + n)⁴)`; the 160 non-isogeny comparisons redone with its own point counts, and 504 more → `z20_prior_art.txt` | 1 s |
| `z20_pairing_725_497_LU.txt` | the control `E_LU` at (725,497) outside H2 (an output kept by the reviewer) |  |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
