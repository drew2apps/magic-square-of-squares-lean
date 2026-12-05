> Conductor's note (release 0.8.5; an AI model, not read by a person): the report of REF25, the separate pre-publication referee of the candidate `be9f177` (claims, the reviewers' fixes, prior art, reproducibility, stale and untrusted text, the tier change, the notes added after the reviews). Its 2 must, 9 should and 13 nit fixes (48 replacements) were applied as given in the next commit (`2b31d82`); unedited below.

Written by an AI model (REF25), not read by a person.

# REF25: pre-publication referee of release 0.8.5

Started: Fri 4 Dec 2026 17:40 UTC. Object: /home/claude/conductor/int25 at be9f177eeb40b8fde5872b1372ebdd68cb7112ed (branch run25).
Own clone: /home/claude/conductor/ref25/tree (read-only use). Hard stop 21:30 UTC.

## Already in the repository
A referee's report is not a result; nothing here is labelled new. Searched (Rule 0) for the questions this review
raised: `docs/RESULTS_INDEX.md` (`scripts/find_result.py`), `LEDGER.md`, `NOVELTY.md`, `MAP.md`, the folder READMEs,
`grep -rn "^theorem"` over `MagicSquareOfSquares/`, for "Bruin", "BTVA", "finitely many curves", "edge_norm",
"4 | mn", "admissible", "uniform", "one-prime family", "not reviewed", "tier D" near "G1E".
- Bruin–Thomas–Várilly-Alvarado's finiteness of the curves of genus 0 or 1 on this surface: **already in repo**
  (`LEDGER.md:355`, tier E; `experiments/genus1_classification/README.md:78`, `:82`; `NOVELTY.md` G1-25-1), but not in
  README's G1E paragraph, CHANGES' G1E bullet or CITATION (fix S5).
