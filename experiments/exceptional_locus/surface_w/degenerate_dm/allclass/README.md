Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `degenerate_dm/allclass/`: Lemmas AC-A..AC-C and the 575 classes of rank one

**Tier D.** LEDGER row: "Lemmas AC-A..AC-C and the classes of rank one (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** rev010_A: Lemmas hold; census reproduces on samples.

**Changed on integration.** rev010_A SHOULD-4 replaces "575 rank-1 classes closed modulo C0*": 467 of the 575 are closed given Theorem 108-ρ's certified bound and Propositions NA-1..3, the other 108 modulo `C0*` (applied in `LEDGER.md`). This report calls the lemmas A, B, C; here they are AC-A..AC-C (surface W).

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Notes: `allclass_table.md`.
- Programs (each starts with the authorship line): `box_known.py`, `classes_small.py`, `count_pairs.py`, `cover_calib.py`, `cover_hunt.py`, `cover_try.py`, `cover_try2.py`, `deg83.py`, `gen_hunt.py`, `idx_check.py`, `kill_deg16.py`, `kill_more.py`, `kill_quad.py`, `kill_run.py`, `killtest.gp`, `kt_dbg.py`, `kt_orbits.py`, `kt_try.py`, `label_outputs.py`, `make_table.py`, `run_ab.py`, `run_all.py`, `summarize_ab.py`, `viol30.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `box_known.jsonl.xz`, `box_other.jsonl`, `classes_small.log`, `count_pairs.log`, `count_pairs_final.log`, `cover_hunt_sample.jsonl`, `cover_hunt_sample.log`, `cover_hunt_viol.jsonl`, `cubicpts.log`, `deg83.log`, `gen_hunt_box.jsonl`, `gen_hunt_sample.jsonl`, `gen_hunt_viol.jsonl`, `gen_hunt_viol.log`, `kill_deg16.log`, `kill_deg16b.log`, `kill_more.json`, `kill_quad.json`, `kill_quad.log`, `kill_run.log`, `kt_orbits.log`, `run_ab.log`, `run_all.log`, `viol30.json`.
- Compressed by INT010 (`xz -9`; restore with `xz -dk FILE`, which gives the program's output byte for byte): `box_known.jsonl.xz`.

- Exploratory, kept (REF010 S11 listed them as candidates for pruning; they are kept because `REPORT.md` names them): `kt_dbg.py`, `kt_try.py`, `cover_try.py`, `cover_try2.py`: abandoned helpers.
## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/degenerate_dm/allclass`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
