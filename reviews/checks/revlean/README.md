Written with Claude (an AI model) for this project (DOCS, integration INT095, 24 December 2026 UTC).

# `reviews/checks/revlean/`: the programs of the review REVLEAN

The programs of [review_revlean.md](../../review_revlean.md), the separate AI review (not peer review) of
`MagicSquareOfSquares/ThreePrimeRelations.lean` and its documents. They test the reviewer's reading of the Lean statements
in Python (exact integers, standard library); they do not run Lean. Copied from the reviewer's work folder, unedited except
one line in `e1search.py` and `forgecand.py`: the reviewer's absolute path in `sys.path.insert` is replaced by the
script's own directory. Rerun with `python3 -I -B` from this folder on 24 December 2026 by DOCS: the output of both is
unchanged (`e1search.py`: 53 degenerate and 0 non-degenerate solutions of E1 and E2 for each of the three triples).

| Program | What | Time |
|---|---|---|
| `reading.py` | the reviewer's Python reading of the definitions and theorems (24,018 assertions on explicit and random data) | seconds |
| `e1search.py` | all `K ∈ {−1, 0, 1}^{3×4}` (531,441) satisfying E1 and E2 for three triples of split primes, and which Lean hypotheses they meet | under a second |
| `forgecand.py` | candidate forged variants for the forge file, evaluated on explicit data | seconds |

No CI job runs them.
