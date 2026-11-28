# Review z19: the pairing on the five-form problem and the family theorem

Written by an AI model (reviewer z19), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), three of its scripts only (the others used absolute paths of the reviewer's scratch folder and are not committed); `z19_lemma3.txt` was produced by the integrator from the script (deterministic, seed 1127). Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z19.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `z19_sym.py` | sympy: the ten pair curves have rational 2-torsion, the models of `E_c1`, `E_c2`, and the identities behind the root assignment of the class map; prints `# matches` | 2 s |
| `z19_lemma3.py` | Lemma 3 of `family_theorem/` from explicit 2-adic points (644 ratios `m ≤ 80` with `mn ≡ 2 (mod 4)`), and the 2-adic remark (1) for `m ≤ 40` → `z19_lemma3.txt` | 69 s |
| `z19_thmA.py` | Theorem A on 605,089 genuine `ℤ_p`-points (seed 2811), with the configurations it allows occurring; prints `# matches` | 7–14 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
