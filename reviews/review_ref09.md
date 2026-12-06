> Integrator's note (DOCS, release 0.9.0; written with Claude, an AI model): the report of REF09, the separate pre-publication referee of the candidate `f0ec4f4` (after the fix batch of the four reviews REV09-T, -N, -A, -B): fit to publish once its four musts are applied; all 22 of its fixes were applied before the release (`CHANGES.md`, 0.9.0), its two tested patches in `scripts/checks/check_readme_numbers.py` and `scripts/checks/verify_manifest.py`. Copied from the conductor's reports folder (`reports/ref09.md`; sha256 85375aacdd2ad2c4…) with the machine paths of the workspace written `<workspace>/`, the name of the owner's client folder and the two quotations of its description that its should 5 removed from `review_rev09b.md` not repeated, and its closing line to the conductor about memory left out; file:line citations in it are of `f0ec4f4`. Its programs are in the conductor's scratch folder, not in this repository.

Written by an AI model (REF09), not read by a person.

# REF09: pre-publication referee of release 0.9.0

Started: Sat 5 Dec 2026 20:59 UTC. Object: <workspace>/int26 branch run26 at f0ec4f4 (cloned read-only to
<workspace>/ref09/tree). Hard stop 04:00 UTC Sun 6 Dec 2026.

## Already in the repository
(filled below)

## Log
- 20:59 UTC: read BRIEF_COMMON25, brief_ref09, wording_090, fixes_r26. Cloned int26@f0ec4f4 (244 MB). Scratch git at
  <workspace>/ref09.
- 21:05 UTC: read the four reviews' musts/shoulds (REV09-N 3 musts F5/F10/F20; REV09-A M1; REV09-B M1-M6; REV09-T M1-M2)
  and reports/docs.md "Fix batch" (F13 not applied, with reason; CITATION version/date and "<release date>" left for
  the release step).
