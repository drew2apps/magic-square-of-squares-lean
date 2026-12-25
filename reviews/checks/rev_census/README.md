Written with Claude (an AI model), 24 December 2026 (UTC), by the integrator PACKW (integration INT095). Not checked by a person.

# `reviews/checks/rev_census/`: the programs of the review rev_census

The report is [../../review_rev_census.md](../../review_rev_census.md) (verdict: rev_census (the census Ge1_l: identical in three windows; count 8,150 reproduced)); what it checks is census 1, step 1 of `experiments/exceptional_locus/surface_w/class_census/` (tier D; LEDGER row proposed in integration INT095). At most four of the reviewer's programs, the ones its verdict rests on, changed only by a first authorship line where a program had none and by machine paths written `<workspace>/`. Outputs and logs are not committed. No CI job runs them, except `rev_census.c`, which `class_census/check_window.py` compiles.

`rev_census.c` (modes `tables`, `dump`, `sieve`, `plain`, `check`; `gcc -O2 -o rev_census rev_census.c -lm`; run by `class_census/check_window.py`), `second_enum.py` (its control (i), a separate enumeration of the tables).
