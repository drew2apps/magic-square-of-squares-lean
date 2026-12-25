Written with Claude (an AI model), 24 December 2026 (UTC), by the integrator PACKW (integration INT095). Not checked by a person.

# `reviews/checks/rev_fc/`: the programs of the review rev_fc

The report is [../../review_rev_fc.md](../../review_rev_fc.md) (verdict: rev_fc (two reports: J1, J2, J3 hold; B9 to r <= 79,000: no discrepancy, a sample for all classes, complete for the swap class to r <= 131,000)); what it checks is census 1, step 2 (the joint class test), and census 2 of `experiments/exceptional_locus/surface_w/class_census/` (tier D; LEDGER row proposed in integration INT095). At most four of the reviewer's programs, the ones its verdict rests on, changed only by a first authorship line where a program had none and by machine paths written `<workspace>/`. Outputs and logs are not committed. No CI job runs them, except `rev_census.c`, which `class_census/check_window.py` compiles.

`fc_rev.py` (J2, J3; its verdicts on all 8,934 census-1 fibres are the column `surv_fcrev` of the census-1 tables; cypari2, numpy), `controls.py` (its controls; imports `fc_rev.py` from this folder), `swapcensus.c` (the swap-class census of the second report), `mask.c` (its C mask routine).
