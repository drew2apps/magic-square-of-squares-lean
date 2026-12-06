Written with Claude (an AI model) for this project (DOCS, release 0.9.0).

# The "nothing lost" test of the 0.9.0 restructure

The tools with which the executor RS checked that the restructure of `experiments/` and `scripts/` (release 0.9.0,
[docs/MOVED_IN_0.9.0.md](../../../docs/MOVED_IN_0.9.0.md)) lost nothing, added here after the separate hostile review
REV09-A found that the test could not be rerun from the tree. They are records of that work: their first lines name
their authors (LAYOUT, the planning agent; RS, the executor); the only change in 0.9.0 is the one below.

| file | what it is |
|---|---|
| `check_content_kept.py` | the test: two trees, file by file and as content multisets (every file of 0.8.5 at its new path with the same bytes, or edited exactly as the edit log says, or removed as `prune.tsv` says; nothing else added; the multisets equal); `--selftest` plants seven faults, each must be refused |
| `rs_editlog.py` | derives the edit log from the two trees (one row per substitution; each file's rows are replayed before they are written) |
| `move_map.tsv` | the 191 moves (old path, new path, reason; a path ending in `/` is a folder moved whole) |
| `prune.tsv` | the 23 removals (12 deleted on purpose, 11 exact duplicates whose kept copy must still be there) |

**Changed in this copy:** one removed file's name held a person's name, so its row in `prune.tsv` gives the file by its
sha256 (`sha256:edbcc51e…`), and `check_content_kept.py` resolves such a row to the one file of the old tree with those
bytes. The edit log itself is not committed (it quotes the machine paths that the restructure replaced); `rs_editlog.py`
regenerates it.

**Rerun** (about ten seconds each step; from the repository root, with `$T` an empty scratch folder):

```
git worktree add --detach "$T/old" 8aa1cfa        # the tree of release 0.8.5
git worktree add --detach "$T/new" be2a0f2        # the last commit of the restructure
D=scripts/tools/restructure_0_9_0
python3 -I $D/rs_editlog.py --old "$T/old" --new "$T/new" --map $D/move_map.tsv --prune $D/prune.tsv --out "$T/edits.tsv"
printf '%s\n' experiments/{archive,census,census_extended,centre_primes,cuboid_and_related,curves_on_the_surface,exceptional_locus,fibre_arithmetic_and_selmer,local_laws_and_pairings,seven_squares}/README.md \
  reviews/checks/README.md experiments/local_laws_and_pairings/pairing_formula/README.md \
  experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier_run.py docs/MOVED_IN_0.9.0.md > "$T/added.txt"
python3 -I $D/check_content_kept.py --old "$T/old" --new "$T/new" --map $D/move_map.tsv --prune $D/prune.tsv \
  --edits "$T/edits.tsv" --added "$T/added.txt" --prune-conditional
git worktree remove "$T/old"; git worktree remove "$T/new"
```

Expected last lines: `rs_editlog: 5801 rows in 1106 files …` and `check_content_kept: OK (7096 OLD files: 5967
byte-identical at their new or old path, 1106 edited exactly as logged, 23 pruned (12 deleted on purpose, the rest exact
duplicates with a kept copy); 14 files added; multiset equal)` (DOCS reran both on 5 December 2026 with this copy).
`--prune-conditional` applies the eleven duplicate removals, which the restructure made together with their readers'
one-line path changes.

**What it shows and what it does not.** Since the edit log is derived from the two trees, the test shows where every
file went and that nothing was added or lost; it does not say what each edit is. That was checked by REV09-A (every
changed line classified; 40 edited files chosen at random read in full). Three of the removed empty files, the run
markers `done_11000`, `done_12000`, `done_13000` of `experiments/census_extended/stress_test_and_degenerate_types/g3/`,
were put back later in 0.9.0, because `run_g3.sh` and `run_g3_stages.sh` read them (REV09-A, S1); the test above is of
the restructure's own commit, where they were removed.
