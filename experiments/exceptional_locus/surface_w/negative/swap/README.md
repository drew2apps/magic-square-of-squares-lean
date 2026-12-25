Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, from the research of 22–23 December 2026 (the report `wildC`). Not checked by a person.

# `negative/swap/`: the swap τ ↔ σ and the Fermat closure (surface W)

**Tier D** (not counted; no census count changes); **not a route.** Supports the row "The swap τ ↔ σ and the Fermat
closure (surface W)" of [LEDGER.md](../../../../../LEDGER.md), section "The surface W, continued", and the sentence of
the row "Negative results (surface W)" that rev_wildC's text replaces: the swap reduction (exact identities), the
closure's weaker hypothesis (3″), and the pseudosquare sketch that (3″) is expected to be false under Hypothesis H.
The review is [reviews/review_rev_wildc.md](../../../../../reviews/review_rev_wildc.md); its programs (certified
factorizations, the five-class test) are in [reviews/checks/rev_wildc/](../../../../../reviews/checks/rev_wildc/README.md);
the report, with the review's texts, is
[history/surface_w_2026-12-23/negative/swap/wildC.md](../../../../../history/surface_w_2026-12-23/negative/swap/wildC.md).
**Read with the review:** `a2lawBlib.kernels` trial-divides only to 10⁶ and drops composite cofactors, so the
"B-kernel" counts of `a2pseudo.py` are upper bounds; with full factorizations `q = 130841` lies in the B-kernel on 1
of the 134 fibres, not 8 (rev_wildC MUST 1, `r5_wildC8.py`).
The research folder `wildC/`, changed only by a first line "Written with Claude (an AI model)" where a program had
none and by machine paths made relative (run every program from here; `a2lib.py` and `a2good.py` import the
repository's `history/surface_w_2026-12-08/fibre_laws/`). Needs `cypari2` and `sympy`.

## Rerun (from this folder; times on 2 shared cores, 23 December 2026)

| Command | Time | Output |
|---|---|---|
| `python3 -I swap_sym.py` | 1 s | the swap identities and the classes of the degenerate points: for `τ = 1, i, 1 + i` the four forms and `Z1Z2`, `Z3Z4` |
| `python3 -I a2pseudo.py` | under a second | `q = 130841`, then the 8 fibres `t = 24, 34, 72, 76, 88, 170, 210, 268` that `a2pseudo.py` lists as in the B-kernel, each with the killing prime of `(1, q)` (101 to 173); with full factorizations only `t = 170` stays (rev_wildC MUST 1) |
| `python3 -I a2lawB_adv2.py`, `python3 -I a2resid.py …` | minutes to hours (not rerun here) | `a2lawB_adv2.log`, `a2resid_big.log` (not reviewed: the A″ residual densities) |

| File | What (from the report's own list) |
|---|---|
| `swap_sym.py` | exact swap identities, classes of the degenerate points of both fibrations, `a² + b² = 2N²` |
| `aprime_resid.py`, `aprime_resid2.py` | densities of (D1), T′, parity for A′ (`σ` up to 10⁶–10⁷) |
| `a2lib.py`, `a2resid.py`, `a2resid_big.log` | the A″ residual under the proved bad-prime lemmas (not reviewed) |
| `a2good.py`, `a2tail.py` | good-prime closure of A″ on residual `σ` |
| `a2lawBlib.py`, `a2lawB.py`, `a2lawB_fam.py`, `a2lawB_adv.py`, `a2lawB_adv2.py`, `a2lawB_adv2.log` | law B stress tests (counts are upper bounds, above) |
| `a2pseudo.py` | the pseudosquare mechanism (C21) |
| `a2control.py`, `NOTE_controls.txt` | control against the repository's `τ = 180 + 143i` facts |
