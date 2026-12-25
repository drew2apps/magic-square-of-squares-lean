Written with Claude (an AI model), 24 December 2026 (UTC), by the integrator PACKW (integration INT095). Not checked by a person.

# `reviews/checks/rev_b9/`: the programs of the review rev_b9

The report is [../../review_rev_b9.md](../../review_rev_b9.md) (verdict: rev_b9 (the mixed census holds on the windows tested: 4,735,327 fibres, 0.13 per cent; 19 of 19 survivors reproduced)); what it checks is census 2 of `experiments/exceptional_locus/surface_w/class_census/` (tier D; LEDGER row proposed in integration INT095). At most four of the reviewer's programs, the ones its verdict rests on, changed only by a first authorship line where a program had none and by machine paths written `<workspace>/`. Outputs and logs are not committed. No CI job runs them, except `rev_census.c`, which `class_census/check_window.py` compiles.

`rev_b9.c` with `core9.h` (REV_MIX2's `core.h` with larger tables and one mutation switch), `brute.c` (its brute-force control, no shared code), `runwin.sh` (its window driver; its work folder written `<workspace>/b9`).
