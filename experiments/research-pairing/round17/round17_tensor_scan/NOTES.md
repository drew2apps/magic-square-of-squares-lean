Written by an AI model, not read by a person.

# NOTES — round17_tensor_scan (sub-agent g1x, 30 November 2026)

Main write-up: `TENSOR_SCAN.md`. Kill test not triggered (controls reproduced 28 minutes into the time box).
A regular symmetric 20-differential `η₂₀` that is not a power of `ω₄` was found (trivial character) and verified
exactly over `ℚ` (see `TENSOR_SCAN.md` §5). In degree 24 the trivial character has a regular space of dimension
14 modulo `p` (9 in the eigenspace `(+,+)`, two primes; 1 + 1 + 3 in the others, one prime), against 2 from
`ω₄⁶`, `ω₄η₂₀` (§5.1; not lifted to `ℚ`). Scope of the scan: all 256 characters
for `m ≤ 13`; trivial character for `m ≤ 22`. Everything is tier D: unreviewed, written and run by an AI model.

## Files

Library and drivers
- `ts_core.py` — the pipeline (own formulation: chart `x = (E−α)/β`, `y = (E+α)/β`; six of the nine lines solved
  explicitly; exact criterion at the eight triple points). numpy, python-flint, gcc.
- `ts_rref.c` — verbatim copy of `../round16_moonshot/moonshot_m3_bombieri_lang/sd_rref.c`
  (SHA-256 `2c34d479a2e33f60f52dcc6274fb012e85296f533579e8b3c364d795b7098ae4`), compiled at first use by `ts_core.py`
  with `gcc -O3 -march=native -shared -fPIC -o _ts_rref.so ts_rref.c -lm` (the `.so` is not delivered). The idea of
  exact products modulo a prime `< 2^26` by float BLAS is that of `sd_common.matmul_mod`, re-written. Nothing is
  imported from other folders.
- `ts_scan.py` — scan driver; appends one JSON line per `(m, T, eigenspace)`.
- `ts_direct.py` — second, independent implementation of the conditions (direct expansion in charts).
- `ts_new20_compute.py` — degree 20 (or another degree), eigenspace `(+,+)`, one prime: saves the regular space.

Scripts with a saved output (`# matches`)
- `ts_summary.py` / `.txt` — tables from the raw results; controls of part (a); per-orbit comparison with round 16.
- `ts_checks.py` / `.txt` — checks of the pipeline (identification of `ω₄`, powers, second chart, squares, `ω₃`).
- `ts_orbit_check.py` / `.txt` — `m = 7, 8`: all 256 characters one by one; constancy on orbits.
- `ts_new20_verify.py` / `.txt` — degree 20: 7 primes, direct chart test, lift to `ℚ`, check on an unused prime;
  writes `new20_exact.json`.
- `ts_new20_exact.py` / `.txt` — exact PARI verification of `new20_exact.json` (23 charts, symbolic `s`), identity
  `row1 = ω₄⁵`, two exact necessary conditions, symmetry.
- `ts_new24_direct.py` / `.txt` — degree 24: chart test modulo `p` of the nine basis tensors of the eigenspace
  `(+,+)` (two primes) and of the 14 basis tensors of all four eigenspaces (first prime, second value of `s`);
  rank of the differential of the map defined by the nine.

Data
- `results_trivial.jsonl`, `results_all.jsonl`, `results_all_b.jsonl` (prime 67108763), `results_p2.jsonl`
  (prime 67108859, trivial character `m = 4, 8, 12, 16`): raw rows with seconds.
- `new20_p<prime>.npy` (7 files, 270 kB each): reduced echelon basis modulo `p` of the regular space in degree 20.
- `new20_exact.json` (680 kB): the exact numerators of `ω₄⁵` (`row1`) and `η₂₀` (`eta20`).
- `new24_p67108763.npy`, `new24_p67108859.npy` (2 MB each): reduced echelon bases modulo `p` of the regular space
  of degree 24, eigenspace `(+,+)`; `new24_s*_p67108763.npy` if another eigenspace has a non-zero regular space.
- `log_*.txt`: run logs (not needed to reproduce; `log_new24_*.txt` hold the degree-24 dimensions quoted in §5.1).
- The authorship sentence is the first line of every text file, including the `.jsonl` files and
  `new20_exact.json` (whose second line is the JSON object; the readers skip the first line). The `.npy` files are
  binary numpy arrays and cannot carry it: they are named here instead.

