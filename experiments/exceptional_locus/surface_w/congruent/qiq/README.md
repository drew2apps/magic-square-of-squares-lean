Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `congruent/qiq/`: Theorem E1234 and the quotients over Q(i)

**Tier D. The six-quotient filter H is not established (a negative result: `E′_1234` blind on (1, 1); the rest blocked by `Ш[2]` over `ℚ(i)`).** LEDGER row: "Theorem E1234 (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** rev010_B: holds with gaps.

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Notes: `table48.md`.
- Programs (each starts with the authorship line): `qiq_lib.py`, `sel2.py`, `step11_c1.py`, `step12_kill_scan.py`, `step12b_kill_scan_D1.py`, `step12c_small.py`, `step13b_verify.py`, `step1_verify.py`, `step1b_jac.py`, `step1c_split.py`, `step1d_curveS.py`, `step1e_sym.py`, `step3_e34.py`, `step3b_points.py`, `step3e_e1234.py`, `step3f_e1234_points.py`, `step4d_queue.py`, `step5_sample.py`, `step5b_classify.py`, `step7_odd.py`, `step7b_non11.py`, `step8_sel2.py`, `step8b_parity.py`, `step9_points.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `kt_isog.jsonl`, `sel2_wminus.json`, `step12_kill_scan.json`, `step12b_kill_scan_D1.json`, `step3_e34.json`, `step3_e34_e1234.json`, `step5_sample.jsonl`, `survivors48.json`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/congruent/qiq`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
