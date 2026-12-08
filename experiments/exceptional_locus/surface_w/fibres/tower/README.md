Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `fibres/tower/`: the tower of fibres and the Fermat closure (a remark; a negative result)

**Tier D, a remark: the implication holds, but its hypothesis (3′) is false if Schinzel's Hypothesis H holds (rev010_B FATAL 1), and the points form is circular (review_closure FATAL); it is not a route to a proof.** LEDGER row: "The Fermat closure, a remark (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** review_closure (holds with gaps; the points form FATAL); rev010_B (FATAL 1).

**Changed on integration.** Where this report states the closure as a conditional theorem or a route, `LEDGER.md` (row "The Fermat closure, a remark (surface W)", rev010_B FATAL 1, applied by INT010) and `docs/SURFACE_W.md` §7 replace it; review_closure finding 5 corrects one sentence of the "late finding" (see `reviews/review_closure.md`).

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Programs (each starts with the authorship line): `brute_check.py`, `checks_misc.py`, `fibre_selmer.py`, `ident_check.py`, `killers.py`, `killers2.py`, `level2.py`, `level2_closed.py`, `make_table.py`, `plant_check.py`, `plant_check3.py`, `run_all.py`, `run_big.py`, `run_sample.py`, `sublaws.py`, `sublaws2.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `brute_check.txt`, `killers.txt`, `level2_R13.txt`, `plant_check.txt`, `plant_check3.txt`, `run_R13_G200.txt`, `runbig_14_30.txt`, `runsample_31_80.txt`, `sel_R13_G200.json`, `selbig_14_30_G200.json`, `selsample_31_80_1.json`, `sublaws.txt`, `sublaws2.txt`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/fibres/tower`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
