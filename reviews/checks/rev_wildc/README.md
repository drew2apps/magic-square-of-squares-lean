Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `reviews/checks/rev_wildc/`: the programs of the review rev_wildC

The report is [../../review_rev_wildc.md](../../review_rev_wildc.md) (verdict: the swap reduction, the Fermat closure and the pseudosquare sketch (surface W): hold with gaps (MUST 1–4, SHOULD 5–9, applied)); what it checks is the row(s) The swap τ ↔ σ and the Fermat closure (surface W); the replaced sentence of "Negative results (surface W)" of
`LEDGER.md`, section "The surface W, continued" (tier D), and the programs in `experiments/exceptional_locus/surface_w/`.
These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in two
ways: a first line "Written with Claude (an AI model) …" where a program had none, and the absolute paths of the
reviewer's work folder and of the research folders made relative to this folder (run each from here; a folder that is
not in the repository is written `<workspace>/…`). Outputs are copied byte for byte; pickled and binary caches and files
over 500 KB are not committed. No CI job runs them.

`r1_identities.py` (the swap and the five γ identities), `r4_hyph.py` (the five polynomials of the sketch), `r2_pseudo.py` with `r2_q1889.log`, `r2_q130841.log` (certified criterion and local images), `r3_cmp_goodimg.py` (a comparison with the repository's `history/surface_w_2026-12-08/fibre_laws/goodimg.py`), `r5_wildC8.py` (MUST 1: full factorizations), `r6_fiveclass.py`, `r7_qimage.py`, `r8_newq.py`, `OUTPUTS.txt` (SHOULD 7: the five-class level).

Files: `OUTPUTS.txt`, `cmp_a2pseudo.log`, `r1_identities.py`, `r2_pseudo.py`, `r2_q130841.log`, `r2_q1889.log`, `r3_cmp_goodimg.py`, `r4_hyph.py`, `r5_wildC8.py`, `r6_fiveclass.py`, `r7_qimage.py`, `r8_newq.py`.
