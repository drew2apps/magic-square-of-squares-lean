Written with Claude (an AI model), 8 December 2026 (UTC), by the integrator R092 for release 0.9.2. Not checked by a person.

# `history/restructure_0_9_2/`: the 0.9.2 split of the surface W, its tools and every edited line

A record, as `restructure_0_9_0/` and `restructure_0_9_1/` are for those releases (REF092 SHOULD 6). Release 0.9.2 split
the surface W of a candidate first called 0.10.0 (never released; `CHANGES.md`, 0.9.2) into the programs that rerun the
six LEDGER rows, `experiments/exceptional_locus/surface_w/`, and the research record, `history/surface_w_2026-12-08/`.
The map of every file is [`../MOVED_IN_0.9.2.tsv`](../MOVED_IN_0.9.2.tsv). Because the candidate's bytes were never
published, `edits_0_9_2.tsv` is the public record of what changed in them.

| File | What |
|---|---|
| `edits_0_9_2.tsv` | Every line that differs between a file of the candidate and its place in 0.9.2 (file, line, old, new): the header paragraph and the `lib/swlib.py` imports of the released programs, the merge of `check2.py` into `reduction/check_reduction.py`, the paths in `check_surface_w.py`, the placements of `check_review_texts_applied.py`, one dead path in `degenerate_dm/certify/fibre.py` (REF092 N3), the links rebased in the record's Markdown, and the record's README (replaced). 299 rows in 81 files; every other file of the candidate is byte for byte |
| `edits_0_9_2.py` | Writes the table from the candidate's `surface_w/` (from the bundle of that candidate, commit `16efad8`) and this tree, or checks it (`--check`) |
| `restructure.py` | The split: which files are released, the merge, the map (run once; `thm_twist_verify.py` and its output were moved to the released `corner_law/` afterwards by hand, and the dropped duplicate `fibres/tower/fibre_selmer.py` was restored, REF092 MUST 2) |
| `edit_programs.py` | The `lib/swlib.py` consolidation in 12 programs and the merge of `check2.py` |
| `headers.py` | The header paragraph of each released program (a second pass, by hand, moved each paragraph below the file's first comment block) |
| `fixlinks.py` | The rebase of the relative Markdown links of the moved files |
| `outputs.py` | The 0.9.2 block of `docs/OUTPUTS.md` (full sha256 and command of each output not committed), from INT010's two lists of those outputs, which are not in the repository |

The tools are kept as run, except that their machine paths are now arguments; they need the candidate's tree and are
not needed to use the repository. Rerunning the check: `python3 -I -B history/restructure_0_9_2/edits_0_9_2.py
--candidate <the candidate's experiments/exceptional_locus/surface_w> --repo . --check`.
