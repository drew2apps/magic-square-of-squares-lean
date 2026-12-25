Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `reviews/checks/rev_b3box/`: the programs of the review rev_b3box

The report is [../../review_rev_b3box.md](../../review_rev_b3box.md) (verdict: the M4a box (surface W): no FATAL in the mathematics; M1–M6 and S1–S8 applied; its findings 2, 4 and 5 are the reviewer's own results, tier D); what it checks is the row(s) The M4a box (surface W) of
`LEDGER.md`, section "The surface W, continued" (tier D), and the programs in `experiments/exceptional_locus/surface_w/`.
These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in two
ways: a first line "Written with Claude (an AI model) …" where a program had none, and the absolute paths of the
reviewer's work folder and of the research folders made relative to this folder (run each from here; a folder that is
not in the repository is written `<workspace>/…`). Outputs are copied byte for byte; pickled and binary caches and files
over 500 KB are not committed. No CI job runs them.

`rb.py`, `t1.py` (the reviewer's own model of `C_A`, `H`, `P_M`), `rbox.py` (the uniform box, 32 pairs, 128 cases), `efast.py` (the exceptional set per fibre on 7,158 fibres; its 4.0 MB log is committed compressed as `efast_1.log.xz`), `ecurve2.py`, `esym*.py`, `eknown.py`, `ell1.py` (the exceptional set for every `τ`), `tors4*.py`, `torsQ.py`, `loc23.py` (torsion), `sat2.py`, `sat3.py`, `satchk.py` (2-saturation; saturation to 1000), `invchk.py` (involution identities), `covchk.py` (the coverage on 10 fibres; it reads `experiments/exceptional_locus/surface_w/parity/inputs/`). `ecurve.py`, `t1b.py`, `t1c.py`, `t1d.py`, `s0.py` are first attempts the report marks superseded. Not committed: `efac.bin`, `efac2.bin` (binary caches).

Files: `covchk.log`, `covchk.py`, `ecurve.py`, `ecurve2.log`, `ecurve2.py`, `efast.py`, `efast_1.log.xz`, `eknown.py`, `ell1.py`, `esym.py`, `esym2.py`, `invchk.py`, `loc23.py`, `rb.py`, `rbox.py`, `rbox_7.log`, `re.log`, `s0.py`, `sat2.py`, `sat3.py`, `satchk.py`, `t1.py`, `t1b.py`, `t1c.py`, `t1d.py`, `tors4.py`, `tors4b.py`, `tors4c.py`, `torsQ.py`.
