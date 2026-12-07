> Integrator's note (INT31b, release 0.9.1; written with Claude, an AI model): the report of REF091, the separate pre-publication referee of the 0.9.1 candidate `e0bb507` (after the reviews REV-B, REV-P and REV-L and their integration by INT31): ready after its four musts; 32 numbered items (4 must, 15 should, 13 nit). Copied from the conductor's reports folder (`reports/ref091.md`; sha256 40699fe76b7fd113…) with only the machine paths of the conductor's workspace replaced by `<workspace>/`; file:line citations in it are of `e0bb507`. INT31b applied its items as written, except its must 4 (the LR78 slot), which the conductor had worded instead (kept, not a placeholder); what was applied is in `CHANGES.md` (0.9.1). Its small programs are in [checks/ref091/](checks/ref091/README.md), among them `bls_q.py`, a proof independent of PARI that Corollary 3's 155-digit `q` is prime (Brillhart–Lehmer–Selfridge). Its verdicts are an AI referee's, not a person's; every row it covers stayed tier D until the owner's decision of 7 December 2026 (tiers C and D as in `LEDGER.md`, section "The forced Cassels–Tate class").

# REF091: pre-publication referee of the 0.9.1 candidate

Referee: an AI (Claude), hostile but fair. Written with Claude (an AI model).
Candidate: <workspace>/int31, branch run28, HEAD e0bb507; base v0.9.0 = 5322aec.
Own clone: <workspace>/ref091/repo (detached at e0bb507). Read only. Started 09:42 UTC 6 December 2026.
Hard stop 13:30 UTC.

## Progress log
- 09:42 clone made; starting diff read.
- 09:58 two lanes of reruns started in <workspace>/ref091/run (results.tsv); reading reviews and front documents.
- 10:20 findings so far (to be numbered in the final list):
  - README.md:263 still says "Last release: v0.9.0"; CITATION says 0.9.1 (must).
  - docs/RESULTS_INDEX.md section 0.9.1 intro says REV-P and REV-L were "running when 0.9.1 was built"; both reports are in the release (must).
  - sign_laws/R2.md:75-78: after REV-L item 6's replacement, the old sentence "Which is the case is exactly the missing local evaluation." dangles; R2.md:16 keeps "R′ suggests it is incomplete" beside the marker (should).
  - theorem_b/README.md:52-55: "beyond_F.py ... O ... draw a different random sample" is false here: my rerun of bF_O (and bF_E) is identical apart from per-line timings and an appended "ELAPSED" line that beyond_F.py does not print (should).
  - Reruns so far: corollary.py identical (also apart from PARI stack lines); els_D.py 60 and els_D2.py 2 60 identical; vl_comp identical; vl_comp200 identical except a missing "ELAPSED 12 s" last line; verify_tangent 40 of 40 OK, other sample (documented).
