> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report of REF010, the separate pre-publication referee of the 0.10.0 candidate `ec095e4` (the surface W, its four reviews review_closure, review_r3c, rev010_A, rev010_B, as integrated by INT010): publishable after fixes, no FATAL; 3 MUST, 11 SHOULD, 6 NIT. Copied from the conductor's reports folder (`reports/ref010.md`; sha256 4c21c73829739883…) with only the machine paths of the conductor's workspace replaced by `<workspace>/` and the referee's one-line closing note on what it remembered (a note to the conductor, about none of this work) left out; file:line citations in it are of `ec095e4`. INT010 applied every item as written in commit `0136128` (`CHANGES.md`, 0.10.0, "The referee REF010"): its S11 candidates are kept, because every one is named by a committed report or read by a committed program, and are marked exploratory in their READMEs; for its N5, links in the three exempted reports are still checked (a planted broken link is refused), only their malformed tables are exempt. The referee ran its checks and mutations on a copy of the tree and on throw-away copies; it committed no programs, so there is no `reviews/checks/ref010/`. Its verdicts are an AI referee's, not a person's.

# REF010 referee report, release 0.10.0 (branch r010, HEAD ec095e4, base e0b37dd)

Written with Claude (an AI model), as pre-publication referee. 8 December 2026 (UTC). Nothing in the candidate was edited;
runs were made on `next/r010/refcopy` and on throw-away copies under `/tmp`. Nothing sent or pushed.

## Verdict: publishable AFTER FIXES (no FATAL; 3 MUST, all small text/README fixes; 11 SHOULD; NITs)

The mathematics is presented at tier D throughout, the Fermat closure is a negative remark, Theorem T / Corollary F are
special cases of X8 R3 / XF-8 (78 vs 431 of 737, which I reproduced with rev010_B's either_count.py), Theorem 108-rho has
no "infinite family", "467 of 575 given ..." is in place. Every FATAL/MUST of rev010_A and rev010_B is applied
(check_review_texts_applied: 24 placements of 18 texts). No pinned, cited, Lean, requirements, COMPLETE.md or census file
changed; v1 genus-one bytes identical; the v2 hash story checks out against the uploaded zip. quick.sh ALL OK; the
surface-w job passes; tree clean. What is wrong: one count (13 vs 14 Demjanenko-Manin fibres) in five places, the LEDGER
preamble still describes 0.9.1 as the newest release, and the program cited for the 467 does not run as committed.

## Fixes

### MUST

**M1. LEDGER.md line 7, stale release preamble.** It begins "**Release 0.9.1 (7 December 2026) adds the section ...". Insert at the start of line 7:
> **Release 0.10.0 (8 December 2026) adds the section "The surface W"**: the research of 7–8 December 2026 on the surface W (a magic square of squares whose edge ratio obeys the corner law, in Gaussian form), 14 rows, all tier D, and six rows of tier E, after four separate AI reviews (review_closure, review_r3c, rev010_A, rev010_B); much of it was already in the repository under other names, and several results are negative; none counted; no census count changes (`CHANGES.md`, 0.10.0). 

**M2. 13, not 14, fibres closed by Demjanenko–Manin.** `fibres/dm/REPORT.md` lines 12-19: 14 "bad" fibres = 13 by DM + `13 + 10i` by rank 0 of `E12`.
- LEDGER.md l.462: "All 14 fibres that needed Demjanenko–Manin are census ratios already closed" -> "The 14 fibres not closed by a quotient of rank 0 (the 13 by Demjanenko–Manin and `13 + 10i`) are census ratios already closed".
- docs/SURFACE_W.md l.70: "(computed; 14 of them by Demjanenko–Manin, all census ratios already closed)" -> "(computed; 13 of them by Demjanenko–Manin and `13 + 10i` by rank 0 of `E12`; these 14 are census ratios already closed)".
- docs/NOVELTY.md l.504 (SW-02): "(14 by Demjanenko–Manin)" -> "(13 by Demjanenko–Manin, `13 + 10i` by rank 0 of `E12`)".
- docs/RESULTS_INDEX.md l.486 (R-0100-SW-FIBRES): "(14 by Demjanenko–Manin; census ratios already closed)" -> "(13 by Demjanenko–Manin, one by rank 0 of `E12`; census ratios already closed)".
- experiments/exceptional_locus/surface_w/README.md l.19: "Demjanenko–Manin on 14 fibres" -> "the 14 bad fibres (13 by Demjanenko–Manin)".

**M3. The program cited for "467 of 575" does not run as committed.** `reviews/checks/rev010a/allclass_U.py` (named in LEDGER row "Lemmas AC-A..AC-C", SURFACE_W §5, CHANGES) opens `degenerate_dm/allclass/box_known.jsonl`, which is committed only as `box_known.jsonl.xz`: `FileNotFoundError`. After `xz -dk` it prints "classes 574 with rho* in [0.06, 0.891125]: 466 outside: 108 ... NOT covered: 0" (466 + the hunted class = 467). Same for `box_check.py`, `gen_check.py` there and nine `surface_w` programs that read the five xz'd files (their folder READMEs do say `xz -dk`; rev010a's does not). Add to `reviews/checks/rev010a/README.md`:
> `allclass_U.py`, `box_check.py` and `gen_check.py` read outputs that are committed compressed: first run `xz -dk experiments/exceptional_locus/surface_w/degenerate_dm/allclass/box_known.jsonl.xz` (and, for `gen_check.py`/`box_check.py`, the other `.xz` files they name), then `python3 -I allclass_U.py` from this folder. It prints "classes 574 with rho* in [0.06, 0.891125]: 466 outside: 108" and "NOT covered: 0"; with the hunted class (1047+644i, 17) that is the 467 of 575 of `LEDGER.md` (rerun by REF010, 8 December 2026).
(Better still: commit that output as `allclass_U_out.txt`.)

