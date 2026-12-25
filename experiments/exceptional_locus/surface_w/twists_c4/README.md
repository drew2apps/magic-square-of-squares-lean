Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, from the research of 22–23 December 2026 (the report `c4_and_108fk`). Not checked by a person.

# `twists_c4/`: Theorem C4 and Theorem 108-f^k on the twisted surfaces `W_k` (surface W)

**Tier D** (not counted; no census count changes); **they do not prove the corner law.** Supports the rows "Theorem C4
(surface W)" and "Theorem 108-f^k (surface W)" of [LEDGER.md](../../../../LEDGER.md), section "The surface W,
continued": the forced Cassels–Tate pair on `E_core(s1s2k)` (Cassels' formula, its local factors, the finite check at
`q = 3, 5, 7`) and the transport of Theorem 108-f to `W_k` (the `k`-free box over `ℚ(u)`, the threshold, the per-fibre
hypothesis (H′_k), the e-side ranks). The review is [reviews/review_rev_c4k.md](../../../../reviews/review_rev_c4k.md),
with its own Selmer groups and Cassels formula, its box and threshold, in
[reviews/checks/rev_c4k/](../../../../reviews/checks/rev_c4k/README.md); the report, with the review's texts, is
[history/surface_w_2026-12-23/twists_c4/c4_and_108fk.md](../../../../history/surface_w_2026-12-23/twists_c4/c4_and_108fk.md).
The research folder `c4k/`, changed only by a first line "Written with Claude (an AI model)" where a program had none
and by machine paths made relative (run every program from here; the archimedean bounds come from `../degenerate_sym/`).
Not copied: an index-convention test the report lists (`test1.py`, `test2.py`; the review's `t_conv.py` replaces it), a
debugging script and a profile. Needs `cypari2`, `sympy`, `python-flint`.

**The review's MUST 1 on the check `c4check.py`:** it evaluates Cassels' formula only at `p | k` and `q ∈ {3, 5, 7}`
(it assumes step (3)); the formula at every place that can contribute is `allq.py` (9 fibres) and the review's
`c4test.py` (457 fibres). **Its SHOULD 6:** `cert_fk17.log` was not written by the committed `cert_fk.py` (its labels
say "p2 allowance L + log 2" and lack "KMIN"); `cert_fk17_rerun.log` is the committed code's output, rerun here by
INT094 (exit 0, 5 s): the same margins to every printed digit, with the labels "KMIN 17" and "L + 2 log 2".

## Rerun (from this folder; times on 2 shared cores, 23 December 2026)

| Command | Time | Output |
|---|---|---|
| `python3 -I c4check.py 17 2 30 3 60` | 5 s | the C4 checks on the fibres of `k = 17` with `r ≤ 30`: every line `CT=prod`, `loc-ok`, `jac-ok`; `counterexamples: []` |
| `bash runA.sh` | about 25 minutes (15 `k`, up to 100 s each; not rerun here) | `runA.out` (the 2,265 fibre tests of the row) |
| `python3 -I smallq.py` | under a second | `q 3, 5, 7 … configs with no good point: []` (step (3) at the small primes) |
| `python3 -I allq.py` | 1 s | `nontrivial local terms at q not dividing k: []` on the 9 fibres |
| `python3 -I cert_fk.py 17` | 5 s | equal to `cert_fk17_rerun.log` (Proposition B4: margins SR 490.7, G 260.7, LR 850.7 at `T = 72.5`) |
| `python3 -I f1check.py 17 5` | 1 s | Lemma F1 at `N′ = N√k`, exact over `ℚ(i, √k)`, on 5 fibres: each identity `True` (the entries `False` are the alternatives with the other sign). `f1check.log` was written by an earlier version of the program (another list of 8 fibres, and one more printed value per line, `x((1+i)G)`), so it is not byte-equal to a rerun; on the fibres both list the identities agree |
| `python3 -I boxu_qt.py 20` | under a second | rewrites `boxu_qt_20.json`, equal to the committed file (the `k`-free box over `ℚ(u)`, `N(μ) < 20`: rational roots only `±1`); `boxu_qt.py 145` takes minutes (the review's own box, 260 cases, took 515 s) and gives `boxu_qt_145.json` |
| `bash runB.sh`, `bash runE.sh`, `bash runF.sh` | about an hour each (not rerun here) | `runB.out` and `boxk_qt_k*_20.json` (the box in `W_k`'s parameter for 12 `k`); `runE.out`, `eside_k*_r2-40.jsonl` (e-side ranks); `runF.out`, `fibres_fk_k*_r2-40.jsonl` ((H′_k) per fibre); `union.py` and `summF.py` give the table of the row |

| File | What (from the report's own list) |
|---|---|
| `ct.py` | fibres of `W_k`; Cassels' formula (conics, tangent forms, `p`-adic local points, Hilbert symbols) |
| `c4check.py`, `runA.sh`, `runA.out`, `run67609.out` | Theorem C4 checks on 15 `k` (formula at `p \| k` and `q ≤ 7`, explicit local factor, Jacobi symbols, PARI) |
| `smallq.py`, `allq.py` | the finite check at `q = 3, 5, 7`; local factors at all `q < 3000` on 9 fibres |
| `boxu_qt.py`, `boxu_qt_{20,50,145}.json` | the `k`-free exact box over `ℚ(u)` (Proposition B5) |
| `boxk_qt.py`, `pis.txt`, `runB.sh`, `runB.out`, `boxk_qt_k*_20.json` | the same box in `W_k`'s parameter `t` for 12 `k` |
| `cert_fk.py`, `cert_fk17.log`, `cert_fk17_rerun.log`, `cert_fkT.log` | Proposition B4 (`T = 72.5`; `T = 10, 15, 7.5`) |
| `fibres_fk.py`, `runF.sh`, `runF.out`, `fibres_fk_k*_r2-40.jsonl`, `summF.py`, `f13.py`, `f13_k977_e3.jsonl` | the per-fibre hypothesis (H′_k) |
| `perfib_c0.py`, `hgt.py`, `hcheck.py` | the per-fibre closure inequality; checks of the height lower bound |
| `eside.py`, `runE.sh`, `runE.out`, `eside_k*_r2-40.jsonl`, `union.py` | e-side ranks, C4 fibres, the union for class 1 |
| `fsieve.py`, `fsieve_B3000.log` | a direct search for class-`f = 1` points `σ` (falsifier), with a control on W |
| `f1check.py`, `f1check.log` | Lemma F1 at `N′ = N√k` |
| `fsel.py` | f-side Selmer screening (a remark) |