- 09:48 (correction: the two entries above stamped 09:58 and 10:20 were written at about 09:45 and 09:47; times from date -u from here on.)
- 09:52 more findings: docs/GLOSSARY.md:89 "partner class ... closing either member closes both" is the statement REV-L item 1 found false as written (609 : 200, t = 1) (must); CHANGES 0.9.1 says "16 rows at tier D and four rows of tier E", LEDGER has 15 and 5 (should); THEOREM_P.md:17 P″ row says "Theorem OP's local computations are not yet reviewed" (REV-P 6.2 applied verbatim, but REV-P §4a–4c and REV-L item 4 then read OP: holds) (should); RECOUNT.md:37 "Paused on Drew's request" (0.9.0 wrote the owner's name in chatter as "the owner") (nit). Checked: closed() implies edge_norm's mod 7/17/31/47 clause on all 2,404 survivors with m ≤ 3000 (so "closed() + P5" = "closed() + edge_norm"); all 71 second-route pairs are "no square" with the cover-descent Lean theorem; Gauss's criterion holds on all 21,377 primes p ≡ 1 (8) below 1.1e6 (own check); 1,216,587 and 2,384 recomputed; REV-B's "19,950 primes below 1.02e6" is 19,941 below 1,020,000 (the 19,950th is 1,020,361) (nit).
- 09:54 reruns: density.py 32000 (2 procs, 227 s): d32000b.txt sha256 4fb15a40… = committed (byte-identical); 22,970/50,643 = 0.4536 recomputed from it. recount.py 1000 2000 120 1 (2 procs, 158 s, on my d32000b.txt): all 121 JSON rows equal to the committed rc_1k.jsonl. summarize.py on the committed rc files: 106/114/91 closed before isogeny, +6/+0/+1 by undecided.py = 318/340; laws −1 on 63+69+53 = 185. quotients.py identical (apart from PARI's stack line). s0_local.py identical (1 s, not "about 2 minutes"). census_E identical; rho2 identical; bF_E, bF_E2, bF_O identical apart from per-line timings and an appended ELAPSED line. local_xs_wide_test.py: OK (107 rows, 0 failures), 338 s; --negative OK, 9 s. check_tiers + --selftest OK; check_links OK; quick.sh ALL OK (14 s). check_second_routes OK and --selftest OK; check_revb_applied ALL APPLIED.
- 09:56 Corollary 3's q (155 digits) proved prime independently of PARI: q − 1 = F·R with F = 8M fully factored (2 and the 34 primes), Pocklington witnesses for every prime of F, F³ ≥ q, and q = c2F² + c1F + 1 with c2 = 34970, c1 = 374, c1² − 4c2 = −4 not a square (Brillhart–Lehmer–Selfridge; Crandall–Pomerance Thm 4.1.6). Script: <workspace>/ref091/tools/bls_q.py (pure Python, under a second). This answers REV-B §7 item 5 (second verifier) by a different proof.
- 09:56 the "45.4% of the opposite-parity survivors have their partner closed by Theorem B" (positive_proportion/README.md:58-59, POSITIVE_PROPORTION.md:21, PROOF.md §10.3) is 22,970/50,643 counted from the OP side, restricted to OP survivors whose odd partner has m + n ≤ 32000: the same classes as the 0.4536 count, not a second observation; of all 100,534 non-square OP survivors with m ≤ 32000 it is 22.8% (should).
- 09:56 LEDGER DFull row: "with it DFull agrees with the second program on every Selmer basis element of the 106 ratios" rests on round 28's patched_compare.py and round 30's test_dfull_patch.py, neither in the repository (programs/README.md:24); the committed test only checks that the points are local points (should: say so). Also not in the repository but named as if present: limits/r33/README.md (sigma4.py, closure.py, pairs.py), R27_NEGATIVE.md (check_143_28.py), PART_A_C.md (explore.py, mine.py, bword.py, family_test.py, family17.py) (nit).
- 09:58 programs/compare.py replaces rank_second.sqrt_mod_p (sympy.sqrt_mod) by its own Tonelli–Shanks ("the repository's square root loops on some inputs (seen in round 1)"); compare.py is imported by prime_check.py, beyond_F.py, corollary.py, recount.py, crosstab15000.py, check_normform.py and ceiling/chk.py, so every "the repository's DFull" check of the forced-class folder ran DFull with that one helper swapped. Not disclosed in the READMEs or LEDGER (should). REV-B's cmp_prog.py does not patch it (DFull unpatched agrees on 943 pairings). The hang was not reproduced here (sympy 1.14: 0 timeouts on about 15,000 inputs, primes up to 10^80).
- prime_check.py part 0 (109 s): identical to pc_0.txt apart from timings (596 OK).
- 10:01 verify_local.py 400 3 3000 (481 s): vl_prime.txt byte-identical. prime_check.py parts 1, 2: identical apart from timings (596 OK each). CI dry-run of the research17 step running in a fresh clone (<workspace>/ref091/ci_clone, pip offline). Review programs queued (lane D).
- 10:01 docs/REFERENCES.md has none of: Loughran–Matthiesen (JEMS 2024, arXiv:1904.12845), Xu arXiv:2609.03238, Lei–Xu arXiv:2609.23419, Lemmermeyer, Z. Wang 1511.03810/1511.03813, Kuhn 1988; Shukla–Stoll's entry still says "(abstract)" though REV-B read §2 of the source (should).
- 10:01 R2.md:20 "Consequence: the s_δ route adds nothing to κ ... | follows from Theorem S" without "(an outline)", against REV-L's "Theorem S labelled an outline wherever quoted" (nit).
- 10:04 check_normform.py on its 60 ratios (353 s, 3 jobs on 2 cores): identical to normform_check.out apart from the shell's `time` lines appended to the committed file; total 320 agree 320. prime_check part 2 identical apart from timings.
- 10:07 review programs rerun (no documented commands except cmp_prog.py; arguments taken from the reports): REV-B tangent_lemma.py, props.py 7 12 120 identical; cor3_check.py: 484 classes, q 155 digits, PARI isprime 1, primecert 21 steps valid, 31/20/13 census pairs, 443 members 0 failures. REV-L swap_identities.py, r33_points.py (12 points), f1_check.py 51 100 (out and jsonl), summarize_laws.py identical. REV-P count.c (gcc -O2) at X = 10^8, with and without `both`: the same 9,208 lines as fast_1e8.txt / both_1e8.txt (order differs: threads), 0 member disagreements. prime_check part 3 identical apart from timings. My clone's tree is clean.
- 10:10 CI dry-run (fresh clone of e0bb507, the step's script extracted verbatim from research.yml, pip offline, 2 cores shared with other runs): research17's new step EXIT 0 in 473 s, tree clean; ci.yml quick's second-routes step EXIT 0, tree clean.
- 10:10 recount.py 4000 8000 120 2 (325 s): to compare. rootno.py on rc_1k: w_1k.jsonl identical. r33: sigma4_laws.py identical; forced.py 700 2: forced_p700.jsonl identical apart from the "secs" field; level2.py on lawhunt_20000.jsonl gives (s ≡ 4, −1): 57 and (s ≡ 0, +1): 9 = R33.md's 66 decided cases, but only when run from its own folder: `sys.path.insert(0, "."); from features import feats` fails elsewhere (ModuleNotFoundError), against forced_class/README.md:52 "run from anywhere" (should). PARI here is 2.17.4 (pinned cypari2 2.2.9); r33/README says 2.19 is needed, yet these three ran.
- 10:12 recount.py 4000 8000 120 2: all 121 rows equal to rc_4k.jsonl. r33 pieces.py 700 2: same 12 rows and closure flags; one field differs (p = 601, odd member, piece X·F4·Q: ellrank lower bound 0 here, 2 committed; PARI 2.17.4 here). lawhunt.py, like level2.py, inserts "." into sys.path (must be run from r33/). h7_e04_rank.py (the program round 30's always-on fix would change) with the default flag: "# matches", 86 s, tree clean.
- 10:13 own driver (<workspace>/ref091/tools/wide_cmp.py): DFull with WIDE_LOCAL_XS = True and its own sqrt_mod_p (unpatched) against cassels_own.py on 10 of the 107 reproducer ratios (the p = 17 one and 9 random p = 2 ones, seed 5): 67 of 67 Selmer-basis pairings agree. Supports the LEDGER DFull row's claim on a sample; the release itself has no committed program for it.
- 10:16 local_law: els_D2.py 2 1000 (439 s, one core): els_a.txt sha256 ac8de7f2… = the README's; check_law.py on it: 304,191 ratios, 0 mismatches, 425 census pairs soluble and lawful. Parts b, c, d started (each under 10 minutes). local_law/README.md:43 'about 25 minutes on one core per part' is wrong (about 6–7 minutes; nit).

## Numbered fixes (draft written 10:20 UTC; final list below supersedes it if changed)

Severity: MUST = fix before tagging 0.9.1; SHOULD = fix in this release if possible; NIT = optional. Line numbers are of
e0bb507. "→" gives the exact replacement text.

### MUST
1. README.md:263. "Last release: v0.9.0 (6 December 2026); what each release changed is in [CHANGES.md](CHANGES.md)."
   → "Last release: v0.9.1 (6 December 2026); what each release changed is in [CHANGES.md](CHANGES.md)."
   (CITATION.cff:14 says 0.9.1; 0.9.0's own release commit set this line to its own version.)
2. docs/RESULTS_INDEX.md:430–431. "Every row is tier D until the owner decides after the separate AI reviews REV-B (done:
   `reviews/review_revb.md`), REV-P and REV-L (running when 0.9.1 was built)."
   → "Every row is tier D until the owner decides after the separate AI reviews REV-B (`reviews/review_revb.md`), REV-P
   (`reviews/review_revp.md`) and REV-L (`reviews/review_revl.md`), all three in this release."
3. docs/GLOSSARY.md:89 (partner class). "linked by the Lean partner map (`fullSquares_partner`): closing either member
   closes both." is the statement REV-L item 1 found false as written (609 : 200, t = 1).
   → "linked by the Lean partner maps: closing the opposite-parity member closes the odd one always
   (`fullSquares_partner_half`, with `not_fullSquares_one`), and closing the odd member closes the opposite-parity one
   when `(m² + n²)/2` is not a square (`fullSquares_partner`; always so on the family F; REV-L item 1)."
4. LEDGER.md:411–413, CHANGES.md:10, docs/GLOSSARY.md:165. The authority document ships a placeholder "Slot: the Lean
   census rows of LR78 (release 0.9.1; to be filled by the conductor)". Either fill it with the owner's decision before
   tagging, or, if LR78 is not in 0.9.1: delete LEDGER.md:410–413 (the blank line and the slot paragraph); CHANGES.md:10
   → "  - *Not in this release*: the Lean census rows of LR78 (4-coverings, `lean_rank/LeanRank/QF78/`, another agent);
   no count changes."; GLOSSARY.md:165 delete the sentence "LR78: the Lean build agent of 4-covering closures of census
   rows (a slot in `LEDGER.md`)."

### SHOULD
5. README.md:197–200 (Theorem B bullet): the "Hence" drops the hypothesis `s ≡ 4 (mod 8)`, and the prime is a Gaussian
   prime whose norm has 155 digits. → "- **Theorem B (forced class)** (tier D, resting on Cassels' formula and Gauss's
   criterion as quoted; REV-B: holds, with gaps that its replacement texts fix): on an explicit family F of odd ratios
   the pairing is a product of quartic symbols, `(−1)^{s/4}` (`s` the even one of `(m ± n)/2`), so it is −1 when
   `s ≡ 4 (mod 8)`. Hence **infinitely many ratios pass every congruence test of the census and carry no magic square**
   (built from one Gaussian prime whose norm has 155 digits), and so do their opposite-parity partners (Corollary 4
   (forced class), tier D)."
6. README.md:201–203 (Theorems P bullet): "a share 0.4533 … carries no magic square" reads as an exact share and hides
   that the classes counted are a density-zero set. → "- **Theorems P, P′, P″ (forced class)** (tier D, resting on a
   quoted analytic lemma; the review REV-P: holds, with small gaps that its texts fix): ordered by `N = (m² + n²)/2`,
   the partner classes that pass the census's tests and that Theorem B shows to carry no magic square have density
   0.4533 among all such classes (0.4765 and 0.5210 with two further sign laws). The classes that pass the tests are
   themselves a density-zero set of all ratios."
7. README.md:204–206 (limits bullet): "no conjecture weaker than Bombieri–Lang is known to finish the problem" is a
   claim about the whole literature from a heuristic note whose quoted theorems were not opened; "ceiling" is undefined.
   → "- **The limits** (computed or heuristic, tier D): 93.5% of 340 sampled such classes close by some pairing or
   rank-0 curve, and none is a "ceiling" (a class that no pairing and no rank-0 curve can close, as far as can be
   computed); the research conjectures that no density one is reached at this level, and found no conjecture weaker
   than Bombieri–Lang that would finish the problem (`limits/FINISH.md`; the theorems it quotes were not opened)."
   Same wording for forced_class/README.md:30 ("no conjecture weaker than Bombieri–Lang is known to finish" → "the
   research found no conjecture weaker than Bombieri–Lang that would finish"), limits/README.md:17,
   docs/RESULTS_INDEX.md:446 ("no conjecture weaker than Bombieri–Lang known to finish" → "no conjecture weaker than
   Bombieri–Lang found that would finish") and LEDGER.md:399 ("no conjecture weaker than Bombieri–Lang is known to
   finish the problem" → "the research found no conjecture weaker than Bombieri–Lang that would finish the problem").
8. CITATION.cff:37–40. → "  Release 0.9.1 adds, at tier D and after separate AI reviews, the forced Cassels-Tate class
   on an elliptic curve of each edge ratio: a sign law that excludes an explicit infinite family of edge ratios passing
   every congruence test of the census, and, ordered by (m^2 + n^2)/2, a positive proportion of the partner classes of
   such ratios, with no change to the census. Computed or" (then the existing "experimental (tier D): an" line).
9. CHANGES.md:4. "16 rows at tier D and four rows of tier E" → "15 rows at tier D and five rows of tier E" (LEDGER.md
   section has 15 claim rows; Tier E gains Shukla–Stoll, Gauss, Loughran–Matthiesen, Poonen–Stoll, Cassels–Flynn).
10. positive_proportion/THEOREM_P.md:17 (P″ row, REV-P 6.2 applied verbatim but written before REV-P §4a–4c): after
   "Theorem OP's local computations are not yet reviewed" add " [INT31: REV-P (§4a–4c) and REV-L (item 4) then read
   Theorem OP in full: it holds, with wording gaps fixed in sign_laws/LAWS.md]". As it stands it contradicts LEDGER.md's
   Theorem OP row.
11. sign_laws/R2.md:79 and :16 (REV-L item 6 half-applied). Line 79: delete the sentence left over from round 32,
   "Which is the case is exactly the missing local evaluation." (it pointed at the sentence REV-L replaced). Line 16:
   "not proved; R′ suggests it is incomplete (§3) [REV-L item 6, applied by INT31] observed constant in d on 8 values
   of d (§3)" → "not proved [REV-L item 6, applied by INT31]; observed constant in d on 8 values of d (§3)".
12. theorem_b/README.md:53–55. The claim that `beyond_F.py … O` draws another sample is false here: bF_O.txt, bF_E.txt
   and bF_E2.txt reproduce exactly apart from the per-line timings and a last "ELAPSED n s" line that beyond_F.py does
   not print. → "`beyond_F.py` (groups E, E2, O): identical to the committed files apart from the per-line timings and
   a last line "ELAPSED n s" that the round's shell added (the script does not print it). `verify_tangent.py 40 1` (40 of
   40 OK) draws a different sample from the same seed than the committed file (the same sample on every run here; the
   cause is not identified), so that file is not byte-reproducible; its check passes."
13. positive_proportion/README.md:58–59. "the conductor's partner-map check … 45.4% of the opposite-parity survivors have
   their partner closed by Theorem B" is the same 22,970 / 50,643 read from the other member, and only over the 50,643
   opposite-parity survivors whose odd partner has m + n ≤ 32,000 (of all 100,534 non-square opposite-parity survivors it
   is 22.8%). → "a check on `d32000b.txt` found that tier-A survival is partner-invariant (each of the 50,643
   opposite-parity non-square survivors whose odd partner has `m + n ≤ 32000` has a surviving partner), so the 45.4% of
   those survivors whose partner Theorem B closes is the same count, 22,970 / 50,643, read from the other member: not a
   second observation (computed; not a proof)." (Same point for POSITIVE_PROPORTION.md:21 and PROOF.md:426–428, round
   30's text: an "[INT31: …]" note if wanted.)
14. LEDGER.md:402 (DFull row). The agreement claim rests on programs not in the repository (programs/README.md:24:
   round 28's patched_compare.py, round 30's test_dfull_patch.py, stopped at 60 ratios); the committed test checks only
   that the points lie on the covering. "and with it `DFull` agrees with the second program on every Selmer basis
   element of the 106 ratios" → "and with it `DFull` agreed with the second program on every Selmer basis element of
   the 106 ratios at p = 2 in round 28 (108 comparison lines; round 30's rerun, 60 ratios before it was stopped;
   neither comparison program is in the repository)"; and in the "What has to be trusted" cell, after "by its own
   square test" add "; the test computes no pairing". (REF091 checked 67 of 67 pairings on 10 of the 107 ratios with
   its own driver; the owner may cite that or commit a small comparison test.)
