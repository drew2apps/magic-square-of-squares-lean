Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, from the research of 22–23 December 2026 (the report `c0sym` and its fixed version 2). Not checked by a person.

# `degenerate_sym/`: Theorem 108-sym (surface W)

**Tier D** (not counted; no census count changes). Supports the row "Theorem 108-sym (surface W)" of
[LEDGER.md](../../../../LEDGER.md), section "The surface W, continued": on every primitive fibre with
`E_n(ℚ(i)) = ℤ[i]G + E[2]` the degenerate class is the 8 degenerate points, with the archimedean bound in closed form
in `ρ` (Lemmas R_r, SR, G, LR), compared with the threshold on 1,300 `ρ`-balls. The review is
[reviews/review_rev_c0sym.md](../../../../reviews/review_rev_c0sym.md), its programs (among them the independent
certifier `mycert.py`) [reviews/checks/rev_c0sym/](../../../../reviews/checks/rev_c0sym/README.md); the reports are in
[history/surface_w_2026-12-23/degenerate_sym/](../../../../history/surface_w_2026-12-23/README.md).

These are the programs of the fixed version 2 (the research folder `c0sym/v2/`), with the review's MUST-3 applied in
`largerho.py` (the tail of `Aser` starts at `k = K`). Changed here only: a first line "Written with Claude (an AI
model)" where a program had none, machine paths made relative to this folder (run every program from here), and in
`xcheck_repo.py` the folder of the repository's `heights/ginf.py` put on `sys.path` as an absolute path (a relative
`'.'` stays cached for the first folder). `classes/allclass_sym.py` is here only because `degenerate_f/fibres_f.py`
executes its first part (the function `Xsym`); its own driver, the closure of the 575 rank-one classes, was computed
after the review and is **not reviewed** (no row; its inputs are not copied). Needs `python-flint` (arb), `sympy`,
`cypari2` (pinned in `requirements.txt`).

## Rerun (from this folder; times on 2 shared cores, 23 December 2026)

| Command | Time | Output |
|---|---|---|
| `sh run_all.sh` | 29 s | rewrites `logs/xcheck_repo.log`, `lemma_s_check.log`, `check_sr.log`, `check_lr.log`, `check_zform.log`, `cert_SR.log`, `cert_LR.log`, `cert_G.log`, `envelope_G.log`, `fibres108_sym.log`: all ten equal to the committed files (rerun by INT094, exit 0) |
| `python3 -I check_lemmaN.py` | 1 s | last line `(2) 6 rho x 2 c x 16 points: mismatches = 0 ...` (Lemma N for every `ρ`, MUST-4) |
| `python3 -I tails_v2.py` | under a second | equal to `logs/tails_v2.log` (the written tails, SHOULD-2) |

`logs/two_plus_i_onecircle.log` is the output of rev_c0sym's `mycert.py point 3/4 0.7 256` (`reviews/checks/rev_c0sym/`),
the certificate for `2+i` (SHOULD-1), as the research session reran it. `fibres108.jsonl` is the input of
`fibres108_sym.py` (the 108 fibres of Theorem 108).

| File | What (from the report's own list) |
|---|---|
| `geval.py`, `geval_hp.py` | evaluator of `g_∞^(c)` on the lemniscatic curve (double and high precision) |
| `xcheck_repo.py` | `geval` against the repository's `degenerate_dm/heights/ginf.py` |
| `lemma_s_check.py` | Lemma S (`ρ ↔ 1/ρ`) numerically |
| `smallrho.py`, `check_sr.py` | Lemma SR and its certificate (`ρ ≤ 0.1`) |
| `general.py`, `envelope.py` | Lemma G and its envelope (`0.1 ≤ ρ ≤ 0.995`) |
| `largerho.py`, `check_lr.py` | Lemma LR and its certificate (`ρ ≥ 0.891125`) |
| `check_zform.py` | the closed forms of Lemma Z |
| `check_lemmaN.py` | Lemma N for every `ρ` (MUST-4) |
| `tails_v2.py` | the two written tails, term by term (SHOULD-2) |
| `fibres108_sym.py` | the closed-form bound against the 108 certified fibres of Theorem 108 |
| `run_all.sh` | the ten certificates and checks above |