- 21:20 UTC: step 1-2 reading done (README full, CITATION, LEDGER header + tier table, GLOSSARY, CONTRIBUTING,
  REPRODUCE). README authorship paragraph = wording_090 verbatim (script compare: True). Found so far: CITATION.cff:37-38
  still says the seven 0.9.0 items are "conditional on that release's review" (stale after REV09-T; must). README:57
  "every label used here" vs GLOSSARY:5 "the labels a reader meets most often" (should). Front-facing files: no
  "read by no person" refrain (searched README, CONTRIBUTING, GLOSSARY, REPRODUCE, MAP, LEDGER, CITATION, MOVED, topic
  READMEs, docs/reading/*, g1_full README).
- 21:35 UTC: step 5 (part): fresh `git archive` export at /tmp/ref09_export: quick.sh ALL OK (8.6 s), verify_manifest
  OK (7316 files), MANIFEST.sha256 sha256 852bc149... = docs.md's. Side finding: the same export placed inside another
  git repository (my scratch) fails verify_manifest ("listed but not tracked by git", "git: 0 tracked files"), because
  `git -C ROOT ls-files` answers for the enclosing repository. Plant test of README numbers
  (scripts/plant_readme.py, plant_census.py): caught 233/192 first screen, 256, 16, 27184, 1977, 8 of 192, 28, 39,
  seven, 13, 544, 60, 5148, 425/425/0. MISSED (no content check fails): the census methods line README:177-179
  (268, 122, 18, 6, 2, 9, "233 of the 425"), 152, "8 points", 416/9, 422/3, "three with gaps", "Nine ... 24-differentials",
  "degree 20 and 24", "78" (tier-A table), "13 GB". README:45-47 says the census section is checked by check_counts.py
  and census_table.py, and the other counts by check_readme_numbers.py: false for these. check_counts.py checks
  LEDGER's method rows, not README's (check_counts.py:300).
- 21:55 UTC: steps 2-4, 6 (part): reviewers' musts traced (N F5 applied; N F10 / B M2 applied differently, census
  methods line unchecked; N F20 applied; A M1 applied; B M1 applied with placeholders; B M3 applied (no path of the owner's client folder or
  /mnt/attach left; 7 pinned programs keep sandbox paths, declared); B M4 resolved by wording; B M5 applied to
  GLOSSARY but README:57 and MAP:9, :52 still say "every label"; B M6 applied (19 labels); T M1, M2 applied). Private:
  reviews/review_rev09b.md:17 (a longer description of the owner's folder) and :194 ("New things worth remembering ...",
  an agent-to-conductor memory note) were not shortened although the integrator's note at :1 says the parenthesis was.
  Stale: G2.md:223 "conductor's steer"; ROUND23_LR_NOTES.md:158 "needs Magma or new code" (not pinned).
- 22:10 UTC: step 5 done. In /tmp/ref09_export (fresh `git archive` of f0ec4f4, outside any git repo): README:56
  `find_result.py "5 mod 8"` run from /tmp (outside the tree): finds R-G1-1b-a (A-S8 fix works); `lean_theorems.py
  --count` from /tmp: 5148; CONTRIBUTING's rank-0 example (40, 9) with global.py under ulimit 4 GB: "40 9 CLOSED by
  ['w*K']" (0.5 s; PARI stack warnings as documented), row 4 of closing_curves_192.tsv is (40,9) w*K; REPRODUCE's
  closing_curves_192.py: OK (206 rows, 192 pairs); G1E folder README "How to rerun": --check, P5 diff, generic_cert
  check diff, line_cert 7 3 CERTIFIED (18 s), --perturb FAIL (kill test caught).
- 22:30 UTC: tested patch <workspace>/ref09/patch/check_readme_numbers.diff (3 more sentences: the census
  heading, the methods line, the earlier counts 416/9, 422/3, 418/7; sources check_counts_data.json): on the export,
  OK (19 sentences, 64 numbers), --selftest OK (16 plants refused), and all 9 census-line plants of plant_census.py now
  caught; `patch -p1 --dry-run` applies. Export restored (verify_manifest OK).
- 22:40 UTC: tested patch patch/verify_manifest.diff: skip the git comparison unless `git rev-parse --show-toplevel`
  is ROOT. Export inside another git repo: only the patched file's own hash differs (so after MANIFEST regeneration it
  passes); in the git clone the git comparison still runs (7316 tracked).
- 22:55 UTC: dry run of every proposed fix on the export (scripts/apply_fixes.py, 25 old->new texts, each found exactly
  once; plus patch/check_readme_numbers.diff): verify_manifest --write, then quick.sh ALL OK (check_readme_numbers 19
  sentences, 64 numbers; check_tiers 75 statements; check_links 521 files); ci.yml still parses. Export and /tmp
  run folders deleted.

## Already in the repository (filled)
REF09 adds no mathematics. Searched before writing checks: `scripts/checks/` (check_counts.py, check_readme_numbers.py,
check_tiers.py, check_pins.py, verify_manifest.py, quick.sh), reviews REV09-A/B/N/T and their pin finders. Used as is:
quick.sh, check_tiers, check_readme_numbers. **New** (scratch only, <workspace>/ref09/, not for the tree
except the two patches): scripts/plant_readme.py, plant_census.py (plant tests), pinned.py (own pin finder, the same
idea as REV09-B's), apply_fixes.py (dry run of every text fix below), patch/check_readme_numbers.diff (**extends**
check_readme_numbers.py), patch/verify_manifest.diff (**extends** verify_manifest.py).

## Fixes, ranked (file:line at f0ec4f4; old -> new; why). Every old text occurs once; all applied together on an
## export with the first patch: quick.sh ALL OK. No touched file is pinned (own pin finder).

### MUST
1. CITATION.cff:34 old "Lemma F and H^0(S^2 Omega) = 0), conditional on that release's review." -> new "Lemma F and
   H^0(S^2 Omega) = 0), confirmed by that release's separate AI review (REV09-T)." Why: the Zenodo abstract is the only
   place left that still states the condition after REV09-T (README:168-171, LEDGER:336/342, GLOSSARY, RI, NOVELTY and
   the seven item READMEs give the outcome). check_tiers does not see it (the tier letter is right).
2. README.md:45-47 claims "the census section by `check_counts.py` and `census_table.py`" and "the other counts ... by
   `check_readme_numbers.py`". False: planted 268->267, 122->121, 18->17, 6->5, 2->3, 9->8 in README:177-178 and
   "233 of the 425"->232 (README:178) pass every content check (only the manifest hash differs); check_counts.py:300
   checks LEDGER's method rows, census_table.py only docs/CENSUS_TABLE.md; check_readme_numbers.py:5-6 states the same
   false premise. Also unchecked: 152, "8 points", 416/9, 422/3 (README:185), "three with gaps", "degree 20 and 24".
   REV09-N F10 / REV09-B M2 (musts) were applied differently and not fully. Fix: apply
   <workspace>/ref09/patch/check_readme_numbers.diff (3 more sentences: census heading, methods line,
   earlier counts; sources check_counts_data.json; 19 sentences, 64 numbers; selftest 16 plants refused; all 9 census
   plants caught); then README.md:45-46 old "the census section by `check_counts.py` and\n`census_table.py`, the other
   counts of the first screen and of the sections below by `check_readme_numbers.py`, the" -> new "the census section
   by `check_counts.py`,\n`census_table.py` and `check_readme_numbers.py`, most other counts of the first screen and of
   the sections below by\n`check_readme_numbers.py` (its docstring lists them; the rest, such as 152 or the 8 points over
   ℚ(i), are traced in `LEDGER.md`), the"; check_readme_numbers.py:5-7 old "from. check_counts.py and census_table.py
   already check the census section (425 listed, ... 233 / 192), lean_theorems.py --check the theorem count and
   check_tiers.py the tiers;\nthis script checks the rest:" -> new "from. check_counts.py checks the census triple (425
   listed, 425 closed, 0 open), census_table.py docs/CENSUS_TABLE.md,\nlean_theorems.py --check the theorem count and
   check_tiers.py the tiers; this script checks the numbers below (the\ncensus section's heading, methods line and
   earlier counts included):"; quick.sh:8 old "every census count stated in the text agrees with its source (Lean
   lists, data files)" -> new "the census counts stated in LEDGER.md and the other documents it reads agree with their
   sources"; CHANGES.md:11 old "42 numbers in 16 sentences against their source files, 10 planted changes refused;" ->
   new "64 numbers in 19 sentences against their source files, 16 planted changes refused;". (Exact strings:
   scripts/apply_fixes.py.)
3. README.md:57 old "every label used here (G1E, M3-12, `F0`, REV25-A, run 17, …), in a line or two." -> new "the
   labels used most often here (G1E, M3-12, `F0`, REV25-A, run 17, …), in a line or two; `find_result.py` finds the
   rest."; MAP.md:9 old "every label is explained in [docs/GLOSSARY.md](docs/GLOSSARY.md)." -> new "the labels met most
   often are explained in [docs/GLOSSARY.md](docs/GLOSSARY.md)."; MAP.md:52 old "(0.9.0) Every label a reader meets
   (tiers, ...), one or two lines each, with where it lives" -> new "(0.9.0) The labels a reader meets most often
   (tiers, ...), one or two lines each, with where they live; `find_result.py` for the rest". Why: REV09-B M5 (must)
   was applied to GLOSSARY:5 only; the front page still makes the claim REV09-B found false (18 of 30 labels absent).
4. Release step (already listed by DOCS as not done; must before the tag): CITATION.cff:14-15 version 0.8.5 -> 0.9.0
   and date-released; "<release date>" at CHANGES.md:3 and LEDGER.md:7; MANIFEST.sha256 regenerated last after the
   fixes above; ci.yml (full) and research.yml green on that exact commit before tagging (REPRODUCE §4: "A release is
   made only from a commit on which both are green"; the fix batch was not CI-run, CHANGES.md:12).

### SHOULD
5. reviews/review_rev09b.md:17 old (a longer description of the owner's folder) -> new
   "(a folder on the owner's computer)"; :194 delete the bullet "- New things worth remembering (from this review, not
   memory): ... (corrected in the log)." Why: the integrator's note at :1 says this parenthesis was shortened; it was
   not, and :194 is an agent-to-conductor memory hand-off about the owner (private/internal content). Not pinned.
6. "By hand" (17 times in LEDGER, e.g. :131 "re-derived by hand", :143 "checked by hand", :196 "derived by hand";
   RESULTS_INDEX:400 "proved by hand") can be read as a person's check, against the owner's rule. Add to
   docs/GLOSSARY.md §1 before the row "class A / class B (outputs)": "| **by hand** | Derived or checked in writing,
   without a program; in this repository by an AI model (the writer or a separate AI review), unless a person is
   named. | `LEDGER.md` |".
7. scripts/checks/verify_manifest.py:44: a release archive unpacked inside another git work tree (e.g. a home folder
   kept in git) fails with 7316 "listed but not tracked by git" lines and "git: 0 tracked files" (reproduced). Patch
   <workspace>/ref09/patch/verify_manifest.diff (use git only if `git rev-parse --show-toplevel` is ROOT);
   tested in both cases.
8. docs/FOUR_POINTS.md:168 "Read by nobody but its authors (a person who is not a number theorist, and an AI model)"
   is the one sentence outside reviews/ saying that a person read a whole argument. Consistent with the new README
   only if the owner did read it: owner to confirm; if not, REV09-B M4's text ("Read by no person (written by an AI
   model; its reviews, all by separate AI agents, are named in `LEDGER.md`)"). REV09-B M4 otherwise acceptably resolved.
9. experiments/curves_on_the_surface/genus1_classification/run_1977/ROUND23_LR_NOTES.md:157-158 old "needs a rank\n
   bound first, which needs Magma or new code." -> new "needs a rank\n  bound first, which this run did not compute."
   (the last "needs Magma" sentence outside reviews/ and pinned files; REV09-B S9's class).

### NIT
10. docs/GLOSSARY.md:7-8 the find_result sentence twice: old "follow the link\nor search with `python3
    scripts/tools/find_result.py "<label>"`." -> new "follow the link."
11. experiments/curves_on_the_surface/genus2/G2.md:222-223 old "paused on the\n  conductor's steer of 3 Dec 16:00)" ->
    new "paused on\n  3 December 2026)" (REV09-B S10 fixed :354, :463, not this one).
12. experiments/curves_on_the_surface/genus1_bound/lowdeg/magma/README.md:50 old "(prepared on the Mac)" -> new
    "(prepared on the owner's computer)" (REV09-B N7 missed it).
13. experiments/curves_on_the_surface/genus1_classification/README.md:90 old "(about 7 pages; H1.md §5)" -> new
    "(about 8 pages; H1.md §5, `docs/reading/G1E_READER.md` §5)" (the reader says 8 since REV09-B N1).
14. CITATION.cff:20 old "D: computed or experimental)." -> new "D: computed or experimental, or a written proof
    resting on quoted theorems)." (as README:23, LEDGER; the abstract names G1-B, which is that kind).
15. README.md:140 old "as aiXiv:2612.00004," -> new "as aiXiv:2612.00004v1," (README:94 says v1).
16. README.md:150 old "read only through page readers" -> new "read only through text-extraction tools, not on the
    printed page".
17. experiments/README.md:6 old "`explore5/` §1" -> new "`local_laws_and_pairings/explore5/` §1" (the other items of
    that list carry their topic folder; `explore5/` does not resolve from there).
18. .github/workflows/ci.yml:297 step name old "every tier stated for a labelled result agrees with LEDGER.md" -> new
    "the tiers of the results in its list agree with LEDGER.md" (REV09-B S7 fixed REPRODUCE and quick.sh, not this).
19. REPRODUCE.md:3 old "[0.9.0: the three levels below were added by DOCS, an AI model; the sections after them are
    the detailed reference.]" -> new "The three levels below are the summary; the sections after them are the
    detailed reference." (an agent name in the second line of a front document).
20. README.md:95 old "(REFK14's wording, exactly as" -> new "(in the words of the separate Lean review REFK14, exactly
    as" (REV09-N F4's class).
21. experiments/fibre_arithmetic_and_selmer/selmer_e08/README.md:16 old "`E_08`'s 2-Selmer group as the kernel of the
    explicit matrix, every local image" -> new "for coprime `m, n` with `m − n` odd, `E_08`'s 2-Selmer group as the
    kernel of the explicit matrix, every local image" (REV09-T M1's hypothesis, in the topic README too).
22. REPRODUCE.md:177 old "and `AUDIT_REQUEST.md` lists the questions" -> new "and
    [docs/AUDIT_REQUEST.md](docs/AUDIT_REQUEST.md) lists the questions".

## Brief items: findings
1. First impression: README's first screen (lines 1-49) is clear, honest and professional: the problem is open, three
   established lines with tiers, the tier key, the authorship paragraph, three commands. GLOSSARY, CONTRIBUTING,
   REPRODUCE read well; defects above (3, 10, 16, 19, 20). Very long source lines (README:23, :122, CHANGES) render fine.
2. Authorship: README "How this was made" = wording_090 verbatim (scripted compare). CITATION abstract carries the same
   content with the AI disclosure (lines 38-42). LEDGER tier table C/D as approved (D in two kinds, acceptable).
   CONTRIBUTING rule 8 = the convention. No "read by no person" refrain in the front documents (README, CONTRIBUTING,
   GLOSSARY, REPRODUCE, MAP, LEDGER, CITATION, NOVELTY intro, MOVED, topic READMEs, docs/reading/*, g1_full README);
   it stays in records, CHANGES history and Lean headers, as the rule says. No sentence found that says a person checked
   a proof; "reviewed the results" (README:29, CITATION:39) is the owner's approved text and is followed by what checked
   each result; fixes 6 and 8 for "by hand" and FOUR_POINTS:168.
3. Reviewers' musts: REV09-N F5 applied (README:162-171, GLOSSARY, link); F10 applied differently, not fully (fix 2);
   F20 applied (G1_FULL_SYSTEM.md:450). REV09-A M1 applied (CHANGES:3-4). REV09-B M1 applied with release placeholders
   (fix 4); M2 = fix 2; M3 applied (no path of the owner's client folder, /mnt/attach left; 7 pinned programs keep sandbox paths, named);
   M4 resolved by the wording (fix 8 for the owner); M5 applied to GLOSSARY, missed on README/MAP (fix 3); M6 applied
   (19 labels; check_tiers OK, 75 statements, selftest OK). REV09-T M1, M2 applied (LEDGER:359, RI:420-421,
   NOVELTY:459-460). F13 (single-file G1E proof) not applied, reason given in CHANGES: acceptable.
4. Tiers: check_tiers OK and --selftest OK; read: README, CITATION, GLOSSARY, CONTRIBUTING, MAP, LEDGER table agree
   (Θ₄ C, G1-B D, 1977-line run D, C1 0.8.5 form C, the seven 0.9.0 items C). REV09-T outcome (7 hold, 3 with wording
   gaps, none back to D) is stated in README, LEDGER, RI, NOVELTY, GLOSSARY, CHANGES and all seven item READMEs; only
   CITATION still says "conditional" (fix 1).
5. Reproducibility: fresh git-archive export of f0ec4f4: quick.sh ALL OK (8.6 s), verify_manifest OK (7316 files),
   MANIFEST.sha256 sha256 852bc149a48a3c4916ada70f1db8e7fe7c4ef5fb75d7c5b90d25b9308f1e3b30 (= DOCS's); in the git clone
   OK with git (7316 tracked). README commands: find_result.py "5 mod 8" from /tmp finds R-G1-1b-a; lean_theorems
   --count 5148 from /tmp; CONTRIBUTING (40, 9) global.py "CLOSED by ['w*K']"; closing_curves_192.py OK (206 rows, 192
   pairs); G1E folder README reruns: P5, generic_cert check, line_cert 7 3 CERTIFIED, --perturb FAIL (kill test).
   No Lean build (no Lean here), no CI run.
6. Private and stale: no personal details of the owner (searched employer, family, towns, e-mail, other projects);
   machine paths only in the seven declared pinned programs and pinned review files; fixes 5, 9, 11, 12 for what is
   left. "What a person must read" headings are reader lists, kept.

## Final
23:00 UTC, 5 Dec 2026. Counts: 4 must (one of them the known release step), 5 should, 13 nit; 22 numbered fixes. Fit to
publish after the musts: yes. Nothing wrong found in the mathematics' tiers, the counts (425/425/0; 233/192; 5148), the
Lean count, the authorship wording or the reproducibility of the quick check. Not done: no Lean build, no CI run, no
rerun of long programs, no literature search (none needed). Nothing pushed, posted or sent; int26 untouched (my clone
<workspace>/ref09/tree; temp copies deleted).
- 23:02 UTC: clone <workspace>/ref09/tree deleted to free disk (the scripts take the tree path as an
  argument; rerun them on int26 or a fresh clone). Scratch git: <workspace>/ref09 (scripts/, patch/).