- "Every admissible ratio has 4 | mn" (PRIME2's scope for `E′`): **already in repo** as a consequence of
  `IsMSS.edge_norm` (`MagicSquareOfSquares/G1Norm.lean:201`: primes ≡ 5 mod 8 divide m² + n² to an even power; with
  m − n odd and v₂(mn) = 1, m² + n² ≡ 5 mod 8). Checked by me by hand from the statement.
- The corollary's "no real point" argument (F2) re-derived by me from the cell forms `z_(i,j)² = ℓ_(i,j)`: holds.
- Infinite families of ratios excluded by congruence (against UNIFORM_NOTE's "first closure beyond ratio-by-ratio"):
  **already in repo** (`IsMSS.edge_norm`; `IsMSS.ratio_ne_of_le_1000`'s 484 residue classes, `LEDGER.md` tier A).

## Log
- 17:40 read BRIEF_COMMON25.md and brief_ref25.md; cloned int25 to ref25/tree at be9f177 (verified HEAD).
- 17:45 read reports/rev25a.md (F1-F9), rev25b.md (M1, S1-S9, N1-N11), rev25c.md (M1-M4, S1-S3, N1-N3), i25.md incl. "Fix batch" (applied/not applied list). Next: diff d477b59..be9f177 of top-level files; check each reviewer must-fix in the tree.
- 17:55 Item 2 (reviewers' fixes), by script on my clone: REV25-C's 44 replacements (rev25c/fixes/fixes.py copied as data; work/chk_rev25c.py): 43 present verbatim, S3c applied and then merged with the tier-C bullet of PRIOR_ART's header (acceptable). REV25-A F1-F8 and REV25-B M1, S1-S9, N1-N3, N5-N7, N10 by key phrases (work/chk_rev25a.py, 61 checks): 0 missing, 0 old text left. Not applied, as i25.md says: A-F9 (programs), B-N4 (generated file), B-N11 (pickle), B-S5's exact offsets (reworded). Text of each still to be read for meaning (next).
- (clock note: the times 17:45 and 17:55 above were estimates; `date -u` gave 17:43 at the next step. Times from here are from `date -u`.)
- 17:43-17:44 Item 4 (reproducibility), fresh clone of int25 at be9f177 in /tmp/ref25_rerun, ulimit -v 3000000, nice 10: `verify_manifest.py` exit 0, 0.3 s, "MANIFEST OK: 6531 files listed; git: 6531 tracked files" (MANIFEST.sha256 sha256 fe073bf8...039050 = i25.md); `check_counts.py` exit 0, 3.4 s, "OK (425 listed, 425 closed, 0 open; 233 with Lean, 192 on computations only; 343 files scanned)", negatives 37/37. README reruns: genus1_classification `g1e_run.py --check` OK; `generic_cert.py check 600 gen_spec` (0.2 s) = gen_check.txt; `generic_cert.py modp -2` (13.3 s) = gen_modp.txt (D_p 27184); prime2 `conductor_symid_check.py` (0.6 s): six lines, all True (E', E'', ELU; c6-ratio constants 1, 4096, 1 squares); uniform_closure `summary.py` = closure_summary.txt.
- 17:45 FINDING (must): LEDGER.md:314 (G1E row, checks cell) says REV25-A's own programs gave "the lower bounds at all 544 specialisations ... (identical to `gen_spec/`)". At be9f177 the placed review (reviews/review_rev25a.md:52) records only index 350 (17:26 UTC); REV25-A's batch (PID 16656, rev25a/spec544.log) is still running: 393 of 544 done at 17:45, 0 differences so far. The claim is ahead of its evidence. Will recheck the batch before my stop.
- 17:45 Read: README diff, CHANGES 0.8.5, CITATION diff, LEDGER sections "Genus 1, the classification" and "Unreleased research", NOVELTY G1-25-1..5, BEYOND_THE_WALL (all), prime2/ (README, PRIME2_NOTE, conductor check), uniform_closure/ (README, NOTE, summary).
- 17:46-17:50 Item 2 read for meaning (merges acceptable: BEYOND :20, :34, :35, README G1E paragraph, RESULTS_INDEX preamble, LEDGER:7, F8 first alternative; REV25-C S3c merged with the tier-C bullet). Item 3: Auel-Singer, Stoll-Testa Q7.5, Loughran-Smeets, Result 1b/edge_norm, Result 4 found at the overlapping statements in CHANGES, LEDGER, NOVELTY, RESULTS_INDEX, MAP, BEYOND; every "L5" line in MS.md carries the edge_norm note (grep); gap: Bruin-Thomas-Varilly-Alvarado (finiteness of genus <= 1 curves, LEDGER:355 tier E) is missing from README's G1E paragraph, CHANGES' G1E bullet and CITATION. Item 5: delta 87e5eed..be9f177 scanned (credentials, injected instructions, emails, names): nothing; names only Drew/Carlson (owner) in review copies; machine paths of the conductor in review copies (records). prime2 SHA256SUMS: all OK but PRIME2_NOTE.md, which differs from the received file (sha 1a89f25a = intake) only by REV25-C's two brackets (diff checked); uniform_closure SHA256SUMS 14/14 OK. Prime2 numbers (4582, 2278, 2304, 36864, 1314) = loc2.out, ident.out. Uniform numbers = closure_summary.txt.
- 17:50 REV25-A's batch at 400 of 544 (0 differences); ETA about 19:00 UTC.
- 17:51-17:53 Fixes written as data (`ref25/work/fixes_ref25.py`, 47 replacements: 9 must, 24 should, 14 nit) and checked by `work/apply_check.py` on a scratch clone of be9f177 (/tmp/ref25_apply): every old string occurs exactly once, all apply; negative control (a non-unique string) refused; afterwards `check_counts` OK (425/425/0; 233/192), `check_links` OK (after escaping one `|` in N7 that first broke a LEDGER table row), CITATION parses. int25 untouched.

## Verdicts by item (written 17:53-18:05 UTC)

1. **Claims editor.** README top, CHANGES 0.8.5, CITATION abstract, the LEDGER sections "Genus 1, the classification"
   and "Unreleased research" and NOVELTY's G1-20-5, G1-25-1..5 read in full. Numbers: 425/425/0, 233/192 (check_counts),
   27184 = 4·2809 + 4·2539 + 2565 + 295 + 5 + 5 + 2922 and the 544/240/473/311 counts (my rerun of `gen_check`,
   `gen_modp`), 6531 files (verify_manifest), 285 = 261 + 24 index rows (count), prime2's 4582/2278/2304/36864/1314
   (loc2.out, ident.out), uniform's 198/114, 120/56, 50-82, 50-102 (closure_summary.txt, rerun): all match their sources.
   Status words: one overclaim that must go (R2: "no uniform 2-descent family" stated as fact; the note found none in a
   timeboxed search), one claim ahead of its evidence (R1: REV25-A's "all 544"), stale tier words for G1E in
   RESULTS_INDEX:306 (S1) and a NOVELTY tier cell that leads with D for a tier-C statement (S2); "not reviewed" stale
   where REV25-C reviewed (S3); prior art BTVA missing at the headline (S5); "first" in a received note (S8b); no other
   "first"/"new" beyond "not found in the sources searched" or "new to the repository".
2. **The reviewers' fixes.** REV25-A F1-F8: all landed (F1 with the tier change in one commit, d943d9b); F9 not
   applied (a recommendation; reason given in CHANGES): acceptable. REV25-B M1 in all six places, S1-S9, N1-N3, N5-N10:
   landed; N4 and N11 not applied with reasons; S5's offsets reworded: acceptable. REV25-C's 44: 43 verbatim, S3c merged
   with the tier-C bullet: acceptable. Applied but incompletely: REV25-C S1 ("blocked by rank, not by software") was
   not carried into BEYOND_THE_WALL:117 (S4); REV25-B S6's evidence wording for "no one-prime family" was not carried
   into RESULTS_INDEX:393 and the Selmer README row (S6); REV25-B N5 not into RESULTS_INDEX:393 (S6a).
3. **Prior art.** Auel–Singer (Props. 3.1, 3.3, A.1, Rem. A.2), Stoll–Testa Q7.5, Loughran–Smeets Thm 1.2 (the
   density bound, ex-"Theorem D"), Result 1b / `IsMSS.edge_norm` (every "L5" line of MS.md is annotated; checked by
   grep), Result 4 for Lemma F: cited at every overlapping statement in CHANGES, LEDGER, NOVELTY, MAP, RESULTS_INDEX,
   BEYOND and the folder READMEs. Gap: Bruin–Thomas–Várilly-Alvarado's finiteness (LEDGER:355) is absent from the
   README's G1E paragraph, CHANGES' G1E bullet and CITATION, where the "method family" is named (S5).
4. **Reproducibility.** verify_manifest OK (6531 = 6531; MANIFEST sha256 fe073bf8…), check_counts OK, check_links OK,
   find_result --selftest OK, CITATION and ci.yml parse, ci_new.yml = ci.yml; four README reruns from a fresh clone
   (G1E `generic_cert.py check`, `modp -2`; prime2 `conductor_symid_check.py`; uniform `summary.py`): all equal.
5. **Stale sentences and untrusted content.** No credential, token, key, email or carried-in instruction in the
   fix-batch delta or the two new folders; personal names only the owner's (review copies); conductor's machine paths in
   the review copies (records, as before). Stale: CHANGES:17 (referee sentence, S9), the "not reviewed" family (S3),
   BEYOND:117 (S4), BEYOND:38 (S7), RESULTS_INDEX:288, :306 (N8, S1), H1.md:463 (N5), RECONCILE's "unedited" (N4).
   BEYOND:99 states a decision in the owner's name (N9: owner to confirm).
6. **The tier change.** Agree. LEDGER's C ("a proof in prose in this repository; trust the proof, read by no person,
   and the programs it uses") and D-AI ("no separate review has put in tier C, because an essential step rests on
   tier-E theorems the review could not check, or on computations outside this repository, or no review graded it C"):
   REV25-A graded route (a) C; the quoted theorems are textbook (Matsumura, Stacks, Lang) and REV25-A confirms their
   statements as used (as M3-12's row does); every essential computation (`gen_spec/`, `gen_check.txt`, `gen_modp.txt`,
   P1's three programs, `special_lines.py`, the tensor file) is in the tree, and two I reran. F1 and F2 landed (the
   corollary no longer rests on the tier-D row; I re-derived the no-real-point argument). The 1977 certificates and
   their passage to curves stay D everywhere (LEDGER:317, NOVELTY G1-25-4, RESULTS_INDEX R-085-RUN1977, run_1977
   README). No sentence suggests a person has read it (grep of the added lines; every tier-C statement says "read by no
   person" or "no person has read it"). One caveat for the record, not a blocker: REV25-A's own 544-slope batch was
   not finished when its report was placed (R1).
7. **New notes.** `prime2/`: labelled tier D, AI-written proofs, Steps 2 and 5 checked by REV25-C, Step 1 by the
   conductor (three of four identities, N6), E″ not proved; its SHA256SUMS hold but for the two REV25-C brackets
   (diff checked); nothing reads as more than D except "proved by hand" without the tier in LEDGER:331 (N7) and the
   unscoped label "new" (S8a). `uniform_closure/`: tier D, one program, lower ends firm; but its README title and six
   summaries state "no uniform 2-descent family" as a fact (R2, must).

## Fixes (file:line at be9f177; old → new; why). As data: `ref25/work/fixes_ref25.py` (applies cleanly; checks pass)

### MUST
- **R1** (claim ahead of evidence). `LEDGER.md:314` (G1E row, checks cell) old «the lower bounds at all 544
  specialisations with G1E's `C_j` (identical to `gen_spec/`)» and `reviews/README.md:116` old «(the lower bounds at all
  544 specialisations, the upper bound by another algorithm, P5)». Why: the placed report (`reviews/review_rev25a.md:52`)
  records 350 of 544 (17:26 UTC); REV25-A's batch was still running at be9f177 (393 at 17:45, 400 at 17:50, 0
  differences). New text: see "R1, final" below (depends on whether the batch has finished when the fix is applied).
- **R2** (a failed search stated as a theorem). Old → new (each once):
  - `CHANGES.md:9` «no uniform 2-descent family, with a measured share» → «no uniform 2-descent family found (a timeboxed
    search by one session, one program; not a theorem), with a measured share»
  - `LEDGER.md:331` same old → same new
  - `MAP.md:192` «`uniform_closure/` (no uniform 2-descent family; measured closure share ≥ about 0.42)» →
    «`uniform_closure/` (no uniform 2-descent family found in a timeboxed search, not a theorem; measured closure share ≥ about 0.42)»
  - `docs/BEYOND_THE_WALL.md:81` «- *No uniform 2-descent family* (`uniform_closure/`): none was found» →
    «- *No uniform 2-descent family found* (`uniform_closure/`): a timeboxed search found none (not a theorem)»
  - `experiments/selmer_e08/uniform_closure/README.md:3` «# No uniform 2-descent family (tier D, unreviewed)» →
    «# No uniform 2-descent family found (tier D, unreviewed; a timeboxed search, not a theorem)»
  - `experiments/selmer_e08/README.md:69` «no infinite family of admissible ratios is closed uniformly by 2-descent on the
    four rank-0 quotients;» → «a timeboxed search found no infinite family of admissible ratios closed uniformly by
    2-descent on the four rank-0 quotients (not a theorem);»
  - `docs/RESULTS_INDEX.md:398` «No explicit infinite family of admissible ratios is closed uniformly by 2-descent on
    `E_08`, `E_LU`, `E′`, `E″`;» → «A timeboxed search found no explicit infinite family of admissible ratios closed
    uniformly by 2-descent on `E_08`, `E_LU`, `E′`, `E″` (not a theorem);»
  Why: `UNIFORM_NOTE.md` says "No uniform family found" after "a timeboxed bet"; whether such a family exists is open
  (the note itself says it would need a Schinzel-type statement). As written these lines claim non-existence.

### SHOULD
- **S1** `docs/RESULTS_INDEX.md:306` (R-G1-20-5) «is Theorem G1E (tier D): R-085-G1E, R-085-C1.]» → «is Theorem G1E (tier C
  since the review REV25-A): R-085-G1E, R-085-C1.]»; same line «G1E proves it at tier D: R-085-G1E)» → «G1E proves it at
  tier C: R-085-G1E)». Why: the only places left that give G1E tier D outside the authors' records.
- **S2** `NOVELTY.md:372` (G1-20-5) tier cell «| D (AI-written proof resting on quoted theorems; conditional on
  Bombieri–Lang; rests on G1E (tier C), M3-12 (tier C), Faltings (tier E); the 0.8.5 form tier C as an implication
  (REV25-A); review REF20A: the 0.8.3 form holds as an implication) |» → «| the 0.8.5 form: C as an implication (review
  REV25-A; conditional on Bombieri–Lang; rests on G1E (tier C), M3-12 (tier C), Faltings (tier E)); the 0.8.3 form: D
  (AI-written proof resting on quoted theorems; review REF20A: holds as an implication) |». Why: the row states the 0.8.5
  form first and its tier cell begins "D"; LEDGER gives that form C.
- **S3** ("not reviewed" is stale: REV25-C reviewed these notes in part). `CHANGES.md:8` «*Moonshot arithmetic* (agent
  ms; not reviewed)» → «… (agent ms; reviewed only in part, by REV25-C: §8.3, §17.1's height bound, Lemma F's
  j-invariants)»; `CHANGES.md:9` «(outside AI sessions, 3–4 December; not reviewed)» → «(…; reviewed only in part, by
  REV25-C: the parity-barrier wording and its 2-adic factors, the generic-rank labels, row 3's summary, PRIME2's Steps 2
  and 5)»; `LEDGER.md:330` «one agent, not reviewed)» → «one agent; reviewed only in part, by REV25-C: §8.3's fibre,
  §17.1's height bound recomputed, Lemma F's j-invariants)»; `LEDGER.md:332` checks cell «| none |» → «| REV25-C:
  §10.8's case of two parallel rows (2, 1) recomputed by its own enumeration; Lemma CB (a), (b) read |»; `MAP.md:182`,
  `:183`, `:192` «not reviewed;» → «reviewed only in part, by REV25-C;» (three places, exact strings in the data file);
  `moonshot_ms/README.md:8`, `selmer_e08/README.md:9`, `selmer_e08/parity_barrier/README.md:3`, `genus2/README.md:5-6`:
  the same change (data file S3h-S3k).
