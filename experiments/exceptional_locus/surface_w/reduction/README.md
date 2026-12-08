Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `reduction/`: the surface W in Gaussian form (the reduction)

**Already in the repository as the case `c = 1` of `docs/G1_FULL_SYSTEM.md` (Lean `IsMSS.primitive_factorization`, `IsMSS.two_mul_norms_isSquare`, tier A); new here: the Gaussian form and the angle form.** LEDGER row: "The surface W (surface W)" in [LEDGER.md](../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../docs/SURFACE_W.md).

**Review.** review_closure (identities correct; its finding 4 replaces the "Reduction" paragraph of `NOTE.md`, applied and marked); rev010_B: holds.

**What would falsify it; controls.** See the notes in this folder and the review named above.

## Files

- Notes: `NOTE.md`.
- Programs (each starts with the authorship line): `check2.py`, `check_reduction.py`, `verify.py`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/reduction`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. 

| Program | What | Command (from this folder) | Time |
|---|---|---|---|
| `check_reduction.py`, `check2.py` | the two edge-ratio laws against the Gaussian-square conditions on 20,000 random pairs | `python3 -I -B check2.py` | seconds |
| `verify.py` | rebuilds the squares found by the search at 40 and checks them | `python3 -I -B verify.py` | seconds |
| `../check_surface_w.py identities` | the identities in CI (job `quick`) | `python3 -I -B ../check_surface_w.py identities` | under a second |
