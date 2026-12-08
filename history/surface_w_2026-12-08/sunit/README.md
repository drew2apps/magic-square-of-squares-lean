Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `sunit/`: a second write-up of Theorem S (S-units)

**Already in the repository: Theorem S (`experiments/centre_primes/sunit_theorem/SUNIT_THEOREM.md`, NSQ-08, tier C); this is a second write-up with small changes of presentation; it has no LEDGER row.**

**Review.** none.

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Programs (each starts with the authorship line): `r2_scan.py`, `sunit_checks.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `r2_scan.txt`, `sunit_checks.txt`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/sunit`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
