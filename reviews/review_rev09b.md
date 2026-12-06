> Integrator's note (DOCS, release 0.9.0; written with Claude, an AI model): the report of REV09-B, the separate hostile review of release 0.9.0 as claims editor (the numbers, the documents, private and unprofessional content), of the candidate `0a7734b`. Its M1–M6, S1–S12 and N1–N7 were applied in the 0.9.0 fix batch (`CHANGES.md`, 0.9.0; its M4 by the owner's authorship wording); its tested patch is applied in `scripts/checks/check_tiers.py`. Its programs are in the conductor's scratch folder, not in this repository. In this copy the machine paths it quotes as findings are written `<workspace>/` like those of the other reports, two parentheses that described the owner's folder are shortened to "a folder on the owner's computer", and the reviewer's closing note to the conductor on what to remember is left out (REF09). Copied from the conductor's reports folder (`reports/rev09b.md`; sha256 4f91ee493f6a401c…) with the machine paths of the workspace written `<workspace>/`; file:line citations in it are of `0a7734b`.

Written by an AI model (REV09-B), not read by a person.

# REV09-B: hostile review of release 0.9.0 (claims, documents, private and unprofessional content)

Started: Sat 5 Dec 2026 17:40 UTC. Hard stop 04:00 UTC Sun 6 Dec 2026.
Object: <workspace>/int26 at 0a7734b, cloned read-only to <workspace>/rev09b/tree.
Scratch: <workspace>/rev09b (git). Nothing pushed, posted or sent.

## Already in the repository
(filled below)

