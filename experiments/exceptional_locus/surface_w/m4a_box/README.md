Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, from the research of 22–23 December 2026 (the report `b3box`). Not checked by a person.

# `m4a_box/`: the M4a box (surface W)

**Tier D** (not counted; no census count changes); **it closes no fibre.** Supports the row "The M4a box (surface W)" of
[LEDGER.md](../../../../LEDGER.md), section "The surface W, continued": the box form of a "Theorem 108-M4a" for the
non-CM factor `M4a` of the degenerate class cover, exact over `ℚ(i)(t)`; the per-fibre lattice and box; the coverage of
the 64 fibres with `r ≤ 40` on which both CM root numbers are +1 (a route available on 51, none closed, 7 of them in the scope of the written reduction; the other 60 unclosed fibres with `r ≤ 40` were not examined). The review is
[reviews/review_rev_b3box.md](../../../../reviews/review_rev_b3box.md); the reviewer's own uniform results (the 2-primary
torsion and the 2-saturation for every `τ`, the exceptional set `E` closed for every `τ`) are its programs in
[reviews/checks/rev_b3box/](../../../../reviews/checks/rev_b3box/README.md); the report, with the review's texts, is
[history/surface_w_2026-12-23/m4a_box/b3box.md](../../../../history/surface_w_2026-12-23/m4a_box/b3box.md).
The research folder `b3box/`, changed only by a first line "Written with Claude (an AI model)" where a program had none
and by machine paths made relative (run every program from here); it imports the closed forms through
`../parity/inputs/cf46.py`, so first run `cd ../parity/inputs && python3 -I sym46.py && python3 -I sym46b.py`. Not copied:
the first versions and debugging scripts the report marks superseded (`psi_test.py`, `t*.py` except `t13.py`), a report
backup, two empty files. Needs `cypari2` and `sympy`.

## Rerun (from this folder; times on 2 shared cores, 23 December 2026)

| Command | Time | Output |
|---|---|---|
| `python3 -I qt_box.py 3` | 2 s | equal to `qt_box_K3.log` up to the timings (the uniform box over `ℚ(i)(t)`, `\|α\|, \|β\| ≤ 3`) |
| `python3 -I qt_box.py 5`, `python3 -I qt_box.py 7` | minutes (not rerun here) | `qt_box_K5.log`, `qt_box_K7.log` (`\|α\|, \|β\| ≤ 7`: identically real only the two degenerate classes) |
| `python3 -I cov.py` | under a second | the coverage counts of the row: `any M4a twist rank 1 34`, `M6 rank mu-1 37`, `M4a or M6 51`, `M4a one twist rank 1 … 27`, `neither 13`, `M4a both twists rank 1 … 7` (reads `../parity/inputs/`; "route available", none closed) |
| `python3 -I job1.py r40 11 600 out.jsonl` | hours (not rerun here) | `box_r40.jsonl`, `box_r40.log` (per fibre: index of `G_±`, `H` and `K`-saturation, the exact box); likewise `box_41_60`, `box_k1`, `box_rand`; `summ1.py` summarises |
| `python3 -I eset.py 3+2,4+1,…` | seconds per fibre (not rerun here) | `eset.log` (the exceptional set per fibre; the reviewer's uniform closure replaces it, M6) |

| File | What (from the report's own list) |
|---|---|
| `b3lib.py` | the pieces, Connell models, `K`-isomorphisms to `M`, `G_±`, torsion over `K` |
| `job1.py`, `box_r40.jsonl`, `box_41_60.jsonl`, `box_k1.jsonl`, `box_rand.jsonl` (with `.log`), `summ1.py`, `fib_r40.txt` | per fibre: index of `G_±`, `H` and `K`-saturation, exact box with real-point and square tests |
| `qt_box.py`, `qt_box_K{3,5,7}.log` | exact box uniformly over `ℚ(i)(t)`, full lattice |
| `eset.py`, `eset.log`, `t13.py` | the exceptional set `E` exactly per fibre; a check of its `K`-points |
| `conn.py`, `conn_test.jsonl`, `bcheck.py`, `bscan.py`, `bscan.log` | connector `ℚ`-models and ranks; `B_AB`, `B_AC` at `K`-points |
| `sgn.py`, `eq2.py`, `sgn6.py` | involution signs; ranks of `E″` |
| `cov.py` | coverage of the 64 fibres |
