Written with Claude (an AI model) for this project (RS, the executor of release 0.9.0's restructure).

# `reviews/checks/`: the programs of the reviews

Added in 0.9.0.

Each folder `reviews/checks/<id>/` holds the programs, inputs and outputs that the separate hostile AI reviewer `<id>` wrote and ran for its report `reviews/review_<id>.md`; until release 0.8.5 the folder was `experiments/referee_<id>/` ([docs/MOVED_IN_0.9.0.md](../../docs/MOVED_IN_0.9.0.md)). Each has a `README.md` (what it checks, the tier of what it checks, the `LEDGER.md` rows, the CI job). They are the reviewers' evidence: in 0.9.0 their programs were changed only in their paths (the moved folders; machine paths of the reviewers' scratch copies replaced by paths from the program's own place, `MSS_REPO` for a copy outside the tree, or `MSS_WORKSPACE` for a scratch folder that is not in the repository), and their notes other than the READMEs keep their text (records). Two changes beyond a path, each noted in the folder's README or here: `z15/` no longer holds `session_data/` (its readers read the same files in `experiments/local_laws_and_pairings/explore4/`), and the sample scripts `x6/samples/samples.sh` and `z9/g3_samples.sh` copy the census-wide programs and export `MSS_REPO` instead of patching the session's absolute path with `sed`. Their checks are rerun by the jobs of `.github/workflows/research.yml` where the folder README says so.

| Folder | Report |
|---|---|
| [`x3/`](x3/README.md) | [`review_x3.md`](../review_x3.md) |
| [`x4/`](x4/README.md) | [`review_x4.md`](../review_x4.md) |
| [`x6/`](x6/README.md) | [`review_x6.md`](../review_x6.md) |
| [`z7/`](z7/README.md) | [`review_z7.md`](../review_z7.md) |
| [`z8/`](z8/README.md) | [`review_z8.md`](../review_z8.md) |
| [`z9/`](z9/README.md) | [`review_z9.md`](../review_z9.md) |
| [`z11/`](z11/README.md) | [`review_z11.md`](../review_z11.md) |
| [`z12/`](z12/README.md) | [`review_z12.md`](../review_z12.md) |
| [`z13/`](z13/README.md) | [`review_z13.md`](../review_z13.md) |
| [`z14/`](z14/README.md) | [`review_z14.md`](../review_z14.md) |
| [`z15/`](z15/README.md) | [`review_z15.md`](../review_z15.md) |
| [`z16/`](z16/README.md) | [`review_z16.md`](../review_z16.md) |
| [`z17/`](z17/README.md) | [`review_z17.md`](../review_z17.md) |
| [`z18/`](z18/README.md) | [`review_z18.md`](../review_z18.md) |
| [`z19/`](z19/README.md) | [`review_z19.md`](../review_z19.md) |
| [`z20/`](z20/README.md) | [`review_z20.md`](../review_z20.md) |
| [`z21/`](z21/README.md) | [`review_z21.md`](../review_z21.md) |
| [`z22/`](z22/README.md) | [`review_z22.md`](../review_z22.md) |
| [`z23/`](z23/README.md) | [`review_z23.md`](../review_z23.md) |
| [`z24/`](z24/README.md) | [`review_z24.md`](../review_z24.md) |
| [`z25/`](z25/README.md) | [`review_z25.md`](../review_z25.md) |
| [`z26/`](z26/README.md) | [`review_z26.md`](../review_z26.md) |
| [`z27/`](z27/README.md) | [`review_z27.md`](../review_z27.md) |
| [`z28/`](z28/README.md) | [`review_z28.md`](../review_z28.md) |
| [`z29/`](z29/README.md) | [`review_z29.md`](../review_z29.md) |
| [`z31/`](z31/README.md) | [`review_z31.md`](../review_z31.md) |
| [`z33/`](z33/README.md) | [`review_z33.md`](../review_z33.md) |
| [`z34/`](z34/README.md) | [`review_z34.md`](../review_z34.md) |
| [`z36/`](z36/README.md) | [`review_z36.md`](../review_z36.md) |
| [`z37/`](z37/README.md) | [`review_z37.md`](../review_z37.md) |
| [`z38/`](z38/README.md) | [`review_z38.md`](../review_z38.md) |
| [`z39/`](z39/README.md) | [`review_z39.md`](../review_z39.md) |
| [`z41/`](z41/README.md) | [`review_z41.md`](../review_z41.md) |
| [`z42/`](z42/README.md) | [`review_z42.md`](../review_z42.md) |
| [`z43/`](z43/README.md) | [`review_z43.md`](../review_z43.md) |
| [`z44/`](z44/README.md) | [`review_z44.md`](../review_z44.md) |
| [`z45/`](z45/README.md) | [`review_z45.md`](../review_z45.md) |
| [`z46/`](z46/README.md) | [`review_z46.md`](../review_z46.md) |
| [`z47/`](z47/README.md) | [`review_z47.md`](../review_z47.md) |
| [`z48/`](z48/README.md) | [`review_z48.md`](../review_z48.md) |
| [`z49/`](z49/README.md) | [`review_z49.md`](../review_z49.md) |
| [`z50/`](z50/README.md) | [`review_z50.md`](../review_z50.md) |
| [`z51/`](z51/README.md) | [`review_z51.md`](../review_z51.md) |
| [`z52/`](z52/README.md) | [`review_z52.md`](../review_z52.md) |
| [`rev09t/`](rev09t/README.md) | [`review_rev09t.md`](../review_rev09t.md) (0.9.0; added after the restructure, by DOCS) |
| [`revb/`](revb/README.md) | [`review_revb.md`](../review_revb.md) (0.9.1; the forced-class research, by INT31) |
| [`revl/`](revl/README.md) | [`review_revl.md`](../review_revl.md) (0.9.1; the forced-class research, by INT31) |
| [`revp/`](revp/README.md) | [`review_revp.md`](../review_revp.md) (0.9.1; the forced-class research, by INT31) |
| [`closure/`](closure/README.md) | [`review_closure.md`](../review_closure.md) (0.9.2; the surface W, by INT010) |
| [`r3c/`](r3c/README.md) | [`review_r3c.md`](../review_r3c.md) (0.9.2; the surface W, by INT010) |
| [`rev010a/`](rev010a/README.md) | [`review_rev010a.md`](../review_rev010a.md) (0.9.2; the surface W, by INT010) |
| [`rev010b/`](rev010b/README.md) | [`review_rev010b.md`](../review_rev010b.md) (0.9.2; the surface W, by INT010); since 0.9.2 three of its programs read moved paths: `corF_check.py` and `corF_kb.py` read `surface_w/congruent/cong/`, now `history/surface_w_2026-12-08/congruent/cong/` (first `xz -dk` its `fibre_close_*.jsonl.xz`), and `run_twist.py` reads the census files of `corner_law/twist/`, which `run_census.sh` now writes in `experiments/exceptional_locus/surface_w/corner_law/` (`docs/OUTPUTS.md`); change the path at the top of each (the programs are unedited) |
| [`ref091/`](ref091/README.md) | [`review_ref091.md`](../review_ref091.md) (0.9.1; the referee of the release candidate, by INT31b) |
| [`independent/`](independent/README.md) | none: independent checks (0.9.1; an AI model, 6 December 2026): a Pocklington–Lehmer proof that the 155-digit prime of the forced class is prime, an ECPP verifier, and a re-implementation of Table 1 and Computation 4.7 of the G1E paper (`papers/genus-one/`) |
