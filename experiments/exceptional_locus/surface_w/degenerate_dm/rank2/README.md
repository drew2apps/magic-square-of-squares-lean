Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `degenerate_dm/rank2/`: rank two: the identity and the census

**Tier D (computed; conditional on the `C0*` estimate). No finiteness statement.** LEDGER row: "Rank two (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** none.

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Notes: `rank2_table.md`.
- Programs (each starts with the authorship line): `batch.sh`, `batch_class.sh`, `cert.py`, `cert_posctl.py`, `chain.sh`, `chain2.sh`, `chain3.sh`, `chain5.sh`, `check_kappa.py`, `check_partner.py`, `enum2.py`, `make_table.py`, `phase_dist.py`, `r2core.py`, `r2ctx.py`, `ranks.py`, `run_class.py`, `run_fibre.py`, `step1_struct.py`, `test_enum.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `batch_L100_nocert_partial.jsonl`, `batch_L100_r22rest2_cert.jsonl`, `batch_L100_r22rest_cert.jsonl`, `batch_L100_r23_40_cert.jsonl`, `batch_L333_r22_cert.jsonl`, `batch_class_L60.jsonl`, `rank2_classes_args.txt`, `rank2_classes_survivors.json`, `rank2_fibres_r40.txt`, `rank2_r22.txt`, `rank2_r22_rest2.txt`, `rank2_r23_40.txt`, `ranks_r40.jsonl`, `robust_scale10_L30.jsonl`, `step1_identity.jsonl`, `validate_box200.jsonl`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/degenerate_dm/rank2`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
