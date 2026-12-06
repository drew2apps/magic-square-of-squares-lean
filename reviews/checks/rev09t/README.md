# rev09t: the programs of review REV09-T

Written with Claude (an AI model) for this project (DOCS, release 0.9.0), from REV09-T's scratch folder; the programs and
outputs below are REV09-T's own, each with its own first line. Nothing here is counted in the census.

**What.** The checks that REV09-T, the separate hostile AI review of the seven tier promotions of release 0.9.0
([`review_rev09t.md`](../../review_rev09t.md); verdict: all seven hold, none goes back to tier D), wrote and ran. Each
is its own code, written from the proofs' statements, not from the writers' programs. The items it checks are tier C
(`LEDGER.md`, section "Tier promotions of release 0.9.0"); these programs are evidence, not proofs. No CI job runs them
(they need PARI/GP through `cypari2`, SymPy and, for `thm96/`, python-flint; some take minutes).

| folder | what it checks | output |
|---|---|---|
| `lemma_f/` | Lemma F: `lf_atoms_indep.py`, the 39 atoms rebuilt from the recipes of the proof (smooth of the stated genus at every good `r`; the hidden identities); `lf_pieces_pari.py` with `run18.sh`, the 26 pieces only, PARI's `hyperellcharpoly` at the 18 ratios of `atoms_18` | `lf_atoms_indep.out`, `run18.out` |
| `delta/` | `Δ = 1/2` for the edge-ratio fibration: D1–D4 of the proof, D2b, and the `ℚ_p`-points of the fibres over `x0` with `p ‖ x0² + 1` | `delta_indep.out`, `d2b_indep.out` |
| `grl/` | the generic-rank lower bounds: 24 sections on the rebuilt atoms over `ℚ(r)`, 36 specialisations of infinite order, a control | `grl_indep.out` |
| `selmer/` | `E_08`'s 2-Selmer rule against PARI `ellrank` on 1,914 ratios (`sel_indep.py`); `scope_test.py`, the rule and the root-number forms outside the hypothesis (`m`, `n` both odd: 364 of 364 and `E_LU` 183 of 364 disagree) | `sel_indep.out`, `scope_test.out` |
| `rootnum/` | the root-number closed forms of `E_08`, `E_LU`, `E′` against PARI `ellrootno` (3,930 ratios, 91,139 local factors) | `rn_indep.out` |
| `lowdeg/` | genus 2–4 over plane curves of low degree: the 18 tangent conics, the six discriminants of Prop. 4.3 (v) | `lowdeg_indep.out` |
| `thm96/` | Theorem 9.6: `hT_third_chart.py`, a third count of `h_T(m)` in a third chart (exact FLINT rank); `commutator_indep.py`, Lemma 3.2's signs numerically | `m*_chart_*.txt`, `commutator_indep.out` |
| `writer_reruns/` | the writers' cheap programs rerun at `0a7734b` (12 programs); outputs equal to the committed ones after removing timings | `*.new`, `README.md` |

**Paths.** In 0.9.0 two programs were changed in their paths only: `selmer/scope_test.py` loads `sel_indep.py` and
`../rootnum/rn_indep.py` from its own folder, and `lemma_f/run18.sh` calls `lf_pieces_pari.py` from its own folder and
works in `${TMPDIR:-/tmp}/rev09t_run` (the review's copies named its scratch folder). `scope_test.py` rerun after the
change from an empty folder: the same last line as `scope_test.out`. The review ran them on PARI/GP 2.17.4.

**Run** (from this folder): `python3 -I selmer/scope_test.py`; `sh lemma_f/run18.sh`;
`python3 -I thm96/hT_third_chart.py 2` (`m = 2`; `m = 4` takes much longer).