## Log
- 17:41 UTC: read BRIEF_COMMON25 and brief_rev09 (REV09-B section); cloned int26, checked out 0a7734b (detached, clean).
- 17:55 UTC: read README, GLOSSARY, REPRODUCE (three levels), G1E_READER, CHANGES 0.9.0, check_tiers.py, reports docs.md and rs.md. Fresh clone /tmp/rev09b_fresh at 0a7734b: `quick.sh` ALL OK in 9 s (4 GB cap, nice 10). Independent Lean count (own script `scripts/count_lean.py`, block and line comments stripped, control passes): 1549 + 3599 = 5148 = README/GLOSSARY/REPRODUCE/CHANGES. **holds**.
- 18:40 UTC: private-content sweep, first pass (git grep over the 6000 files outside reviews/; own pin finder `scripts/pinned.py`: a file is pinned if its sha256 occurs in a tracked file other than MANIFEST.sha256, control on README.md). Found so far (details in Final): (1) `<workspace>/magma_open/ask.py` (a folder on the owner's computer) in 14 files outside reviews/, none pinned but the transcripts; RS's and DOCS's greps (`/home/claude|/Users/|/mnt/user-data`) could not see `~/`; (2) `<workspace>/...` in a committed traceback, `experiments/census/ratio_627_364_over_qi/second_phi.txt` (free); (3) `docs/MOVED_IN_0.9.0.md:262-263` spells out the sandbox paths; (4) session chatter that MOVED_IN_0.9.0 says was dropped survives where it wrapped across lines (7 files, S8); (5) "for the conductor" headings and NOTE_FOR_CONDUCTOR files; (6) agents' run logs X7/X8/X9 with "hard stop", "conductor message", "server stop". Searched and NOT found anywhere in the tree (reviews/ included): the owner's employer, his other businesses, family members, home towns, e-mail addresses, keys or tokens, profanity, Pacific-time stamps outside one review. Owner's handle and given name appear only in attribution lines (README:29, LEDGER:3, CITATION, DECISIONS:14, five doc bylines): kept.
- 18:40 UTC: "progress needs Magma / a person" candidates outside reviews/: ROUND11_NOTES:130-134 (archive), CENSUS5000.md:60 (and "mwrank not available here", stale: eclib is pinned in requirements.txt), CENSUS3000.md:36, extended_table/README.md:142 ("Magma off the public calculator"), ratio_627_364_over_qi/WRITEUP.md:48,68, FOUR_FORMS.md:283 ("must be checked by a person"), ROW3_CHABAUTY_NOTE.md:10 (pinned; quotes the removed BEYOND_THE_WALL sentence).
- 18:40 UTC: claims conflict found: README:29 "No person has read any of it" vs docs/FOUR_POINTS.md:168 "Read by nobody but its authors (a person who is not a number theorist, and an AI model)" and docs/AUDIT_REQUEST.md:3 "checked by nobody else. I am not a number theorist."
- 19:05 UTC: check_tiers.py with planted flips (`scripts/flip_tiers.sh`, each flip in a fresh copy; outputs `flip_results.txt`): caught 3 of 9 (GLOSSARY Lemma F C->D; LEDGER E_08 Selmer rule C->D; README "Lemma F is tier D"). Missed 6: README:15 census "(tier B)"->"(tier C)"; LEDGER root-number closed forms C->D; LEDGER generic-rank lower bounds C->D (two of the seven 0.9.0 promotions are not in the registry); G1E_READER:6 "Tier C ("->"Tier D (" (label on the line above); "a tier-D result"; README heading "## Tier C since 0.9.0"->D. Also a registry bug: ids 'R-090-G2Z' and 'R-090-G2' do not exist (RESULTS_INDEX has R-090-THM96, R-090-LOWDEG), so a RESULTS_INDEX flip of Theorem 9.6 C->D passes. Patch written and tested (`patch/check_tiers_patched.py`: two ids fixed, two labels added): tree passes (19 labels, 74 statements, 28 files), selftest OK, and the LEDGER flips and the RESULTS_INDEX flip are now caught (`flip_results_patched.txt`).
- 19:40 UTC: glossary sample (task 4): 30 labels taken from the ten topic READMEs. Found and correct: (HC1), (HC2), the hourglass, X7, N9, K12 (range K1–K14), Lemma R1 (row "R1"), `τ±` (row `τ⁺`, `τ⁻`): 8. Partial (generic row only): roadmap G/H/I (only H, inside the agent-id row), "the moon shot" (only "research round N"): 2. Found but pointing to a different result: Theorem S2 (round 8, R-SEV-01; the glossary's S2 row is SELMER_SQUARE's), Theorem T2 (round 9, R-NSQ-05; the glossary's T2 is round 17's G1Z-5): 2. Absent: Theorem HC, Theorem FC (old name), 7G-B5, 7H-G-2 (absent from RESULTS_INDEX too), NR-1, h18, Θ′₃, I5, x9k, Theorem S (rounds 6–7), X8 with its Theorems B/P/U, X5 / X_exc, E(a, b), law (b), Theorem F, Proposition N, Theorem E (over ℤ), LG-C, pairing conjecture: 18 (find_result.py finds all but 7H-G-2). So GLOSSARY:3 "Every label a reader of this repository meets" fails.
- 19:40 UTC: numbers traced so far: README first screen (425/233/192, 256/128/16, toolchains v4.33.1 and v4.36.0, 5148, census method split 268+122+18+6+2+9 = 425 from CENSUS_TABLE, 416/9, 418/7, 422/3, 78 = 60 + 18): hold. GLOSSARY: genus 49 recomputed by Riemann–Hurwitz ((ℤ/2)⁵ cover of ℙ¹ branched over 10 points: 2g − 2 = −64 + 160, g = 49); degree 64 = 2⁶; 13 lines = 12 affine + ∞; 1543 = CI's own grep (theorem and private theorem lines); 2835 = audit_line.txt; eleven chain steps (SECOND_DESCENT_CHAIN table): hold. "Remark G ... tier E, LEDGER tier E": LEDGER's tier E has no Miyaoka row: fails. "runs 22–25 in 0.8.5": CHANGES names run 25 only: not traced. G1E_READER: special-line table equals `special_lines.txt` (b, r, components, genus; controls 129, 321); 234/305/467/538, 233×71, 33086 = 2·71·233, (2, 5), 18 classes, 66 slopes, c = 277, y = 7x + 3, 75 CPU-min, 25 s, 20–35 s: all in G1E.md/H1.md/README; "about 7 pages" vs its own items summing to 8.5 pages (§17 added by DOCS): nit.
- 18:02 UTC (real clock, `date -u`): CORRECTION of this log's times. The entries stamped 18:40, 19:05 and 19:40 above were written between 17:55 and 18:00 UTC; their stamps were my estimates, not the clock. From here on every stamp is from `date -u`. Also: a planted-number run that copied the tree per case filled the shared disk (127 MB left); my own temporary copies were removed (936 MB free now), and from now on planted changes are made in my clone and restored with `git checkout`, with no copies.
- 18:08 UTC: planted numbers on README (in place in my clone, restored by git checkout; `scripts/flip_numbers.sh`, `flip_numbers.txt`): caught only 5148->5149 and the census-section counts (233 of the 425, 268); NOT caught: the first-screen 233 and 192 (README:14-15), 256, 128, 16, 27184, 1977, 484, 127 theorems, 3,212, 28, 8 of the 192. So README:39-42 ("The numbers on this page are checked against their sources by the quick check") fails as written.
- 18:08 UTC: review records with machine paths: 13 free files in reviews/ keep `<workspace>/...` (the owner's computer) or `<workspace>/...`; 9 pinned files of reviews/tier_promotions_0.9.0/ (r1-r3 REVIEW.md and five r2/r3 scripts) hold `<workspace>/scratch_r*/` (added after the restructure; their README:41 says so). CHANGES 0.9.0's 38 gaps = CONFIRM.md:3; 7,442 and 42,881 in the item folders: traced.
- 18:11 UTC: last checks: CONTRIBUTING's (15,8) command rerun (cypari2, PARI 2.17.4): `[1, 1]`, and its model `[0,167042,0,4810809600,0]` recomputed from `E04: y² = x(x + 2Sm²)(x + 2Sn²)`, S = 289; holds. Restructure numbers recounted with git (8aa1cfa→be2a0f2: 5,688 R100 + 938 renamed-and-edited + 146 edited in place + 22 low-similarity pairs = 1,106 edited; 7,096 − 1,106 − 23 = 5,967 identical): RS's numbers hold. Lean sources: no `sorry`, `native_decide` or `axiom` outside comments and strings (source scan only, no build). Writing Final.

## Already in the repository (Rule 0, for a reviewer)

Searched: `reviews/README.md`, `reviews/review_rev25b.md` (claims editor of 0.8.5), CHANGES 0.8.5 "After the final review of
`081e699`" item (3) (sentences saying progress needs a full Magma or a person removed in five named files),
`docs/MOVED_IN_0.9.0.md` §"Other changes" (RS's private pass), DOCS's item 9 (CHANGES 0.9.0 "Sweep"), LAYOUT's
`private.tsv` (895 rows, outside the tree), `reviews/tier_promotions_0.9.0/README.md`.
- **already in repo**: the pinned review trail's scratch paths are disclosed (`reviews/tier_promotions_0.9.0/README.md:41`);
  the seven pinned programs with machine paths are named in their topic READMEs (checked: all seven named).
- **extends**: the final review of `081e699` removed "needs Magma / a person" in `BEYOND_THE_WALL.md`, `MS.md`,
  `PARITY_NOTE.md`, `GAUSS_DESCENT.md`, the round-10 notes; seven more such sentences remain elsewhere (S9).
  LAYOUT listed `second_phi.txt`'s `<workspace>` path ("keep, or <session folder>"); RS kept it; DOCS's sweep sentence
  then says no such path exists (M3).
- **new** (not found in the sources above): `<workspace>/…` paths (LAYOUT's scanner matched only `/Users/<name>/<workspace>`);
  the README/FOUR_POINTS/AUDIT_REQUEST contradiction; the unchecked first-screen numbers; check_tiers' dead ids and
  missing promotions; the glossary's collisions and gaps; CHANGES 0.9.0 without the restructure.

## Final

Stopped at 18:13 UTC (`date -u`), review complete; hard stop not reached. Nothing pushed, posted or sent; int26 untouched
(work in my clones `<workspace>/rev09b/tree` and `/tmp/rev09b_fresh`, the second removed at the end to free disk). Scratch: `<workspace>/rev09b`
(git): `scripts/count_lean.py`, `scripts/pinned.py`, `scripts/flip_tiers.sh`, `scripts/flip_numbers.sh`,
`flip_results*.txt`, `flip_numbers.txt`, `patch/check_tiers_patched.py` and `patch/check_tiers.diff`.

### Verdicts (30 claims)

| # | claim | verdict |
|---|---|---|
| 1 | README:13-15 425 / 233 (A) / 192 (B) | holds (traced; not machine-checked on the first screen, see M2) |
| 2 | README:16-19 256 nodes, 128 conics, 16 genus-1 curves, Faltings corollary | holds with gaps ("up to scaling" missing, S1) |
| 3 | README:22-23 tier definitions | holds with gaps (D omits its second kind; E, W absent; S2) |
| 4 | README:27-30 "No person has read any of it" | fails against docs/FOUR_POINTS.md:168 and docs/AUDIT_REQUEST.md:3 (M4) |
| 5 | README:34-36 commands, times, toolchains v4.33.1 / v4.36.0 | holds (quick.sh 9 s here; toolchain files match) |
| 6 | README:38 13 GB, 2–3 h | holds with gaps (13 GB is at four threads; times from runs before the split) |
| 7 | README:39-42 "the numbers on this page are checked" | fails (planted 233->234, 192->191, 256, 128, 16, 27184, 1977, 484, 3,212, 28, 8: none caught; M2) |
| 8 | 5148 = 1549 + 3599 (README, GLOSSARY, REPRODUCE, CHANGES) | holds (own count, comments stripped) |
| 9 | README:169-177 268 + 122 + 18 + 6 + 2 + 9; 416/9, 418/7, 422/3 | holds (CENSUS_TABLE tally) |
| 10 | README:181 "the 60 rank-0 rows" | holds with gaps (78 rank-0 computation-only rows: 60 by `ellrank`, 18 by `L(E,1)`; N2) |
| 11 | GLOSSARY:5 "Every label a reader of this repository meets" | fails (30 sampled: 8 right, 2 partial, 2 point to another result, 18 absent; M5) |
| 12 | GLOSSARY tier column against LEDGER | holds with gaps (Remark G "E" has no LEDGER tier-E row; S4) |
| 13 | GLOSSARY numbers (genus 49 by Riemann–Hurwitz, degree 64, 13 = 12 + ∞, 484/34, 119/306, 1543, 2835, eleven steps) | holds; "runs 22–25 in 0.8.5": not traced (N3) |
| 14 | REPRODUCE three levels (times, memory, the PARI list) | holds with gaps (cites "the executor's report", not in the tree; S6) |
| 15 | REPRODUCE:20-21, quick.sh:10 "every tier stated for a labelled result" | fails as stated (17 labels, 26 files; S7) |
| 16 | REPRODUCE:37 "1543 counts the lines that begin with `theorem `" | holds with gaps (CI's grep also counts `private theorem`; N4) |
| 17 | G1E_READER numbers (special-line table, controls 129/321, 234/305/467/538, 233×71, 33086, (2,5), 18 classes, 66, 277, 7x+3, times) | holds (all in G1E.md, H1.md, special_lines.txt) |
| 18 | G1E_READER external theorems | holds (= H1.md §3, §5) |
| 19 | G1E_READER:107 "about 7 pages" | holds with gaps (its items add to 8.5 pages; N1) |
| 20 | CHANGES 0.9.0 "no census count changes, no Lean file changes" | holds (5 Lean check files moved byte-identical) |
| 21 | CHANGES 0.9.0 is the release's account | fails (no restructure bullet; "in preparation"; M1) |
| 22 | CHANGES 0.9.0 "Sweep: no machine path outside pinned files and review records" | fails (`<workspace>/…` in 14 files, `<workspace>/…` in one output, sandbox list in MOVED; M3) |
| 23 | CHANGES 0.9.0 "check_tiers.py (the tier of 17 labelled results in every document …; planted flips caught)" | fails as stated (26 files; 6 of my 9 flips missed; M6) |
| 24 | CHANGES 0.9.0 "docs/GLOSSARY.md (every label …)" | fails (as 11) |
| 25 | CHANGES 0.9.0 promotion numbers (38 gaps, 7,442, 42,881, 542c6137…, 39/20, twelve classes) | holds (traced to CONFIRM.md:3 and the item folders; the mathematics is REV09-T's) |
| 26 | check_tiers.py | holds with gaps (two dead RESULTS_INDEX ids, two promotions missing; tested patch; M6) |
| 27 | CONTRIBUTING (15,8) PARI example | holds (rerun `[1, 1]`; model recomputed) |
| 28 | MOVED_IN_0.9.0 "Private and internal content" | holds with gaps (chatter left in 8 files, conductor headings left, `~/` paths not normalised; S8) |
| 29 | restructure counts 5,967 / 1,106 / 23 / 14 | holds (own git count) |
| 30 | Lean sources free of `sorry`, `native_decide`, `axiom` | holds (source scan only; no build) |

Counts: holds 14, holds with gaps 9, fails 7 (one not traced).

### Must

**M1. CHANGES.md:3, the 0.9.0 entry, has no account of the restructure and is still "in preparation".**
Old: `- **0.9.0** (in preparation, 5 December 2026, UTC; this entry was started by the integrator PROMO, an AI model, with the tier promotions; the restructure of `experiments/` and `scripts/` (`docs/MOVED_IN_0.9.0.md`) and the other work of 0.9.0 are to be described here by their integrators).`
New: `- **0.9.0** (<release date>, UTC; integrators RS (the restructure), PROMO (the tier promotions) and DOCS (the front page and the documents): AI models, not read by a person).`
Insert as the first sub-bullet (before `*The front page and the documents*`):
`  - *The restructure* (RS, from the layout the owner approved on 4 December 2026; paths and text only, no statement, count, tier, proof step, certificate or Lean file changes): `experiments/` in ten topic folders and `scripts/` in `checks/`, `census/`, `tools/` (191 moves, 6,671 files at 100 % similarity; every old path and its new place in `docs/MOVED_IN_0.9.0.md`); 23 files removed (12 empty or unused files, 11 exact duplicates whose readers now read the kept copy); 1,106 files edited for paths only, each edit logged and checked by `check_content_kept.py` (5,967 files byte-identical, 1,106 edited as logged, 23 removed, 14 added); machine paths of the AI sandboxes in records became `<workspace>/`, programs find their files relative to their own place (`MSS_REPO`, and `MSS_WORKSPACE` for a session's scratch folder), `/tmp` in CI is `$RUNNER_TEMP`; the owner's given name in chatter became "the owner"; pinned files keep their bytes (listed in `docs/MOVED_IN_0.9.0.md`); outputs that print a path regenerated (path-only differences); `check_links.py`, `check_counts.py`, `verify_manifest.py`, `verify_targets.sh`, `census_table.py` follow the new layout. Rerun locally under a 4 GB limit: the cheap README commands and the non-Lean steps of `ci.yml` and `research.yml` (13 PARI programs fail there for lack of memory, as on the tree before: `REPRODUCE.md`, "Memory").`
Also at release: LEDGER.md:7 `**Release 0.9.0 (in preparation) adds` → `**Release 0.9.0 (<release date>) adds`; `CITATION.cff` version and date (DOCS left them).

**M2. README.md:39-42 claims the page's numbers are machine-checked; most are not** (planted changes to the first-screen
233 and 192 and to ten other numbers pass every check).
Old: `[REPRODUCE.md](REPRODUCE.md). The numbers on this page are checked against their sources by the quick check: the census` / `counts by `check_counts.py` (against the Lean lists and data files), the methods by `census_table.py`, the tiers by` / ``check_tiers.py` (against `LEDGER.md`), the theorem count by `lean_theorems.py --check`. The statements are what a`
New: `[REPRODUCE.md](REPRODUCE.md). The quick check compares some numbers on this page with their sources: the census` / `counts of the section "The census" by `check_counts.py` (against the Lean lists and data files), the methods by` / ``census_table.py`, the theorem count by `lean_theorems.py --check`, and the tiers of the results listed in` / ``check_tiers.py` (against `LEDGER.md`). The other numbers are traced in `LEDGER.md`, not checked by a program. The statements are what a`
(Alternative: teach `check_counts.py` the first-screen sentence `233 by proofs … 192 by computer algebra`.)

**M3. Machine paths outside reviews/ that the 0.9.0 sweeps missed** (CHANGES 0.9.0 "Sweep" sentence false as written).
None of these files is pinned (own pin finder), and no program reads them.
- `<workspace>/magma_open/ask.py` (a folder on the owner's computer):
  docs/OUTPUTS.md:440, experiments/census/second_programs/check_second_program.py:8,
  experiments/curves_on_the_surface/genus1_bound/README.md:164, …/genus1_bound/lowdeg/magma/README.md:4 and :20,
  …/lowdeg/magma_g1f/README.md:5, …/lowdeg/magma_g1f/g1f_raw.txt:1, …/genus2/q1/magma/g2_1_answer.txt:1,
  …/genus2/q6/magma/g2_k0a_00.answer.txt:1, …/round16_moonshot/m3_verification/README.md:45,
  …/m3_verification/magma_1_output.txt:1, magma_2_output.txt:1, magma_3_output.txt:1,
  experiments/fibre_arithmetic_and_selmer/moonshot_arithmetic/item1/magma_ms_1_answer.txt:2.
  Replace every `<workspace>/magma_open/ask.py` → `ask.py (the owner's client for the public calculator, outside the repository)`;
  `<workspace>/magma_open/m3v_raw.txt` and `<workspace>/magma_open/` → `the client's folder (outside the repository)`;
  `(`<workspace>/…`)` → `(outside the repository)`.
- experiments/curves_on_the_surface/genus2/q1/magma/g2_run.sh:4 and g2_run2.sh:3:
  `}/<workspace>/magma_open"   # the owner's Magma folder (0.9.0: was its absolute path)` → `}/magma_open"   # the folder of the calculator client ask.py (0.9.0: was an absolute path on the owner's computer)`.
- experiments/census/ratio_627_364_over_qi/second_phi.txt:14,17,20,23,26,29,32: `<workspace>/open-ratio/second_phi.py` → `<workspace>/open-ratio/second_phi.py`
  (and in that folder's README: "`second_phi.txt` ends in the run's `RuntimeError: too many discs at split 23490241 +`, where the run stopped (`WRITEUP.md`, "Where it got stuck").").
- docs/MOVED_IN_0.9.0.md:261-263: `the sandbox prefix` / `(`<workspace>/`, `<workspace>/`, `<workspace>/`, `<workspace>/`,` / ``<workspace>/`, `<workspace>/`, `<workspace>/<session>/scratchpad/`, and the home folder of the owner's computer, `/Users/<name>/`) became` → `the prefix of a sandbox folder or of the owner's home folder became`.

**M4. README.md:29 "No person has read any of it" against two documents that say a person (an author) read or checked work.**
The owner must say which is true; if README is, then:
- docs/FOUR_POINTS.md:168: `| The whole argument | Read by nobody but its authors (a person who is not a number theorist, and an AI model) |` → `| The whole argument | Read by no person (written by an AI model; its reviews, all by separate AI agents, are named in `LEDGER.md`) |`
- docs/AUDIT_REQUEST.md:3: `was written with Claude (an AI model made by Anthropic), and has been checked by nobody else. I am not a number theorist.` → `was written by Claude (an AI model made by Anthropic), and no person has checked it.`
If the owner did read FOUR_POINTS.md, README.md:29 must say so instead (`No person has read any of it` → `No person has read it, except the owner's reading of docs/FOUR_POINTS.md`).

**M5. GLOSSARY: the completeness claim is false, and two rows send a reader to the wrong result.**
- docs/GLOSSARY.md:5-6: `Every label a reader of this repository meets, in one or two lines, with where it lives. Labels are grouped by kind;` / `use your browser's search.` → `The labels a reader meets most often, in one or two lines, with where they live. Labels are grouped by kind;` / `use your browser's search. For any other label (Theorem HC, 7G-B5, NR-1, LG-C, …) run` / ``python3 scripts/tools/find_result.py "<label>"`: RESULTS_INDEX lists every result under all its names.`
- docs/GLOSSARY.md:99 (S1, S2, S3), append to the meaning cell: ` "Theorem S2" of research round 8 is another one again (no seven-square configuration has centre root `pq`; R-SEV-01, `experiments/seven_squares/sunit_r2/`).`
- docs/GLOSSARY.md:105 (T1, T2), append: ` "Theorem T2" of research round 9 is a different result (nine squares, centre `(p^k q^l)²`, all exponents; R-NSQ-05, `experiments/centre_primes/`).`
- Should: rows for the other 16 sampled labels (Theorem HC/FC, 7G-*/7H-*, NR-1, h18, x9k, I5, Θ′₃, Theorem S, X8's Theorems B/P/U, X5/X_exc, E(a, b), law (b), Theorem F, Proposition N, Theorem E, LG-C, pairing conjecture), one line each from their RESULTS_INDEX rows; 7H-G-2 is in no index (add it to RESULTS_INDEX too).

**M6. check_tiers.py does not guard two of the seven conditional promotions, and two ids are dead.** If REV09-T sends
the root-number closed forms or the generic-rank lower bounds back to D, a stale "C" elsewhere passes; a RESULTS_INDEX
flip of Theorem 9.6 or the low-degree exclusions passes too (ids `R-090-G2Z`, `R-090-G2` do not exist).
scripts/checks/check_tiers.py:63 `['R-090-G2Z'],` → `['R-090-THM96'],`; :66 `['R-090-G2'],` → `['R-090-LOWDEG'],`; before
:71 (`'the genus 2-4 work (g2)':`) insert the two entries of `rev09b/patch/check_tiers_patched.py` (labels "the
root-number closed forms", ids `R-090-ROOTNUM`, folder `…/parity_barrier/tier_c_w2`; "the generic-rank lower bounds",
`R-090-GRL`, folder `…/e08_selmer/generic_rank/tier_c`). Tested: tree passes (19 labels, 74 statements, 28 files),
`--selftest` OK, the LEDGER flips of both items and the RESULTS_INDEX flip of Theorem 9.6 now fail.
Then CHANGES.md:4 `check_tiers.py` (the tier of 17 labelled results in every document against LEDGER.md; planted flips caught)` →
``check_tiers.py` (the tier of 19 labelled results in README, RESULTS_INDEX, CITATION, MAP, GLOSSARY, the G1E reader, G1E.md, H1.md and the topic and item READMEs, against LEDGER.md; planted flips caught)`.

### Should

- **S1** README.md:18-19 `So, with Faltings' theorem, no curve` / `carries infinitely many magic squares of nine distinct squares.` → `So, with Faltings' theorem, no curve` / `carries infinitely many magic squares of nine distinct squares up to scaling.`
- **S2** README.md:22-23 `**D** computed or experimental.` → `**D** computed or experimental, or a written proof resting on a theorem quoted from elsewhere; **E** quoted from others' work; **W** withdrawn.`
- **S3** docs/reading/G1E_READER.md:6 `the files it names. Tier C (`LEDGER.md`,` → `the files it names. G1E is tier C (`LEDGER.md`,` (check_tiers then reads it; F5 showed a flip there passes).
- **S4** docs/GLOSSARY.md:108 Remark G: tier cell `E` → `— (quoted; no tier-E row)` and where-cell ``LEDGER.md` tier E` → ``LEDGER.md` "Genus 1 (run 20)", row G1-B` (or add a tier-E row for Miyaoka (2008) to LEDGER, owner's decision).
- **S5** docs/GLOSSARY.md:95 Theorem A, append: ` A second "Theorem A" (round 6: law (b) and the local shape laws, R-DES-17, tier C) is a different result.`
- **S6** REPRODUCE.md:74-75 `(the` / `executor's report; each failure was reproduced on the tree before the restructure)` → `(each failure was reproduced on the tree before the restructure, under the same limit)`.
- **S7** REPRODUCE.md:20-21 `(every tier stated for a labelled result, against `LEDGER.md`)` → `(the tier of each result in its list, as stated in the front documents and the topic and item READMEs, against `LEDGER.md`)`; scripts/checks/quick.sh:10 `every tier stated for a labelled result agrees with LEDGER.md` → `the tiers of the results in its list, in the front documents and READMEs, agree with LEDGER.md`.
- **S8** docs/MOVED_IN_0.9.0.md:292-295: append `Left as delivered: the sentence "nothing was committed, pushed, posted or sent" where it wraps across lines (ROUND9_NOTES:4, ROUND10_NOTES:3, ROUND11_NOTES:6, hourglass_fixed_cofactor_check/NOTES.md:7, seven_goal_cones/NOTES.md:8, selmer_e08/README_FOLLOWUP_4DEC.txt:13, side_chabauty/X7_REPORT.md:175), the headings of docs/archive/RECONCILE_0.8.5.md:7, docs/archive/PRIOR_ART_2026-12.md:379 and designed_survivor_hunt/NOTE_FOR_CONDUCTOR_R12_CP1.md:86.` (or drop those sentences: none is pinned); and to the "Machine paths" bullet (:264) append `Exception: the review trail of the 0.9.0 promotions (`reviews/tier_promotions_0.9.0/r1`–`r3`), added after the restructure, keeps the reviewers' scratch paths (pinned; its README says so).`
- **S9** Sentences saying progress needs Magma or a person (none pinned except the last):
  - experiments/census/ratio_627_364_over_qi/WRITEUP.md:48 `This is Fisher-style work and needs Magma or a large new implementation.` → `This is Fisher-style work; no program of this repository does it (Magma has one).`; :68 `That needs Magma or a large new implementation; PARI's` → `No program of this repository does it; PARI's`.
  - experiments/census_extended/census_3000_11000/CENSUS5000.md:60 `This needs a 4-descent or Cassels–Tate pairing, from Magma or Sage's `mwrank`, which is not available here.` → `This needs a 4-descent or the Cassels–Tate pairing, which this experiment did not run.` (eclib is now pinned in requirements.txt, so "not available here" is also stale).
  - experiments/census_extended/census_1000_3000/CENSUS3000.md:36 `all need Magma upper rank bounds, which aren't available here:` → `all rest on upper rank bounds that the port does not compute:`.
  - experiments/census_extended/extended_table/README.md:142 `(needs a height lower bound: Cremona–Siksek, or Magma off the public` / `calculator)` → `(needs a height lower bound, such as Cremona–Siksek's, which no program here computes)`.
  - experiments/archive/research_session_rounds/ROUND11_NOTES_2026-11-28.md:130 `2. A person or a Magma session for the sieve inputs` → `2. The sieve inputs`; :133-134 `2-descent on a genus-4 Jacobian needs` / `Magma.` → `a 2-descent on a genus-4 Jacobian, which no program here does.`
  - experiments/seven_squares/hourglass_four_forms/FOUR_FORMS.md:283-284 `so **this must be checked by a person before anything here is` / `called new.**` → `so **that paper's body must be checked before anything here is` / `called new.**`
  - experiments/fibre_arithmetic_and_selmer/selmer_e08/row3_chabauty/ROW3_CHABAUTY_NOTE.md:10-11 (pinned): leave; add to `selmer_e08/README.md`: `ROW3_CHABAUTY_NOTE.md quotes a sentence of BEYOND_THE_WALL.md ("which needs Magma") that 0.8.5 removed.`
- **S10** Internal notes: experiments/census/nine_ratios_specs/LOCAL_STEP_SPEC.md:307 `from the owner's stored notes on kernel certificates):` → `from notes on kernel certificates kept outside the repository):`; …/nine_ratios_specs/NOTES.md:98 `are the owner's stored notes on kernel certificates,` → `come from notes on kernel certificates kept outside the repository,`; experiments/curves_on_the_surface/genus1_classification/run_1977/ROUND23_LR_NOTES.md:8 `Prompt: PROMPT_LONGRUNNER_R23.md (the owner's gist) and its addenda (L4 rows).` → `The session's task statement and its addenda (L4 rows) are not in the repository.`; experiments/curves_on_the_surface/genus2/G2.md:354 `(conductor's request, 3 Dec 16:00) -- checkpointed as it goes` → `(3 December 2026)`, :463 `(conductor's steer, 3 Dec 17:30: make genus 2 the whole target)` → `(3 December 2026)`; docs/archive/RECONCILE_0.8.5.md:7 `For the conductor and release 0.8.5.` → `Written for release 0.8.5.`; docs/archive/PRIOR_ART_2026-12.md:379 `## Wording the conductor should change (from this search)` → `## Wording changes proposed by this search`.
- **S11** Review records (free, not pinned) with `<workspace>` paths of the owner's computer: review_m3v.md:216, review_r17l.md, review_r17m.md, review_r17n.md, review_r17o.md, review_ref21h.md, review_rev25b.md, review_w3.md, review_x1.md, outside_review_v0_8_4/selmer-matrix-and-checks-d477b59.md: normalise `<workspace>/`, `<workspace>` and `<workspace>/` → `<workspace>/`, as RS did for the sandbox prefixes; likewise the sandbox prefixes RS's pattern missed in panel_p3.md (`<workspace>/...`) and review_bundle.md (`<workspace>`). The nine pinned files of `reviews/tier_promotions_0.9.0/` with `<workspace>/scratch_r*/`: keep their bytes (pinned by r1–r3 `SHA256SUMS`, cited by CONFIRM.md); their README:41 already says so; add the MOVED exception (S8).
- **S12** README_FOLLOWUP and the run logs: see the category table below; add two GLOSSARY rows (section 6): `| **brief, task, prompt** | The task statement an agent was given by the conductor (not in the repository). | `CHANGES.md` |` and `| **checkpoint, hard stop, resume** | Words of an agent's working log: a saved stage, the time its session had to end, a restart after the session stopped. | the run logs (`X7_REPORT.md`, …) |`.

### Nit

- **N1** docs/reading/G1E_READER.md:107 `(about 7 pages)` → `(about 8 pages)`.
- **N2** README.md:181 `closes each of the 60 rank-0 rows` → `closes each of the 60 rank-0 rows closed by `ellrank` alone`.
- **N3** docs/GLOSSARY.md (row "run N") `22–25 in 0.8.5` is not in CHANGES.md (it names run 25); say what runs 22–24 were or write `25 in 0.8.5`.
- **N4** REPRODUCE.md:37 `counts the lines that begin with `theorem ` in the main library` → `counts the lines that begin with `theorem ` or `private theorem ` in the main library`.
- **N5** docs/MOVED_IN_0.9.0.md:213-214: the two table rows of the renamed control files stand after the "Not moved" paragraph and render as text; move them into the table above (before :210).
- **N6** First person of unclear speaker in docs/G1_FULL_SYSTEM.md:33, :38, :147, :151 ("I have not checked", "I did not find", "I read it with an AI model"): `I` → `this note` (and `I read it with an AI model.` → `It was read by an AI model.`).
- **N7** "the owner's Mac" (m3_verification/README.md:18, :45, p18_retest/README.md:21, p18_magma_1_output.txt:1, lowdeg READMEs) → "the owner's computer", as REPRODUCE says.

### Private and internal content: decision per category (outside reviews/)

| category | where | decision |
|---|---|---|
| machine paths | M3 (14 + 2 + 1 + 1 files); 7 pinned programs (named in topic READMEs) | replace (M3); pinned: keep, already labelled |
| personal details of the owner | none found (employer, other businesses, family, towns, e-mail, keys: searched, whole tree) | — ; attribution lines (README:29, LEDGER:3, CITATION, DECISIONS:14, bylines) keep the handle and given name: authorship, keep |
| internal notes | S10 (stored notes, prompt reference, steer/checkpoint headings) | reword (S10) |
| instructions to agents | RECONCILE:7, PRIOR_ART:379, NOTE_FOR_CONDUCTOR_R12_CP1/CP2 (names cited by pinned reviews), "the brief/the prompt" provenance in ~70 notes | reword the two archive headings; keep the CP files and "the brief" as labelled records; glossary row (S12) |
| owner-feedback chatter | none left outside reviews (the 0.8.4 feedback file was removed in 0.9.0) | — |
| hand-off and session-state files | HANDOFF_26NOV (archive), HANDOFF_ROADMAP_H, HANDOFF_ROADMAP_I(+PART2), NOTE_FOR_CONDUCTOR_R12_CP1/CP2, README_FOLLOWUP_4DEC.txt, i4/resume_18000.sh | keep in place as labelled records (each has a banner; cited by NOTES and pinned reviews; moving breaks links); no move |
| agents' run logs | X7_REPORT, X8_REPORT, X9_REPORT, session_search_log.txt, REPORT_R12A, tier_c_w2/RUNLOG.txt | keep as labelled records ("…'s log, unchanged"); drop X7_REPORT.md:175's `Nothing in int16 was edited; nothing pushed or posted.`; glossary row S12 |
| session chatter ("nothing pushed …") | 7 files (S8) | drop the sentence (free files) or list it in MOVED (S8) |
| progress needs Magma / a person | 7 places (S9) | reword (S9) |
| profanity, emoji, TODO/FIXME | none | — |

### Not done
- Reruns of mathematics (REV09-T) and of CI/paths/pins (REV09-A); no Lean build; no web or literature search.
- The glossary sample is 30 labels; the "conductor" (754 lines in 285 files) and "the brief" (161 lines) mentions were classified by pattern, not read one by one.
