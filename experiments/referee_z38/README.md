# Review z38: seven squares with two primes (research rounds 10 and 11)

Written by an AI model (reviewer z38), not read by a person; copied into the repository by the integrator (I15b, run 15, 28 November 2026) unchanged. Independent exact recomputations for `experiments/research-pairing/seven_two_primes/` and `hourglass_long_shots/`; the written proofs there are tier C, the counts tier D; nothing here changes the census. The review itself is `reviews/review_z38.md`. The scripts use the old theorem names (P, P4, M, C, …; see the review, §5, for the new names Hg21, Hg41, HgSide, HgCyc, …). Python 3.13, sympy, mpmath. Each program has internal assertions; the outputs are compared byte for byte in CI.

| Program | What it computes | Output | Time (z38) |
|---|---|---|---|
| `resid.py K L [--C] [--PQE]` | its own enumeration of the supports left by S2's rules U, C, L, F, I for `k ≤ K`, `l ≤ L`, then Lemmas HgA, HgB and HgSide(b), (d) (`--C`: also Theorem HgCyc, with the true gcd), every bounded box tested exactly in both orientations of `σ`; exact rationals, log bounds by mpmath interval arithmetic | `r66.txt` (`6 6`: 1654 / 1300 / 44 / 310, 155 up to `σ ↔ σ̄`), `r66C.txt` (`6 6 --C`: 131), `r44.txt`, `r10_2.txt` (48), `r10_2C.txt` (40), `r16_1.txt` (32), `r16_1C.txt` (25) | 14.8 s, 15.1 s, —, 13.4 s, —, —, 1.3 s |
| `cmp.py THEIRS MINE` | set comparison of a residual list of the authors (`residual_k6_l6.txt`) with `resid.py`'s | (prints the differences) | |
| `search.py BOUND K L` | an exact search with no shape theory (`X` = all `|Im G²|`, checked against brute force on 6 centre roots; a planted triple is detected): `p, q < BOUND` | `search_2000.txt` (the six exponent pairs `(2,1) (4,1) (3,1) (2,2) (3,2) (2,3)`, `BOUND = 2000`: 0 solutions) | 5.9 s |
| `thmC.py` | Theorem HgCyc applied to all side families `K ≤ 16` with its own gcd and cofactor code; the HgSide(d) gcd criterion against sympy's gcd for `K ≤ 30` | `thmC.txt` | 1.1 s |
| `p4q_direct.py` | the `p = 5` case of Theorem Hg41 directly: `|U|²/N_c²` is not a fourth power for any `π | 5` | `p4q_direct.txt` | 0.4 s |

The CI lines are in the job `research` of `.github/workflows/ci.yml` (run-15 block). Not committed: z38's reruns of the authors' scripts (`z38/run/`).
