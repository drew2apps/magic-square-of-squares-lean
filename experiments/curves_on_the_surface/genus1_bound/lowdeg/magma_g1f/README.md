Written with Claude (an AI model) for this project (agent g1f).

# Magma requests of g1f (2 December 2026, UTC)

Public Magma calculator (V2.29-10), sent from the owner's computer by `ask.py` (the owner's client for the public calculator, outside the repository) under the shared
lease (`magma_lease.py`, tag g1f), one request at a time, at least 60 s apart. `g1f_raw.txt` here is the verbatim
transcript (13 requests; its first line, an authorship note, was added afterwards). Every request file listed below is
contained verbatim in the transcript (checked by string search). Externally trusted: the Gröbner bases are Magma's;
only the printed verdicts are recorded.

Purpose: a second program, after REFG1B's SymPy computation, for the 9 quintic configuration classes that g1c's list
lost (REFG1B finding M1; `../refg1b_m9/orig_configs_d5_missing9.json`, = v3 minus v2 by `../d5_crossref.py`).

| time (UTC) | request | what | verdict |
|---|---|---|---|
| 00:35:48 | `g1f_ctrl.m` (`gen_g1f_requests.py`) | control of G1C's generator in degree 5, evaluation only: configuration T(0:0:1), T2(0:1:0), T2(0:1:1), T2(0:1:-1) with the explicit degenerate solution `(q/3)^2 (0, t, 1)`, `q = t^2 + 2t + 3`, `lam = -1` | positive control: 0 of 58 equations nonzero; negative controls (`alpha + t^5`; `lam = 2`): 29 and 12 nonzero. Same as the local replica `ctrl_local.py` |
| 00:38:04 | `g1f_m9_0.m` | REFG1B #1 with G1C's generator unchanged (= block 0 of REFG1B's `missing9_magma_NOT_SENT.m`) | time limit (60 s) |
| 00:41:40 | `../sqrt_enc/g1f_sq_0.m` | REFG1B #1, "square-root" encoding (`sqrt_enc.py`) | time limit |
| 00:50:17 | `../sqrt_enc/g1f_sqr_0.m` | the same with the row ideals' Gröbner bases added | time limit |
| 00:58:22 … 01:07:30 | `../prop/g1f_pr_k.m`, k = 0, 1, 3, 6, 7, 8, 2, 4, 5 (in this order) | REFG1B #k+1, G1C's generator strengthened by automatically derived vanishing orders (`../prop/gen_prop.py`) | **unit** before the rank saturation, all nine (0.14–2.67 s) |

So all 9 classes give the unit ideal in Magma, one configuration per request. The requests `g1f_m9_1..8.m`,
`g1f_sq_1..8.m` were prepared and copied to the Mac but never sent.

The derived orders (`gen_prop.py`): at an odd point `p_k` over a special point `P_k`, a line through `P_k` has order
`>= 1` (odd) if it is odd there and `>= 2` (even) otherwise; any line through `P_k` is a linear combination of any two
others, so its order is at least the smaller of theirs; orders are rounded up to their parity and the rule iterated.
This only adds consequences of the configuration's own conditions, so a unit ideal still excludes the configuration.
`../prop/prop_selftest.py`: soundness on 209936 random local maps, tightness (the derived orders are attained) at all
212 odd points of the 48 + 9 configurations, negative control (a wrong rule) detected. After the requests were sent,
`gen_prop.py` was extended (type S points; a `raw` mode); for the 9 configurations it produces the same system (the
Rabinowitsch factor is written as a product `nz` that equals `c2*c3*c4` when there is no S point).