## How to run (repository root; set `OPENBLAS_NUM_THREADS=1` on a loaded machine)

    python3 -I experiments/research-pairing/round17_tensor_scan/ts_summary.py          (seconds; pure Python)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_checks.py           (about 3 min)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_orbit_check.py      (about 4 min)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_new20_verify.py     (about 2 min)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_new20_exact.py      (about 2 min; cypari2)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_direct.py     (about 2 min)
  to regenerate the raw data (not needed for the scripts above):
    python3 -I .../ts_scan.py trivial "2 3 ... 22" results_trivial.jsonl
    python3 -I .../ts_scan.py all "2 3 ... 13" results_all.jsonl
    python3 -I .../ts_new20_compute.py 67108763          (and the six other primes of ts_new20_verify.py)
    python3 -I .../ts_new20_compute.py 67108763 24       (and 67108859; other eigenspaces: ... 24 1 -1 etc.)

`ts_scan.py` and `ts_new20_compute.py` write data files and have no `# matches` line; the six scripts above do.
`ts_summary.py` needs the `.jsonl` files as delivered (it reads the round-16 files `sd_scan_m*.txt` for part E).

## Run times (this machine, 2 cores shared, load 5–10)

Final solver: trivial character, per Klein eigenspace: about 1 s (`m = 10`), 3 s (`m = 15`), 15–50 s (`m = 18`),
50–140 s (`m = 20`), 130–440 s (`m = 21, 22`). All 51 orbits: `m = 10`: about 6 min, `m = 11`: 6 min, `m = 12`: 15 min,
`m = 13`: more than 25 min. The seconds in the `.jsonl` rows for `m ≤ 9` (all characters) and `m ≤ 17` (trivial)
come from two earlier, slower versions of the solver (python-flint `nullspace`; then flint `rref`), which gave
the same dimensions.

## Proved / computed / tested

- Proved (written out in `TENSOR_SCAN.md` §1): the form of the conditions (G1X-1), given M3-L(2) and G1-7.
- Computed modulo a prime (zeros and upper bounds proved given §1): all tables of §3; the dimension 14 in degree 24
  (the twelve tensors beyond `ω₄⁶`, `ω₄η₂₀` are **not** established over `ℚ`).
- Exact over `ℚ` (PARI): regularity of `η₂₀` and of `ω₄⁵` in 23 charts; `row1 = ω₄⁵`; the two restrictions.
- Tested: the pipeline checks of §4 (counts there); invariance of `⟨ω₄⁵, η₂₀⟩` under `α ↔ β` at 4 points.

## What failed or was changed on the way

- Solver, version 1 (incremental kernel with python-flint) and version 2 (echelon basis with flint `rref`) were
  too slow under load (66 s for an eigenspace at `m = 15`); version 3 (echelon basis on free columns, float BLAS,
  `ts_rref.c`) is 10–20 times faster. All three gave identical dimensions where they overlap.
- Lift of `η₂₀`: entry-wise rational reconstruction from 3 primes failed (heights too large); the plane lattice
  with LLL needs ≥ 5 primes; a first version took the LLL vector on 16 coordinates without clearing a common
  factor of those coordinates and failed the unused-prime check; fixed by rational reconstruction of the other
  coordinates.
- One of eight background runs for degree 20 (prime 67108739) ended without output (probably memory); 7 primes
  remain. The second-prime scan row for `m = 20` was replaced by these runs.
- The scan of all characters at `m = 14` was stopped after 6 orbits and the scan of the trivial character at
  `m = 23` (first eigenspace unfinished) to free the machine for the verification of degrees 20 and 24. A few rows
  of `m = 15` (all characters) are in `results_all.jsonl` and are not used in any statement.
- Degree 20, trivial character, eigenspaces: `(+,+)` 140 s, others 50–93 s; degree 24: `(+,+)` 181 s and 223 s,
  the other three eigenspaces 319–330 s each (three processes in parallel).

## Not done

See `TENSOR_SCAN.md` §7.

---

# Second session (30 November 2026, 16:22–17:42 PST)

Follow-up asked by the coordinator: degree 24 exactly over `ℚ`, records, Hilbert function. Write-up:
`TENSOR_SCAN.md` §8–§10. No existing file was renamed or deleted. Existing files changed in this session:
`ts_core.py` (the conditions at infinity are generated one layer at a time, to save memory: same rows in another
order; optional argument `keep` of `Setup`/`analyse` to restrict the unknowns), `ts_new20_compute.py` (appends its
dimensions to `results_eigen.jsonl`), `ts_summary.py`/`.txt` (new rows of the trivial character), `NOTES.md`,
`TENSOR_SCAN.md` (sections added; §1–§7 unchanged), `results_trivial.jsonl` (rows appended), `new24_exact.json`
did not exist before. All `ts_*.txt` of the first session were regenerated only where said below.

## New files

