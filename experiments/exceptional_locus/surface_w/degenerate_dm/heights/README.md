Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `degenerate_dm/heights/`: heights on the degenerate class (`heights.md` and its programs)

**Tier D.** LEDGER row: "R3c, Theorem 108 and Theorem 108-ρ (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** review_r3c (its finding 1 is applied in `heights.md`, marked).

**What would falsify it; controls.** See the notes in this folder and the review named above.

## Files

- Notes: `heights.md`.
- Programs (each starts with the authorship line): `ginf.py`, `step1_copy.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `ghat.json`, `taus.txt`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/degenerate_dm/heights`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. 