15. Disclose compare.py's patch of DFull. programs/compare.py:30 sets `RS.sqrt_mod_p = _tonelli` ("the repository's
   square root loops on some inputs (seen in round 1)"); prime_check.py, beyond_F.py, corollary.py, recount.py,
   crosstab15000.py, check_normform.py and ceiling/chk.py import compare.py, so every "repository's DFull" check of the
   folder ran DFull with that helper replaced. programs/README.md:12, at the end of the compare.py row, add: "
   compare.py replaces `rank_second.sqrt_mod_p` (sympy's `sqrt_mod`) by its own Tonelli–Shanks square root (round 27
   saw the former loop on some input; not reproduced in release 0.9.1's referee run); every script here that imports
   compare.py runs `DFull` with that one helper replaced. REV-B's `cmp_prog.py` does not, and agrees on 943 pairings."
   LEDGER.md:390, "with the repository's `DFull`, a second program" → "with the repository's `DFull` (its modular square
   root replaced by round 27's, `programs/compare.py`), a second program". (If the hang is real it is a defect of
   rank_second.py to record; I could not reproduce it: 0 timeouts on about 15,000 inputs, sympy 1.14.)
16. docs/REFERENCES.md has no 0.9.1 entries. Add a block "Release 0.9.1 (the forced Cassels–Tate class)": D. Loughran,
   L. Matthiesen, J. Eur. Math. Soc. 26 (2024) 4779–4830, arXiv:1904.12845 (Lemma 2.8, Definitions 2.1, 2.5–2.6 read by
   REV-P in arXiv v2); Xu, arXiv:2609.03238 and Lei–Xu, arXiv:2609.23419 (LaTeX read by REV-B); Z. Wang,
   arXiv:1511.03810, 1511.03813 (cited by REV-P, not opened); B. Poonen, M. Stoll, Ann. of Math. 150 (1999) (quoted by
   round 32, not opened); J. W. S. Cassels, E. V. Flynn, Prolegomena, ch. 14, and R. Kuhn 1988 (quoted by REV-L, not
   opened); F. Lemmermeyer, Reciprocity Laws, ch. 5 (Gauss's criterion, not opened); G. Tenenbaum, Thm II.5.3 (behind
   Loughran–Matthiesen, not opened). And REFERENCES.md:153, Shukla–Stoll "(abstract)" → "(§2, eq. (cas) and the
   theorem cas = ctp read from the LaTeX source by REV-B, 0.9.1)".
