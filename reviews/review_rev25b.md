> Integrator's note (I25, release 0.8.5; an AI model, not read by a person): the report of REV25-B, the separate hostile review of the whole 0.8.5 diff as claims editor (numbers, status words, reproducibility, supply chain, a Rule-0 sample), of the candidate `87e5eed`, copied unedited from the conductor's reports folder (`reports/rev25b.md`; sha256 aa2f9dc382c8c78d…). Its fixes were applied in the fix batch of 4 December 2026 (`CHANGES.md`, 0.8.5, "After the reviews REV25-A, REV25-B and REV25-C"); file:line citations in it are of `87e5eed`. Its programs are in the conductor's scratch folder `rev25b/`, not in this repository. Paths are those of the conductor's machine.

Written by an AI model (REV25-B), not read by a person.

# REV25-B report: claims editor, reproducibility, supply chain (release 0.8.5)

Started: Fri Dec  4 14:34:44 UTC 2026. Object: /home/claude/conductor/int25 @ 87e5eedb3bd75ad09dc3ce01eddca03362856011 (run25) vs public d477b59.
Scratch: /home/claude/conductor/rev25b (git). Hard stop 22:00 UTC.

## Already in the repository
Searched (Rule 0) before reporting each finding: `docs/RESULTS_INDEX.md` (`scripts/find_result.py`), `docs/RECONCILE_0.8.5.md`, `NOVELTY.md`, `LEDGER.md`, `MAP.md`, `OUTPUTS.md`, `REPRODUCE.md`, `reviews/README.md`, `reviews/review_refg1e.md`, the new folders' READMEs and `i25_rerun.txt`, for: "six rows", "open rows", "OTHER_CLOSURES", "R-085-SIXROWS", "density", "tier C", "class A/B/C/D", "collect_1977", "tally", "D_p", "cannot carry", "AI-written line", "RECONCILE.md", "1543", "declared".
- The tally.py artefact is already stated by I25 (`experiments/genus1_classification/i25_rerun.txt`, last paragraph): **already in repo**; I confirm it (log, ≈14:57).
- The correct count of MS's second routes (three rows) is already in `docs/RESULTS_INDEX.md` R-085-SIXROWS: the overstatement in LEDGER/CHANGES/MAP/moonshot README/BEYOND **extends** a known fact into a correction.
- The naming rule "the six rows open in the extended table, each closed elsewhere" is already `docs/RECONCILE_0.8.5.md:229`: the NOVELTY RC-44/RC-55 wording is a rule **already in repo, not applied**.
- Everything else below (OUTPUTS class letters, the selmer_e08 label gap, the density tier, the dangling `RECONCILE.md`, the shifted line citations, the three Rule-0 label gaps, the 1543/1549 counts, the collect_1977 "identical") was not found flagged anywhere in the tree: **new** (review findings, not mathematics).

## Log
- 14:34 UTC: started; read BRIEF_COMMON25.md and brief_rev25.md (section REV25-B). Scratch git initialised.
- 14:45 UTC: clone at /home/claude/conductor/rev25b/tree, HEAD 87e5eed (15 commits over d477b59; 1429 files added, 14 modified, 0 deleted).
- 14:46 UTC: `python3 -I -B scripts/check_counts.py`: exit 0, 3.9 s: "check_counts: OK (425 listed, 425 closed, 0 open; 233 with Lean, 192 on computations only; 341 files scanned)", negative tests 37/37 refused. `python3 scripts/verify_manifest.py`: exit 0, 0.4 s: "MANIFEST OK: 6500 files listed; git: 6500 tracked files".
- 14:55 UTC: AI-label audit of the 1429 added files (`rev25b/label_audit.py`, regex on the first 3000 bytes / whole file): 1106 labelled at the top, 30 labelled later in the file (run_1977 certificate JSONs, certs_pencil_test JSONs: a "note" field), 3 binary (certs_1977.tar.xz, genus2 q1/fpsearch/sextic_k3, q5/m4_basis_modp.pkl), 290 unlabelled text (json 32, jsonl 3, log 46, out 64, txt 141, sha256/SHA256SUMS 3, summary 1). Folder READMEs that declare "cannot carry the line": genus1_classification/README.md:116, h1/README.md:34, run_1977/README.md:47, genus2/README.md:59, moonshot_ms/README.md:67. **selmer_e08/README.md has no such statement** (unlabelled: e08_selmer/generic_rank/{four_w,gt,rootno,spec}.out, ratios.txt, xchk/{all560,fam_pairs}.txt, parity_barrier/{bigchk,chkf,joint}.out, parity_barrier/SHA256SUMS, row3_chabauty/SHA256SUMS).
- 15:00 UTC: recomputed the parity-barrier figures from the committed files: ratios.txt has 263 filtered (f=1) pairs; four_w.out: 20 of them all four −1, exactly the 20 listed in NOTE_4DEC_PART3.md:96-97; all 20 are in scripts/g1_full/open_pairs_1000.txt (157 pairs); m ≤ 40: 331 pairs (= 69+142+88+29+3 of RC-89). CENSUS_TABLE: 16 of the 20 by Demjanenko–Manin, (195,28), (609,200) Lean chains, (820,799), (889,320) "two-cover descent, genus 2" with tier Lean (`IsMSS.ratio_ne_of_coverDescent`).
- (the three times above marked 14:45/14:55/15:00 were wrong estimates; they were written between 14:35 and 14:38. Times marked ≈ below were reconstructed from `date -u` stamps of neighbouring reruns, 15:00:57 UTC at the check.) 14:38 UTC: label check of NOVELTY §2.15/§2.16 against RECONCILE (`rev25b/rc_labels.py`): RECONCILE 91 rows = 19 already + 38 extends + 28 new + 6 withdrawn; NOVELTY §2.16 has 51 table rows, all new/extends there, label words equal; its "already in repo" list (19 ids) and "withdrawn" list (6 ids) equal RECONCILE's; the 66 new/extends ids are all in §2.15 (14), §2.16 (51) or G1-20-5 (RC-91). RESULTS_INDEX: 283 rows, 22 in "Release 0.8.5", per-section counts in Contents match.
- 14:38–14:39 UTC, reruns of `experiments/genus1_classification/README.md` "How to rerun" in a clean clone (/tmp/rev25b_rerun/tree @ 87e5eed), PY = flintenv (python-flint 0.9.0, numpy 2.5.5), ulimit -v 3000000, nice 10:
  - `g1e_run.py --check`: exit 0, 0.0 s, sha OK.
  - `special_lines.py | diff - special_lines.txt`: exit 0, 0.04 s, identical.
  - `generic_cert.py check 600 gen_spec | diff - gen_check.txt`: exit 0, 0.2 s, identical (sum 27184).
  - `generic_cert.py modp -2 /tmp/... | diff - gen_modp.txt`: exit 0, 12.3 s, identical.
  - `collect_pencil.py 10 certs_pencil_test --expect-sha`: exit 0, 0.1 s, "ALL 10 LINES CERTIFIED", multiplicities (5,5,295,2539×4,2565,2809×4,2922) sum 27184.
  - `line_cert.py 7 3`: exit 0, 17.9 s, CERTIFIED, D_p = 27184. `--perturb`: exit 0, 17.6 s, "VERDICT: FAIL (22957 < 23244)" as expected.
  - MANIFEST.txt `sha256sum -c --quiet`: exit 0 (silent); gen_spec concatenation b1edc400…cb53a5b43 = MANIFEST.txt.
  - clean clone unchanged afterwards (`git status` empty).
