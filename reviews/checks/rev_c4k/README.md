Written with Claude (an AI model), 23 December 2026 (UTC), by the integrator INT094, after release 0.9.2. Not checked by a person.

# `reviews/checks/rev_c4k/`: the programs of the review rev_c4k

The report is [../../review_rev_c4k.md](../../review_rev_c4k.md) (verdict: Theorem C4 (surface W): holds (MUST 1–2, SHOULD 1–4, applied); Theorem 108-f^k (surface W): holds with gaps (SHOULD 5, 8, 10 applied; 6, 7, 9 not done, said in the row)); what it checks is the row(s) Theorem C4 (surface W); Theorem 108-f^k (surface W) of
`LEDGER.md`, section "The surface W, continued" (tier D), and the programs in `experiments/exceptional_locus/surface_w/`.
These are the reviewer's programs and outputs, written by the reviewer and run with `python3 -I`, changed only in two
ways: a first line "Written with Claude (an AI model) …" where a program had none, and the absolute paths of the
reviewer's work folder and of the research folders made relative to this folder (run each from here; a folder that is
not in the repository is written `<workspace>/…`). Outputs are copied byte for byte; pickled and binary caches and files
over 500 KB are not committed. No CI job runs them.

`rct.py` (the reviewer's own `Sel²` and Cassels formula), `t_conv.py` (six index conventions against PARI), `c4test.py` with `c4test_big.out`, `c4test_huge.out` (C4 at every place on 457 random fibres), `smallq_rev.py` (step (3) at `q = 3..13`), `boxu_rev.py` with `boxu_rev_145.out`, `boxu_rev_145.json`, `boxu_rev_10.json` (the `k`-free box), `cert_rev.py`, `cert_rev.log` (the threshold on three grids; it imports the bounds of `experiments/exceptional_locus/surface_w/degenerate_sym/`), `hcheck_rev.py`, `chan_rev.py` (heights; Chan (2.1), (2.9)), `rows_rev.py`, `rows_rev.out` (150 table fibres).

Files: `boxu_rev.py`, `boxu_rev_10.json`, `boxu_rev_145.json`, `boxu_rev_145.out`, `c4test.py`, `c4test_big.out`, `c4test_huge.out`, `cert_rev.log`, `cert_rev.py`, `chan_rev.py`, `hcheck_rev.py`, `rct.py`, `rows_rev.out`, `rows_rev.py`, `smallq_rev.py`, `t_conv.py`.