### SHOULD

**S1. L2′ containment: state the basis; do not attribute it to rev010_B.** Nobody reviewed "the boxes lie inside L2′'s box" (PLAN flagged it "[REV-W to confirm]"). It holds by heights: at `u = u′ = 1` the two edge ratios `(z2+z4):(z8+z6)` and `(z2+z4):(z8−z6)` of a W point are `(s1 − s2) : (s1 + s2)` and `t1 : t2`, and for all 16 unit choices the reduced coordinates are `≤ 2·max(r, p)²` (REF010: 3,000 random pairs, maximum ratio 1.9997), so `≤ 5.12·10⁶ < 10⁷` when `max(r, p) ≤ 1600`. LEDGER l.472, after "(ratio height `10⁷`; LEDGER tier D row "L2′")", add: "(the edge ratios of a W point have coordinates at most `2·max(r, p)² ≤ 5.12·10⁶`; checked by REF010, not by a review)"; same clause in docs/SURFACE_W.md l.130. docs/NOVELTY.md l.493: "confirmed or settled by rev010_B" -> "confirmed or settled by rev010_B (M2-U by rev010_A; the L2′ containment by REF010's height bound)".

**S2. Qualify "(3′) is false if H holds" in the summaries** (rev010_B's own text qualifies it: four forms given M4-H's unreviewed inputs, five forms expected). CHANGES.md l.4: "law A fails under Hypothesis H by round 16's M4-H" -> "law A fails under Hypothesis H by round 16's M4-H (given its unreviewed inputs)", and "whose hypothesis (3′) is false if Schinzel's Hypothesis H holds (rev010_B FATAL 1)" -> "whose hypothesis (3′) is false if Schinzel's Hypothesis H holds (four forms, given M4-H's unreviewed inputs; five forms expected; rev010_B FATAL 1)". docs/GLOSSARY.md l.94 and docs/RESULTS_INDEX.md l.497: append "(four forms, given M4-H's unreviewed inputs; five forms expected)" after "Hypothesis H holds". LEDGER l.463 and SURFACE_W l.73 ("if Schinzel's Hypothesis H holds law A fails"): add "(given M4-H's unreviewed inputs)".

**S3. Check C4 does not test that enclosures enclose.** Replacing `driver.py`'s box evaluation by a midpoint evaluation (`self.F.eval_cf(chart, c, 1e-9)`) leaves `fibre108` OK (sups 0.71/3.88) and `fibre108 --selftest` OK. Add to the selftest a containment test (random boxes: the ball of `eval_cf(chart, c, h)` must contain point values at random points of the box; `certify/containment_test.py` already does this) and require it to refuse the midpoint mutation. Until then the CI text should say "re-runs the certifier" rather than "certifies".