- `ts_new24_support.py` — degree 24, one eigenspace, one prime, unknowns restricted to the support found modulo
  67108763 (about 1.6 times fewer unknowns); writes `new24r<tag>_p<prime>.npy` and a line of
  `results_support.jsonl`. For the lift only.
- `ts_new24_lift.py` / `.txt` — lift of each eigenspace to `ℚ` (CRT, LLL, check on a full computation not used);
  writes `new24_exact.json` (integer coefficients of the `Q_k`; first line: authorship sentence).
- `ts_new24_exact.py` / `.txt` — exact PARI verification of every tensor of `new24_exact.json` in 26 charts (both
  charts at `P1, P2, P3`), restrictions to the centre line, to `x = y`, to the line at infinity, identities
  `pp_1 = ω₄⁶` and `ω₄η₂₀ = Σ c_j pp_j`, kernel of the restriction to the centre line. About 15 minutes.
- `ts_eigen_table.py` / `.txt` — table of the degree-24 computations by eigenspace and prime.
- `results_eigen.jsonl` (full computations; the five rows of the first session were copied from its logs and are
  marked so), `results_support.jsonl` (restricted computations).
- `new24_p<prime>.npy`, `new24_s<S><N>_p<prime>.npy` (full), `new24r..._p<prime>.npy` (restricted): echelon bases
  modulo `p`.
- `ts_new26_direct.py` / `.txt` — degree 26, eigenspace `(+,+)`, prime 67108763: chart test modulo `p` of the 14
  basis tensors (`new26_p67108763.npy`, written by `ts_new20_compute.py 67108763 26 1 1`). One prime, not lifted.
- `run_chain.sh`, `run_chain2.sh` — job queues used for the background runs (`run_chain.sh`: its header comment
  says that finished jobs are skipped; that is not implemented).
- `log_chain*.txt`, `log_trivial2.txt`, `log_new24_exact.txt`, `log_new26_67108763.txt`, `log_checks2.txt`,
  `log_reruns.txt` — logs.

## How to run (repository root)

    python3 -I experiments/research-pairing/round17_tensor_scan/ts_eigen_table.py      (seconds)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_lift.py       (about 1 min; cypari2)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_new24_exact.py      (about 15 min; cypari2)
    python3 -I experiments/research-pairing/round17_tensor_scan/ts_new26_direct.py     (about 1 min)
  data: `ts_new20_compute.py PRIME 24 [S N]` (full, 2–6 min each under load), `ts_new24_support.py PRIME S N`.

## What failed or was changed on the way (second session)

- Two chains started at the same moment both compiled `_ts_rref.so`; one job (prime 67108753, `(+,+)`, full)
  loaded a half-written file and stopped with an error. It was not repeated as a full computation.
- A `pkill` pattern also matched the shell of a queue, so the restricted runs for `(−,−)` started 15 minutes late.
- The machine was shared (load 5–9): a full degree-24 eigenspace took 5–6 minutes of wall-clock time. The scan of
  the trivial character beyond `m = 23` was started, stopped twice to free memory and processor for the lifts, and
  restarted; what it reached is in `TENSOR_SCAN.md` §10.
- Out of memory: with six of my processes in parallel the memory limit of the sandbox was reached and three runs
  were killed (a full run of `(+,−)` for the prime 67108757, and the scan of `m = 25`); after that at most three
  or four processes ran together, and both were repeated.
- **Eigenspaces `(+,−)` and `(−,+)` not lifted.** The lattice step found no short vector for `(+,−)` with 8 primes
  (208 bits; the reduced vectors stay at the size of the modulus), so the primitive integer vector of this
  1-dimensional space has entries beyond about `2^203` (for `(+,+)` 67 bits and for `(−,−)` 102 bits sufficed);
  `(−,+)` was tried with fewer primes.
  More primes (each a 4–6 minute run here) were not affordable. The residues computed are kept
  (`new24_s1-1_p*.npy`, `new24r_s1-1_p*.npy`, same with `s-11`); `ts_new24_lift.py b` will lift them when enough
  primes are present (it prints `# DIFFERS` now, and `ts_new24_lift_b.txt`, `new24_exact_b.json`,
  `ts_new24_exact_b.txt` do not exist). So in degree 24 the status "exact over `ℚ`" covers 12 of the 14 tensors.
- `new24_exact.json` was written three times with identical tensors for `(+,+)`; the exact verification that is
  recorded in `ts_new24_exact.txt` ran on the final file (12 tensors). An earlier complete run on the 9 tensors of
  `(+,+)` alone gave the same lines for `pp_1..pp_9`.

## Re-runs at the end of the second session