17. .github/workflows/research.yml:621–623 (research17 header) and CHANGES.md:6. The job's budget comment is not
   updated for the new step (302 s on 2 cores by INT31; 473 s for the whole step in my dry run). After "the job stays
   well under its limit of 120)." add: "# Since 0.9.1 (INT31) a third step runs local_xs_wide_test.py and its
   --negative control, Corollary 3's corollary.py and check_revb_applied.py (about 5-8 minutes on 2 shared cores here,
   so perhaps 15-25 minutes on GitHub's runner at the ratio of research; the job's estimate is then about 95-110 of its
   120 minutes)." Consider a job of its own. CHANGES.md:6 "(research job `research17`, over 2 minutes)" → "(research
   job `research17`, about 5 minutes on 2 cores)".
18. limits/r33/level2.py:8 and lawhunt.py:13 insert "." into sys.path and import a sibling (features, forced): they run
   only from their own folder, against forced_class/README.md:52 "run from anywhere". Either replace `"."` by
   `__import__('os').path.dirname(__import__('os').path.abspath(__file__))` (a path-join change like INT31's others,
   noted in the header), or add to limits/r33/README.md: "level2.py and lawhunt.py import a sibling file through
   sys.path '.': run them from this folder."
19. Documented commands are missing for limits/descent4/ (ctmatrix.py, undecided.py, exact.py: the EFF used for
   ex_1k.jsonl, und_1k_4k.jsonl, und_16k.jsonl), limits/structure/rootno.py (w_*.jsonl), limits/ceiling/ (ceiling.py
   needs closure_out.txt, not in the repository; chk.py, eff.py arguments), limits/recount/sample_tierA.py (s64k.txt,
   s256k.txt), limits/r33/ (lawhunt.py, pieces.py, forced.py, sigma4_lval.py, rerun_filter.py arguments and times) and
   the review programs other than cmp_prog.py. Add to limits/README.md (and the reviews/checks READMEs) one line per
   output: the command that made it, or "not regenerable from the repository" and why.

