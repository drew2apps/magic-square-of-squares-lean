# L8 outputs (round 20)

Written by an AI model, not read by a person. These are experiments (tier D) and are not counted.

The files here are the programs' raw output, unchanged, so they carry no header of their own.

- `hc1/sweep_LO_HI.txt`: one `COUNTERS` line of `hgm_sweep LO HI` for each block of 10⁶ cofactors, 10⁷ < M ≤ 10⁸.
- `hc2/k1_LO_HI_j.txt`: one `COUNTS` line of `hgfix_k1 sweep LO HI j 2`.
- `hc2/k2_1e9_1e11.txt`: the output of `hc2_indep.py range 1000000000 100000000000 2`.
- `SHA256SUMS`: the SHA-256 of each file, as `sha256sum` writes it.

`../l8_sum.py` checks that the files are complete and sums them. `../NOTES_L8.md` gives the results and the CI lines.
