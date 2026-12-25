Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, from the research of 22–23 December 2026 (the reports `b1_108f` and `p2proof`). Not checked by a person.

# `degenerate_f/`: Theorem 108-f and Theorem P2 (surface W)

**Tier D** (not counted; no census count changes). Supports the row "Theorem 108-f and Theorem P2 (surface W)" of
[LEDGER.md](../../../../LEDGER.md), section "The surface W, continued": the class `f = 1` of `F_τ` through `E_e0` (the
K = 8 box over `ℚ(t)`, the transport to Theorem 108-sym's functions, the threshold, the per-fibre hypothesis), and in
`p2/` the local sup at 2 (Theorem P2) with its informative points. The review is
[reviews/review_rev_108f.md](../../../../reviews/review_rev_108f.md), its programs
[reviews/checks/rev_108f/](../../../../reviews/checks/rev_108f/README.md) (its own points, box cases, F6 subdivision,
`tors151.py`: `elltors` on the 151 fibres); the reports, with the review's texts, are in
[history/surface_w_2026-12-23/degenerate_f/](../../../../history/surface_w_2026-12-23/README.md).

The research folders `b1/` (this folder) and `p2proof/` (`p2/`), changed only by a first line "Written with Claude (an
AI model)" where a program had none and by machine paths made relative (run every program from its own folder; the
archimedean bounds are imported from `../degenerate_sym/`). Not copied: the B2 census of `b1_108f` (`census49.py`,
`censsumm.py` and its 1.9 MB output: not reviewed, no row) and a test file. Needs `cypari2`, `sympy`, `python-flint`.

## Rerun (from this folder; times on 2 shared cores, 23 December 2026)

| Command | Time | Output |
|---|---|---|
| `python3 -I boxf_qt.py 3` | 3 s | rewrites `boxf_qt_K3.json`, equal to the committed file (the box with `\|Re α\|, \|Im α\| ≤ 3`) |
| `python3 -I boxf_qt.py 8` | about 9 minutes (561 s in `boxf_qt_K8.log`) | `boxf_qt_K8.json`, `boxf_qt_K8.log`: 1,156 cases, identically real only the 8 degenerate points, no rational root `t > 1` (not rerun here) |
| `python3 -I cert_f.py` | 31 s | equal to `cert_f.log` (Proposition F6; the review's own subdivision gives 340.1, hence "margin > 340") |
| `python3 -I transport_test.py 2+1 4+1` | 1 s | the values of the f-side functions at the degenerate points (Lemmas F2–F4) |
| `python3 -I fibres_f.py 40 out.jsonl` | minutes (PARI `ellrank` on 331 fibres; not rerun here) | `fibres_f_r40.jsonl` (331 lines; the hypothesis on the 151 rank-1 `E_e0` fibres); `fibres_f.py 26` gives `fibres_f_r26.jsonl` |
| `python3 -I realsieve.py 3000 3+2 4+3 …` | minutes (not rerun here) | `realsieve_B3000.log` (only degenerate `σ` on 14 fibres) |
| `cd p2 && python3 -I goodmodel.py` | 1 s | equal to `goodmodel.log` (the good model over the degree-8 field) |
| `cd p2 && python3 -I check_b1.py`, then `python3 -I check_b1b.py` | 1 s each | `check_b1.py`: `28/38 agree` (the 10 others are the 5 points where B1's `lindep` fit failed); `check_b1b.py` refits those with the predicted log 2 coefficient: all agree, error ≤ 1e-11 |
| `cd p2 && python3 -I batch.py …`, `sheet.py`, `probe_z8.py`, `big.py` | minutes to an hour each (not rerun here) | `batch1.log`, `batch2.log`, `sheet.log`, `z8.log`, `big.log` (the informative points of `p2proof` §3) |

| File | What (from the reports' own lists) |
|---|---|
| `fside.py`, `fside_id.py`, `fside_id2.py`, `fside_real.py` | `D_f`, its map to `E_e0`, the degenerate images, the per-fibre reality test |
| `boxf_qt.py`, `boxf_qt_K{1,3,8}.json`, `boxf_qt_K8.log` | the exact box over `ℚ(t)` and the identities of Lemma F1 |
| `realsieve.py`, `realsieve_B3000.log` | real-point sieve, box 3000 |
| `transport_test.py`, `p2probe.py` | Lemmas F2–F4; `p = 2` values at the degenerate points |
| `p2vertex.py`, `p2probe3.py`, `p2probe3_*.log`, `p2probe4.py`, `p2conic2.py` | `p = 2` values at the depth-0 points and at informative points (fields of degree 4 to 16) |
| `cert_f.py`, `cert_f.log` | Proposition F6 (ball arithmetic with Theorem 108-sym's bound functions) |
| `fibres_f.py`, `fibres_f.log`, `fibres_f40.log`, `fibres_f_r26.jsonl`, `fibres_f_r40.jsonl` | per-fibre hypotheses and closure inequality, `r ≤ 26` and `r ≤ 40` |
| `p2/goodmodel.py`, `goodmodel.gp`, `goodmodel.log` | good model of `W² = U³ − 4U` over the degree-8 field; the centre `c` of `ξ_X` |
| `p2/center.py`, `center8.py` | 2-adic distance from `c` to `ℚ_2(i)`; `ℤ[ζ8]` classes |
| `p2/probe_qi.py`, `findm.py`, `findm2.py`, `batch.py`, `batch1.log`, `batch2.log`, `probe_2_1_a.log`, `summ.py` | informative points with `X ∈ ℚ(i)`; predictions; summaries |
| `p2/sheet.py`, `sheet.log` | the other sheet `(X, −w)`: sign test |
| `p2/probe_z8.py`, `z8.log` | points with `X ∈ ℚ(ζ8)` (degree 32): non-integer log 2 coefficients |
| `p2/big.py`, `big.log` | the fibre `16+i` (`v = 7`) |
| `p2/check_b1.py`, `check_b1b.py` | B1's rational-`X` values against Lemma P2-5 |