### NIT
20. limits/RECOUNT.md:37 "**Paused on Drew's request**" → "**Paused at the owner's request**" (0.9.0 wrote the owner's
   given name in chatter as "the owner"; limits/README.md:14 already says "paused at the owner's request").
21. LEDGER.md:442 (Gauss row) "checked numerically on the 19,950 primes `p ≡ 1 (mod 8)` below `1.02·10⁶` by REV-B" →
   "checked numerically by REV-B on the first 19,950 primes `p ≡ 1 (mod 8)` (up to 1,020,361; its program is not in the
   repository)". (There are 19,941 below 1.02·10⁶; REF091 found no failure on all 21,377 below 1.1·10⁶.)
22. forced_class/README.md:26 "a share `κ = 0.4533` (Theorem B), `0.4765` (with B′), `0.5210` (with OP) of tier-A
   partner classes carries no magic square" → "the tier-A partner classes shown to carry no magic square have density
   `κ = 0.4533` (Theorem B), `0.4765` (with B′), `0.5210` (with OP)"; :28 "those classes occur on a density-zero set"
   → "(Theorem S, an outline) those classes occur on a density-zero set"; :33 "section "The forced Cassels–Tate class
   (0.9.1)"" → "§2.18, "Release 0.9.1: the forced Cassels–Tate class"".
