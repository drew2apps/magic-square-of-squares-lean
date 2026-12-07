Written with Claude (an AI model) for this project (INT33, release 0.9.1); the programs and outputs are REV-LR78's.

# REV-LR78's programs: the hostile Lean review of LR78's 60 census rows by 4-descents

The record of [reviews/review_revlr78.md](../../review_revlr78.md), the separate hostile review (an AI agent, 6 December
2026) of `lean_rank/LeanRank/QF78/` (`LEDGER.md`, row "60 more census ratios excluded end to end in Lean, by
4-descents"). Copied as the reviewer left them; they read the Lean files and the census files as data and are not run
by CI. Nothing here is counted: the review's verdicts are in its report.

| File | What it is | How to rerun |
|---|---|---|
| `match60.py`, `match60.out` | The independent recount of the 60 rows: the 72 ratios of `Rows1`–`Rows11`, 60 with `m ≤ 1000`, all in `computationOnly192` and exactly the 60 pairs that `closing_curves_192.tsv` closes by "rank 0 (ellrank)"; the 36 classes; for 29 rows the Lean route uses the partner's curve while the TSV records the pair's own (the lines "TSV run differs", expected) | from the repository root, plain Python: `mkdir -p /tmp/lr/lean && ln -s "$PWD/lean_rank/LeanRank" /tmp/lr/lean/LeanRank && python3 -I reviews/checks/revlr78/match60.py . /tmp/lr` (`match60.out` is that output on the 0.9.1 tree, written by INT33) |
| `extract36.py`, `cert36.json` | The shape of each of the 36 class certificates (`e₂`, `e₃`, the sizes of `c.good`, `tor`, `reps`, the curve of `finrank_m_n`), read from the `C<m>_<n>.lean` files | `python3 -I extract36.py lean_rank/LeanRank/QF78 cert36.json` |
| `pari36.py`, `pari36.json`, `pari36.log` | PARI 2.17.4 (cypari2): `ellrank` on the census curve and on each Lean descent curve (`[0, 0, 2]` on all 36: rank 0, `dim Sel₂ = 4`), torsion, conductor | `python3 -I pari36.py cert36.json pari36.json` (needs cypari2) |
| `ana36.py`, `ana36.log` | PARI's `ellanalyticrank` on the 36 census curves: analytic rank 0 for all, with `L(E,1)` | `python3 -I ana36.py cert36.json` (needs cypari2) |
| `emu.py`, `emu_check.py` | A Python transcription of `Tree.lean`'s `Spec.run` (integer semantics), used to re-check the local tests of `C49_31` (`sp2_0`, 16 tests) and `C1279_47` (`sp1_0`, 128 tests) and to choose forged witnesses; Lean is the judge | `cd reviews/checks/revlr78 && python3 emu_check.py ../../../lean_rank/LeanRank/QF78/C49_31.lean F2_0 sp2_0` (the folder must be on the path; `emu_check.py` also adds the reviewer's own scratch path, which does not exist here) |
| `forge/RevF49_31.lean`, `forge/RevF1279_47.lean`, `forge/RevSel49_31.lean` | The reviewer's forgeries, built on the owner's computer one module at a time: `C49_31` with one local test changed (refused at `chk2_0`), `C1279_47` (the isogeny route) with one test changed (refused by the kernel at `chk1_0`), and two forged 2-Selmer lists of `C49_31` with a genuine Selmer class dropped (both refused; the control passes) | as modules of `lean_rank/LeanRank/QF78/` (copy them there and `lake build LeanRank.QF78.RevF49_31` etc.); they are not part of the library |

Left out (not reproducible from the repository, or too large): the reviewer's build tree (27 MB: release 0.9.0 with
LR78's files and the forgeries, as built on the owner's computer), the unpacked tarballs of LR78's Mac builds it compared
(104 MB), its read-only copy of `leanprover/lean-action` at the pinned commit (1.1 MB), `times.py` (the module times,
which read LR78's Mac build logs, not in this repository) and a scratch copy of its report.
