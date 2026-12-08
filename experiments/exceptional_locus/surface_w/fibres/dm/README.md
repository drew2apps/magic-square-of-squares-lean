Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `fibres/dm/`: Demjanenko–Manin on the 14 fibres that needed it

**Tier D (computed); all 14 fibres are census ratios already closed (no count changes).** LEDGER row: "The fibres `F_τ` (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** not reviewed.

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Notes: `summary_table.md`.
- Programs (each starts with the authorship line): `check_census_id.py`, `dm_controls.py`, `dm_fibre.py`, `e12_lvalue.py`, `er_rank0.py`, `generator.py`, `index_bound.py`, `iso1310.py`, `lrank1310.py`, `mw.py`, `planted_h12.py`, `rank_exact_e1.py`, `rank_exact_routes.py`, `rank_isog.py`, `rank_isog_1310.py`, `ranks2.py`, `ranks3.py`, `ranks_h.py`, `routes.py`, `routes2.py`, `section.py`, `summary.py`, `wdm2.py`, `wdm3.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `dm_controls.txt`, `dm_fibre.json`, `e12_lvalue.json`, `epc1310_effort.txt`, `er_rank0.json`, `generator.log`, `mw.json`, `planted_h12.log`, `planted_h12_more.log`, `rank_exact_e1.json`, `rank_exact_routes.json`, `rank_isog.json`, `rank_isog_part.json`, `ranks2.json`, `ranks3.json`, `ranks_h.json`, `wdm2.json`, `wdm3.json`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/fibres/dm`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
