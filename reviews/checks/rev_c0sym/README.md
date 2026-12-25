Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `reviews/checks/rev_c0sym/`: the programs of the review rev_c0sym

The report is [../../review_rev_c0sym.md](../../review_rev_c0sym.md) (verdict: Theorem 108-sym (surface W): holds with gaps (MUST-1..4, SHOULD-1..6, applied)); what it checks is the row(s) Theorem 108-sym (surface W) of
`LEDGER.md`, section "The surface W, continued" (tier D), and the programs in `experiments/exceptional_locus/surface_w/`.
These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in two
ways: a first line "Written with Claude (an AI model) …" where a program had none, and the absolute paths of the
reviewer's work folder and of the research folders made relative to this folder (run each from here; a folder that is
not in the repository is written `<workspace>/…`). Outputs are copied byte for byte; pickled and binary caches and files
over 500 KB are not committed. No CI job runs them.

The independent certifier `mycert.py` (modes `sr N`, `range lo hi N r ntheta`, `lr N`, `point rho r ntheta`; `mycert_2pi_r085.log` failed by design: r = 0.85 is outside the series radius) and its logs; `ev.py`, the reviewer's evaluator; `t_struct.py`, Lemmas N, S0, T, K; `v1_bound.py`, the counterexample hunt. `cmp_geval.py` and `tails.py` ran the research's first version of the programs for comparison; that version (`<workspace>/next/c0sym`, the paths they keep) is not in the repository: the committed version 2 in `experiments/exceptional_locus/surface_w/degenerate_sym/` differs from it only in the tail of `largerho.Aser` (MUST-3) and in `sys.path`. Not copied: `r3c_copy/`, the reviewer's re-run of review_r3c's box, which is `reviews/checks/r3c/` (same summary hash).

Files: `cmp_geval.py`, `ev.py`, `mycert.py`, `mycert_2pi_r07.log`, `mycert_2pi_r085.log`, `mycert_4pi.log`, `mycert_lr.log`, `mycert_mid.log`, `mycert_sr.log`, `t_struct.py`, `tails.py`, `v1.log`, `v1_bound.py`.