**S4. LEDGER rows that omit an overlap of PLAN §1** (stated only in SURFACE_W/NOVELTY): row "R3c, Theorem 108 ..." add "The method is round 16's M2-U (Demjanenko–Manin on `E_a`, `K < 48`), `ea_dm` and `FOUR_POINTS.md` (CEN-06), here on `E_n` over `ℚ(i)`."; row "The corner law as one condition ..." add "This is the surface version of round 16's negative results M1-U / LG-H."; row "Searches of W", after "New searches: the lattice Censuses B and C": add "(the lattice idea is that of the tier-D row on the 3,573 square-type ratios `m ≤ 20,000`)".

**S5. Tunnell is cited as tier E but has no tier-E row** (LEDGER l.466, "Tunnell's criterion where used (tier E)"). Add a Tier E row: "| If `n` is congruent then Tunnell's two counts satisfy `A_n = 2B_n` (unconditional direction, via Coates–Wiles); used only to certify that `core(dm)` is not congruent (0.10.0: Theorem 1(d) (surface W)) | J. B. Tunnell, Invent. Math. 72 (1983) 323–334 | Not opened; the criterion as implemented in `congruent/cong/` (tunnell_out.txt) |", or drop "(tier E)".

**S6. docs/OUTPUTS.md 0.10.0 rows** (58): the Command column says "the program that writes it is named in the folder's REPORT.md", and the sha256 is cut to 16 hex. Give the command for the rows released statements rest on, at least: `corner_law/twist/census_k*.jsonl` (`python3 -I twist_sel.py K R0 R 200 OUT`, from `corner_law/twist/`; 62,513 = 36,563 + 16,313 + 2·4,081 + 1,475 fibres), `fibre_laws/crit_*.json` (202,861 / 30,770), `search/census/dangerous.json` and `surv_1600.npy` (5,766,258), `congruent/cong/surv_enum1000*.json`. Full hashes are in the folder READMEs: say so in the block's first sentence.

**S7. search/README.md, row "the control at 40".** Its command `python3 -I -B search_W3ctl.py 40 40` prints "sieve-survivors=0"; the 131,200 comes from `python3 -I -B search_W.py 40 40` ("pairs 739600 hits 131200", writes `hits_40_40.json`, 2.1 MB, not committed; `found_40_40.json` is `[]`). Replace the command cell by "`python3 -I -B search_W.py 40 40` (131,200 hits, all degenerate); `python3 -I -B search_W3ctl.py 40 40` (the sieve: 0 non-degenerate survivors)".

**S8. Copied reports that still say the opposite of the LEDGER in their verdicts.** `congruent/cong/REPORT.md` l.20 "3. **New: Theorem T**": insert after it "[rev010_B MUST 2, noted by INT010: not new; X8's step C (R3) read on the f-class, with a stronger hypothesis; see `LEDGER.md`]". `fibres/tower/REPORT.md` "Overall" bullet ("the infinite-descent mechanism is replaced by a one-step closure"): append "[rev010_B FATAL 1, noted by INT010: that closure's hypothesis (3′) is false if Hypothesis H holds; not a route]". (The integrator notes say "LEDGER is right", but these are the first lines a reader sees.)

**S9. "show"/"cannot prove" resting on a sketch.** docs/SURFACE_W.md l.46 "Lemma L2 (a sketch) and the family `T = (p, 1, 1, 1)` show that" -> "indicate (L2 is a sketch) that"; docs/RESULTS_INDEX.md l.488 "the four-circle descent cannot prove the corner law" -> "the four-circle descent cannot prove the corner law (given L2, a sketch)".

**S10. NOVELTY §2.19 prior art.** SW-06 (Theorem 1(d)): add "Robertson, Math. Mag. 69 (1996) 289–293 (a magic square of squares as points in arithmetic progression on a congruent-number curve); Auel–Singer Prop. 3.3 (the `M = 0` section is 16 copies of `y² = x³ − x` over `ℚ(i)`)". SW-03/SW-13: add "the descent-fibration method under Hypothesis H (Colliot-Thélène–Skorobogatov–Swinnerton-Dyer, Invent. Math. 134 (1998); Swinnerton-Dyer) is the classical frame of 'fibre 2-descents + H' behind M4-H". My light search (arXiv, web, GitHub; queries on congruent numbers, Demjanenko–Manin, Gaussian, twisted surfaces) found nothing stating W's Gaussian form, Theorem 1(d), the W_k equivalence, Lemmas AC-A..C or certified DM bounds over ℚ(i) for this problem; arXiv:2310.12164 (Gaussian squares) and MathPages kmath511 (already cited) do not overlap.

