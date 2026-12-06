Written by an AI model (I25, the integrator of release 0.8.5), not read by a person. 4 December 2026 (UTC).

# No uniform 2-descent family found (tier D, unreviewed; a timeboxed search, not a theorem): a negative result with a measured closure share

`UNIFORM_NOTE.md` (the round-23 session, 4 December 2026; second intake of that day, `SHA256SUMS` verified): a
timeboxed attempt to find an explicit infinite family of admissible ratios on which 2-descent proves rank 0 for one of
the four generic-rank-0 quotients `E_08`, `E_LU`, `E′`, `E″` uniformly. **None was found.** What it measured (one
program, PARI's `ellrank` 2-descent upper bounds; some runs on `E′`, `E″` ran out of memory, so only the lower ends
are firm): the share of admissible ratios that 2-descent on these four quotients closes is 0.58 on every admissible
ratio with `m < 60` (114 of 198) and **at least about 0.42 in every random sample** up to `m = 2·10⁵` (0.47 for
`m ∈ [10³, 2·10³)`; 0.42 to 0.68 for `[10⁴, 2·10⁴)`; 0.42 to 0.85 for `[10⁵, 2·10⁵)`, 120 ratios each). It cannot reach
1: about 1/16 of the ratios have all four root numbers −1 (`../parity_barrier/`), and a uniform family would need
Schinzel-type control of the factorisations of `m`, `n`, `m ± n`, `m² + n²`.

Labels: the measured share and the negative result are **new** to the repository (one program; not a theorem); the
reason it cannot reach 1 **extends** `../parity_barrier/` and `../e08_selmer/NOTE_4DEC_PART3.md` §2 (no one-prime
family forces `dim Sel² = 2`). Nothing here closes a row or changes a count; "closed" in the note means "some
quotient has 2-descent upper bound 0", which is a rank-0 closure of the ratio only together with the torsion step of
the census (`scripts/g1_full/global.py`).

Files: `UNIFORM_NOTE.md`; `selscan.gp`/`.out` (every admissible ratio, stopped at `m = 60`), `selsamp3.gp` …
`selsamp5.gp` and `.out` (random samples), `redo.gp`/`redo.out` (partial rerun with a larger stack), `summary.py` and
`closure_summary.txt`, `formula.gp` (copy of `../parity_barrier/formula.gp`), `SHA256SUMS` (every file of this folder;
`sha256sum -c SHA256SUMS` passes): the line of `UNIFORM_NOTE.md` was **updated at integration** (after the bracket
`[I25/REF25 …]`; the received file's sha256 begins `91fd001fe41e32dd`), and the line of this `README.md` was **added
at integration**; the other lines are as received. Outputs and `SHA256SUMS`
cannot carry the AI-written line; they were written by the session's programs. Run: `gp -q FILE.gp < /dev/null` (not
rerun here) and `python3 -I -B summary.py` from this folder (rerun by I25: output identical to
`closure_summary.txt`).