23. Files named as if present but not in the repository: limits/r33/README.md (sigma4.py, closure.py, pairs.py),
   limits/R27_NEGATIVE.md (check_143_28.py), theorem_b/PART_A_C.md (explore.py, mine.py, bword.py, family_test.py,
   family17.py), limits/EARLY_SCANS.md (arr.py, ctscan.py and 14 others), programs/README.md:24 (patched_compare.py,
   test_dfull_patch.py). One INT31 line in each folder README: "Not in the repository: … (named in the round's notes)".
24. Committed outputs with lines the programs do not print: bF_E.txt, bF_E2.txt, bF_O.txt, vl_comp200.txt (a last
   "ELAPSED n s") and programs/normform_check.out (the shell's `time` lines). Say so in theorem_b/README.md and
   programs/README.md, beside "copied byte for byte".
25. scripts/checks/check_readme_numbers.py checks 21 README sentences; the new section's numbers (0.4533, 0.4765, 0.5210,
   93.5%, 340, 71, 155) are not tied to a source. Add them, or note the gap.
26. sign_laws/R2.md:20 "follows from Theorem S" → "follows from Theorem S (an outline; REV-L)"; NOVELTY.md:484 (FC-6)
   "Lemma F1, Theorems R and S, the partner swap" → "Lemma F1, Theorem R and Theorem S (an outline), the partner swap".
