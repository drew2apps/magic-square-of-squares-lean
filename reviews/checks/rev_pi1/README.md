Written with Claude (an AI model), 24 December 2026 (UTC), by the integrator PACKW (integration INT095). Not checked by a person.

# `reviews/checks/rev_pi1/`: the programs of the review rev_pi1

The report is [../../review_rev_pi1.md](../../review_rev_pi1.md) (verdict: rev_pi1 (the cover tower; the two diagonal classes and their test; extension E1–E5: the three census lists excluded by the joint and the ρ tests)); what it checks is census 1, step 3, and the diagonal classes of `CLASS_CENSUS.md` §4 of `experiments/exceptional_locus/surface_w/class_census/` (tier D; LEDGER row proposed in integration INT095). At most four of the reviewer's programs, the ones its verdict rests on, changed only by a first authorship line where a program had none and by machine paths written `<workspace>/`. Outputs and logs are not committed. No CI job runs them, except `rev_census.c`, which `class_census/check_window.py` compiles.

`newtest.py` (the class test with the diagonal classes; sympy, numpy), `census2.py` (E1), `control_trivial.py` (its control at trivial points), `tc.c` (its Todd–Coxeter enumeration of Part 1). `census2.py` and `control_trivial.py` import `newtest.py`: run them from this folder without `-I`.