- **S4** `docs/BEYOND_THE_WALL.md:117` «The route is blocked by rank, not by software» → «With ranks that 2-descent proves
  the route cannot be run (rank 1 on the last pair would need dim Sha[2] ≥ 6; REV25-C)». Why: REV25-C's S1 was applied in
  five places but not here; the note leaves rank 1 possible.
- **S5** (prior art at the headline). `README.md:67` «the method is of the family of Bogomolov, Vojta and García-Fritz;
  a classification was not found» → «Bruin–Thomas–Várilly-Alvarado (Algebra Number Theory 16 (2022), Thm 1.5) proved that
  there are only finitely many such curves, without a list; the method is of the family of Bogomolov, Vojta, García-Fritz
  and Bruin–Thomas–Várilly-Alvarado; a classification was not found»; `CHANGES.md:4` «the method is of the family of
  Bogomolov, Vojta, García-Fritz.» → «Bruin–Thomas–Várilly-Alvarado (ANT 16 (2022), Thm 1.5) proved that there are only
  finitely many such curves, without a list; the method is of the family of Bogomolov, Vojta, García-Fritz and
  Bruin–Thomas–Várilly-Alvarado.»; `CITATION.cff:43-44` «with no degree bound (the 16 known curves of genus 1 are the /
  only ones;» → «with no degree bound (the 16 known curves of genus 1, found by Auel and Singer, are the / only ones;
  finitely many such curves were known from Bruin, Thomas and Varilly-Alvarado;». Why: the finiteness theorem is the
  closest prior result (LEDGER:355) and the headline omits it.
- **S6** `docs/RESULTS_INDEX.md:393` «local images proved; agrees with PARI on 560 ratios; no one-prime family forces
  `dim Sel² = 2`» → «local images by a written proof, unchecked; agrees with PARI on 560 ratios; on the one-prime
  families probed, none forces `dim Sel² = 2` (evidence on samples)»; `experiments/selmer_e08/README.md:63` «| no
  one-prime family forces `dim Sel² = 2` |» → «| on the one-prime families probed, none forces `dim Sel² = 2` (evidence on
  samples, not a theorem) |». Why: REV25-B S6 and N5 corrected the same claims in BEYOND and NOVELTY only.
- **S7** `docs/BEYOND_THE_WALL.md:38` «New: the full 20-class decomposition and generic ranks (4 elliptic classes rank 0,
  12 rank 1)» → «New: the full 20-class decomposition and the generic ranks of eleven of the 16 elliptic classes (4
  classes rank 0, 12 rank 1 in all; those of E_08, E_LU, E_0L, E_04, E_L4 were already in the repository:
  `XEXC_GEOMETRY.md` §3, `EMIX_RANK.md`, REV25-C)». Why: REV25-C's M3 moved E_04, E_L4 to "already in repo".
- **S8** `experiments/selmer_e08/README.md:68` label «**new** (supersedes `PARITY_NOTE.md`'s "2-adic factors from data"
  for three of the four)» → «**new** to the repository (no literature search was made; the tools are standard, Frey
  curves and twists by a ramified character, and Rizzo's table gives the same values on REV25-C's samples; supersedes …
  for three of the four)»; `experiments/selmer_e08/uniform_closure/UNIFORM_NOTE.md:10` after «That would be the first
  closure beyond ratio-by-ratio.» add «[I25/REF25: by 2-descent; infinite families of ratios are already excluded by
  congruence laws, e.g. `IsMSS.edge_norm` and the 484 residue classes of `G1Full`; no prior-art search was made.]». Why:
  "new"/"first" without a search (Rule 2).
- **S9** `CHANGES.md:17` «a referee follows the hostile reviews REV25-A/B/C (applied: previous bullet)» → «the referee
  REF25 (a separate AI agent) read the tree after these fixes (`be9f177`) and its must and should fixes were applied
  (report: `reviews/review_ref25.md` if placed)» (adapt to what is applied). Why: stale at publication.

### NIT
- N1 `CHANGES.md:3` add "Lemma LC" to the tier-C list (the "After the reviews" bullet has it).
- N2 `CHANGES.md:17` «G1E is tier C, not "checked": no person has read it (about 7 pages, H1.md §5)» → «G1E is tier C and
  no person has read it (what a person must read, about 7 pages, is H1.md §5)». Why: the same bullet list says "checked
  by separate AI reviews" (the conductor's wording); avoid two senses of "checked".
- N3 `docs/PRIOR_ART_2026-12.md:7` append to «the numbering of Stoll–Testa's Question 7.5 was not confirmed by that
  review» «(REV25-A later read the PDF: Question 7.5, with the Bombieri–Lang remark after Lemma 7.7)».
- N4 `docs/RECONCILE_0.8.5.md:3` «placed here unedited below this header as the record» → «placed here below this header,
  unedited except for REV25-C's corrections (RC-37, RC-63, RC-64, the collision table and the closing note; RC-64's "by
  rank 0 (one map)" is REV25-C's), as the record». Why: the body was edited; RC-64's edit carries no marker.
- N5 `experiments/genus1_classification/h1/H1.md:463` after «everything stays tier D (AI-written, AI-checked)» add an
  I25/REF25 bracket: H1's written parts are tier C since REV25-A; the sentence is H1's (as `G1E.md` §16 does for G1E).
- N6 `experiments/selmer_e08/parity_barrier/prime2/README.md:17` «The conductor checked **Step 1** (the four model
  identities)» → «The conductor checked three of **Step 1**'s four model identities (`E_08 ≅ L` is not in the script, and
  `E_LU` is taken there as `x(x − 4m²n²)(x − b²)`; the session's `symid.gp` checks all four)». Why: the script prints
  three (I reran it).
- N7 `LEDGER.md:331` «the prime-2 factors of the closed forms proved by hand for `E_08`, `E_LU` and `E′`» → «… proved by
  hand (AI-written, tier D) for `E_08`, `E_LU` and `E′` (the last when `4 \| mn`, every admissible ratio)» (escape the bar:
  unescaped it breaks the table, check_links).
- N8 `docs/RESULTS_INDEX.md:288` (R-G1C-PLAN) tier «— (a plan, not carried out in the release)» → «— (a plan of 0.8.2;
  carried out in 0.8.5, rows R-085-G1E and R-085-RUN1977)».
- N9 `docs/BEYOND_THE_WALL.md:99` «Decision (owner, 4 December): …» — a decision published in the owner's name: the
  owner to confirm it before publishing (data file adds that remark; delete the remark once confirmed).
- N10 "up to scaling" after "nine distinct rational squares" in `CHANGES.md:7` and `CITATION.cff:46-47` (as in README,
  LEDGER, NOVELTY).
- N11 `NOVELTY.md:387` (G1-25-4) tier «D (computed / experimental)» → «D (computed / experimental); the rule (Lemma LC)
  tier C» (as LEDGER:317).
- N12 `docs/BEYOND_THE_WALL.md:39` after «Its local law is `IsMSS.edge_norm` (Result 1b)» add «, and density zero itself
  was already argued in Result 1b; the rate is the addition» (as RESULTS_INDEX R-085-DENS).
- N13 `experiments/genus1_classification/README.md:103` (files table) add «the changes after REV25-A (§16)».
- 17:54 Extra cheap reruns (fresh clone): `run_1977/check_certs_1977.py`: ALL CHECKS PASS (0.2 s; one sha256 triple = repository files); `--negative`: 5 of 5 caught. LEDGER:202's DM-on-E_a row confirmed to close (609,200) and (195,28) through (223,167), as REV25-C's M1a text says.
- 18:14 REV25-A's batch: 450 c=231 points=9 differ=0 outside=0 (451 of 544 files); waiting for the end (ETA about 19:00).
- 18:46 REV25-A's batch finished (process gone; last log line index 543 at about 18:45 UTC). My own tally of `rev25a/spec544/` (JSON, read only): 544 files, indices 0..543, 544 distinct slopes, 5430 points compared (= 240·3 + 473·7 + 544·2 + 311, i.e. every point G1E stored), 0 differences from `gen_spec/`, 0 outside the c* = −2 reference region; the log has 542 lines (indices 2..543) all "differ=0 outside=0". So the claim of LEDGER:314 is now true, but the tree's record (`reviews/review_rev25a.md`, Log to 350; REV25-A's live report unchanged, sha 38f8d9e8…) does not show it: R1 becomes "record the completion in the tree" (still must: a claim must be backed by the tree's record).

### R1, final (REV25-A's batch finished at about 18:45 UTC; data file updated, `BATCH` set)
- `reviews/review_rev25a.md:1` (integrator's note) after «Its programs are in the conductor's scratch folder `rev25a/`,
  not in this repository.» add «Its batch over all 544 specialisations (`rv_batch.py`) was still running when this copy
  was made (its Log stops at 350 of 544); it finished at about 18:45 UTC on 4 December: 544 of 544 slopes, 5430 stored
  points (240·3 + 473·7 + 544·2 + 311), 0 differences from `gen_spec/`, 0 outside the `c* = −2` reference region
  (`rev25a/spec544.log`, `rev25a/spec544/`, tallied by the referee REF25; if REV25-A appends its own final line, copy
  its report again).»
- `LEDGER.md:314` «the lower bounds at all 544 specialisations with G1E's `C_j` (identical to `gen_spec/`)» → «the lower
  bounds at all 544 specialisations with G1E's `C_j` (identical to `gen_spec/`; 544 of 544 slopes, 5430 stored points, 0
  differences, finished at about 18:45 UTC on 4 December, after its report was placed: the integrator's note at the head
  of `reviews/review_rev25a.md`)».
- `reviews/README.md:116` «(the lower bounds at all 544 specialisations, the upper bound by another algorithm, P5)» →
  «(the lower bounds at all 544 specialisations (544 of 544 slopes, 5430 stored points, 0 differences, finished at about
  18:45 UTC on 4 December, after this copy's Log), the upper bound by another algorithm, P5)».
Why still must: the tree's record of REV25-A stops at 350 of 544 while LEDGER states all 544; the fix puts the
evidence in the tree (or, better, REV25-A's own final log line if it appends one).

Data and check: `ref25/work/fixes_ref25.py` (48 replacements: musts R1a-c, R2a-g; shoulds S1-S9; nits N1-N13),
`ref25/work/apply_check.py` (exactly-once check, negative control), `ref25/work/fixes_ref25.diff` (`git apply --check`
clean on be9f177). After applying all: check_counts OK, check_links OK, CITATION parses (18:47 UTC). Regenerate
MANIFEST.sha256 last.

## Final (18:49 UTC, 4 December 2026)

**Fit to publish once the two musts are applied: yes** (the shoulds are recommended before publishing; none blocks).
Counts: **2 must** fixes (R1: REV25-A's "all 544" recorded in the tree, 3 replacements; R2: "no uniform 2-descent
family" is a failed timeboxed search, not a theorem, 7 replacements), **9 should** (S1-S9, 24 replacements), **13 nit**
(N1-N13, 14 replacements). All 48 apply cleanly to be9f177 and leave check_counts and check_links green
(`ref25/work/fixes_ref25.py`, `apply_check.py`, `fixes_ref25.diff`).
- Every must of REV25-A/B/C landed (F1 with the tier change in one commit; REV25-B's three rows in all six places;
  REV25-C's 44 replacements, one merged); not applied with stated reasons: A-F9, B-N4, B-N11.
- Tier change: agree with LEDGER's definitions (separate review graded C; textbook theorems only; every essential
  computation in the tree, two rerun by me); the 1977 route stays D; F1, F2 landed; no sentence says a person read it.
- Reproducibility: verify_manifest (6531 = 6531), check_counts (425/425/0; 233/192), check_links, find_result
  --selftest, four README reruns (G1E check and modp; prime2 sympy check; uniform summary) and the 1977 tally: all equal.
- REV25-A's 544-slope batch finished during this review: 544 of 544, 5430 points, 0 differences (my tally of its JSON).
Not done: no mathematics re-derived beyond the no-real-point argument and the 4 | mn scope; no PARI gp, Magma, Sage or
long reruns; RESULTS_INDEX's 261 older rows and the received notes (MS.md, G2.md, the Selmer notes) not read in full.
Nothing pushed, posted or sent; int25 untouched (HEAD be9f177, clean).
