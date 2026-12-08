Written with Claude (an AI model) for this project.

# Contributing

This repository was written with Claude (Anthropic's AI model) in a project led by its owner, and its written proofs
have not yet been through independent peer review. So a contribution that **reads** something (a Lean statement, a written proof, a program) counts as much as one that
adds something. Labels used below are explained in [docs/GLOSSARY.md](docs/GLOSSARY.md).

## The rules

1. **Tiers.** Every claim has one tier from [LEDGER.md](LEDGER.md): A (Lean), B (a census closure by computation),
   C (a written proof with exact programs, after a separate review), D (computed or experimental, or a proof resting
   on quoted theorems), E (quoted), W (withdrawn). A new claim enters at tier D. It moves to tier C only after a
   separate review finds that it holds, and only by the owner's decision. Say "proved" only for tier A, or for tier C
   with its tier named.
2. **LEDGER first.** LEDGER.md is the authority on tiers. Write or change the LEDGER row first; then make
   [docs/RESULTS_INDEX.md](docs/RESULTS_INDEX.md), [docs/MAP.md](docs/MAP.md), [docs/NOVELTY.md](docs/NOVELTY.md), the folder's
   README and [CHANGES.md](CHANGES.md) agree with it. `scripts/checks/check_tiers.py` fails when a tier stated
   elsewhere differs from LEDGER's.
3. **Search before you derive (Rule 0).** Many results here go by several names. Before you compute or write, run
   `python3 scripts/tools/find_result.py "<terms>"` with several names for the same object (for example "5 mod 8",
   "edge_norm", "Result 1b"). Label every result **already in repo** (cite it), **extends** (cite it and say what is
   new), **new**, or **withdrawn**.
4. **Nothing is claimed new without a prior-art search.** Search the literature and say what was searched. Then write
   "not found in the sources searched", never "first" or "new" on its own. Record the search in `docs/NOVELTY.md`.
5. **Counts change only by the owner's decision.** No change may alter a census count (425 listed, 425 closed,
   0 open; 293 in Lean, 132 by computation), a statement, a proof step or a certificate without it.
   `scripts/checks/check_counts.py` checks the counts in the text.
6. **Pinned files are never edited.** A file listed in a `SHA256SUMS` file, or whose hash a certificate records
   (for example `g1e_lib.py` and `line_cert.py` of the genus-1 classification), may be moved, never changed. Put a
   correction in the folder's README instead.
7. **Independent implementations stay separate.** A second program written to check a first must not import it.
8. **Every new file says who wrote it.** Its first line (where the format allows) is "Written with Claude (an AI
   model)", or the name of the person who wrote it.
9. **Computations modulo a prime are evidence, not proof**, unless a stated lemma lifts them (as Lemma S does for an
   upper bound in G1E).

## Check a copy, and check before a commit

```
bash scripts/checks/quick.sh      # under a minute, Python 3 only
```

It runs `verify_manifest.py` (every file has the hash in `MANIFEST.sha256`), `check_counts.py`, `check_links.py`,
`check_tiers.py`, `check_readme_numbers.py`, `check_pins.py`, `check_sums.py` (every `SHA256SUMS` in the tree), `census_table.py` (compared with `docs/CENSUS_TABLE.md`), `find_result.py --selftest`,
`lean_theorems.py --check` and the 1977-certificate tally. After your last change, rewrite the manifest:
`python3 scripts/checks/verify_manifest.py --write`. The Lean and long checks are in [REPRODUCE.md](REPRODUCE.md).

## Check one census row

1. Find the pair in [docs/CENSUS_TABLE.md](docs/CENSUS_TABLE.md): its method, files, closing curve and Lean theorem.
2. **A row with a Lean proof** (293 of 425): read the theorem's statement in the file named in the row (for the nine
   counted on Lean, start with the one-page packet in [docs/reading/](docs/reading/README.md)). Then build it (below).
   Check that the statement says what the row says: the ratio, the order, the hypotheses.
3. **A row closed by computation only** (132 of 425): its closing curve is a row of
   `scripts/census/g1_full/closing_curves_192.tsv` (Weierstrass coefficients `[a1, a2, a3, a4, a6]`, the method, the
   map from the census pair). Recompute the rank with PARI, for example for (15, 8):

   ```
   pip install -c requirements.txt cypari2
   python3 -c "import cypari2; P = cypari2.Pari(); print(P.ellrank(P.ellinit([0,167042,0,4810809600,0]))[:2])"
   # [1, 1]: rank exactly 1, the input of Demjanenko-Manin for this row
   ```

   That is only the input of a Demjanenko–Manin row. A rank-0 row closes end to end in two seconds, for example (40, 9):

   ```
   cd scripts/census/g1_full && echo '{"open": [[40, 9]]}' > /tmp/p.json && python3 -I -B global.py /tmp/p.json /tmp/out.json
   # 40 9 CLOSED by ['w*K']   (its closing curve is row 4 of closing_curves_192.tsv)
   ```

   `python3 -I -B scripts/census/g1_full/closing_curves_192.py` rebuilds every model from `(m, n)`;
   `experiments/census/second_programs/` has a second program for each rank step. If a row does not say what its
   files say, please open an issue.

