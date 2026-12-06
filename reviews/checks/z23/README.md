# Review z23: the pairing conjecture (Theorems E and G, the coverage, the reduction)

Written by an AI model (reviewer z23), not read by a person; copied into the repository by the integrator (I13, run 13, 28 November 2026), with their path lines one level deeper since 0.9.0 (the scripts find the repository at `../../..`, or at `$Z23_REPO`). Tier C/D, not counted; nothing here changes the census. The review itself is `reviews/review_z23.md`. Run under PARI 2.17.4 (cypari2 2.2.9), sympy 1.14.0, Python 3.13; times are the review's or the integrator's, on shared cores.

| Script | What it checks | Time |
|---|---|---|
| `z23lib.py` | the reviewer's `Cand`, partner map and tuple of a point (Lemma S1), from its own derivation; a module |  |
| `z23_sym.py` | sympy: the exchange and partner identities, Lemma C1 | 1 s |
| `z23_exc.py N` | Theorem E never excludes an exceptional ratio (legs ≤ N), with two mutations caught | 1 s (N = 3000) |
| `z23_local.py K S`, `z23_local_selftest.py` | the four local laws of Theorem E on exact p-adic points (K random H2 ratios, seed S) | 7 s, 1 s |
| `z23_g.py 5000 0`, `z23_cmp.py 300`, `z23_classes.py`, `z23_classcrit.py` | the coverage recount (3,566 / 1,851 / 3,082; per partner class 2,388 / 1,247 / 2,068), writes `passers_5000.txt` (committed; CI's `git diff` checks it), the per-ratio comparison with `famlib.py`, the class laws of `CLASS.md` for comparison | 10, 14, 1, 4 s |
| `z23_excG.py N` | Theorem G and formula (3) on the classes of the rational points `t = ±1` at square-type ratios: all in the radical | 10 s (N = 20000) |
| `z23_fam.py 100000 1000` | E1, E2, E3 (four classes mod 40), G1 | 5 s |
| `z23_937.py`, `z23_937g.py` | `Cand`, `S′` and `Θ` on explore4's 937 ratios and the 57 keepers | 1 s, 2 s |
| `brute4.c`, `brute3.c`, `z23_brute_check.py`, `z23_brute3_check.py` | every four-form (three-form) solution in a box, by exact integer squares → `brute4_1000_300.txt`, `brute4_300_1500.txt`, `brute3_300_300.txt`; all trivial points of exceptional ratios, `δ08` in `Cand` | 58 s for `brute4 1000 300` and its check |
| `z23_Eresid.py`, `z23_ptsG.py`, `z23_g1000.py` | Theorem E against `referee_z16`'s residual code at larger heights; points for G; a recount to 1000 (not in CI) | 1–3 min |
| `z23_local_300_s2.txt` | the output of `z23_local.py 300 2` (3,332,034 local points; 65 s; not in CI) |  |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run 13 block).
