Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator INT010 for release 0.10.0, from the research of 7–8 December 2026. Not checked by a person.

# `fibre_laws/`: Proposition L and laws A, B

**Tier D (AI-written proofs; computation). Special cases already here: Theorem C of `COMPLETE.md`, XF-8's laws (`EXCEPTIONAL_FAMILY.md` §11), `LAST_PAIR.md` §12, M4-D.** LEDGER row: "Proposition L and laws A, B (surface W)" in [LEDGER.md](../../../../LEDGER.md), section "The surface W"; the account: [docs/SURFACE_W.md](../../../../docs/SURFACE_W.md).

**Review.** rev010_B: holds; review_closure recomputed 248 fibres with its own descent.

**Changed on integration.** rev010_B SHOULD 10: "Not uniform" should cite M4-H: if Schinzel's Hypothesis H holds, law A fails on the fake Selmer set of infinitely many fibres, so no local or first-descent argument can prove it (applied in `LEDGER.md`).

**What would falsify it; controls.** See `REPORT.md` (its checks and controls) and the review named above.

## Files

- `REPORT.md`: the research report, with the integrator's note on top.
- Programs (each starts with the authorship line): `classify.py`, `closure_class.py`, `compare.py`, `compare_big.py`, `extra.py`, `fibre_selmer.py`, `gcd_form.py`, `goodcheck.py`, `goodimg.py`, `goodrows.py`, `goodrows_sample.py`, `ident_lawAB.py`, `lawcrit.py`, `padic_check.py`, `pairs.py`, `primetypes.py`, `recip_check.py`, `show_img.py`.
- Outputs (as the programs wrote them; machine paths inside them written `<workspace>/`): `cls_2_13.json`, `padic_12_60_1.txt`, `padic_80_60_2.txt`.

## How to run

Run every program from this folder (`cd` into it; from the repository root: `cd experiments/exceptional_locus/surface_w/fibre_laws`): the paths in the programs are relative to their own folder (on integration, the absolute paths of the research workspace were replaced by these relative paths and by nothing else). Packages: those pinned in `requirements.txt` (sympy, cypari2, python-flint, numpy); with python-flint installed set `SYMPY_GROUND_TYPES=gmpy`. Each program's command and time are in `REPORT.md`.