## Add a check to a census row

A census row lives in these files: the pair in `MagicSquareOfSquares/G1Census1000.lean` (`exceptions1000`, generated
by `scripts/census/g1_full/gen_census1000.py`); its method in `scripts/census/g1_full/open_pairs_1000.txt`,
`dm_closures.txt` or `scripts/checks/check_counts_data.json`; for the 132 computation-only rows (and the 60 that moved to
Lean in 0.9.1), its closing curve in `scripts/census/g1_full/closing_curves_192.tsv`; its Lean theorem, if any, in the files named in
`docs/CENSUS_TABLE.md` (map: [scripts/census/g1_full/README.md](scripts/census/g1_full/README.md)). A check is a
program that rebuilds the row from `(m, n)` and prints one line per pair, with its output committed beside it and a
step in `.github/workflows/ci.yml`, job `quick`: `python3 -I -B <program> | diff - <output>`. Then
`python3 scripts/checks/verify_manifest.py --write` and `bash scripts/checks/quick.sh`. A check never changes a count;
a change of method or tier starts with the LEDGER row and needs the owner's decision (rules 2 and 5); a changed count
also needs `check_counts_data.json`, `census_table.py`'s totals, the census section of `experiments/census/README.md` (the README's until 0.9.1) and
`docs/CENSUS_TABLE.md`
regenerated.

## Add a Lean proof

- **Two projects, two toolchains.** The main library `MagicSquareOfSquares/` uses Lean v4.33.1 (`lean-toolchain`) and
  Mathlib at the commit of `lake-manifest.json`. `lean_rank/` uses Lean v4.36.0, Mathlib v4.36.0 and M. Stoll's
  `EllipticCurves` (for every rank statement). `lean_rank/` also compiles the main-library modules listed in the
  `roots` of `lean_rank/lakefile.toml` (and their imports), so those must build under both toolchains.
- **Build.** From the root: `lake exe cache get && lake build` (about 20 minutes). For `lean_rank/`:
  `(cd lean_rank && lake exe cache get && lake build)`; it needs about 13 GB of memory (set `LEAN_NUM_THREADS=2` on a
  smaller machine; [REPRODUCE.md](REPRODUCE.md)).
- **No `sorry`, no `native_decide`, standard axioms only** (`propext`, `Classical.choice`, `Quot.sound`). In the main
  library, `lake env lean scripts/checks/Audit.lean` checks every theorem and must end with `AUDIT OK`. In
  `lean_rank/`, each module has `#print axioms` lines for its theorems; CI requires every such line to be answered
  with the standard axioms in the build log. Add those lines for your theorems.
- **Controls.** A headline theorem gets a forge file (`lean_rank/scripts/*Forge.lean`: false variants that must fail
  at stated lines) and, where useful, a checks file; add both to the workflow that runs the others
  (`.github/workflows/ci.yml`, job `build` or `rank`).
- **Names.** Do not rename a theorem that is cited outside the repository (release notes, formal-conjectures, papers);
  add an alias instead.
- **After the build.** Regenerate the theorem lists: `python3 scripts/tools/lean_theorems.py` and
  `python3 scripts/tools/lean_theorems.py --root lean_rank/LeanRank`. The theorem count changes with them:
  `python3 scripts/tools/lean_theorems.py --count` gives the new sentence, and `--check` fails until every document that
  states the count has it. Add the LEDGER tier-A row, the RESULTS_INDEX row
  and the MAP row. CI compiles both projects on every push and pull request (`ci.yml`, jobs `build` and `rank`).

## Add a computation

- **Where.** A new folder under the topic it belongs to, `experiments/<topic>/<name>/` (the topics:
  [experiments/README.md](experiments/README.md)); a program that the census or a check uses goes under `scripts/`.
- **Its README** says, in this order: the authorship line; what the folder shows, with its tier and its label
  (already in repo / extends / new / withdrawn); what would falsify it and the controls you ran; every command, run
  from the repository root, with its time and memory; the committed outputs.