**S11. Junk candidates in the 653-file copy** (cited only in REPORT logs as abandoned helpers; could be pruned or listed as "exploratory" in the folder README): `degenerate_dm/allclass/kt_dbg.py`, `kt_try.py`, `cover_try.py`, `cover_try2.py`; `corner_law/vt2/cand_search2.py`, `cand_search3.py` (superseded by `cand_search4.py`); `congruent/cong/fcmp2.py`; `corner_law/corner/cache_a.*`, `cache_b.*` (caches). None is a correctness problem.

### NIT
- N1. LEDGER l.467 / SURFACE_W §4 (rev010_B's verbatim text) say "X8's R3 (tier C/D)"; LEDGER row "X8, step C uniform" is tier C. Leave the quote, add after it "[X8, step C uniform is tier C in this file]".
- N2. CHANGES "the largest `search/joint/enum_1000.json`, 159 MB" vs OUTPUTS "167.0 MB" (MiB vs MB): use one unit.
- N3. CHANGES says 50 not-committed outputs + nine small ones; OUTPUTS' 0.10.0 table has 58 rows (some of the nine are only in folder READMEs).
- N4. experiments/README.md l.1 still says "the topic index of release 0.9.1, POL" though 0.10.0 edited it: add "; rows marked 0.10.0 by INT010".
- N5. `check_links.py` exempts three whole REPORT.md files (malformed tables); links inside them are now unchecked.
- N6. Copied reports keep `<workspace>/next/moonshot/...` and "the conductor's reports folder": session-internal names, harmless.

## Numbers recomputed

| Claim | Source | Recomputed | ok |
|---|---|---|---|
| 2,065,702,500 pairs, `r, p ≤ 300` | search/run_300.txt | 45,450² = 2,065,702,500; run_300 "pairs=2065702500 ... non-degenerate solutions=0" | yes |
| control at 40: 131,200 | search_W.py 40 40 (rerun) | "pairs 739600 hits 131200" | yes (command in README wrong, S7) |
| 202,861 fibres `r ≤ 1000` | count; congruent/cong/h3_stats_out.txt | 202,861 | yes |
| 30,770 need good primes | fibre_laws/REPORT.md only | not recomputable (crit_*.json not committed) | text only |
| 62,513 twisted fibres | twist_sel.taus_upto | 36,563 + 16,313 + 4,081 + 4,081 + 1,475 = 62,513 | yes |
| C3 small census (k = 5233, r ≤ 20) | check_surface_w twist_local (rerun) | 173 fibres empty, killing primes {17,41,113,137,191,193,199} | yes |
| 1,889 of 18,281 (Corollary F) | congruent/cong/fibre_close_summary.txt | "TOTAL fibres 18281 closed 1889 (10.3%)"; 18,281 = count r ≤ 300 | yes |
| 78 vs 431 of 737 | reviews/checks/rev010b/either_count.py 60 (rerun, copy) | "fibres 737 / BOTH 78 / EITHER 431" | yes |
| 25,545 a_p; 760/760; 2,670 | congruent/cong/thm1d_verify_out.txt | as stated | yes |
| 37 fibres `r ≤ 13`: 23 + 13 + 1 | fibres/dm/REPORT.md | 37 = count; 13 DM + 1 E12 | yes, but "14 by DM" wrong (M2) |
| 108 rank-1 fibres, 0 uncovered | certify/batch_results.jsonl.xz | 108 distinct τ, all uncovered = 0 | yes |
| 467 of 575 (108 outside) | rev010a/allclass_U.py (after xz -dk) | 466 of 574 + 1 hunted; 108 outside; 0 not covered | yes (program broken as committed, M3) |
| 49 rank-2 fibres; 392 = 8·49 | degenerate_dm/rank2/REPORT.md | 20 + 10 + 19 = 49 | yes |
| 5,766,258 survivors; 1,085 boxes | search/census/REPORT.md | outputs not committed | text only |
| C4: 2+i sups, C0* ≤ 1.8063 < 3.1572 | check_surface_w fibre108 (rerun) | identical | yes (but S3) |
| corner law Lean `m ≤ 1000` | LEDGER row "119 of the 425 ..." / `ratio_norm_sq_or_two_sq_of_le_1000` | present | yes |

## Checks run
- quick.sh: ALL OK (17 s; verify_manifest "MANIFEST OK: 8736 files"; check_tiers 44 labels; check_links OK; check_counts 425/425/0, 293/132; cited_files OK).
- surface-w job commands: twist_local 3.7 s, --selftest 2.8 s, fibre108 6.1 s, --selftest 24.4 s; review texts ALL APPLIED (24/18) and selftest; all exit 0; `git status` clean.
- Mutations: C1 (Z2 sign; "twice a square" dropped) and C2 (point at infinity dropped; core(d·m²)) fail as they should; C3 (Selmer always empty; unsound kill at 17) caught by the k = 1 control and the selftest; C4 midpoint evaluator NOT caught (S3).
- Pinned: no CITED_FILES path, .lean, requirements.txt, docs/COMPLETE.md or census file in the diff; papers/SHA256SUMS +2 lines only; v1 genus-one pdf/tex sha = e0b37dd; v2 zip sha 5543705f…830f contains the repo's v2 .tex (31b03c8e…) and G1E_supplement.zip (a62314cf…). Workflows: research.yml 9 jobs; action pins unchanged (same SHAs as elsewhere); no new pip pins.
- Hygiene: no /home/claude, /Users/, /mnt/, /root, /tmp paths, tokens, __pycache__/.pyc in the 759 added files; every added .md and .py has the authorship line (program outputs are byte copies, exempt); no agent ids.


## Log
- 16:47 refcopy cloned (<workspace>/next/r010/refcopy, branch r010, HEAD ec095e4). 785 files changed vs e0b37dd.
- 17:05 Check 3 (pinned): no CITED_FILES path changed; papers/SHA256SUMS: only the two v2 lines added; v1 pdf/tex bytes = e0b37dd (982026e3…, 31762ba8…); no .lean, requirements.txt, COMPLETE.md, census file changed. Action pins unchanged (new job uses the same checkout/setup-python SHAs). research.yml now 9 jobs.
- 17:05 Check 4: quick.sh ALL OK (17 s) on refcopy; surface-w job commands all exit 0 (twist_local 3.7 s, selftest 2.8 s, fibre108 6.1 s, selftest 24.4 s, review texts ALL APPLIED 24/18 + selftest), tree clean after.
- 17:05 Finding (MUST): 13 vs 14 DM fibres. moon_dm (fibres/dm/REPORT.md l.12-25): 14 bad fibres = 13 by DM + 13+10i by rank 0 of E12. LEDGER row "The fibres F_τ" says "All 14 fibres that needed Demjanenko–Manin"; SURFACE_W §3 says "14 of them by Demjanenko–Manin". Both wrong.
- 17:05 Finding (SHOULD): "W boxes lie inside L2′'s box ... re-checks" (LEDGER Searches row, SURFACE_W §1, §6) was flagged "[REV-W to confirm]" in PLAN; neither rev010_A nor rev010_B confirms it. Bound argument (s1,s2,t1,t2 ≤ 2·1600² < 10⁷) makes it plausible; state the basis.
- 17:12 Finding (MUST): LEDGER.md line 7 (release preamble) has no 0.10.0 sentence; it still opens with "**Release 0.9.1 (7 December 2026) adds …**". Stale.
- 17:12 Finding (SHOULD): unqualified "(3′) is false if Hypothesis H holds" / "law A fails under H" in CHANGES 0.10.0, RESULTS_INDEX R-0100-SW-FERMAT, GLOSSARY "(3′)" drop rev010_B's qualifier (four forms given M4-H's unreviewed inputs; five forms expected). NOVELTY §2.19 intro credits rev010_B with settling L2′ and M2-U overlaps; it did not (L2′: nobody; M2-U: rev010_A).
- 17:12 Finding (MUST, same as above): "14 by Demjanenko–Manin" also in NOVELTY SW-02 and RESULTS_INDEX R-0100-SW-FIBRES.
- 17:25 Mutations (one or more per check, in /tmp copies): C1 (Z2 sign; "twice a square" dropped from the law) FAILED as it should; C2 (point at infinity dropped; core(d m^2)) FAILED; C3 (selmer always empty: k=1 control and selftest fail; unsound kill at 17: k=1 control and selftest fail) caught. **C4 NOT caught**: driver.py's box evaluation replaced by a midpoint evaluation (eval_cf(chart, c, 1e-9)) -> `fibre108` OK (sup 0.71/3.88) and `fibre108 --selftest` OK. C4's selftest only refuses thresholds below the sampled sup; it does not test that the enclosures are enclosures. SHOULD.
- 17:40 Numbers recomputed: 2,065,702,500 = 45,450² (run_300.txt agrees); 202,861, 737, 18,281, 37 = counts of primitive τ (r ≤ 1000/60/300/13, r−s odd); 1,889 of 18,281 (fibre_close_summary.txt "TOTAL fibres 18281 closed 1889 (10.3%)"); 62,513 = 36,563 + 16,313 + 2·4,081 + 1,475 (twist_sel.taus_upto); 25,545 / 760 of 760 / 2,670 (thm1d_verify_out.txt); 467 = 466 of 574 + 1 hunted, 108 outside (allclass_U.py after xz -dk). 30,770, 5,766,258, 1,085 only in REPORT.md text (outputs not committed).
- 17:40 Finding (SHOULD): reviews/checks/rev010a/allclass_U.py (cited by LEDGER for the 467) fails as committed: FileNotFoundError on box_known.jsonl (committed only as .xz). Same for box_check.py, gen_check.py and 9 surface_w programs reading the five xz'd files; surface_w READMEs say "xz -dk", rev010a README does not. Its output is not committed.
- 17:40 Finding (SHOULD): docs/OUTPUTS.md 0.10.0 rows: Command column is "the program that writes it is named in the folder's REPORT.md", not a command; sha256 there truncated to 16 hex (full in folder READMEs).
- 17:48 Check 2: every FATAL/MUST of rev010_A (MUST-1..4) and rev010_B (FATAL 1, MUST 2-4) applied (check_review_texts_applied: 24 placements of 18 texts; MUST-4 of A by the LEDGER column wording). Gap (SHOULD): congruent/cong/REPORT.md body still says "3. **New: Theorem T**" (l.20); its note says MUST 2 is "applied in LEDGER.md" only.
- 17:48 Overlaps of PLAN §1 not stated in the LEDGER row where the result appears (stated only in SURFACE_W/NOVELTY): M2-U (row R3c/108), M1-U/LG-H (row corner law L2), the earlier lattice search on 3,573 square-type ratios (row Searches: "New searches: the lattice Censuses B and C"). SHOULD.
- 16:54 (clock re-read with date -u: the log times 17:05-17:48 above were estimates and ran ahead; true UTC now 16:54.)
- 16:55 Check 6 (prior art, light; arXiv/web): nothing found that states W's Gaussian form, Theorem 1(d), the W_k equivalence, Lemmas AC-A..C or certified DM bounds over Q(i) for this problem. Related, to cite: Robertson, Math. Mag. 69 (1996) 289-293 (MSS <-> points in AP on a congruent-number curve; already cited in NOVELTY for the statement, not in SW-06); Auel-Singer arXiv:2609.09351 Prop. 3.3 (M=0 section = 16 copies of y^2 = x^3 - x over Q(i)) beside Prop. 3.4 (already cited); the descent-fibration method under Schinzel's Hypothesis H (Colliot-Thélène-Skorobogatov-Swinnerton-Dyer, Invent. Math. 134 (1998)) as the classical frame of "fibre 2-descents + H" behind M4-H/FATAL 1. Checked and not overlapping: arXiv:2310.12164 (Gaussian squares, no two-Gaussian parametrisation), MathPages kmath511 (already cited).
- 16:57 genus-one v2: aiXiv record shows v2 hash 5543705f…830f "(SHA-256 of the v2 LaTeX source)"; next/p093/aixiv_genus_one_v2/Carlson_genus_one_source.zip has exactly that sha256 and contains Carlson_genus_one.tex (sha 31b03c8e… = repo v2 .tex) and anc/G1E_supplement.zip (a62314cf… = repo). papers/README's explanation is right. v1 bytes identical to e0b37dd.
- 16:57 search/README.md row "control at 40": its command `search_W3ctl.py 40 40` prints "sieve-survivors=0"; the 131,200 comes from `search_W.py 40 40` ("pairs 739600 hits 131200", writes hits_40_40.json 2.1 MB). found_40_40.json is [] . NIT/SHOULD.
- 16:57 Theorem 108: batch_results.jsonl.xz has 108 distinct τ, all uncovered = 0. Rank two: 49 = 20 + 10 + 19, 392 = 8·49 (rank2/REPORT.md).
- 16:57 LEDGER row Theorem 1(d) cites "Tunnell's criterion where used (tier E)" but LEDGER has no Tunnell row in Tier E. SHOULD.
- 16:57 rerunning rev010_B either_count.py 60 (the 431 of 737) in background.
- 17:00 Report rewritten: verdict on top (publishable after fixes: M1-M3, S1-S11, N1-N6), numbers table, checks. S1 height bound checked numerically (all unit choices: coordinates <= 2 max(r,p)^2).