With the final `ts_core.py`, run from the repository root with `python3 -I`, last line `# matches`:
`ts_checks.py`, `ts_orbit_check.py`, `ts_new20_verify.py`, `ts_new20_exact.py`, `ts_new24_direct.py` (re-runs against
the outputs of the first session, unchanged); `ts_summary.py` (its `.txt` was regenerated, because the table of the
trivial character has new rows, then run a second time), `ts_eigen_table.py` and `ts_new24_lift.py` (run twice).
`ts_new24_exact.py`: run once on the final file (first run, writes its `.txt`). `ts_new24_lift.py b`: `# DIFFERS`
(nothing to lift yet), as said above. `ts_scan.py`, `ts_new20_compute.py`, `ts_new24_support.py` write data and have
no such line. The compiled `_ts_rref.so` is not delivered (it is rebuilt at first use; do not start two runs at
the same moment in a fresh copy).

## Not done (second session)

- Lift and exact verification of the two tensors of `(+,−)`, `(−,+)` in degree 24.
- Degree 26: only the eigenspace `(+,+)`, one prime (regular dimension 14 modulo `p`); no second prime, no lift.
- The scan of the trivial character for `m ≥ 26` (see `TENSOR_SCAN.md` §10 for what was reached); a row of
  `m = 25` (eigenspace `(−,−)`) was computed by `ts_new20_compute.py` and copied into `results_trivial.jsonl` (marked).
- `ts_new24_exact.py` was run once on the final file (about 20 minutes under load); it was not run a second time.
- No literature search in this session either. No novelty or priority claim.


## Coordinator's note: review and re-runs (30 November 2026; written by an AI model, not read by a person)

**Review.** A hostile reviewer (sub-agent g1xcheck, own PARI engine, none of this folder's code or criteria for
the main check) read the folder as it stood after the first session (before §8 to §10 of `TENSOR_SCAN.md` were
added). Verdict: NOT BROKEN, 5 corrections to this folder and 1 to the sibling note. Its report is copied
unchanged as `REVIEW_G1X_by_g1xcheck.md`; its scripts are in `../round17_reviews/g1xcheck_tensor_scan/`.
Confirmed independently: `η₂₀` of `new20_exact.json` is regular on `Ṽ` (all 9 branch lines, all 8 nodes in honest
coordinates of the resolution, `β = 0`), is not a multiple of `ω₄⁵`, and takes the stated constant on the centre
line; `dim H_m` and the regular dimension for `m = 4..12`, trivial character (9 of 9); 6 of the 14 degree-24
vectors modulo `p`. NOT verified by the reviewer: the upper bound "dimension 2" in degree 20, the tables for
`m ≥ 13`, twisted characters beyond one tensor, the degree-24 lift and upper bounds, anything of §8 to §10.

**The corrections were NOT applied to `TENSOR_SCAN.md`; read it with them:**

| review item | correction |
|---|---|
| 1 | G1X-1 is right; G1-7 (2) of the sibling note is wrong for twisted characters (erratum in `../round17_genus1_bound/NOTES.md`) |
| 2 | status of G1X-1: "proved given the ramification statement of G1-7 (re-derived in the review, finding 1); for `T ≠ ∅` at the three nodes on `β = 0` the bookkeeping is tested only through the orbit and square checks of §4" |
| 3 | lead paragraph: "dimension 2: at least 2 exactly over ℚ, at most 2 computed modulo 7 primes (given §1 and `ts_core.py`)" |
| 4 | "not a product": every splitting of 20 has a factor of degree ≤ 10; the space of all regular tensors is the direct sum of the 256 character pieces, which is 0 for `m ≤ 10`, `m ≠ 4, 8`, and `⟨ω₄⟩`, `⟨ω₄²⟩` there; so the statement depends on the twisted zeros for `m ≤ 10` (computed modulo one prime, given G1X-1) and on dimension 1 in degrees 12 and 16. The same for degree 24 (factor of degree ≤ 12, scan to 13) |
| 5 | the constant `−70108146911061867127` depends on the normalisation of `η₂₀` chosen in the file (second LLL vector); the logic of §5 depends on M3-14 |

**Re-runs by the coordinator** (repository root, `python3 -I`): `ts_summary.py`, `ts_new20_exact.py`,
`ts_new20_verify.py`: equal to the saved outputs apart from PARI's stack-size line; last line `# matches`. The
scans, the lifts, `ts_new24_exact.py`, `ts_new24_direct.py`, `ts_new26_direct.py` were NOT re-run by the
coordinator (the sub-agent reports one run of `ts_new24_exact.py` on the final file). The `.npy` files are binary
arrays written by the scripts (AI-generated data; they cannot carry the authorship line). `_ts_rref.so` is not
included: `ts_core.py` compiles `ts_rref.c` when needed.