27. "under review" after the reviews are done: README.md:187 "(release 0.9.1; tier D, under review)" → "(release 0.9.1;
   tier D, after separate AI reviews)"; LEDGER.md section intro "an AI-written proof under review" → "an AI-written proof,
   reviewed by separate AI reviews, tier set by the owner"; the tier cells "D (AI-written proof, under review)" likewise
   if the owner wishes.
28. docs/GLOSSARY.md:90 "that passes the census's congruence tests (`gen_census1000.py`'s `closed()` and
   `IsMSS.edge_norm`, …)" → "that passes the census's congruence tests (`closed()` of `gen_census1000.py` is false and
   the conditions of `IsMSS.edge_norm` hold, …)". (Checked: closed() already implies edge_norm's mod 7, 17, 31, 47
   clause on all 2,404 survivors with m ≤ 3000, so "closed() + P5" and "closed() + edge_norm" agree, as the brief says.)
29. MAP.md:186 "κ = 0.4533, 0.4765, 0.5210 of tier-A partner classes" → "κ = 0.4533, 0.4765, 0.5210 of tier-A partner
   classes, ordered by `N`"; experiments/fibre_arithmetic_and_selmer/README.md:13 likewise ("a positive proportion of
   tier-A partner classes" → "… ordered by `N`").
