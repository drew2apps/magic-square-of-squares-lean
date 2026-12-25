Written with Claude (an AI model) for this project (POL, release 0.9.1).

# `history/`: records of earlier states

**Nothing in this folder is evidence for a current tier or count**: [LEDGER.md](../LEDGER.md) is the authority, and
[CHANGES.md](../CHANGES.md) says what each release changed. The files here are kept byte for byte as they were
written; the paths and counts inside them are those of their time.

| Path | What | Until 0.9.1 |
|---|---|---|
| [research_log_to_0.9.1.md](research_log_to_0.9.1.md) | The run log of runs 5–15 and the integrators' notes, verbatim, with the topic READMEs' former column "Until 0.8.5" | `experiments/README.md` (from "What is here" to the end) |
| [sessions/](sessions/README.md) | Records of the AI sessions: the research session's round notes 6–14, the 26 November summary | `experiments/archive/` |
| [docs/](docs/) | Superseded documents: the README until run 17 (`OVERVIEW.md`), the 0.5.0 note (`PAPER.md`), the 0.8.5 reconciliation and CI jobs, a prior-art log, the Kepler71 audit, and the snapshot `BEYOND_THE_WALL.md` (release 0.8.5) | `docs/archive/`, `docs/BEYOND_THE_WALL.md` |
| [MOVED_IN_0.9.0.md](MOVED_IN_0.9.0.md) | Every path that moved in release 0.9.0, old → new | `docs/MOVED_IN_0.9.0.md` |
| [restructure_0_9_0/](restructure_0_9_0/README.md) | The 0.9.0 restructure's "nothing lost" test and its move map | `scripts/tools/restructure_0_9_0/` |
| `MOVED_IN_0.9.1.tsv` | Every file that moved in release 0.9.1, old path → new path (28 files, and the run log's part of `experiments/README.md`) | new in 0.9.1 |
| `restructure_0_9_1/` | The 0.9.1 moves: the map (`map_0_9_1.tsv`), the tool that applied them and rewrote the paths in editable files (`restructure_1_0_0.py`, POLINV's draft for 1.0.0, with the files the papers cite protected), and every line it edited (`edits_0_9_1.tsv`: file, line, old text, new text); the authorship lines of 0.9.1 (`c9_authorship.py` and its log `c9_edits.tsv`) | new in 0.9.1 |
| [surface_w_2026-12-08/](surface_w_2026-12-08/README.md) | The research record of the surface W (7–8 December 2026): reports, notes, exploratory and superseded runs, as integrated for the candidate first called 0.10.0; the programs that rerun the released rows are in `experiments/exceptional_locus/surface_w/`; unlike the entries above, it holds programs (285 of its 536 files) | new in 0.9.2 (never released before) |
| [MOVED_IN_0.9.2.tsv](MOVED_IN_0.9.2.tsv) | Every file of that candidate's `experiments/exceptional_locus/surface_w/`, old path → its place in 0.9.2 (released, record, merged) | new in 0.9.2 |
| [restructure_0_9_2/](restructure_0_9_2/README.md) | The 0.9.2 split of the surface W: its tools (machine paths now arguments) and every line it edited in the candidate's files (`edits_0_9_2.tsv`) | new in 0.9.2 |
| [surface_w_2026-12-23/](surface_w_2026-12-23/README.md) | The research record of the surface W, continued (22–23 December 2026): the reports behind the section "The surface W, continued" of `LEDGER.md`, each under an integrator's note, and the unreviewed reports of the same days (`unreviewed/`); the programs that rerun the rows are in `experiments/exceptional_locus/surface_w/` | new after 0.9.2 (INT094, 23 December 2026) |
| [wall_2026-12-24/](wall_2026-12-24/README.md) | The record of the wall rounds of 23–24 December 2026: the reports of rounds 1 and 2 and of the Brauer–Manin session, the comparison with the public notes of C. D. Long and U. Schwarz, the prior-art search and the reports of the negative results, each under an integrator's note; no row of `LEDGER.md` rests on a file here unless the README says so | new after 0.9.2 (INT095, 24 December 2026) |

**An old path.** A path of the form `docs/archive/…`, `experiments/archive/…`, `docs/BEYOND_THE_WALL.md`,
`docs/MOVED_IN_0.9.0.md`, `scripts/tools/restructure_0_9_0/…`, or `NOVELTY.md` and `MAP.md` at the root, is resolved by
`MOVED_IN_0.9.1.tsv`; an older one by `MOVED_IN_0.9.0.md`. Release 0.9.1 moved no file that the papers in
[papers/](../papers/README.md) cite (`papers/CITED_FILES.tsv`), so `experiments/` keeps its name. Records (this folder,
`reviews/`, `CHANGES.md`'s entries, pinned files, Lean comments) keep their old paths; `scripts/checks/check_links.py`
resolves their links through the table and reports them.

**Rerunning the 0.9.1 moves on release 0.9.0's tree plus 0.9.1's content** (a check, not needed to use the
repository): `python3 -I -B history/restructure_0_9_1/restructure_1_0_0.py --repo <a copy> --map
history/restructure_0_9_1/map_0_9_1.tsv --redirects <out.tsv> --apply --edits <edits.tsv>` on a copy at the commit
before the move (see `CHANGES.md`, 0.9.1, "Polish").
