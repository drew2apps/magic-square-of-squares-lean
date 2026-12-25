Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `reviews/checks/rev_parity/`: the programs of the review rev_parity

The report is [../../review_rev_parity.md](../../review_rev_parity.md) (verdict: the parity laws R6, R4, R5, the M4a lower bound, the half-trace points, the link and the consequence (surface W): hold (MUST M1–M3, SHOULD S1–S7, applied; M2 with one correction)); what it checks is the row(s) The parity laws R6, R4, R5, the M4a lower bound and the half-trace points (surface W) of
`LEDGER.md`, section "The surface W, continued" (tier D), and the programs in `experiments/exceptional_locus/surface_w/`.
These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in two
ways: a first line "Written with Claude (an AI model) …" where a program had none, and the absolute paths of the
reviewer's work folder and of the research folders made relative to this folder (run each from here; a folder that is
not in the repository is written `<workspace>/…`). Outputs are copied byte for byte; pickled and binary caches and files
over 500 KB are not committed. No CI job runs them.

`rp_link.py`, `rp_census.py`, `rp_link2.py`, `rp_kappa2.py` (the corner forms from scratch, the census of the 210 genus-1 pieces, the exact isomorphisms, the second degenerate class), `rp_res.py` (resultants), `rp_cong.py`, `rp_sel.py` (table-free 2-adic signs; the Monsky test), `rp_curves.py`, `rp_w.py`, `rp_special.py`, `rp_w23.py` (per-prime audits), `rp_half.py`, `rp_cov.py`, `rp_halfnum.py` (half-trace points), `rp_kdrows*.py` (the Kellock–Dokchitser rows against PARI), `rp_m4c2.py`, `rp_m4c3.py`, `rp_pari_bug*.py`, `rp_m4b2.py` (finding F-TOOL). Their pickled caches are not committed (each program that reads one is preceded by the one that writes it, as the report's table says); `rp_link.py`, `rp_curves.py`, `rp_res.py`, `rp_half.py` read the closed forms from `experiments/exceptional_locus/surface_w/parity/inputs/models46.pkl` (first run `sym46.py` and `sym46b.py` there). The second run of F-TOOL is `experiments/exceptional_locus/surface_w/parity/pari_caveat/`.

Files: `conductor_pbug_models.py`, `conductor_pbug_stab.py`, `rp_census.py`, `rp_cong.py`, `rp_cov.py`, `rp_curves.py`, `rp_f5gen.py`, `rp_half.py`, `rp_halfnum.py`, `rp_kappa2.py`, `rp_kdrows.py`, `rp_kdrows2.py`, `rp_link.py`, `rp_link2.py`, `rp_m4b2.py`, `rp_m4c2.py`, `rp_m4c3.py`, `rp_pari_bug.py`, `rp_pari_bug2.py`, `rp_pari_bug3.py`, `rp_res.py`, `rp_sel.log`, `rp_sel.py`, `rp_special.py`, `rp_w.py`, `rp_w23.py`, `rp_w_1.jsonl`, `rp_w_8.jsonl`, `rp_w_8.log`.
