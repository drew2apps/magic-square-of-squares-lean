Written with Claude (an AI model) for this project (INT095, agent PACK3, 24 December 2026).

# `reviews/checks/rev_pat/`: main programs of the review REV_PAT

The report is [../../review_rev_pat.md](../../review_rev_pat.md). Files: rp_three.py (enumeration of the p q r matrices, orbits, rank, classes), rp_curves.py (the four quartics and Jacobians, ranks), rp_classlevel.py (class-level closures of (1,1,2,2) and (2,2,1,1)), rp_transfer.py (the transfer argument, by search), rp_full.py (full-support discriminants orbit by orbit). They are the programs its verdicts rest on, copied unedited apart from an authorship line and machine paths; they were run in the review's own folder and read inputs that are not committed here, so they do not run from the tree as they stand. The full record of the review (logs, outputs, further scripts) is not in the repository. The checker of the folder they bear on, `experiments/centre_primes/nine_three_primes_squarefree/check_all.py`, does not import them.
