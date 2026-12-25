Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `reviews/checks/rev_108f/`: the programs of the review rev_108f

The report is [../../review_rev_108f.md](../../review_rev_108f.md) (verdict: Theorem 108-f and Theorem P2 (surface W): both hold (SHOULD-1..5, applied)); what it checks is the row(s) Theorem 108-f and Theorem P2 (surface W) of
`LEDGER.md`, section "The surface W, continued" (tier D), and the programs in `experiments/exceptional_locus/surface_w/`.
These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in two
ways: a first line "Written with Claude (an AI model) …" where a program had none, and the absolute paths of the
reviewer's work folder and of the research folders made relative to this folder (run each from here; a folder that is
not in the repository is written `<workspace>/…`). Outputs are copied byte for byte; pickled and binary caches and files
over 500 KB are not committed. No CI job runs them.

`as_reduce.py` (the explicit reduction of Lemma P2-3), `mypts.py` with `scan*.py`, `runpts*.sh`, `pts.log`, `summ.py` (the reviewer's 19 informative points), `mybox.py` (box cases over `ℚ(ζ8)(t)`), `myF6.py` (F6 on its own 1,638 balls: minimum 340.1), `mygen.py`, `tors151.py` (the generator hypothesis on 10 fibres; `elltors` on the 151 fibres), `F4check.py` (Lemma F4, sympy). They import the archimedean evaluator and bounds from `experiments/exceptional_locus/surface_w/degenerate_sym/`.

Files: `F4check.py`, `as_reduce.log`, `as_reduce.py`, `cmp_ref.py`, `cmp_ref2.py`, `myF6.log`, `myF6.py`, `mybox.log`, `mybox.py`, `mygen.log`, `mygen.py`, `mypts.py`, `picks.txt`, `pts.err`, `pts.log`, `pts_old.err`, `pts_old.log`, `pts_profiled.log`, `runpts.sh`, `runpts2.sh`, `runpts3.sh`, `runpts4.sh`, `scan.py`, `scan2.py`, `scan3.py`, `scan4.py`, `scan_21_d2.log`, `scan_21_d7.log`, `scan_21_dm3.log`, `scan_21_qi.log`, `scan_41_d7.log`, `scan_41_qi.log`, `scan_81_qi.log`, `summ.py`, `tors151.log`, `tors151.py`.
