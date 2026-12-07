Written with Claude (an AI model) for this project (release 0.9.0, after the newcomer review REV09-N).

# `scripts/census/g1_full/`: the programs and outputs behind the census of edge ratios `m ≤ 1000`

This folder holds the programs that close the 425 census ratios by computation (tier B) and the data the Lean census
files are generated from. It is a flat folder of about 200 files from several runs; this page is the map. The tier of
each closure is in `LEDGER.md`, and one row per ratio, with its method, files and Lean theorem, is in
[docs/CENSUS_TABLE.md](../../../docs/CENSUS_TABLE.md).

**The five forms.** For an edge ratio `m : n` and a parameter `t = a/b`, four cells of the square are squares
identically and five numbers must be squares: `F0 = m²b² + n²a²`, `F8 = n²b² + m²a²`, `F4 = s(a² + b²)` with
`s = (m² + n²)/2`, `L = F4 − 2mnab`, `U = F4 + 2mnab` ([docs/G1_FULL_SYSTEM.md](../../../docs/G1_FULL_SYSTEM.md),
"The system"). A ratio is closed when every solution of the five-form system is degenerate (`t ∈ {0, ±1, ∞}`).

| step or method | program | output (committed) | census rows |
|---|---|---|---|
| the congruences: 484 classes at 34 primes, 425 pairs with `m ≤ 1000` | `classify.c`, `local.py`, `gen_lean.py`, `gen_census1000.py` | `modp_classes.txt`; the Lean files `G1FullCertificates.lean`, `G1Census1000.lean` | which ratios are in the census |
| rank 0: an elliptic quotient of rank 0 | `global.py` | `open_pairs_1000.txt` (the 157 pairs rank 0 does not close) | 268 (19 of them through `L(E,1) ≠ 0`: `census_lvalue_identify.py`, `census_lvalue_exact.py`) |
| Demjanenko–Manin on three curves of rank 1 (`E04`, `D1`, `E0L`) | `dm.py`, `dm2.py`, `dm3.py`; heights `height_sides.py`, `height_certify.py`; rank bounds `eclib_check.py`, `magma_check.py` | `dm_closures.txt`, `dm_evidence.txt`, `eclib_check.txt`, `magma_check.txt`, `magma_raw.txt` | 122 |
| Demjanenko–Manin on the curves of `F0·F8·GL` | `dm_sigma.py`, `sigma_certify.py`, `sigma_exact.py` | their `.txt` outputs | 18 |
| four points on `E0L` | `dm4.py` (with `dm4_identities.py`, `dm4_twist.py`) | `dm4_log.jsonl`, `dm4_pairs.txt` | 6 |
| Fisher's `Θ₄` (rank exactly 1 without Magma; tier C) | `rank_fisher_theta4.py`, `rank_fisher_theta4_gen.py` | their `.txt` outputs | the 8 pairs named in `experiments/census/README.md`, "Not proved here" (the README's section until 0.9.1) |
| the closing curve of each computation-only closure | `closing_curves_192.py` | `closing_curves_192.tsv` | the 192 |

The other programs of the folder are checks, second routes and records of earlier runs; `docs/OUTPUTS.md` gives the
command and time of every committed output that no CI job reruns. The commands, run from this folder, are in
[docs/G1_FULL_SYSTEM.md](../../../docs/G1_FULL_SYSTEM.md), "Reproduce". The Python packages are pinned in the
repository's `requirements.txt` (`pip install -c ../../../requirements.txt cypari2`).

**To check one rank-0 row,** for example (40, 9):

    echo '{"open": [[40, 9]]}' > /tmp/p.json && python3 -I -B global.py /tmp/p.json /tmp/out.json

prints `40 9 CLOSED by ['w*K']` in about two seconds (with cypari2; PARI first prints its stack-size line, and under a
4 GB memory limit it also prints thread-stack warnings and still finishes). The closing curve is row 4 of
`closing_curves_192.tsv`. A Demjanenko–Manin row needs more: `CONTRIBUTING.md`, "Check one census row".

**Release 0.9.1 (INT31): `DFull.local_xs`.** `rank_second.py` has an opt-in fallback for local points when two roots of
the curve are `p`-adically close (round 30's fix): `rank_second.WIDE_LOCAL_XS = True` turns it on; the default is off,
because one research program (`h7_e04_rank.py`) catches the old assertion and would print other lines. The 107 rows where
the old sampler fails are `local_xs_reproducers.tsv`, tested by `local_xs_wide_test.py` (research job `research17`);
the 52 CI commands that import `rank_second.py`, run before and after, are in [LOCAL_XS_0.9.1.md](LOCAL_XS_0.9.1.md).
No output of this folder changes.
