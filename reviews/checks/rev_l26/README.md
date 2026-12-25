Written with Claude (an AI model) for this project (INT095, agent PACK3, 24 December 2026).

# `reviews/checks/rev_l26/`: main programs of the review REV_L26

The report is [../../review_rev_l26.md](../../review_rev_l26.md). Files: rv1_lemmaR.py (Lemma R as a polynomial identity), rv2_elim.py (the 52 elimination identities, Gröbner bases, resultants), rv3_cycles.py (inequalities and Lemma C), rv4_subst.py (Lemma S and its finite check), rv6_brute.c (exact brute force of E1, E2 for the 26 matrices). They are the programs its verdicts rest on, copied unedited apart from an authorship line and machine paths; they were run in the review's own folder and read inputs that are not committed here, so they do not run from the tree as they stand. The full record of the review (logs, outputs, further scripts) is not in the repository. The checker of the folder they bear on, `experiments/centre_primes/nine_three_primes_squarefree/check_all.py`, does not import them.
