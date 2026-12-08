Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `fibres/`: the fibres F_τ

**Tier D (computed). `F_τ` is the census five-form system at the ratio `|s1 − s2| : |s1 + s2|` (already in the repository); the 14 fibres closed by Demjanenko–Manin are census ratios already closed: no count changes.** LEDGER row: "The fibres `F_τ` (surface W)" in [LEDGER.md](../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../docs/SURFACE_W.md).

**Review.** review_closure checked the identifications (finding 7e); the DM fibres are not reviewed.

**What would falsify it; controls.** See the notes in this folder and the review named above.

## Files

- Notes: `NOTE2.md`.
- Programs (each starts with the authorship line): `fibres.py`, `fibres2.py`, `jinv.py`, `ranks1.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `fibres.json`.
- Subfolders: `dm/`, `tower/` (the same conventions).

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/fibres`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. 

| Program | What | Command (from this folder) | Time |
|---|---|---|---|
| `fibres2.py` | the 37 fibres `r ≤ 13` and their quotients (output `fibres.json`) | `python3 -I -B fibres2.py` | minutes (PARI) |
| `ranks1.py`, `jinv.py`, `fibres.py` | ranks and j-invariants of the quotients; the first version | `python3 -I -B ranks1.py` | minutes |
