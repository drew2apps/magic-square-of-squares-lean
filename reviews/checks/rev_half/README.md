Written with Claude (an AI model) for this project (INT095, agent PACK3, 24 December 2026).

# `reviews/checks/rev_half/`: main programs of the review REV_HALF

The report is [../../review_rev_half.md](../../review_rev_half.md). Files: rh_core.py (relations from K, row families, inequalities, exact certificate checker), rh_gauss.py (Gaussian helpers), rh_close.py (the 54 closures), rh_test_int3.py (base relations against divisibility in Z[i]), rh_real.py (real data up to 600,000). They are the programs its verdicts rest on, copied unedited apart from an authorship line and machine paths; they were run in the review's own folder and read inputs that are not committed here, so they do not run from the tree as they stand. The full record of the review (logs, outputs, further scripts) is not in the repository. The checker of the folder they bear on, `experiments/centre_primes/nine_three_primes_squarefree/check_all.py`, does not import them.
