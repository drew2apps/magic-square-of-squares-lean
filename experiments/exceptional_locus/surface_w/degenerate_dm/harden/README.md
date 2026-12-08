Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `degenerate_dm/harden/`: Theorem 108, Theorem 108-ρ and Propositions NA-1..3

**Tier D (AI-written proofs resting on quoted theorems; certified numerics).** LEDGER row: "R3c, Theorem 108 and Theorem 108-ρ (surface W)" in [LEDGER.md](../../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../../docs/SURFACE_W.md).

**Review.** rev010_A: no FATAL; NA-1..3 hold; Theorem 108 and 108-ρ hold with gaps.

**Changed on integration.** rev010_A MUST-1 (citations), MUST-2 (Lemma S) and MUST-3 ("an infinite family") are applied in `THEOREM_108.md` and `NONARCH_PROOFS.md`, marked; "Theorem U" is renamed Theorem 108-ρ (surface W) and "Theorems 1–3" of `NONARCH_PROOFS.md` are Propositions NA-1..3 (surface W) (SHOULD-6). In this report (verdict (C)) "an infinite family" and the CITATIONS note are superseded by those texts.

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Notes: `NONARCH_PROOFS.md`, `THEOREM_108.md`.
- Programs (each starts with the authorship line): `alg_checks.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `alg_checks.log`.
- Subfolders: `global2/`, `rho/` (the same conventions).

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/degenerate_dm/harden`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
