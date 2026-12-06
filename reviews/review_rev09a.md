> Integrator's note (DOCS, release 0.9.0; written with Claude, an AI model): the report of REV09-A, the separate hostile review of the restructure of release 0.9.0 (moves, removals, edits, paths, pins, CI), of the candidate `0a7734b` against v0.8.5 (`8aa1cfa`). Its M1, S1–S8 and N1–N6 were applied in the 0.9.0 fix batch (`CHANGES.md`, 0.9.0); its two tested patches are applied in `scripts/checks/check_pins.py`, `scripts/tools/find_result.py` and `scripts/tools/lean_theorems.py`. Its other programs, logs and outputs (about 1 GB) are in the conductor's scratch folder, not in this repository; the restructure's own test is in `scripts/tools/restructure_0_9_0/`. Copied from the conductor's reports folder (`reports/rev09a.md`; sha256 f3a9d1621c1fca7f…) with the machine paths of the workspace written `<workspace>/`; file:line citations in it are of `0a7734b`.

Written by an AI model (REV09-A), not read by a person.

# REV09-A: hostile review of release 0.9.0 (restructure, reproducibility, supply chain)

Started: Sat Dec  5 17:40:54 UTC 2026. Object: <workspace>/int26 at 0a7734b (cloned to
<workspace>/rev09a/tree). Baseline: v0.8.5 = 3aa8602 (tree = int25 at 8aa1cfa). Hard stop 04:00 UTC 6 Dec.
Scratch: <workspace>/rev09a (git).

## Already in the repository
REV09-A adds no mathematics; Rule 0 applied to the checks it audits. Searched in the tree at 0a7734b: `MAP.md` (sections
13, 14), `docs/MOVED_IN_0.9.0.md`, `REPRODUCE.md` (Three levels, sections 1-4, Memory), `CONTRIBUTING.md`, `CHANGES.md`
(0.9.0 entry), `scripts/checks/` (`verify_manifest.py`, `check_links.py`, `check_counts.py`, `check_pins.py`,
`check_tiers.py`, `quick.sh`), `requirements.txt`, `scripts/census/g1_full/requirements*.txt`, the three workflows; and
the executors' tools outside the tree (`<workspace>/layout/out/`, `<workspace>/rs/tools/`).
Terms: "content kept", "edit log", "prune", "SHA256SUMS", "pinned", "frozen", "VERIFIED_BUILD", "requirements", "pip install".
- **already in repo**: `scripts/checks/verify_manifest.py` (MANIFEST = every tracked file), `check_links.py` (relative
  links of 485 Markdown files outside `reviews/`, or in `reviews/checks/`), `check_pins.py` (requirements vs workflows),
  `docs/MOVED_IN_0.9.0.md` (old path -> new path), REPRODUCE's memory table (programs that fail under 4 GB).
- **not in repo** (only in the executor's scratch `rs/tools/`): `check_content_kept.py`, `rs_editlog.py` (the edit log
  is *derived from the two trees*, so the content check verifies placement and the multiset, not the nature of the
  edits), `rs_ci.py` (the local workflow runner), the frozen list `rs/out/sites/frozen.txt`. A reader of the tree cannot
  rerun the "nothing lost" check of CHANGES 0.9.0. (Finding A-x below.)

## Log
- 17:41 Read BRIEF_COMMON25.md and brief_rev09.md (top + REV09-A). Cloned int26 at 0a7734b into scratch/tree.
- 17:42 Rule 0 section written (searched MAP 13-14, MOVED_IN_0.9.0, REPRODUCE, CONTRIBUTING, CHANGES 0.9.0, scripts/checks, workflows, RS and LAYOUT tools). Read rs.md in full. Plan: item 1 (rerun RS check + my own independent check + 40-file sample), item 3 (pins), item 4 (requirements/pip), item 2 (links/paths/CI/README runs/prunes).
- 17:43 Item 1a: RS's check_content_kept.py (copied to rev09a/rstools, sha256 recorded) rerun. Selftest 7/7 refused. 8aa1cfa->be2a0f2 with a freshly derived edit log: OK, 5967 identical, 1106 edited, 23 pruned, 14 added (reproduces RS). 8aa1cfa->0a7734b: needs 2 more map rows (controls/-1_0_--force.json, -1_1_--force.json renamed m1_* in 71e30c4, declared in MOVED_IN_0.9.0:213-214) and 174 added files of promo/docs: OK, 5964 identical, 1109 edited, 23 pruned, 188 added, multiset equal. NOTE: rs_editlog derives the edit log from the two trees, so 'edited exactly as logged' holds for any edit by construction; the check proves placement + multiset + no unlisted file, not that edits are path-only. Hence my own classifier next.
- [between 17:41 and 17:57; label corrected] Item 1b: own classifier `rev09a/tools/classify_edits.py` (selftest 8/8; independent of RS's tool logs: strips path-like
  tokens and level counts from both sides of every changed line and compares the rest; machine-path and private-marker
  classes) on 8aa1cfa -> be2a0f2 (the restructure): 1106 edited files; changed lines: path 3496, machine 560, private 141,
  inserted 162, deleted 3, other 151. Every one of the 151 "other" lines read by eye (out/other_be.txt): Path-division /
  os.path.join forms the stripper does not collapse (about 110), prose rewrites of MAP.md, check_links.py, check_counts.py
  and selmer_e08/README.md that RS declared as hand edits, /tmp -> mkdtemp (declared, commit 4), "Conductor's line" ->
  "Reading order", owner's name -> "the owner". The 162 inserted / 3 deleted lines are in 13 files (check_links 70, MAP 29,
  experiments/README 23, g1e_run 12, round17/README 10, ...): all declared hand edits. 107 review records in reviews/
  (outside checks/) were edited: machine paths -> <workspace> and the owner's name only (declared in MOVED_IN_0.9.0 and
  CHANGES as the one exception to "records keep their old paths"), plus outside_review_v0_8_4/README.md (an index).
