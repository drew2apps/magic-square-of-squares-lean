Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0. Not checked by a person.

# `reviews/checks/rev010a/`: the programs of the review rev010_A

The report is [../../review_rev010a.md](../../review_rev010a.md) (verdict: no FATAL; NA-1..3 hold; Theorem 108 and Theorem 108-ρ hold with gaps; Lemmas A–C hold; 467 of the 575 classes closed given Theorem 108-ρ); what it checks is in `LEDGER.md`, section "The surface W", and `experiments/exceptional_locus/surface_w/`. These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in their paths: the absolute paths of the reviewer's work folder and of the research folders are now relative to this folder (run each from here). The programs that the report cites, and the outputs under 100 KB (JSON) or 200 KB (text) that it cites, are committed; the report's "Scripts" section says what each does and how it was run. No CI job runs them.

Files: `agg_check.py`, `agree_test.py`, `allclass_U.py`, `allclass_U_out.txt` (added by INT010), `box_check.py`, `contain_test.py`, `disc_L.py`, `gen_check.py`, `m0_check.py`, `my_ginf.py`, `p2_12_5_A.log`, `p2choices.py`, `p2global.py`, `rerun_fibres.jsonl`, `rerun_fibres.py`, `rerun_rho.jsonl`, `rerun_rho.py`, `sample_rho.py`, `sym_check.py`, `t_sym.py`.

[REF010 M3, applied by INT010:] `allclass_U.py`, `box_check.py` and `gen_check.py` read outputs that are committed compressed: first run `xz -dk experiments/exceptional_locus/surface_w/degenerate_dm/allclass/box_known.jsonl.xz` (and, for `gen_check.py`/`box_check.py`, the other `.xz` files they name), then `python3 -I allclass_U.py` from this folder. It prints "classes 574 with rho* in [0.06, 0.891125]: 466 outside: 108" and "NOT covered: 0"; with the hunted class (1047+644i, 17) that is the 467 of 575 of `LEDGER.md` (rerun by REF010, 8 December 2026).

`allclass_U_out.txt` is that output, rerun by INT010 on the integration tree (8 December 2026; under a second, after `xz -dk`; the decompressed file was removed afterwards): "classes 574 with rho* in [0.06, 0.891125]: 466  outside: 108", "NOT covered: 0".
