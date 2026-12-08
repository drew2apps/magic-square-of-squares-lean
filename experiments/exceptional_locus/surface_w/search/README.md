Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `search/`: searches of W

**Tier D (computed). The box `r, p ≤ 300` lies inside the box of the long-runner's L2′ search of the exceptional family (ratio height `10⁷`), so it is a re-check, not new ground.** LEDGER row: "Searches of W (surface W)" in [LEDGER.md](../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../docs/SURFACE_W.md).

**Review.** none (the control at 40 is rerun below).

**What would falsify it; controls.** See the notes in this folder and the review named above.

## Files

- Programs (each starts with the authorship line): `search_W.py`, `search_W2.py`, `search_W3.py`, `search_W3ctl.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `found_127_127.json`, `found_300_300.json`, `found_40_40.json`, `run_300.txt`.
- Subfolders: `census/`, `joint/` (the same conventions).

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/search`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. 

| Program | What | Command (from this folder) | Time |
|---|---|---|---|
| `search_W3.py` | the sieve search, `r, p ≤ 300` (output `run_300.txt`) | `python3 -I -B search_W3.py 300 300` | 287 s |
| `search_W3ctl.py`, `search_W.py` | the control at 40: 131,200 degenerate points, all kept by the sieve; `found_40_40.json` | `python3 -I -B search_W.py 40 40` (131,200 hits, all degenerate; writes `hits_40_40.json`, 2.1 MB, not committed); `python3 -I -B search_W3ctl.py 40 40` (the sieve: 0 non-degenerate survivors) [REF010 S7] | seconds |
| `search_W2.py` | an earlier variant (exact, int64) | `python3 -I -B search_W2.py 127 127` | minutes |
