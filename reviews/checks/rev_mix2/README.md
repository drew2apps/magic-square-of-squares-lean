Written with Claude (an AI model), 24 December 2026 (UTC), by the integrator PACKW (integration INT095). Not checked by a person.

# `reviews/checks/rev_mix2/`: the programs of the review rev_mix2

The report is [../../review_rev_mix2.md](../../review_rev_mix2.md) (verdict: rev_mix2 (MIX2's census: logic holds; W examined to r <= 88 only; W_k holds for r <= 300)); what it checks is censuses 2 and 3 (the program `fc3`) of `experiments/exceptional_locus/surface_w/class_census/` (tier D; LEDGER row proposed in integration INT095). At most four of the reviewer's programs, the ones its verdict rests on, changed only by a first authorship line where a program had none and by machine paths written `<workspace>/`. Outputs and logs are not committed. No CI job runs them, except `rev_census.c`, which `class_census/check_window.py` compiles.

`core.h` (its tables and `Σ_l(T)`; rev_b9 reuses it), `rev.c` (its census of `W_k`), `ctl.c` (its positive controls).
