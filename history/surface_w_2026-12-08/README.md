Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator R092 for release 0.9.2. Not checked by a person.

# `history/surface_w_2026-12-08/`: the research record of the surface W

**Nothing in this folder is evidence for a tier or count**: [LEDGER.md](../../LEDGER.md), section "The surface W", is
the authority, and [docs/SURFACE_W.md](../../docs/SURFACE_W.md) summarises it. This is the record of the research of
7–8 December 2026 on the surface W (an AI research session: the moon-shot notes and four push rounds), as INT010
copied it for a candidate first called 0.10.0, with INT010's per-folder READMEs and integrator's notes. Release 0.9.2
(R092) kept here everything the released rows do not need to be rerun: the reports (`REPORT.md`, with the reviews'
replacement texts INT010 applied in place, each marked), the moon-shot notes (`reduction/NOTE.md`, `fibres/NOTE2.md`),
exploratory scripts and their caches (the files INT010's READMEs mark "Exploratory, kept"), superseded runs and the
negative strands. The files are byte for byte as in the candidate, except: relative links rebased to this folder's
place; this README replaces the candidate's `surface_w/README.md`; the 116 files that rerun the released rows moved to
[experiments/exceptional_locus/surface_w/](../../experiments/exceptional_locus/surface_w/README.md); `check2.py` was
merged into `reduction/check_reduction.py` there. [MOVED_IN_0.9.2.tsv](../MOVED_IN_0.9.2.tsv) gives every file's place.

**Why this entry holds programs.** Unlike the earlier entries of `history/`, which hold notes and restructure tools
only, this one holds the research programs (285 of its 536 files): they were never published elsewhere, so this is
the only public copy of the computations behind the reports, of the reruns of the row "Negative results" (`fibres/tower/`,
`corner_law/vt2/`, `negative/ctp/`, `congruent/qiq/`) and of most commands in `docs/OUTPUTS.md`. They are kept here, not
in `experiments/`, so that the released folder holds only what reruns the six rows (the referee REF092 on this choice:
keep every program, its option (c)).

**Reading the record.** Paths, row names ("14 rows", "SW-…", "row … (surface W)") and release numbers ("0.10.0") inside
are the candidate's. The programs' paths are the candidate's too. 39 programs import a module that is now released (`twist_sel`, `sel_review`, `box_known`, `cert`, `ginf`, `fibre`, `r2core`, `r2ctx`, `run_fibre`, `enum2`, `mwsearch`, `exact1`, `wp`, `fibdata`, `jenum`, `jtest`): to run one, copy it into the released folder that holds that module (`MOVED_IN_0.9.2.tsv`) and run it there. `fibres/dm/dm_fibre.py` (and `rank_isog.py`, `rank_isog_1310.py`, which import it) and `degenerate_dm/harden/global2/global2.py` climb one `..` more than this folder allows: run them from a copy at the same subpath under `experiments/exceptional_locus/surface_w/`. Outputs not committed are
listed, with sha256 and command, in [docs/OUTPUTS.md](../../docs/OUTPUTS.md).

| Folder | What (the candidate's label) | Released row now |
|---|---|---|
| [`reduction/`](reduction/README.md) | the moon-shot note: W in Gaussian form (review_closure finding 4 applied) | The surface W and its fibres |
| [`fibres/`](fibres/README.md), [`fibres/dm/`](fibres/dm/README.md) | part 2 of the note; the 14 fibres not closed by rank 0 (13 by Demjanenko–Manin) | The surface W and its fibres |
| [`fibres/tower/`](fibres/tower/README.md) | the tower and the Fermat closure, a remark (rev010_B FATAL 1, review_closure finding 5 applied) | Negative results |
| [`fibre_laws/`](fibre_laws/README.md) | Proposition L and laws A, B on 202,861 fibres | the pointer in row "Round 14, XF-8"; Negative results |
| [`corner_law/corner/`](corner_law/corner/README.md), [`twist/`](corner_law/twist/README.md), [`vt2/`](corner_law/vt2/README.md) | the one-condition form, L1, L2; `W_k` and its census (rev010_B MUST 4, SHOULD 5, 6 applied); level 2 | The corner law, `W_k` and Lemma P; Negative results |
| [`congruent/aprime/`](congruent/aprime/README.md), [`cong/`](congruent/cong/README.md), [`qiq/`](congruent/qiq/README.md) | Theorem 1(d); Theorem T and Corollary F (rev010_B MUST 3 applied); Theorem E1234 | Theorem 1(d) and 1(d)^k; the pointer in row "X8, step C uniform"; Negative results |
| [`degenerate_dm/`](degenerate_dm/README.md): `cm1/`, `heights/`, `certify/`, `harden/`, `allclass/`, `rank2/` | R3c (review_r3c findings 4–6 applied in `cm1/REPORT.md`); the reports of the certification, of Theorem 108-ρ, of the classes and of rank two | Theorem 108 and Theorem 108-ρ; Searches and censuses of W |
| [`search/`](search/README.md), [`search/census/`](search/census/README.md), [`search/joint/`](search/joint/README.md) | the searches, Censuses A–C, the joint test and Conjecture J | Searches and censuses of W; Negative results |
| [`negative/ctp/`](negative/ctp/README.md) | the Cassels–Tate route on `E12`, `E34` | Negative results |
| [`sunit/`](sunit/README.md) | a second write-up of Theorem S (no row) | — |
