Written with Claude (an AI model) for this project (DOCS, integration INT095, 24 December 2026 UTC).

# `reviews/checks/revq/`: the programs of the review REVQ

The programs of [review_revq.md](../../review_revq.md), the separate AI review (not peer review) of
`experiments/exceptional_locus/surface_w/twists_sign/` (the sign law for `W_k`), copied from the reviewer's work folder.
They are unedited except one line in `t4c1.py`, `t4cells.py`, `t4cells2.py`, `t4mut.py` and `t4near.py`: the reviewer's
absolute path in `sys.path.insert` is replaced by the script's own directory. `check_out.txt` is the reviewer's copy of the
output of the folder's `check_sign.py`.

| Program | Task of the review | Needs |
|---|---|---|
| `t1.py`, `t1b.py` | task 1: the reduction; the invariance of `c`, the progression family | sympy |
| `t2.py`, `t2b.py`, `t2mut.py`, `t2ctl.py` | task 2: Theorem R on sampled local points; mutations; controls (`t2ctl.py` reads `t2.py`) | sympy |
| `t3.py` | task 3: a falsifier for C4_d with PARI's `ellrank` | cypari2 |
| `t3sym.py` | task 3: the trace identities of §3.5 | sympy |
| `t4pt.py`, `t4near.py`, `t4asm.py` | task 4: invariants at sampled 2-adic points, near the degenerate locus; the assembly | sympy |
| `t4cells.py`, `t4cells2.py`, `t4mut.py`, `t4c1.py` | task 4: L_2 by residue cells (two decision rules, mutations, larger caps) | sympy (through `t4pt.py`) |

Run from this folder with `python3 -I -B <program>` (sympy and cypari2 as pinned in `requirements.txt`). No CI job runs
them; their results are those of the report.