30. Timings: local_law/README.md:43 "about 25 minutes on one core per part" → "about 6–7 minutes on one core per part"
   (439 s here for part a); sign_laws/README.md:31 s0_local.py "about 2 minutes" (1 s here); local_law/THEOREM_1.md:121
   "item1/check_law.py" → "check_law.py" (round 27's path).
31. sign_laws/LAWS.md:16 and :153 "proved modulo O4" (round 31's status, kept): add "[INT31: O4 proved in round 32,
   O4.md; REV-L item 4: holds]".
32. LEDGER.md:402 and programs/README.md:24 say "the 106 ratios"; local_xs_reproducers.tsv has 107 distinct ratios (106
   at p = 2, one at p = 17). Say "107 (106 at p = 2, one at p = 17)" or name which 106.
- 10:29 els_D2.py 1001 1414 and 1415 1732 (about 417 s each): els_b.txt and els_c.txt sha256 equal to local_law/README.md's. Part d running.

Correction to item 14: write "of the 106 ratios of round 28" (not "at p = 2"); which 106 of the 107 is not recorded.

## Reproducibility (fresh clone of e0bb507; Python 3.13.18, sympy 1.14.0, cypari2 2.2.9 = PARI 2.17.4, python-flint 0.9.0, SYMPY_GROUND_TYPES=gmpy; 2 cores; every program run with python3 -I -B from a scratch folder; both clones' trees clean afterwards)

Byte-identical (or identical apart from per-line timings, PARI's stack line, a "secs" field, or ELAPSED/time lines the
round's shell appended): local_law els_D.py 60, els_D2.py 2 60, els_D2.py all four parts (sha256 = README's, 403–439 s
each) and check_law.py on them (check_law.out identical: 1,216,587 ratios, 0 mismatches); corollary.py 40; vl_comp,
vl_comp200, vl_prime (481 s); prime_check.py parts 0–3 (596 OK each); beyond_F.py E, O, E2; census_E.py; analyze_E.py;
check_rho2.py; density.py 32000 (d32000b.txt sha256 4fb15a40… = README's; 0.4536 recomputed); recount.py 1k and 4k
(all rows equal); summarize.py; quotients.py; rootno.py on rc_1k/4k/16k; s0_local.py; check_normform.py (320 of 320);
r33 sigma4_laws.py, forced.py 700, level2.py (66 decided cases; only from its own folder); pieces.py 700 (one ellrank
lower bound differs, closures equal); local_xs_wide_test.py OK 107/107 (338 s) and --negative OK; check_second_routes.py
and --selftest; check_revb_applied.py ALL APPLIED; check_tiers.py and --selftest; check_links.py; quick.sh ALL OK;
review programs: REV-B tangent_lemma, props 7 12 120, cor3_check, census_e, t0, thm1_check 31 600 3000 (362/362, 74);
REV-L swap_identities, r33_points, f1_check 51 100, summarize_laws, r33_kappa_local 7 60; REV-P count.c at 10^8 with and
without `both` (same 9,208 lines; thread order). CI: research17's new step EXIT 0 (473 s, tree clean); ci.yml quick's
step EXIT 0. h7_e04_rank.py with the default flag: "# matches".
Not byte-reproducible: verify_tangent.py 40 1 (another sample; 40 of 40 OK; documented).
Skipped (over 10 minutes): verify_op_t.py (documented 900 s timeout), recount.py 16000 32000 (561 s on 4 cores),
crosstab15000.py (about 5,800 DFull ratios), r33 lawhunt.py 20000 and sigma4_lval.py, REV-B family/other/cmp_prog/
pari_sha/pari_bsd, REV-L laws/sdelta/r2_fixed_d*/swap_numeric/pari_sha, REV-P laws_check*.
Not run (arguments or inputs not in the repository): limits/descent4/*, limits/ceiling/*, sample_tierA.py, compare.py's
modes, programs/summarize.py, density.py at H = 1000/4000/8000 (outputs of an earlier version of the script).
Own extra checks: q proved prime by Brillhart–Lehmer–Selfridge (tools/bls_q.py); Gauss's criterion on all 21,377
primes p ≡ 1 (8) below 1.1·10⁶; closed() implies edge_norm's mod-7/17/31/47 clause (2,404 survivors, m ≤ 3000);
DFull with WIDE_LOCAL_XS on vs cassels_own.py, 67 of 67 pairings on 10 reproducer ratios; the 45.4% recomputed.

## Verdict
Ready after the four MUST fixes. No mathematical error found in what the front documents state; the hypotheses (F,
s ≡ 4 (mod 8), ordering by N, tier-A = closed() + edge_norm) are carried everywhere except README's Theorem B "Hence"
sentence and CITATION's abstract (items 5, 8). Tiers agree with LEDGER; no "new"/"first"; nothing says the problem is
solved. Ended 10:33 UTC.