- **Files.** Every program and note starts with the authorship line (rule 8). Commit the outputs the text cites. Keep paths
  relative to the repository (no machine paths). A program that must match recorded data gets a `SHA256SUMS` list
  in its folder (`sha256sum -c SHA256SUMS` must pass); never edit a listed file afterwards.
- **Packages.** Use the versions pinned in [requirements.txt](requirements.txt); install with
  `pip install -c requirements.txt <package>`. With python-flint installed, set `SYMPY_GROUND_TYPES=gmpy`.
- **CI.** Add a step that reruns the program and compares its output with the committed file (`diff`): in
  `.github/workflows/research.yml` for tiers C and D, in `ci.yml` for tiers A and B. A step that needs more than a few
  minutes or more than 4 GB of memory says so. A committed output that no job reruns gets a row in
  [docs/OUTPUTS.md](docs/OUTPUTS.md) with its command and time.

## Add a review

A review is a separate agent's (or person's) report on a piece of work it did not write. Put the report, unedited, in
`reviews/review_<id>.md` and its programs and outputs in `reviews/checks/<id>/`, add a row to
[reviews/README.md](reviews/README.md) (what it reviews, its verdict), and apply its findings in separate commits
that cite it. A review by a person is the most useful contribution of all: say so in its first line.

## Starter tasks

Small first contributions, each useful on its own. [docs/REVIEWING.md](docs/REVIEWING.md) lists the five claims to
check and how long each takes.

- **Run the quick check on your machine** (`bash scripts/checks/quick.sh`, under a minute) and open a
  "Confirm a step" issue saying which system you used, or an "Report an error" issue if any line fails.
- **Read one Lean statement against its English.** Pick a row of [docs/LEAN_RESULTS.md](docs/LEAN_RESULTS.md), read
  the theorem in its file, and say whether it states what the row says.
- **Check one census row by hand**, as in [Check one census row](#check-one-census-row) below.
- **Re-implement one test from its prose,** without reading the program first: for example the local law of
  Theorem 1 (`LEDGER.md`, section "The forced Cassels–Tate class"), run it on the census pairs and compare.
- **One of the 18 rank-0 rows not yet in Lean**: find a quotient curve of rank 0 that a 4-descent certifies (see the
  last task below).

## Where to help: open tasks

Added in 0.9.0 after the deep review DR26 ([reviews/review_dr26.md](reviews/review_dr26.md)). Each task is open; a
person's reading is what each one needs most.

- **BTVA §7 against G1E.** Read §7 of Bruin–Thomas–Várilly-Alvarado (Algebra Number Theory 16 (2022)) and their later
  papers against Theorem G1E, and say whether G1E's list of curves is already there. The conductor's reading of the
  arXiv source is [BTVA_S7.md](experiments/curves_on_the_surface/genus1_classification/BTVA_S7.md); MathSciNet and
  zbMATH were not searched.
- **An audit of G1E's five points** ([docs/reading/G1E_READER.md](docs/reading/G1E_READER.md)): Lemma D and its degree
  bounds; the Newton polygons; the modular gcd bound; the regularity of the nine differentials; and the passage from
  the generic line of a pencil to arbitrary curves.
- **Rohrlich 1993 from the printed paper.** Read D. E. Rohrlich, "Variation of the root number in families of
  elliptic curves" (Compositio Math. 87 (1993)) on the printed page, against the quotations (R0)–(R4) in
  `experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier/tier_c_w2/PROOF.md` §2, and check (H), (TC) and
  (T5) there against their sources. That is the path back to tier C for the closed forms of the root numbers, their
  prime-2 factors included (`LEDGER.md`).
- **The 18 computed rank-0 rows left out of Lean**: 0.9.1 put 60 of the 78 rank-0 rows of 0.9.0 into Lean by 4-descents
  (`lean_rank/LeanRank/QF78/`); the other 18 rest on `L(E,1) ≠ 0` only, and the 4-descent found no certificate for their
  curves ([docs/CENSUS_TABLE.md](docs/CENSUS_TABLE.md), the rank-0 rows marked "computation only").

## Style

- One claim per sentence; short sentences. Hypotheses go in the statement, provenance in LEDGER or a footnote.
- Explain every internal label at first use, or add it to [docs/GLOSSARY.md](docs/GLOSSARY.md).
- No "in progress" or "unreleased" in released files; date what may go stale.
- A commit that changes only documentation may carry `[skip ci]`; one that changes a program, an output or a Lean file
  must not. A commit message containing `[full ci]` runs the long jobs of `ci.yml`.