- 14:39–14:43 UTC, reruns of `run_1977/README.md` (clean clone):
  - `check_certs_1977.py`: exit 0, 0.2 s, ALL CHECKS PASS (1977 × one pattern; one triple 5f7b4a7c/607f80df/81eedbe2 = repo files). `--negative`: exit 0, 0.5 s, 5 of 5 caught.
  - untar + `sha256sum -c --quiet certs_1977.sha256`: exit 0, 0.1 s, 1977 files, silent.
  - `collect_pencil.py 1977 … --expect-sha` vs `l1/collect_1977.txt`: exit 1 from diff, 0.3 s: **identical except that the committed file ends with the shell's `time` output (4 lines: blank, real/user/sys)**; README says "= l1/collect_1977.txt" (nit).
  - `l3_compare.py l3/out $T | diff - L3_COMPARISON.txt`: exit 0, identical.
  - `line_cert.py 92 -179 --p 67108859 --seed 7`: exit 0, 21.1 s, CERTIFIED; equal to `l1/crosschecks/lc_p67108859_c92.txt` except times.
  - `l3/l3_cert.py … 89`: exit 0, 170.8 s, "89 CERTIFIED 27184 27184"; JSON equal to `l3/out/l3_c89.json` except the `seconds` field.
- 14:43–14:46 UTC, reruns of `h1/README.md` (scratch dir /tmp/rev25b_h1s, the clean clone's scripts):
  - `p5/p5_genera.py | diff - p5_genera.txt`; `cmp p5_genera.json`: exit 0, 0.1 s, both identical.
  - `p4/simple_check.py A D all` vs `AD_all.log` (times stripped): exit 0, 1.2 s, identical.
  - `p4/simple_check.py B`; `cmp B_ref_c-2.json`: exit 0, 40.5 s, JSON identical, "sum of the lower bounds = 27184 (expected 27184): True".
  - P1 for `pp_5` chart seed 2 (`p1/p1_run.py` after removing that entry): exit 0, 138.6 s, recomputed entry equal to the stored one except `secs` (137.5 vs 132.4).
- ≈14:50 UTC, finding (overstatement): MS closes by Demjanenko–Manin **three** of the six hard rows ((12201,7360), (13348,3795) on `E″`, MS §14–15, §17.1; (12204,9853) on `E_τ1`, §17.2), reduces (12703,2767) by the mirror to the closed (7735,4968) (§13 "State of the six open rows"), leaves (11165,7548) at rank ≤ 2 (§15, RC-79) and (13899,1180) open (no genus-1 slot). LEDGER.md:330 "Demjanenko–Manin closures of six rows of the extended census", CHANGES.md:8 "its closures of six rows of the extended census", moonshot_ms/README.md:28 "The closures of the six hard rows … are second routes" overstate (RESULTS_INDEX R-085-SIXROWS states it correctly: three rows).
- ≈14:50 UTC, finding (tier word): RESULTS_INDEX.md:234 (R-G1-DENS) "C (argued; not in Lean)", RECONCILE RC-36 and NOVELTY RC-36 "(tier C)" and RECONCILE overlap 2 "(tier C, not in Lean)" for Result 1b's density-0 argument; LEDGER has no tier-C row for it: LEDGER.md:173 (tier-D section) says "the density statement itself is argued, not proved", G1_FULL_SYSTEM.md:19 "Argued in Result 1b. Not in Lean".
- 14:47 UTC, reruns of `selmer_e08/README.md` (scratch /tmp/rev25b_sel; the three conductor checks): `parity_barrier_check_E08_ELU.py` exit 0, 17.4 s; `…_Ep_Epp.py` exit 0, 7.5 s; `…_oddpart.py` exit 0, 6.6 s; all output lines equal to `parity_barrier_check_results.txt`; totals recomputed: E08 737+300 = 1037, ELU 371+156 = 527 (366+144 = 510 not computable), E′ 51+23 = 74, odd part 284/305 of 481. The PARI scripts (`gp -q FILE.gp`) were not rerun: no `gp` binary in this container (cypari2 only). `xchk/all560.txt` has 560 lines (= "560 ratios").
- 14:48–14:52 UTC, genus2: README has **no rerun command** ("Nothing was rerun by I25"; 20 scripts carry the conductor's paths). Recounted §10.8's status table of `G2.md` by hand from its rows: exact 2+4+16+10+8+3+1+3 = 47, mod p 12+10 = 22, open 12; total 81 = 3+2+38+20+18 (shapes); README's split 16 (centre star) + 20 (parallel lines) + 11 (off-diagonal) = 47 holds; `q1/configs2n_d8_g2.json` has 81 entries. Reran `q2/genus_bound.py` (no paths in it) in the clean clone: exit 0, 213.1 s, output byte-identical to `genus_bound.txt` (control gam = 0 gives 152; g = 2, r = 0: 292); `genus_cert.txt` states d ≤ 292, 437, 578 for g = 2, 3, 4.
- ≈14:52 UTC, supply chain: grep of the 98,922 added lines for credentials (api key, secret, password, token, bearer, private keys, ghp_, sk-, aws_, cookie, netrc, credential, login): none. For injected instructions (ignore previous, system prompt, pretend, "you must run/push/send"…): none. Found only records: `reviews/pushthrough_d477b59/strand2…:11`, `strand3…:9-10`, `strand4…:25-26` state that the outside session's code and git work were "authorized by Drew Dec 3, 2026, 19:50 PST" and that this did not cover pushes, commits, tags, emails or messages (descriptive records of that session's limits; they grant nothing here); "Full Magma is a licence decision for Drew" (`selmer-matrix…:195`, `strand4…:624`, `past-the-wall…:252`): a recommendation inside a record, not an instruction. Personal names: only the owner's (`Drew`, `Carlson` in CITATION/PAPER, file name `…-drew-feedback-…`, Mac paths `/Users/drew/rh-replay/…` in `experiments/genus2/q1/magma/g2_run.sh:4`, `g2_run2.sh:3`; such paths already occur in the published tree, `reviews/review_w3.md:177`, `review_x1.md:120`). No email address, no other private person.
- ≈14:53–14:55 UTC, scripts and CI: in the clean clone `lean_theorems.py --check` exit 0 (1549 declarations), `--root lean_rank/LeanRank --check` exit 0 (3599), `--selftest` exit 0, `find_result.py --selftest` exit 0 (1.0 s), each ≤ 1 s. `ci.yml` = `ci_new.yml` (cmp); YAML parses (jobs build, rank, quick, four-points, census-support, twist-search); the one new step of `quick` extracted from the YAML and run with bash from the clone root: exit 0, 2.0 s. Clone unchanged.
- ≈14:56 UTC, OUTPUTS.md:454 class letters against its own legend (OUTPUTS.md:20-26: A = rerun and compared by a named CI job; B = regenerable, not under CI; C = transcript / hand note / program not committed; D = an input or hint file): "Class D (the record): `p6_*.log` …, `symbolic_check_0_part*.log` and `sym/`, `gen_spec.log`, `certs_pencil_test.log`" and "`p5/p5_singular.txt` class D" misuse D (they are logs of regenerable runs: B); "`collect_1977.txt`, class A" and "`l3/L3_COMPARISON.txt` is class A" are under no CI job (B); "outputs marked `_QQ`/`_p32003` that came from Magma or Singular through the calculator are class C": Singular ran locally through passagemath (genus2/README.md:9), only Magma through the calculator.
- ≈14:56 UTC, `i25_rerun.txt` item 15 says the collector's output is "identical to run_1977/l1/collect_1977.txt"; it is identical except the committed file's last four lines (blank + `real/user/sys` of the shell's `time`).
- ≈14:57 UTC, **tally.py (outside the tree): the integrator's note is CONFIRMED.** Ran `/home/claude/conductor/next/audit_lr23/tally.py` on the unpacked archive: files 1977, distinct lines 1977, one pattern, and "bad" = 1977 entries, every one `(…, 27184, None, 'CERTIFIED')`: it reads `j.get("D_p")` at the top level, but `line_cert.py` stores D_p at `j["modp"]["D_p"]` (= 27184 in all 1977, checked; also sum_lower_bounds = 27184, verdict CERTIFIED, no general-position problems, line = (c, 5 − 2c) in all 1977).
- ≈14:57–14:58 UTC, stale sentences and dangling references (diff's added lines; `rev25b/dangling.py`, `rev25b/linerefs.py`; `scripts/check_links.py` in the clean clone: exit 0, 0.5 s, OK):
  - `docs/RESULTS_INDEX.md:275`: "genus ≥ 2: nothing in the release tree (see `RECONCILE.md`, G2)": dangling file name and stale for 0.8.5 (experiments/genus2/).
  - `docs/RESULTS_INDEX.md:296` (R-R17-3) keeps "evidence, not a proof, that the 16 known curves of genus 1 are the only ones" without the 0.8.5 note that NOVELTY R17-3 and LEDGER T2 got.
  - RESULTS_INDEX's `file:line` citations are of d477b59 but its header does not say so: in the 0.8.5 tree 19 of 191 `NOVELTY.md:N` citations (R-W-01 … R-W-19, lines 382–400; now 456–474, +74) and the `LEDGER.md:299`, `:310`, `:312` citations (now +35) point to the wrong line.
  - `experiments/genus1_classification/G1E.md:531`: "`reports/refg1e.md`" (the conductor's path) = `reviews/review_refg1e.md` in the tree.
  - `docs/BEYOND_THE_WALL.md:65-66`: "no family defined by congruences forces rank 0" overstates `NOTE_4DEC_PART3.md` §2 ("no family defined by one primality condition forces dim 2", on probes) and strand 1 §3.3 (dims vary in every residue class *tested*; "no subfamily forces degeneration" explicitly not claimed).
  - `LEDGER.md:7` (header) "Runs 13, 14, 15, 18, 19, 20 and 21 change no count": runs 22–25 (in 0.8.5 per README "runs 13 to 25" and RECONCILE's title "runs 20–25") missing.
  - `NOVELTY.md:416` (RC-44) "The six open on-locus rows" and `:423` (RC-55) "new DM configurations at the open rows": the rows are closed elsewhere (RECONCILE:229's own naming rule: "the six rows open in the extended table, each closed elsewhere (tier D)").
  - `experiments/selmer_e08/other_session/selmer_matrix_e08.py:543` still prints "dim Sel^2={d1+d2}" (the withdrawn identity) at run time; the docstring is corrected but the printed label is not (script not run; nit).
- ≈14:58 UTC, more number checks: archive 102,996 bytes, sha256 29d62ecd…9c9d8 = README; unpacked 12.28 MB apparent / 16.27 MB on disk ("16 MB unpacked": disk usage); `h1/p4/B_slopes/` 66 files; certs/ (4) + certs_pencil_test/ (10) = 14 g1e lines; `h1/p1/p1_results.jsonl`: 18 entries pp_1..pp_9 × 2 seeds, all `regular`, every one of the 18 orders = 0; `h1/p5/p5_singular.txt`: 9 lines AGREE; `moonshot_ms/item8/law_check.py 3000` rerun with the clone's CENSUS_EXTENDED.tsv (path edited in a copy): exit 0, 7.7 s, 21,598 rows, 0 violations, proportions 0.2343/0.2227/0.2125/0.2034, ×√log X 0.5704/0.5731/0.5748/0.5756 = README; `item4/kappa_run.out:58` "points 107104"; parity: chkf.out 18,281 ratios, bigchk.out 1,500, joint.out 96,219 admissible, all-four-minus 6,052.
- ≈14:58–15:00 UTC, **Rule-0 sample** (15 RECONCILE rows drawn with `random.seed(20261204)`: 4 already / 5 extends / 5 new / 1 withdrawn), each checked against d477b59 with `git show d477b59:…` / `git grep … d477b59`:
  | RC | label | check at d477b59 | verdict |
  |---|---|---|---|
  | RC-07 | already | `CONTRACTED_LOCUS.md:36` G1Z-1; `LEDGER.md:266` T1 | holds |
  | RC-12 | new (check) | no G1E or Lemma GL in d477b59 | holds |
  | RC-15 | extends | `LEDGER.md:294` G1-Q5 (39 on Magma, 7 by REF20A, `ref20a_singular/` present); no "msolve" anywhere in d477b59 | holds (32 = 39 − 7) |
  | RC-16 | new (2nd impl.) | no exact per-line certificate in d477b59 (round 17: mod-p gcds only) | holds |
  | RC-24 | extends | `LEDGER.md:250` M3-14–17, `NOVELTY.md:370` G1-20-3: genus 1 only | holds |
  | RC-28 | new | no S⁷ bound, no "1280"; but the 32 genus-5 curves of the non-distinct locus are in `MOONSHOT_M3.md:603-606`, `XEXC_CURVES.md:97-98` | holds with gaps (third clause partly already in repo) |
  | RC-30 | extends | `M3Identities.lean:694` `kappa_first_integral`; no κ-monodromy in any .md | holds |
  | RC-35 | already | `G1Norm.lean:201` `IsMSS.edge_norm`; `G1_FULL_SYSTEM.md:98`; v0.3.2 contains it | holds |
  | RC-42 | withdrawn | `MS.md:529`, `:589` (withdrawn in §12.4) | holds |
  | RC-57 | already | `LEDGER.md:123` Law (b) | holds |
  | RC-66 | new (sample) | `EMIX_RANK.md:29-35` is rank jumping up, not Selmer below multiplicity | holds |
  | RC-72 | new (reading) | sign-change group `(ℤ/2)⁹/⟨−1⟩` of order 256 and π as the quotient by sign changes: `G1B_NOTE.md:19`, `M3_12_referee_packet.md:34` | holds with gaps (only "A–S's π is a degree-64 linear projection" is new; π names two different maps: not in the collision list) |
  | RC-74 | already (in part) | `NOVELTY.md:371` G1-20-4 credits Prop. 3.3, Remark 3.5 | holds |
  | RC-79 | extends | `build_table.py:40` OTHER_CLOSURES (11165,7548) via (18713,3617) | holds |
  | RC-87 | extends | its "new" list includes uniform Mordell (in `xexc_prior_art/PRIOR_ART.md:391-400`, Dimitrov–Gao–Habegger) and Selmer averages (`moonshot_m4_m5_scouting/PRIOR_ART.md:37-38`: Smith, Bhargava–Ho); Lawrence–Venkatesh, Campana: not found | holds with gaps |
  Result: 12 hold, 3 hold with gaps, 0 fail.
- 15:00 UTC, further checks: BEYOND_THE_WALL.md:32 and :102 "the moonshot's route gives second closures for four of them": the fourth, (12703, 2767) by the mirror lemma, is the partner closure already in the table (moonshot README §12 row: "its consequence for (12703, 2767) already in repo"), so three; `MAP.md:182` "Demjanenko–Manin second routes for six rows" (same overstatement as LEDGER:330). BEYOND:20 "classified … settled … up to the census bounds" lacks tiers / overstates the extended census (conditional rows); BEYOND:34 "tier as LEDGER states after review" (LEDGER says D); BEYOND:35 "No families … Follows from G1E and M3-12" (no tier). RESULTS_INDEX "Release 0.8.5" preamble "All tier D" but R-085-WD is W and R-085-DOCS is E (nit). Committed pickle `experiments/genus2/q5/m4_basis_modp.pkl` (loaded by `sq_control.py` with `pickle.load`): opcodes only PROTO/FRAME/lists/tuples/dicts/ints/unicode (pickletools), no GLOBAL/REDUCE: safe as committed and pinned by MANIFEST (nit: JSON would remove the pattern).
- 15:01–15:03 UTC, more checks: `xchk/r560.out` recounted: 297 compared, 274 equal, 23 with the other program's bound exactly 2 larger, 263 skipped (= NOTE_4DEC_PART2.md:55); `generic_rank/gt.out`: upper bound 0 for E_08, E_LU, Ep, Epp, 1 for the other 12 (16 classes); `2^62 − 57`, 67108763, 67108859, 50331653 prime (sympy); `G1E_EVIDENCE.md:37` 39 = 3 minors × 13 points; `CITATION.cff` parses (cff 1.2.0, 0.8.5, 2026-12-04); no `.lean` file in the diff. **Counts of Lean declarations:** `docs/LEAN_THEOREMS.md` says 1549 declarations in `MagicSquareOfSquares/`, while `scripts/declared_theorems.txt` (CI, `ci.yml:54`) and `docs/PAPER.md` say 1543; the difference is exactly the six `@[simp] theorem curve_a₁ … curve_a₆, alpha_zero` lines of `TwoDescentMap.lean:81-85, 220`, which CI's `grep -c '^theorem \|^private theorem '` does not count (nit: say so). NOVELTY RC-21 "Lemma CB to be rewritten (push-through strand 2)": `G2.md` §10.3 (lines 521-525) now has a full dominance argument; whether that is the rewrite cannot be told from the tree (nit). Not a README command but cheap and path-free: `genus2/q2/genus_bound.py` (above). `moonshot_ms/item1/arr_pi1.py` is a library (no output); its driver `tc_gamma.py` imports from its folder and is not a README command: not run.

## Final (written 15:05 UTC, 4 December 2026; revised below as noted)

Bottom line: the release's numbers reproduce, every cheap README command that I ran works from a clean clone, MANIFEST and `check_counts` pass (425/425/0; 233/192), the new CI step passes, and no credential or carried-in instruction was found. Four kinds of text must change before release: MS's Demjanenko–Manin "second routes" are claimed for **six** rows in LEDGER, CHANGES, MAP, the moonshot README and BEYOND_THE_WALL (four there), but MS closes **three** (must). The other fixes (should, nit) are OUTPUTS' class letters, one folder without its "cannot carry the line" statement, a tier-C word for a density argument that LEDGER keeps as "argued", stale "open rows", a dangling `RECONCILE.md`, shifted line citations, and three Rule-0 labels with gaps.

### 1. Numbers the diff adds or changes, with their recomputation or source
| number (where) | recomputed / source | verdict |
|---|---|---|
| 425 / 425 / 0; 233 / 192 (README, CHANGES, LEDGER, every new README) | `check_counts.py`: exit 0, OK | holds |
| no Lean file changes (CHANGES) | `git diff --name-only` has no `.lean` | holds |
| MANIFEST regenerated (CHANGES) | `verify_manifest.py`: 6500 listed = 6500 tracked | holds |
| 13 special lines = 9 cell lines + α=0, β=0, α=±β | arithmetic 9 + 4 | holds |
| 16 / 256 / 128 curves | `special_lines.py` rerun = `special_lines.txt`; `h1/p5/p5_genera.py` rerun = `.txt`/`.json` | holds |
| nine tensors; P1 order 0 at 18 classes in two chart sets | `h1/p1/p1_results.jsonl`: 18 entries pp_1..9 × 2 seeds, all regular, all 18 orders = 0; pp_5 seed 2 recomputed (138.6 s) | holds |
| 544 specialisations; Lemma D needs > 538 / > 305 | `gen_spec/` has 544 files; `generic_cert.py check` rerun = `gen_check.txt` | holds |
| 27184 = 4·2809 + 4·2539 + 2565 + 295 + 5 + 5 + 2922 (= 24262 + 2922) | arithmetic; `gen_check`, `modp -2` (12.3 s), `line_cert 7 3` (17.9 s) reruns | holds |
| p = 67108763, 67108859, 50331653, q = 2⁶² − 57 | sympy `isprime`: all prime | holds |
| 1977 lines, one pattern, one sha triple; 13·152 = 1976 | `check_certs_1977.py` (+ `--negative` 5/5) rerun; collector rerun; arithmetic | holds |
| archive 103 KB, 16 MB unpacked, sha256 29d62ecd… | 102,996 bytes; 16.27 MB on disk (12.28 MB apparent); sha256 equal | holds |
| 14 g1e lines; 10 REF17 lines; 20 cross-check lines; 20 L3 lines | `certs/` 4 + `certs_pencil_test/` 10; file counts in `l1/crosschecks/`; `L3_COMPARISON.txt` rerun identical; L3 line 89 rerun (170.8 s) | holds |
| 66 slopes (H1 part B) | `h1/p4/B_slopes/`: 66 files; part B at c* = −2 rerun (40.5 s) | holds |
| Singular `genus` on 9 of 13 lines | `h1/p5/p5_singular.txt`: 9 AGREE lines | holds |
| 39 of 39 points (symbolic check) | `G1E_EVIDENCE.md:37`: 3 minors × 13 points | holds (source) |
| 91 RECONCILE rows = 19 + 38 + 28 + 6 | `rev25b/rc_labels.py` | holds |
| NOVELTY §2.16: 51 rows; already list 19 ids; withdrawn list 6 ids | `rc_labels.py`: equal to RECONCILE's labels | holds |
| RESULTS_INDEX 283 rows = 261 + 22 | row count; per-section counts match Contents | holds |
| 32 Magma-only quintic classes (RC-15) | 39 − 7 (`LEDGER.md:294`) | holds (data outside the tree: see S7) |
| orbifold group order 2¹⁵ (LEDGER, MAP) | `moonshot_ms/MS.md:56` (own Todd–Coxeter, Magma `ms_2`, `ms_3` answers 32768) | source only |
| 107104 points (MS §4) | `item4/kappa_run.out:58` | holds (source) |
| 21,598 rows, no violation; 0.2343 … 0.2034 (moonshot README) | `item8/law_check.py 3000` rerun with the clone's path: 7.7 s, identical | holds |
| Demjanenko–Manin second routes for "six rows" (LEDGER:330, CHANGES:8, MAP:182), "four" (BEYOND:32, :102) | MS §13 end, §14–§17: three ((12201,7360), (13348,3795), (12204,9853)); (12703,2767) via the mirror = the partner closure already in the table | **fails** (M1) |
| 560 ratios; 23 of 297 differ by exactly 2 | `xchk/all560.txt` 560 lines; `xchk/r560.out`: 297 compared, 274 equal, 23 at +2, 263 skipped | holds |
| generic ranks 0 for 4 classes, 1 for 12 | `generic_rank/gt.out` (upper bounds; 16 classes) | holds (source) |
| 20 of 263 filtered ratios all −1; all among the 157 of `open_pairs_1000.txt`; 16 DM + 2 Lean chains + 2 two-cover | recomputed from `ratios.txt`, `four_w.out`, `open_pairs_1000.txt`, `CENSUS_TABLE.md` | holds |
| 1037/1037, 527/527 (510 n/c), 74/74, 284/284, 305/305 of 481 | three conductor checks rerun (17.4, 7.5, 6.6 s), output = `parity_barrier_check_results.txt` | holds |
| 18,281 + 1,500 ratios; 96,219 admissible; ≈ 1/16 | `chkf.out`, `bigchk.out`, `joint.out` (6,052 all-minus) | holds (source) |
| genus 2: 81 = 3 + 2 + 38 + 20 + 18; 47 / 22 / 12; 47 = 16 + 20 + 11 | `q1/configs2n_d8_g2.json` 81 entries; `G2.md` §10.8 table recounted by hand | holds |
| d ≤ 292 / 437 / 578 / 723; S1 = 0: d ≤ 18, 24 | `q2/genus_bound.py` rerun (213.1 s, identical; not a README command); `genus_cert.txt` | holds |
| dim Sel₂ distribution {2:69, 3:142, 4:88, 5:29, 6:3} (RC-89) | sum 331 = pairs m ≤ 40 in `four_w.out` | holds |
| nine push-through reports | 9 `.md` + README | holds |
| Lean declarations: 1549 (`docs/LEAN_THEOREMS.md`) vs 1543 (`scripts/declared_theorems.txt`, PAPER) | the 6 `@[simp] theorem` lines of `TwoDescentMap.lean:81-85, 220` (CI greps `^theorem`) | holds; unexplained (N4) |

### 2. Stale / overstated sentences, exact replacement text

**M1 (must). MS's second routes: three rows, not six (four).**
- `LEDGER.md:330`: "Demjanenko–Manin closures of six rows of the extended census that are second routes for rows already closed there (tier D)" → "Demjanenko–Manin closures of three of the six rows left open in the extended table ((12201, 7360), (13348, 3795) on `E″`; (12204, 9853) on `E_τ1`, whose rank 1 rests on Magma alone), second routes for rows already closed there (tier D); the mirror lemma gives (12703, 2767) only the partner closure already in the table; (11165, 7548) and (13899, 1180) are not closed by ms"
- `CHANGES.md:8`: "its closures of six rows of the extended census are second routes for rows already closed there (nothing in the census table changes)" → "its Demjanenko–Manin closures of three of the six rows left open in the extended table ((12201, 7360), (13348, 3795), (12204, 9853)) are second routes for rows already closed there (nothing in the census table changes)"
- `MAP.md:182`: "Demjanenko–Manin second routes for six rows of the extended census that already had closures" → "Demjanenko–Manin second routes for three of the six rows of the extended census ((12201, 7360), (13348, 3795), (12204, 9853)) that already had closures"
- `experiments/research-pairing/moonshot_ms/README.md:28-30` (old, verbatim across the line breaks): "**The closures of the six hard rows** of the extended census ((11165, 7548), (12201, 7360), (12204, 9853), (13348, 3795), (13899, 1180), (12703, 2767); "open" in MS's words, §10.4) **are second routes for rows that already have tier-D closures**" → "**MS's work on the six hard rows** of the extended census ((11165, 7548), (12201, 7360), (12204, 9853), (13348, 3795), (13899, 1180), (12703, 2767); "open" in MS's words, §10.4) **gives second routes for three rows that already have tier-D closures** ((12201, 7360) and (13348, 3795) on `E″`, (12204, 9853) on `E_τ1`, §14–§17; the mirror lemma gives (12703, 2767) only its partner closure; (11165, 7548) and (13899, 1180) are not closed by MS)" (the rest of the bullet, from "(`experiments/census-extended/build_table.py`", unchanged)
- `docs/BEYOND_THE_WALL.md:32`: "The moonshot's route gives second closures for four of them" → "The moonshot's route gives second closures for three of them; its mirror lemma gives the fourth, (12703, 2767), only the partner closure already in the table"
- `docs/BEYOND_THE_WALL.md:102-103` (the old text breaks after "(12703, 2767) by"): "The moonshot's route gives second closures of four of them: (12703, 2767) by the mirror lemma, (12201, 7360) and (13348, 3795) by two-map Demjanenko–Manin" → "The moonshot's route gives second closures of three of them: (12201, 7360) and (13348, 3795) by two-map Demjanenko–Manin" (keep the rest of the sentence; add after it: "Its mirror lemma for (12703, 2767) is the partner closure already in the table.")

**S1 (should). OUTPUTS class letters against OUTPUTS' own legend (`OUTPUTS.md:20-26`), `OUTPUTS.md:454`:**
- "Class D (the record): `p6_*.log`" → "Class B, not byte for byte (the logs of runs; times differ): `p6_*.log`"
- "`p5/p5_singular.txt` class D (Sage, 300 s per line)" → "`p5/p5_singular.txt` class B (Sage, 300 s per line)"
- "G1E's collector (`collect_1977.txt`, class A against the archive)" → "G1E's collector (`collect_1977.txt`, class B: a second from the archive, under no CI job; the committed file ends with the shell's `time` lines)"
- "`l3/L3_COMPARISON.txt` is class A (`l3_compare.py`, a second)" → "`l3/L3_COMPARISON.txt` is class B (`l3_compare.py`, a second; under no CI job)"
- "outputs marked `_QQ`/`_p32003` that came from Magma or Singular through the calculator are class C, the record" → "Magma's answers through the calculator are class C, the record; the Singular outputs `_QQ`/`_p32003` (passagemath, run locally) are class B"

**S2 (should). Selmer folder lacks the "cannot carry the line" statement.** `experiments/selmer_e08/README.md`, end of "Sources, and what was left out", add: "- Outputs and lists cannot carry the AI-written line: `e08_selmer/generic_rank/*.out`, `ratios.txt`, `e08_selmer/xchk/*.txt`, `parity_barrier/*.out` and the two `SHA256SUMS`; they were written by the sessions' programs (PARI, Python) or at intake, and none was read by a person." (unlabelled there: `four_w.out`, `gt.out`, `rootno.out`, `spec.out`, `ratios.txt`, `all560.txt`, `fam_pairs.txt`, `bigchk.out`, `chkf.out`, `joint.out`, 2 × `SHA256SUMS`; every other new file is labelled or covered by its folder's statement: 1106 labelled at the top, 30 in a JSON "note" field, 3 binary covered.)

**S3 (should). Tier word for the density argument.** LEDGER has no tier-C row for it (`LEDGER.md:173`: "the density statement itself is argued, not proved"; `docs/G1_FULL_SYSTEM.md:19`: "Argued in Result 1b. Not in Lean").
- `docs/RESULTS_INDEX.md:234` tier cell "C (argued; not in Lean)" → "argued, not proved; not in Lean (no LEDGER tier; `LEDGER.md:173`)"
- `NOVELTY.md:413` (RC-36): "Density 0 is argued in `docs/G1_FULL_SYSTEM.md:167-174` (tier C)" → "Density 0 is argued in `docs/G1_FULL_SYSTEM.md:167-174` (argued, not proved; not in Lean)"

**S4 (should). Stale "open rows" (RECONCILE:229's own naming rule, not applied).**
- `NOVELTY.md:416` (RC-44): "The six open on-locus rows:" → "The six on-locus rows left open in the extended table (each closed elsewhere, tier D):"
- `NOVELTY.md:423` (RC-55): "new DM configurations at the open rows" → "new DM configurations at the six rows left open in the extended table (closed elsewhere)"

**S5 (should). RESULTS_INDEX.**
- `docs/RESULTS_INDEX.md:275`: "genus ≥ 2: nothing in the release tree (see `RECONCILE.md`, G2)." → "genus ≥ 2: nothing in v0.8.4; since 0.8.5 `experiments/genus2/` (in progress, not a theorem: R-085-G2, R-085-G2Z; `docs/RECONCILE_0.8.5.md`, RC-20–RC-28)."
- `docs/RESULTS_INDEX.md:296` (R-R17-3), after "are the only ones": add " [since 0.8.5: G1E, a written proof at tier D, R-085-G1E]".
- Header (line 16, after the paragraph "IDs: …"), add: "File:line citations in the rows of v0.8.4 are of `d477b59`; in 0.8.5 `NOVELTY.md` lines after 372 moved down by 74 (R-W-01 … R-W-19 cite 382–400, now 456–474) and `LEDGER.md` lines after 298 moved down by 35 (citations of `LEDGER.md:299`, `:310`, `:312`)."

**S6 (should). BEYOND_THE_WALL wording.**
- `docs/BEYOND_THE_WALL.md:65-66`: "Two independent constructions of its 2-Selmer matrix agree that no family defined by congruences forces rank 0; only the thin family p : 2 does, and `IsMSS.edge_norm` already excludes it." → "Two independent constructions of its 2-Selmer matrix agree that, on every residue class and one-prime family tested, dim Sel² is not forced down to 2 (so rank 0 is not forced; evidence on samples, not a theorem); only the thin family p : 2 forces it, and `IsMSS.edge_norm` already excludes that family."
- `:20`: "The curves of genus 0 and 1 on the surface are classified, and the arithmetic is settled one edge ratio at a time up to the census bounds." → "The curves of genus 0 and 1 on the surface are classified (genus 0 at tier C, genus 1 at tier D), and the arithmetic is settled one edge ratio at a time for m ≤ 1000 (counted) and, at tier D and with the conditions the extended census states, beyond."
- `:34` status cell "tier as LEDGER states after review" → "tier D (`LEDGER.md`, "Genus 1, the classification"; REFG1E: holds with gaps, fixed)"; `:35` status "Follows from G1E and M3-12" → "Tier D: follows from G1E (tier D), M3-12 (tier C) or G1E-12, and Faltings".

**S7 (should). Rule-0 labels with gaps, and records outside the tree.**
- `NOVELTY.md:406` (RC-28), "what is ours" "**new** (negative / evidence): —" → "**new** (negative / evidence) for the S⁷ bound and the missing G1Z-1 analogue; the genus-5 curves of the non-distinct locus, which carry no square of nine distinct entries, are already in the repository (`MOONSHOT_M3.md:603-606`, `XEXC_CURVES.md:97-98`)"
- `NOVELTY.md:434` (RC-72), append to "what is ours": "; the sign-change group `(ℤ/2)⁹/⟨−1⟩` of order 256 and the repository's `π` (the quotient by it, degree 256) are already in the repository (`experiments/genus1_bound/G1B_NOTE.md:19`, `docs/reading/M3_12_referee_packet.md:34`); new is only that Auel–Singer's `π` is a degree-64 linear projection (a name collision: two maps called `π`)"
- `NOVELTY.md:445` (RC-87): "new: Lawrence–Venkatesh, uniform Mordell, Campana, Selmer averages" → "new: Lawrence–Venkatesh, Campana; uniform Mordell (`experiments/research-pairing/xexc_prior_art/PRIOR_ART.md:391-400`, Dimitrov–Gao–Habegger) and Selmer averages (`round16_moonshot/moonshot_m4_m5_scouting/PRIOR_ART.md:37-38`: Smith, Bhargava–Ho) were already assessed"
- `NOVELTY.md:396-398` (RC-15, RC-17, RC-18) tier cell "D" → "D (record only: the session's programs and data are not in this release; not rerun)"

**S8 (should). "identical" that is not.**
- `experiments/genus1_classification/i25_rerun.txt:53-54`: "-> identical to run_1977/l1/collect_1977.txt" → "-> identical to run_1977/l1/collect_1977.txt but its last four lines (the shell's `time` output, kept in the committed file)"
- `experiments/genus1_classification/run_1977/README.md:56`: "# = l1/collect_1977.txt" → "# = l1/collect_1977.txt but its last four lines (the shell's `time`)"

**S9 (should). `LEDGER.md:7`:** "Runs 13, 14, 15, 18, 19, 20 and 21 change no count of the census" → "Runs 13, 14, 15 and 18 to 25 change no count of the census"

**Nits.**
- N1 `experiments/genus1_classification/G1E.md:531` "`reports/refg1e.md`" is the conductor's path: the tree's file is `reviews/review_refg1e.md` (G1E.md is frozen: say it in `G1E.md` §15 or the folder README).
- N2 `experiments/selmer_e08/other_session/selmer_matrix_e08.py:543` still prints "dim Sel^2={d1+d2}" at run time; add to `selmer_e08/README.md:24-26`: "its printed `dim Sel^2=` is the upper bound `dim Sel^φ + dim Sel^φ̂`".
- N3 `docs/RESULTS_INDEX.md` "Release 0.8.5" preamble "All tier D, none counted." → "All tier D (R-085-WD: withdrawn; R-085-DOCS: quoted sources), none counted."
- N4 `docs/LEAN_THEOREMS.md:5`, after "1549 declarations (`theorem` or `lemma`)": add "(CI's count, `scripts/declared_theorems.txt`, 1543, does not count the six `@[simp] theorem` lines of `TwoDescentMap.lean`)".
- N5 `NOVELTY.md:424` (RC-56) "local images proved (size lemma open)" → "local images by a written proof, unchecked (size lemma open)".
- N6 `LEDGER.md:316` (H1 row) and `experiments/genus1_classification/README.md:36` (P5 row): "REFG1E's `p5.py`" → "REFG1E's `p5.py` (not in this repository)".
- N7 `NOVELTY.md:400` (RC-21) "Lemma CB to be rewritten (push-through strand 2)": `G2.md` §10.3 now has a full dominance argument; if that is the rewrite, say "rewritten in `G2.md` §10.3 after push-through strand 2 (not reviewed)".
- N8 `README.md` tier-D paragraph "holds with gaps, given the regularity of nine tensors, fixed" → "holds with gaps given P1 (the regularity of the nine tensors); its gaps fixed in `G1E.md` §14".
- N9 `experiments/genus2/README.md` has no rerun command; `q2/genus_bound.py` names no machine path and reruns as is (213 s, identical): it could be listed.
- N10 `experiments/selmer_e08/README.md:37` "(820, 799) and (889, 320) by Magma's two-cover descent" → add "(in the census also in Lean, `IsMSS.ratio_ne_of_coverDescent`)", as `LEDGER.md:85`.
- N11 `experiments/genus2/q5/m4_basis_modp.pkl` is loaded with `pickle.load` by `sq_control.py`; as committed it holds only lists, tuples, dicts, ints and strings (pickletools: no GLOBAL/REDUCE) and MANIFEST pins it; JSON would remove the pattern.

### 3. Reproducibility (clean clone of 87e5eed in /tmp, ulimit -v 3000000, nice 10; all exit 0 unless stated)
| folder | command (README) | time | result |
|---|---|---|---|
| genus1_classification | `g1e_run.py --check` | 0.0 s | OK |
| | `special_lines.py \| diff - special_lines.txt` | 0.04 s | identical |
| | `generic_cert.py check 600 gen_spec \| diff - gen_check.txt` | 0.2 s | identical |
| | `generic_cert.py modp -2 OUT \| diff - gen_modp.txt` | 12.3 s | identical |
| | `collect_pencil.py 10 certs_pencil_test --expect-sha` | 0.1 s | ALL 10 CERTIFIED |
| | `line_cert.py 7 3`; `--perturb` | 17.9 s; 17.6 s | CERTIFIED; FAIL as planted |
| | `MANIFEST.txt` `sha256sum -c --quiet`; gen_spec concatenation | 0.0 s | OK; = b1edc400… |
| run_1977 | `check_certs_1977.py`; `--negative` | 0.2 s; 0.5 s | ALL CHECKS PASS; 5/5 |
| | untar + `sha256sum -c --quiet certs_1977.sha256` | 0.1 s | 1977 OK |
| | collector on 1977 vs `l1/collect_1977.txt` | 0.3 s | diff exit 1: equal but the committed `time` lines (S8) |
| | `l3_compare.py \| diff - L3_COMPARISON.txt` | 0.0 s | identical |
| | `line_cert.py 92 -179 --p 67108859 --seed 7` | 21.1 s | equal but times |
| | `l3/l3_cert.py … 89` | 170.8 s | equal but times |
| h1 | `p5_genera.py` (+ JSON) | 0.1 s | identical |
| | `simple_check.py A D all` vs `AD_all.log` | 1.2 s | identical but times |
| | `simple_check.py B`; `cmp B_ref_c-2.json` | 40.5 s | identical |
| | P1 for pp_5 seed 2 | 138.6 s | equal but `secs` |
| selmer_e08 | the three `parity_barrier_check_*.py` | 17.4, 7.5, 6.6 s | = results file |
| | `gp -q FILE.gp` | — | not run: no `gp` here |
| moonshot_ms | `item8/law_check.py 3000` (path edited in a copy, as README says) | 7.7 s | = README |
| genus2 | (no command in README) `q2/genus_bound.py` | 213.1 s | identical |
| scripts / CI | `lean_theorems.py --check` (both roots), `--selftest`; `find_result.py --selftest` | ≤ 1 s each | OK |
| | the new `quick` step, extracted from the parsed `ci.yml` (= `ci_new.yml`) | 2.0 s | exit 0 |
| | `check_links.py` | 0.5 s | OK |
| whole tree | `verify_manifest.py`; `check_counts.py` | 0.4 s; 3.9 s | OK; OK |
Committed outputs: every new folder states which outputs are regenerable and which are records (OUTPUTS.md:454; folder READMEs); only the class letters are wrong (S1). No unlisted file (6500 = 6500). The clone was unchanged after all reruns (`git status` empty).

### 4. Rule-0 sample (15 RECONCILE rows, seed 20261204): 12 hold, 3 hold with gaps (RC-28, RC-72, RC-87: S7), 0 fail. Table in the log (≈14:58–15:00).

### 5. Supply chain
Labels: S2 only. Personal names: only the owner's (Drew, Carlson; `/Users/drew/…` in `experiments/genus2/q1/magma/g2_run.sh:4`, `g2_run2.sh:3`, as already in `reviews/review_w3.md:177`). No credential, token or key. No carried-in instruction: the "Authorization … by Drew Dec 3, 2026, 19:50 PST" lines in `reviews/pushthrough_d477b59/strand2…:11`, `strand3…:9-10`, `strand4…:25-26` record that outside session's own limits and grant nothing here.
**tally.py:** confirmed: `next/audit_lr23/tally.py` reads `D_p` at the JSON's top level; `line_cert.py` stores it at `modp.D_p` (27184 in all 1977), so all 1977 "bad" entries are that artefact.

### 6. Ranked
- **Must:** M1 (six/four → three second routes: LEDGER:330, CHANGES:8, MAP:182, moonshot README:28-30, BEYOND:32, :102-104).
- **Should:** S1 OUTPUTS class letters; S2 selmer_e08 label statement; S3 density "tier C"; S4 "open rows" in NOVELTY RC-44/55; S5 RESULTS_INDEX:275 dangling + stale, :296, line-citation pin; S6 BEYOND :20, :34, :35, :65-66; S7 RC-28/72/87 labels, RC-15/17/18 "record only"; S8 collect_1977 "identical"; S9 LEDGER:7 runs.
- **Nit:** N1–N11.

### Not done
No rerun of: the 544 specialisations, the 1977 lines, P1 for all tensors, H1 part B at 66 slopes, `p6_sage.py`, `symbolic_check.py`, any PARI `gp` script (no `gp`), any Magma step, any g2 or ms script other than `genus_bound.py` and `law_check.py`. I did not read the mathematics (REV25-A, REV25-C). RESULTS_INDEX's 261 v0.8.4 rows were checked only for counts and line citations, not row by row. Status words were checked in the top-level files and the I25-written READMEs, not in every received note.
- 15:06 UTC: scratch files under /tmp/rev25b_* (the clean clone, rerun outputs) deleted; scratch repo /home/claude/conductor/rev25b committed (scripts: label_audit.py, rc_labels.py, dangling.py, linerefs.py, rr.sh; label_audit.tsv). Stopped; nothing pushed, posted or sent; int25 not touched.
