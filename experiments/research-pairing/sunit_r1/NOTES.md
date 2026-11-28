Written by an AI model, not read by a person.

# sunit_r1

- `SUNIT_R1.md`: Theorem S1 (no seven-square configuration with a prime-power centre root; rank at least 2), proof by Gauss's lemma in Z[i][Z]. Coordinator; reviewed by z27 (run 14): holds. Its corollary is Lemma R1 of run 13 (z22), kernel-checked in Lean since run 14 (`MagicSquareOfSquares/FewSplitPrimes.lean`). Not the Theorem S1 of `SELMER_SQUARE.md`.
- `s1_check.py` -> `s1_check.txt`: consistency test, under 5 s, ends `# matches`.
- Written proof (tier C, reviewed by z27): Theorem S1. Not done: r = 2 (see `sunit_r2/`), Lean.
- `p2q_identity.py` -> `p2q_identity.txt`: symbolic check of the identity quoted in the round-8 notes for `e = p^2 q` (sign case `ε_a = ε_b`; it checks that the expression solves the relation; that the relation forces it is the by-hand step in ROUND8 §1; the other sign case is reduced by review z27, `experiments/referee_z27/p2q_reduction.py`), a few seconds, ends `# matches`.