- [between 17:41 and 17:57; label corrected] Item 1c: 40-file sample (random.Random(20261205).sample over the 1106, list out/sample40.tsv), each word-diffed and
  read (tools/wdiff.py). 40/40: path substitutions only, or declared machine-path/owner-name replacements. Files:
  RESULTS_INDEX (173 lines, all path tokens), z26/README, M3_12_referee_packet, archive/PAPER, z15_sample, z49_compare_I0,
  genus1_classification/README, NOTE_FOR_CONDUCTOR_R12_CP2 (path + 4 private: "note for the conductor" dropped, "Nothing was
  pushed, posted or sent." dropped), closing_curves_192.tsv, theta4_719_161/NOTES, shapes_family.py, h3/NOTES,
  ROUND10_NOTES, check_B_class.py (+MSS_WORKSPACE fallback), z48_lgh, z15_localcoset, c2_spot, seven_cyclotomic/README,
  ct_check_T, yu_numbers, pipe9k (machine path -> parents[3]/MSS_REPO), local_bf_compare, h1/p4/simple_check,
  PAIRING_CONJECTURE, 7H-D-descent, rank_fisher_note, G2.md, review_z41, z13/gen_jobs, dm_assume1, review_m3v,
  verify_cert719, d1rank, HILL_NOTE, review_z19, gen_sizecheck, review_z36, z52/README, MS.md, second_programs/README.
  Nits found on the way: HANDOFF_ROADMAP_H.md:40 "h6/." -> "h6" (the rewrite ate "/."); z48_lgh.py comment
  "# reviews/referee_z48/ -> repository root" stale (was already wrong at 8aa1cfa).
- Verdict item 1: HOLDS. Nothing lost (placement + multiset + no unlisted file, rerun to 0a7734b); the edits are path
  changes or declared replacements. Gap: the content check's edit log is derived from the trees, so "edited exactly as
  logged" is not evidence about the nature of the edits (the classification is); and neither the check nor its inputs
  are in the repository.
- [between 17:41 and 17:57; label corrected] Item 3 (pins): own tool `tools/pins_check.py` (selftest: positive accepted, changed pinned byte refused, pin file
  gone refused). 8aa1cfa -> 0a7734b: 12 pin files in OLD, 22 in NEW (10 added by the promotions: tier_c* SHA256SUMS, r1-r3).
  Every OLD pin file byte-identical at its new path EXCEPT `experiments/curves_on_the_surface/genus1_classification/
  MANIFEST.txt` (line 17: `<workspace>/ref082/...` -> `<workspace>/ref082/...`, commit 91bb903; the hash on the
  line unchanged; MANIFEST.txt's own sha256 3a5ffa99... is quoted nowhere but MANIFEST.sha256). `sha256sum -c` of all 18
  SHA256SUMS-type files: OK; the 4 others checked as documented: MANIFEST.txt (README's grep | sha256sum -c: OK, gen_spec
  concatenation b1edc400... OK) in both trees; SHA256SUMS.sess from explore5: OK in both trees; certs_1977.sha256 (archive
  members): archive byte-identical, check_certs_1977.py ALL CHECKS PASS (0.4 s) and --negative 5/5 (1.5 s);
  sing_inputs.sha256 lists regenerated files (not in the tree, as at 8aa1cfa). Quoted-hash pins: 311 OLD files are pinned by
  a sha256 quoted in another file (exactly LAYOUT's frozen list, 311 = 311): all 311 byte-identical in NEW. Lean: every
  .lean file, both lakefiles, both manifests and toolchains identical to 8aa1cfa; only lean_rank/scripts/
  census_closure_scan.py changed (a path in a docstring). VERIFIED_BUILD §3 (91 rows): 82 match; the 9 that do not
  are the same 9 at 8aa1cfa: 8 explained with their 0.8.4 hashes in the i21 note (all 8 verified), and
  `lean_rank/lakefile.toml` (comment changed in 0.8.5, 105bafc; not explained: pre-existing). Pre-existing too:
  VERIFIED_BUILD.md:96-97 quotes sha256 6f8056a3... for axioms_targets.txt, which is the hash of the 34-line block printed
  there; the committed file has 37 lines, sha256 b5141477... since d477b59 (0.8.4).
- Verdict item 3: HOLDS WITH GAPS. No pinned byte changed; one pin list's label line was edited (declared kind, not
  declared for this file); two pre-existing mismatches in VERIFIED_BUILD.
- [between 17:41 and 17:57; label corrected] Item 4 (requirements, pip lines, new CI steps). requirements.txt pins 8 packages (sympy 1.14.0, numpy 2.5.5,
  cypari2 2.2.9, python-flint 0.9.0, passagemath-schemes/-singular/-symbolics/-eclib 10.8.14). Workflows: 26 `pip install`
  lines (ci.yml 10, research.yml 16, lean-ci.yml 0); 25 are the 25 lines of 8aa1cfa with `==version` replaced by
  `-c "$GITHUB_WORKSPACE/requirements.txt"` and the same packages; every removed version equals requirements.txt's;
  the 26th is new (research.yml:683, research17's new step 2, python-flint, a no-op after line 636). Semantics: the
  three `-r scripts/census/g1_full/requirements.txt` lines now also constrain transitive numpy/sympy (stricter than at
  8aa1cfa); the resolved set equals g1_full/requirements-freeze.txt (numpy 2.5.5, sympy 1.14.0). PyPI (pip --dry-run
  --only-binary, no package code run, untrusted dir <workspace>/rev09a): all 8 pins exist as cp313 manylinux
  wheels; passagemath's declared deps (numpy>=2.1, sympy<2,>=1.6, memory_allocator<0.2) are compatible. But
  memory_allocator<0.2 has no cp313 wheel (PyPI lists 0.1.4 wheels for cp38-cp312 and an sdist only), so every install
  of passagemath on Python 3.13 builds it from source, as at 8aa1cfa; REPRODUCE §3's offline recipe (`pip download -d
  wheels -r requirements.txt`, then `--no-index`) is then likely to fail for want of its build requirements (setuptools,
  Cython) in wheels/: NOT run (it would execute third-party build code). Actions: all `uses:` pinned by commit hash,
  unchanged from 8aa1cfa. New: `permissions: contents: read` in ci.yml and research.yml (lean-ci already had it),
  `concurrency` groups (comment says correctly that a third push replaces the waiting run; with the release rule
  "both green on the commit", an intermediate commit may get no run: nit).
- [between 17:41 and 17:57; label corrected] Item 4, new CI steps dry-run from a clean clone (rev09a/clean1 at 0a7734b), called from /tmp:
  `bash scripts/checks/quick.sh`: 14 steps OK, `quick: ALL OK`, exit 0, 8.4 s wall; tree clean after. check_tiers
  (17 labels, 68 statements in 26 files) and --selftest OK; check_pins OK (8 pins, 26 lines) and --selftest OK;
  lean_theorems --count prints 5148 = 1549 + 3599; --check both roots OK.
  Kill tests on check_pins (tools/plant_pins.py, 8 planted workflow lines): refused: python -m pip with a version, uv pip,
  git URL, and (by a crash, `ValueError: No escaped character`, not a message) a backslash continuation; ACCEPTED (gaps):
  `-r` of any other requirements file with unpinned packages (the -r argument is skipped unread), `-c` of another file
  whose name ends in requirements.txt, a version on the next line of a folded YAML block. Patch
  rev09a/patch/check_pins.diff fixes the first two and the continuation (repository still OK, its selftest OK).
  docs/OUTPUTS.md:47 is stale since 0.9.0 ("passagemath-eclib, which `requirements.txt` does not list ... installs
  `passagemath-eclib==10.8.14`").
- Verdict item 4: HOLDS WITH GAPS (pins consistent and resolvable; check_pins weaker than its docstring; offline recipe
  unverified and at risk; one stale sentence).
- [between 17:41 and 17:57; label corrected] Item 2f (the 23 prunes). Sizes and hashes at 8aa1cfa read: 10 empty files (sha256 e3b0c442...), dbg.gp (104
  bytes: `read("gen4.gp"); A = ellinit(...); print(elltors(A)); ...`, a debugging line, named nowhere), the owner's
  feedback addendum (6304 bytes), 11 exact duplicates (7 .npy of round17_contracted_locus, 4 z15 session_data inputs):
  content check confirms a kept copy of each in NEW. The addendum's three mathematical corrections (degree 256 not 64,
  Harari's formal lemma for Br(U), genus 0/1 wording) are in docs/BEYOND_THE_WALL.md (lines 20, 25, 54); the file stays
  in tag v0.8.5 and the Zenodo copy; reviews/outside_review_v0_8_4/selmer-matrix-and-checks-d477b59.md:7 still names it
  (a record; the folder README says it was removed). No only-copy of a result, certificate, transcript or reviewer
  evidence was pruned. BUT the three empty markers done_11000, done_12000, done_13000 are NOT "named by no file / records
  only" (prune.tsv's reason): g3/run_g3.sh:5 skips a block only if `[ -f done_$lo ]`, and g3/run_g3_stages.sh:6 waits
  `until [ -f done_$lo ]; do sleep 60; done`. At 8aa1cfa `bash run_g3.sh` resumed at block 14000; at 0a7734b it recomputes
  blocks 11000-13000 (2.6-2.9 h each) and overwrites the committed sd_*_{0,1}.jsonl records, and run_g3_stages.sh alone
  waits for ever at block 11000. Not a lost result; a changed program behaviour. Verdict: HOLDS WITH ONE GAP.
- [between 17:41 and 17:57; label corrected] Item 2a (Markdown links): own checker tools/links_check.py (selftest OK; inline, image, reference and <a href>
  links, outside code; anchors by GitHub slug) over EVERY .md file, reviews/ included: NEW 647 files, 678 links (570 ok,
  101 external, 7 missing); OLD 599 files, 403 links, 7 missing. Regressions (a file with more broken links than at
  8aa1cfa): 0. Broken links in the 48 added files: 0. The 7 missing (4 distinct) are in review records and were
  broken at 8aa1cfa too (referee_run16.md:320 `NOVELTY.md`, review_rev25a.md:276, review_s6.md:16 `K_v`, review_w4.md:188).
  No anchor fails. HOLDS.
- [between 17:41 and 17:57; label corrected] Item 2b (path mentions in text and programs): own tool tools/pathrefs_check.py (selftest OK: planted wrong
  rewrite and planted stale path both found). For each kept .md/.py/.sh/.gp/.c/.yml/.lean/.toml file, every mention that
  resolved at 8aa1cfa (relative to the file's folder, an ancestor or the root), mapped by the move map, must still be
  resolvable in the NEW file. Live files: 2621, 7259 resolved mentions at OLD; 286 lost in 189 files. Of these: 51 in
  Lean files and 7 generators of pinned Lean text (kept on purpose, MOVED_IN_0.9.0 says so); 28 name the dissolved hub
  `experiments/research-pairing` (prose about the old layout: fine); ~59 in programs: on inspection false positives of my
  resolver (Path(__file__).parents[k], EXP-relative joins) or pinned parity checks; the programs are tested by running
  (2d/2e). 110 in 67 Markdown files (out/lost_md.txt): REAL stale relative mentions, e.g.
  reviews/checks/{z7,z8,z9,z11,z18,z23}/README.md say "repository root `../..`" (now `../../..`; the programs were fixed,
  the READMEs not); delivered notes keep sibling names relative to the old hub that no longer resolve:
  census/last_pair_ranks/NOTES.md and nine_ratios_routes/NINE_RATIOS.md `explore3/cassels.py`; round16_moonshot/
  moonshot_m3_bombieri_lang/MOONSHOT_M3.md `xexc_geometry/XEXC_GEOMETRY.md`, `xexc_curves/...`, `xexc_prior_art/...`;
  LL5_NOTE.md `good_prime_mechanism/GOOD_PRIME.md`; SCOUTING_M5.md `x8_exceptional_rank`; fisher2017_check/NOTES.md
  `conductor-t11`, `r12c`, `r12e`; selmer_e08/uniform_closure/README.md `scripts/g1_full/global.py`;
  parity_barrier/README.md `scripts/second_descent/lball_exact.py`; REPRODUCE.md `scripts/g1_full/requirements.txt`(?);
  pre-existing and still wrong: moonshot_m1_local/NOTES.md:25,33 `experiments/research-pairing/moonshot_m1_local/`.
  MOVED_IN_0.9.0.md's sentence "Live documents, delivered notes, programs and the CI workflows were rewritten to the new
  paths" overstates: full paths were rewritten, short relative names mostly not. Verdict: HOLDS WITH GAPS.
- 17:57 Correction: the time labels of the entries above were wrong (written without reading the clock); all of them fall between 17:41 and 17:57 UTC. From here on every label is from `date -u`.
- 18:00 Item 2d started: own harness tools/run_ci.py (GitHub's bash -eo pipefail from GITHUB_WORKSPACE = a clean clone rev09a/clean_ci at 0a7734b, RUNNER_TEMP per job, job/step env, pip stubbed, flintenv Python only for steps whose pip lines name python-flint, nice 10, 4 GB address space, per-step budget). Positive: ci.yml quick steps 3-11 all rc=0 (1, 6, 1, 2, 0, 1, 42, 5, 2 s), tree clean. Negative control: a planted byte in docs/CENSUS_TABLE.md makes steps 3 and 8 fail (rc=1) and keep-mode names the failing command (cmp). Background queue (tools/queue.sh, resumable) running: ci build 3, quick 12, square-section, research17 step 4, twist-search, four-points 5, then more.
- 18:08 Item 2e (README rerun commands): 34 commands from 20 README files (list readme/cmds.tsv: quick.sh; extended_table
  build_table + --negative; ref20a_singular b_enum, b_v2map (+git diff), b_myenc_test; genus1_classification via g1e_run
  special_lines and generic_cert check; h1 p5_genera (edited in 0.9.0), simple_check A D all and B; independent rv_p5;
  genus2 low_degree x3; thm96 x5 (orbi_affine controls / 2 --exact, commutator, r3_run_all 2 with python-flint,
  r3_compare); delta_half x2; lemma_f lf_symbolic; generic_rank grl; e08 tier_c_w2 x2; parity_barrier tier_c_w2
  identities; parity_barrier_run E08_ELU and oddpart; round17 run_ts_summary.sh; reviews/checks z9 recount and
  g3_family_z9, z14 ratios, z13 gen_jobs), run by tools/run_readme.sh from a fresh clean clone rev09a/clean_rd at 0a7734b,
  called from /tmp, each from the folder its README names, 4 GB cap, nice 15, beside the CI queue. 34/34 exit 0 with
  the README's comparison (diff/cmp/"# matches") passing; tree clean after every command. Times (s): 16.4, 0.5, 8.8,
  19.3, 16.1, 55.5, 0.2, 0.8, 0.1, 2.5, 115.6, 0.1, 0.1, 0.1, 7.2, 0.2, 30.5, 0.4, 35.3, 0.2, 0.7, 0.5, 23.5, 1.0, 0.1,
  0.1, 0.1, 42.5, 16.5, 0.5, 14.0, 18.5, 0.0, 0.0 (loaded machine: several 2-5x the README's times). Negative control:
  the same diff against the wrong committed file exits 1. Results readme/results.tsv, outputs readme/out_*.txt.
  Verdict: HOLDS.
- 18:09 Item 2c (CI paths, static): own scanner tools/wf_paths.py (follows cd, subshell cd, simple variables; tests every file-like token against the current folder and the root) on the four... three workflows of both trees: 1591 tokens at 8aa1cfa, 1621 at 0a7734b; unresolved per step IDENTICAL in both trees for every step (the scanner's false positives: outputs, loop variables, ci-logs); no step has more unresolved tokens after the move. With the runs below this is the CI-path evidence. Queue extended: research17 3, four-points 4, research16 (keep, 70 min budget), census-support, research (keep, 70 min), last-pair/scan-5000/scan-15000 (keep, 20-25 min budgets), descents (keep, 40 min).
- 18:16 Item 2b, programs (static): own AST evaluator tools/root_eval.py (no program imported or run) over the
  module-level "repository" assignments (names containing ROOT/REPO built from __file__ with dirname/abspath/join,
  Path.parents[k]/.parent, environ.get defaults). 8aa1cfa: 124 evaluated, 111 land on the repository root; 0a7734b:
  125, 113. Every one of the 111 still lands on the root after the move (0 regressions). The 12 that do not (ROOT/REPO =
  experiments/) are the round16_moonshot and round17 programs that did not find the root at 8aa1cfa either (same depth
  before and after; MOVED_IN_0.9.0 says these delivered records were "rewritten by path only and not repaired").
  Pre-existing and still wrong: their notes' run lines (e.g. moonshot_m1_local/NOTES.md:25) name
  experiments/research-pairing/moonshot_m1_local/, a path that never existed.
- 18:16 Other checks: MOVED_IN_0.9.0's table = move_map (193 rows both ways; every old path existed at 8aa1cfa,
  every new path exists at 0a7734b); 23/23 removals listed (the owner-feedback file with an ellipsis). Topic READMEs: all
  90 subfolders of the ten topics named, each with its 0.8.5 name. .gitignore: one path rewritten, correct. Five Lean
  files moved (scripts/*.lean -> scripts/checks/, R100); the committed audit outputs hold no path, so the moves do not
  change what CI's Lean diffs compare (Lean not run here). CONTRIBUTING's commands: the cypari2 example prints [1, 1]
  (0.1 s); verify_manifest.py --write in a clean clone rewrites MANIFEST.sha256 byte for byte (0 files changed).
  CHANGES 0.9.0 has no entry for the restructure (its header still says it is "to be described here by their
  integrators").
- 18:33 CI runs (exact mode, clean clone): ci build 3 (generators, py_compile, searches; ends with git diff --exit-code) rc=0, 76 s; ci quick 12 (277-line step: transcript checkers, counts, small reruns of every descent program) rc=0, 1551 s; research square-section 3 rc=0, 234 s; tree clean after each. Running: research17 step 4 (new in 0.9.0).
- 18:40 research17 step 4 (new in 0.9.0, review r3's exact m = 4 count) rc=0, 403 s (flintenv Python with python-flint 0.9.0), tree clean. Its negative control queued (one h=0 -> h=1 planted in a copy of r3_m4_exact.txt, clean_neg).

## Findings (draft written at 18:45; the final ranking is in "## Final")

Exact replacement texts are given as `file:line` old -> new. "Pre-existing" = already so at 8aa1cfa (v0.8.5).

**MUST**
- M1. CHANGES.md:3 (0.9.0 entry): the restructure, the largest change of the release, has no entry; the header still
  says "the restructure of `experiments/` and `scripts/` (`docs/MOVED_IN_0.9.0.md`) and the other work of 0.9.0 are to
  be described here by their integrators)". Replacement text in "## Final".

**SHOULD**
- S1. done_11000/12000/13000 pruned although g3/run_g3.sh:5 and run_g3_stages.sh:6 read them (behaviour change).
- S2. MOVED_IN_0.9.0.md:11-12 and :301-303 overstate what was rewritten and run.
- S3. Stale relative paths in ~60 live files (out/lost_md.txt), incl. 6 reviews/checks READMEs' repository level.
- S4. scripts/checks/check_pins.py weaker than its docstring (patch rev09a/patch/check_pins.diff).
- S5. The "nothing lost" check cannot be rerun from the tree; its edit log is derived from the trees.
- S6. REPRODUCE.md §3 offline recipe at risk on Python 3.13 (memory_allocator sdist).
- S7. VERIFIED_BUILD.md §2-3 pins that do not match the tree (pre-existing).
**NIT**
- N1. HANDOFF_ROADMAP_H.md:40; N2. z48_lgh.py:11 comment; N3. docs/OUTPUTS.md:47 stale; N4. genus1_classification
  MANIFEST.txt label edit undeclared; N5. moonshot_m1_local/NOTES.md:25,33 (pre-existing); N6. concurrency note.
- 18:55 CI runs: ci twist-search 2 rc=0, 361 s; research17 step 4 NEGATIVE control (h=0 -> h=1 planted on line 3 of r3_m4_exact.txt in clean_neg): rc=1, the diff names line 3 (389 s) - the new step refuses a changed output; ci four-points 5 rc=0, 134 s. Running research17 step 3.
- 19:22 CI runs: research17 step 3 (round 20 with z52, m3v) rc=0, 1316 s (RS: 1239 s), tree clean. Running last-pair (keep mode, 25 min budget).
- 19:33 Every quick.sh tool run directly from /tmp (not through quick.sh, which cds to the root): verify_manifest,
  check_counts, check_tiers, check_links, check_pins, census_table: correct from anywhere. lean_theorems.py and
  find_result.py are cwd-relative (pre-existing, same at 8aa1cfa): from /tmp, `lean_theorems.py --count` (new in 0.9.0,
  the tool CONTRIBUTING tells contributors to run) prints "0 Lean theorems (... 0 in ..., 0 in ...)" with exit 0;
  `--check` says "docs/LEAN_THEOREMS.md is stale" (exit 1, false); `--write-count` silently does nothing (exit 0);
  `find_result.py "5 mod 8"` says "nothing found; searched:" with an empty list (exit 1) and `--selftest` fails.
  Patch rev09a/patch/cwd_root.diff (one line each: chdir to the root from __file__) tested from /tmp, the root and
  scripts/: all six commands correct; quick.sh then fails only on verify_manifest until MANIFEST.sha256 is rewritten.
  Other: reviews/checks/z15/README.md:8 says "This folder was `reviews/checks/z15/`." (the rewrite turned the old name
  into the new one; should be experiments/referee_z15/). Paths portable: no case collisions, no Windows-invalid names,
  longest 123 characters (two names starting with '-' were renamed in 0.9.0). Workflows: triggers, if-conditions,
  timeouts, runners unchanged; quick +2 steps, research17 +1 step; no $RP left in research.yml.
- 19:40 last-pair (keep, 25 min budget): 23 commands ran (saturation, closure_estimate, fibre for 627,364 and 440,279; planted_control x6; mw_sieve x3, mw_sieve_big), each diff against its committed output silent; 0 failing commands; stopped by the budget inside route_all.py 4 (where RS's 30-min budget also stopped). Running scan-5000.
- 20:04 scan-5000 (keep, 25 min): its first command (tuple_descent.py batch over the 20,423 ratios to 5000, 61 min on GitHub) ran from scripts/census/cover_descent for the whole budget, 0 failing commands; queued again with the two long tuple_descent batch lines left out, and last-pair with route_all.py 4 left out, so that the rest of each step runs. Running scan-15000.
- 20:15 Resumed after the server restart (conductor: wrap up within the hour, no more long reruns; the full CI ran green on GitHub for ecb84a5 = restructure + promotions: lean-ci 3/3, ci 6/6, research 8/8). Queue stopped: the items not started (scan-5000/last-pair remainders, descents, census-support, four-points 4, research16, research) are NOT run by me; scan-15000 left to end at its budget (20:24).

## Final

Written at 20:17 UTC, 5 December 2026, after the conductor's wrap-up request. Object 0a7734b (int26, branch run26),
baseline 8aa1cfa (= v0.8.5's tree). Scratch <workspace>/rev09a (git; tools in tools/, outputs in out/,
logs/, readme/, patches in patch/). Nothing pushed, posted or sent; int26 not touched.

### Already in the repository
See the section at the top: the checks audited here are verify_manifest, check_links, check_counts, check_pins,
check_tiers, quick.sh, MOVED_IN_0.9.0.md, REPRODUCE.md; the content check and the edit log are NOT in the tree (only in
the executor's scratch). Every REV09-A tool (classify_edits, pins_check, links_check, pathrefs_check, root_eval,
wf_paths, run_ci, run_readme.sh, plant_pins) is **new** (written here; independent of RS's tools).

### Verdicts

| # | claim | verdict |
|---|---|---|
| 1a | nothing lost v0.8.5 -> 0a7734b (RS's check_content_kept.py rerun: 7,096 old files: 5,964 identical, 1,109 edited, 23 removed, 188 added, multiset equal; selftest 7/7) | holds |
| 1b | the restructure's edits are path changes or declared replacements (own classifier over all 1,106 files: 3,496 path, 560 machine-path, 141 owner-name/chatter lines, 162 inserted + 3 deleted lines in 13 files, 151 others each read; 40 random files read in full: 40/40) | holds |
| 2a | every Markdown link, all 647 .md files incl. reviews/, anchors (0 regressions; 7 broken links, all in review records and broken at v0.8.5) | holds |
| 2b | every path mention in documents and programs (static: 111/111 repository-root assignments still land on the root; 110 Markdown mentions in 67 files no longer resolve) | holds with gaps (S3) |
| 2c | CI steps' paths (static scan of 1,621 tokens: unresolved per step identical to v0.8.5 for every step) | holds |
| 2d | cheap CI commands from a clean clone in another directory (table below) | holds |
| 2e | README rerun commands: 34 run (brief: 30), 34/34 exit 0 with their diff/cmp, tree clean; negative control refused | holds |
| 2f | the 23 prunes hold no only-copy of a result, certificate, transcript or reviewer evidence | holds with a gap (S1) |
| 3 | no pinned byte changed: 12 pin lists of v0.8.5, 311 files pinned by a quoted sha256 (= LAYOUT's frozen list), 1977-certificate archive + list, every .lean file, lakefiles, manifests, toolchains | holds with gaps (N4; S7 pre-existing) |
| 4a | requirements.txt vs the 26 pip lines (25 = v0.8.5's with `==v` -> `-c requirements.txt`, same versions; all 8 pins exist as cp313 wheels; Actions still SHA-pinned) | holds |
| 4b | new CI steps dry-run: quick.sh (14 steps OK, 8-16 s), check_tiers, check_pins (+ selftests), lean_theorems --count (5148), research17 step 4 (rc 0, 403 s; planted h=0->1 refused) | holds; check_pins weaker than its docstring (S4) |
| 5 | docs/MOVED_IN_0.9.0.md says what was rewritten, run and checked | fails as written (S2) |
| 6 | CHANGES.md 0.9.0 describes the release | fails (M1) |

Counts: holds 8, holds with gaps 4 (one also with a weakness), fails 2. Both fails are documentation of the
restructure; the restructure itself (moves, prunes, edits, pins, paths) holds.

**CI runs by REV09-A** (own harness tools/run_ci.py: GitHub's `bash -eo pipefail`, GITHUB_WORKSPACE = clean clone
rev09a/clean_ci at 0a7734b, RUNNER_TEMP per job, pip stubbed with the pinned packages installed, python-flint only where
a step installs it, nice 10, 4 GB, budgets; harness negative control: a planted byte in docs/CENSUS_TABLE.md fails
quick steps 3 and 8). Loaded 2-core machine, times wall-clock:

| workflow job step | result |
|---|---|
| ci quick 3-11 (manifest, counts, links, tiers, pins, census table, closing curves, extended table, results index + theorem lists + certs) | rc 0 each; 1, 6, 1, 2, 0, 1, 42, 5, 2 s |
| ci quick 12 (277 lines: transcript checkers, counts, small reruns of every descent program) | rc 0, 1551 s |
| ci build 3 (generators, py_compile, searches, git diff) | rc 0, 76 s |
| ci twist-search 2 | rc 0, 361 s |
| ci four-points 5 | rc 0, 134 s |
| research square-section 3 | rc 0, 234 s |
| research research17 3 | rc 0, 1316 s |
| research research17 4 (new) / its negative control | rc 0, 403 s / rc 1, diff at the planted line |
| research last-pair 3 (keep, 25 min) | 23 commands, 0 failing; stopped in route_all.py 4 |
| research scan-5000 3 (keep, 25 min) | first command (61 min on GitHub) still running at the budget; 0 failing |
| research scan-15000 3 (keep, 20 min) | the class_selmer_linalg cross-checks 5000-5100 and 14900-15000 and the full 5000-15000 run, each diff silent (0 failing); stopped by the budget in the tuple_descent batch |
| not run by REV09-A (stopped at the conductor's request): ci four-points 3-4, census-support, build/rank Lean steps, lean-ci; research descents, research, research16, the rest of last-pair, scan-5000, scan-15000 | RS ran most of them locally; the conductor reports all three workflows green on GitHub for ecb84a5 (restructure + promotions: lean-ci 3/3, ci 6/6, research 8/8 jobs); REV09-A did not see those runs |

### MUST

**M1. CHANGES.md has no entry for the restructure**, the release's largest change; its header still holds a
placeholder addressed to integrators. CHANGES.md:3:
- old: "the restructure of `experiments/` and `scripts/` (`docs/MOVED_IN_0.9.0.md`) and the other work of 0.9.0 are to be described here by their integrators)."
- new: "the restructure of `experiments/` and `scripts/` is the first item below; `docs/MOVED_IN_0.9.0.md` maps every old path to its new place)."
- and insert before CHANGES.md:4 ("  - *The front page and the documents* ..."):
  "  - *The restructure* (RS, an AI model, from the plan of the planning agent LAYOUT, approved by the owner on 4 December 2026; checked by the separate hostile review REV09-A): `experiments/` is regrouped into ten topic folders and `scripts/` into `checks/`, `census/` and `tools/` (`docs/MOVED_IN_0.9.0.md`: 193 old paths and their new places; `MAP.md` section 14; a `README.md` in each topic folder). 6,671 files moved in one commit of renames at 100% similarity (`b90af4a`), so `git log --follow` keeps each file's history. 23 files removed: ten empty files, a debugging snippet, the owner's feedback to an outside session (its mathematical corrections are in `docs/BEYOND_THE_WALL.md`) and eleven exact duplicates (the kept copies are named in `docs/MOVED_IN_0.9.0.md`); all are in v0.8.5. 1,106 files of 0.8.5 edited: paths; machine paths of the AI sandboxes written `<workspace>/`; the owner's given name in chatter written "the owner"; the hand edits listed in `docs/MOVED_IN_0.9.0.md`. 14 files added (the ten topic READMEs, `reviews/checks/README.md`, `experiments/local_laws_and_pairings/pairing_formula/README.md`, `experiments/fibre_arithmetic_and_selmer/selmer_e08/parity_barrier_run.py`, `docs/MOVED_IN_0.9.0.md`). No Lean file, census count, certificate or pinned file changed. Checked: every file of 0.8.5 is at its new path with the same bytes (5,967), edited (1,106) or removed (23), and nothing else was added; every changed line was classified and 40 edited files chosen at random were read in full (path changes and the replacements above only); the workflows' commands were run from the new paths locally (all but the Lean steps and the longest research commands) and all three workflows on GitHub (`ecb84a5`, green)."
  (If S1 is applied: "23 files removed: ten empty files" -> "20 files removed: seven empty files" and "(23)" -> "(20)".)

### SHOULD

**S1. Three pruned "empty files" are read by programs.** prune.tsv says done_11000/12000/13000 are named by no file;
but `experiments/census_extended/stress_test_and_degenerate_types/g3/run_g3.sh:5` skips a block only `[ -f done_$lo ]`
and `run_g3_stages.sh:6` loops `until [ -f done_$lo ]; do sleep 60; done`. Since 0.9.0 `bash run_g3.sh` recomputes
blocks 11000-13000 (2.6-2.9 h each) and overwrites the committed `sd_*_{0,1}.jsonl`; `run_g3_stages.sh` alone waits
for ever. Fix: restore the three empty files at `experiments/census_extended/stress_test_and_degenerate_types/g3/`
(`done_11000`, `done_12000`, `done_13000`); delete MOVED_IN_0.9.0.md:227-229; docs/OUTPUTS.md:241
old "`stage_13000.json`; the empty marker `done_13000` was removed in 0.9.0)" -> new "`stage_13000.json`, `done_13000`)".

**S2. MOVED_IN_0.9.0.md overstates what was rewritten, run and checked.**
- :11-12 old "Live documents, delivered notes, programs and the CI workflows were rewritten to the new paths (path substitutions only, apart from the changes listed at the end)." -> new "Live documents, delivered notes, programs and the CI workflows were rewritten to the new paths where a mention gave its path from the repository root or from its own file (path substitutions only, apart from the changes listed at the end); short names relative to the former hub `experiments/research-pairing/` (such as `explore3/cassels.py` or `xexc_geometry/XEXC_GEOMETRY.md`) and folder levels written in prose were mostly left as they were, and are read with this table."
- :302-303 old "the programs that CI runs were checked by running every CI command from the new paths." -> new "the programs that CI runs were checked by running the CI commands from the new paths (every step that needs neither Lean nor more than 4 GB, the long research jobs in part, by the executor and again by the review REV09-A from a clean clone), and by a run of all three workflows on GitHub for `ecb84a5` (green)."
- last sentence old "The tools and the edit log are kept with the executor's report, not in the tree (the log quotes the old machine paths)." -> new "The edit log is derived from the two trees, so this test shows where every file went and that nothing was added or lost, not what each edit is; that was checked by the review REV09-A (every changed line classified: 3,496 path lines, 560 machine-path lines, 141 lines of the owner's name or chatter, 162 inserted and 3 deleted lines in 13 files, 151 others read one by one; 40 edited files chosen at random read in full: path changes and the replacements above only). The tools and the edit log are kept with the executor's report, not in the tree (the log quotes the old machine paths)."

**S3. Stale relative paths in live files** (110 mentions in 67 files: rev09a/out/lost_md.txt). Exact fixes for the
ones that state a fact that is now wrong:
- reviews/checks/z7/README.md:9 "Paths: repository root `../..`," -> "Paths: repository root `../../..`,"
- reviews/checks/z8/README.md:6 "or else `../..`;" -> "or else `../../..`;"
- reviews/checks/z9/README.md:4 "(repository root `../..`, or `MSS_REPO`)" -> "(repository root `../../..`, or `MSS_REPO`)"
- reviews/checks/z11/README.md:5 "repository root `../..` (or `MSS_REPO`)" -> "repository root `../../..` (or `MSS_REPO`)"
- reviews/checks/z18/README.md:3 "unchanged (the scripts find the repository at `../..`)" -> "with their path lines one level deeper since 0.9.0 (the scripts find the repository at `../../..`)"
- reviews/checks/z23/README.md:3 "unchanged (the scripts find the repository at `../..`, or at `$Z23_REPO`)" -> "with their path lines one level deeper since 0.9.0 (the scripts find the repository at `../../..`, or at `$Z23_REPO`)"
- reviews/checks/z15/README.md:8 "This folder was `reviews/checks/z15/`." -> "This folder was `experiments/referee_z15/`."
The remaining sibling names in delivered notes (e.g. census/last_pair_ranks/NOTES.md:70 `explore3/cassels.py`,
round16_moonshot/moonshot_m3_bombieri_lang/MOONSHOT_M3.md `xexc_*` names, fisher2017_check/NOTES.md `conductor-t11`, `r12c`,
`r12e`) are covered by S2's first sentence; rewrite them only if the notes are not to stay as delivered.

**S4. scripts/checks/check_pins.py is weaker than its docstring.** Planted workflow lines (tools/plant_pins.py):
accepted `-r <any other requirements file>` with unpinned packages (the argument after -r is skipped unread),
accepted `-c <any path ending in requirements.txt>`, crashed (ValueError, a traceback rather than a message) on a
backslash continuation, accepted a version on the next line of a folded YAML block. Patch rev09a/patch/check_pins.diff
(lines 45-56 and 69-86: join backslash continuations; require `-c` to be exactly `$GITHUB_WORKSPACE/requirements.txt`
or `requirements.txt`; refuse `-r` of any file but `scripts/census/g1_full/requirements.txt`): the repository still
passes, its selftest passes, three more planted faults are refused; folded YAML blocks stay a stated limit.

**S5. The "nothing lost" check cannot be rerun from the tree.** check_content_kept.py, rs_editlog.py, move_map.tsv
and prune.tsv live only in <workspace>/rs/. Recommend adding them under `scripts/tools/restructure_0_9_0/`
with a README ("git worktree add ../v085 v0.8.5; python3 -I check_content_kept.py --old ../v085 --new . ..."), the
edit log being regenerated by rs_editlog.py (so no machine path need be committed); the one prune path that holds the
owner's name can be matched by its sha256 (edbcc51e...) instead.

**S6. REPRODUCE.md §3 offline recipe is at risk on Python 3.13 (not run).** passagemath 10.8.14 needs
memory_allocator<0.2; PyPI has 0.1.4 wheels for cp38-cp312 only (sdist for 3.13), so it is built from source, and
`pip download -d wheels` does not fetch its build requirements. REPRODUCE.md, after line 116, add: "On Python 3.13 one
dependency of passagemath (memory_allocator < 0.2) has no wheel and is compiled from source, so the offline install also
needs its build requirements (setuptools, Cython) in `wheels/`; this recipe was not tested on 3.13."

**S7. VERIFIED_BUILD.md pins that do not match the tree (pre-existing since 0.8.4/0.8.5).** §3: 9 of 91 rows differ;
8 are explained with their 0.8.4 hashes in i21's note (all 8 verified), `lean_rank/lakefile.toml` is not (comments
changed in 0.8.5, 105bafc). §2 (lines 96-97) gives sha256 6f8056a3... for `axioms_targets.txt`, the hash of the 34-line
block printed there; the committed file has 37 lines, sha256 b5141477..., since d477b59. Add after line 97's block:
"[0.9.0 note: this sha256 and the block are of the 34-line output before REF21H; the committed `axioms_targets.txt` has
37 lines (also `Headline.edge_sums_ne`, `HeadlineCensus.edge_sums_ne`, `Headline.computationOnly192_facts`), sha256
`b5141477fe3b79f20c977f3bdf5c9830b3e530e53fe455425d7f34ee1429e05a`, unchanged since 0.8.4. In §3,
`lean_rank/lakefile.toml` differs from its row in five comment lines since 0.8.5 (`105bafc`); now sha256
`ab48bd8aec83f5bcf743cc59e81acf5c3180586b98224884f6107db9cad31633`, 2033 bytes.]"

**S8. lean_theorems.py and find_result.py depend on the working folder (pre-existing).** Run from outside the root,
`lean_theorems.py --count` (0.9.0's "one count", which CONTRIBUTING tells contributors to run) prints "0 Lean theorems"
with exit 0, `--check` reports a false "stale", `--write-count` silently does nothing, `find_result.py "5 mod 8"`
finds nothing. Patch rev09a/patch/cwd_root.diff: after `a = ap.parse_args()` (lean_theorems.py:297, find_result.py:164)
add `os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))`; tested from /tmp, the
root and scripts/ (all six commands correct).

### NIT
- N1. experiments/census_extended/phantoms_and_survivor_hunt/HANDOFF_ROADMAP_H.md:40 "- **Files:** h6" -> "- **Files:** h6/." (the rewrite ate "/.").
- N2. reviews/checks/z48/z48_lgh.py:11 comment "# reviews/referee_z48/ -> repository root" -> "# reviews/checks/z48/ -> repository root".
- N3. docs/OUTPUTS.md:47 "needs passagemath-eclib, which `requirements.txt` does not list, so the job installs `passagemath-eclib==10.8.14`" -> "needs passagemath-eclib, which `scripts/census/g1_full/requirements.txt` does not list, so the job installs it (10.8.14, from `requirements.txt`)".
- N4. experiments/curves_on_the_surface/genus1_classification/README.md:115 "(the tensor file at g1e's path)" -> "(the tensor file at g1e's path, written `<workspace>/ref082/...` since 0.9.0; no hash changed)": MANIFEST.txt, a checksum list, had a machine path in its file-name column normalised (91bb903); its own sha256 is quoted nowhere but MANIFEST.sha256, so no pin breaks.
- N5. (pre-existing) experiments/curves_on_the_surface/round16_moonshot/moonshot_m1_local/NOTES.md:25 and :33 name `experiments/research-pairing/moonshot_m1_local/`, a path that never existed -> `experiments/curves_on_the_surface/round16_moonshot/moonshot_m1_local/`; the scripts there still do not find the root (MOVED_IN_0.9.0, "Delivered records").
- N6. REPRODUCE.md "before tagging, start both by hand on the branch whose head is the commit)" -> "... is the commit; since 0.9.0's concurrency groups a waiting run is replaced by a newer push, so start them only when no other push is pending)".

### Not done
- Lean: nothing built (no Lean here); the Lean steps' path edits only read; the five moved scripts/*.lean are R100 and
  the audit outputs hold no path.
- Not run by REV09-A: ci four-points 3-4, census-support; research descents, research, research16, the rest of
  last-pair and scan-5000/15000 (stopped at the conductor's request; RS ran most locally; the GitHub run is the
  conductor's report, not seen by me). The PARI-at-4-GB list of REPRODUCE was not re-probed.
- REPRODUCE §3 offline install not tried (would run third-party build code).
- check_tiers kill tests, numbers, private-content sweep, newcomer test: REV09-B/T/N's lenses.

- 20:25 scan-15000 (keep, 20 min): class_selmer_linalg cross-checks and the full 5000 < m <= 15000 run with their diffs silent, 0 failing commands; stopped by the budget in tuple_descent.py batch. Final section written above; stop.
