# Referee report, run 15 (pre-publication)

Written by an AI model (referee_run15), not read by a person.

Started: Sun Nov 29 00:12 UTC 2026 (`date -u`). Target: /home/claude/conductor/int15 at dadebc1 (branch run15) against
published main 2bbb935 (= docs15 1f941a1). Scratch: /home/claude/conductor/referee15/ (clean `git archive dadebc1` copy in
`arch/`, my scripts `counts.c`, `pa_matrix.py`, `strip.py`). Nothing in int15 was edited.

## Progress
- 00:12 started; reading the diff (263 files changed; manifest 3002 files).
- 00:17 Lens 2 done (counts consistent; see Final, row 17).
- 00:19 Lens 3: MANIFEST OK in the clean archive copy; OUTPUTS rows; packages; one CI line writes into the tree (F3).
- 00:21 Lens 4: six+ fixes checked, two reviewer scripts rerun (both match).
- 00:21-00:30 Lens 1: headline table, prior-art matrix, stale-status search; F1-F9 drafted with exact texts; F3's
  replacement lines tested on the archive copy (17 s; equal outputs; nothing written into the tree).
- 00:54 the conductor's whole `research` job dry run at dadebc1 ended: `EXIT 0 after 2586 s`, `git status` clean; its
  copy's `seven_two_primes/residual_k6_l6.txt` has mtime 16:51 PST (rewritten in place during the run, same bytes): F3
  confirmed. Final written.

## Final

Written by an AI model (referee_run15), not read by a person.

**Verdict: ready after fixes.** No blocker found. The Lean claim, the counts, the manifest and the reviewers'
fixes check out; the fixes below are stale status sentences, incomplete prior-art sentences, one CI line that
writes into the tree, and two missing or stale rows. Preconditions for publishing: the conductor's rebuild of the
docstring version ends with exit 0 and the same audit files (F9); the conductor's whole `research` job dry run is green (it is:
exit 0, 2586 s, tree clean); push with `[full ci]` and confirm CI on the exact SHA.

### Headline table (lens 1)

| # | Headline (where) | Tier | Check (mine) | Verdict |
|---|---|---|---|---|
| 1 | `centre_three_split : ThreeSplitStatement`: under `OpenStatement`'s six conditions, for every `e` with `m 1 1 = e²`, three distinct primes `≡ 1 (mod 4)` divide `e`; no primitivity; `centre_of_magic_square_three` (README Lean row, LEDGER:45, CHANGES:10, NineTwoPrimesFinal.lean) | A | hypotheses read against Statement.lean:33-40: the same six, same order; 122 theorems = 31+14+15+15+43+4; no sorry/native_decide/axiom/opaque/maxHeartbeats; 24 role cases in `normalEndgame_holds` = 4 AA + 4 BB + 8 mixed-π + 8 mixed-σ; docstring edits after L3's build are code-identical (comments stripped, 5163225 vs dadebc1, six files); l3out build exit 0, its audit.txt / internal.txt = committed files | holds (CI not yet run on the docstring version) |
| 2 | Theorem T2 (written proof; with R1 and N9 §1.1 every square, primitive or not) (README:70, LEDGER:108, CHANGES:11, ROUND9 §1) | C (AI only) | `{p ≡ 1 mod 4 : p² ∣ 2^n ± 1, n ≤ 26} = {5}` recomputed; z34 R1, R3, R5, R6, R8 in the text | holds; stale "not in Lean" (F4) |
| 3 | Theorem 124 superseded in scope, kept as bounded statement (LEDGER:107, README:70) | C | wording consistent in LEDGER, README, CHANGES, experiments/README | holds |
| 4 | N3-P, N3-Q; squarefree `pqr`: 101 of 177 supports excluded, 76 in 6 orbits open (LEDGER:109, CHANGES:12) | C | 101 + 76 = 177; 19,392 + 14,592 = 33,984 | holds |
| 5 | Seven squares, two primes: Hg21, Hg41, Hg5, Hgl1, HgFin, HgCyc, HgCyc1, HgT, HgQ4; 845 → 155 → 153 → 131 (LEDGER:110, 168; README:70; CHANGES:13) | C / D | z38's `resid.py 6 6 --C` rerun: byte-identical to `r66C.txt`; 131 = 53 interior + 54 2b + 24 side; `(5,1)`, `(6,1)` one each; 155 = 53+48+54, 153 = 53+46+54; "49" only with its correction to 48 | holds |
| 6 | Theorem HC (fixed cofactor) (LEDGER:111, CHANGES:16, ROUND11 §1.1) | C (two AI reviews) | z37 R1, R2, R3, R6, R7 found applied verbatim | holds |
| 7 | (HC1): no seven-square centre root `M·q^l`, `M ≤ 10⁷` (LEDGER:169) | D | own sieve: 814,183 `M ≤ 10⁷` with all primes `≡ 1 (mod 4)` incl. `M = 1`, so 814,182 with `M ≥ 5` as stated; `verify_flags.py` on the ten files: `# matches` | holds |
| 8 | (HC2): none with `p^k ≤ 10⁹` (LEDGER:170) | D | own segmented sieve: 25,423,491 primes + 1,811 higher powers = 25,425,302 | holds |
| 9 | Nine open ratios, one sheet each (LEDGER:171) | doc item | no tier change claimed | holds |
| 10 | Four forms, conditional height bounds, dead end (LEDGER:172) | D | bounds called conditional everywhere I read | holds |
| 11 | L4-3, three primes, four ranges (LEDGER:173) | D | 2,549 primes `≡ 1 (mod 4)` below 5·10⁴, C(2549,3) = 2,757,064,674; least core left out 5·13·50,021 = 3,251,365 (50,021 the least such prime above 5·10⁴) | holds |
| 12 | L4, seventh two-prime range `q < 10⁶`, `a, b ≤ 6` (NOTES_L4 only) | D | 767,320,725 = C(39175,2); 32 part lines sum to 159 CASE3 | holds; no LEDGER row (F7) |
| 13 | L6: no ELS τ± at `m ≤ 10⁷` (LEDGER:174) | D | 47 = 14 + 30 + 2 + 1 | holds |
| 14 | 2/5 class rule (LEDGER:175) | D, sampled | "sampled, not proved" in LEDGER, NOTES_L6, `l6_classes.py`, CI comment, z36 README; never "proved" | holds |
| 15 | L7, conditional on S2(a), (b) (LEDGER:176) | D | conditional stated in LEDGER, CHANGES, NOTES_L7 | holds; NOTES_L7:34 (F6) |
| 16 | L1, evidence (LEDGER:177) | D | "evidence, not a proof" | holds |
| 17 | Audit: 2236 theorems, 1238 declared (1192 + 46), 1219 printed, 1017 auxiliary (README:210, CHANGES:10) | — | `grep -c` = 1238 = declared_theorems.txt; 1192 + 46; audit_output 1219 names + axioms line + AUDIT line; audit_internal 1017 + summary; 1219 + 1017 = 2236; 1870 → 2236 is +122 printed +244 auxiliary; all 122 new public names in audit_output.txt; "1870/1116" survive only as history | holds |

Old names: Theorem FC, (C1), (C2), Step C0, Theorems P, P4, M, C, E, F, L1 and Lemmas A, B, T, Q of rounds 10-11, round
9's P and Q: gone or parenthesised (once per file; ROUND11_NOTES names FC twice, :13 and :96, both as renaming notes);
records (`CHECK_FC.md`, reviews) keep them, as stated. No "first"/"new" claim (one ambiguous "first", N5).

### Findings (exact replacement texts)

**F1 [fix] `experiments/l4-few-primes/NOTES_L4.md`: run 15 upgraded a status word and calls tier C "proved".**
- :44 `## How it works (each step proved here, elementary)` → `## How it works (each step a written proof here, elementary, read by no person; review z31: holds)` (the run-14 heading, replaced in run 15 without a review asking for it).
- :102-103 `Theorem 124 excludes nine squares with two primes for exponents ≤ 124, so three primes is the frontier for the magic square.` → `Theorem T2 (tier C; kernel-checked with Lemma R1 in NineTwoPrimes*.lean, tier A) excludes nine squares with two primes for all exponents, so three primes is the frontier for the magic square.`
- :106 `one prime by Lemma R1 (proved)` → `one prime by Lemma R1 (kernel-checked, FewSplitPrimes.lean)`; :107 `and e = pq by Theorem S2 (proved).` → `and e = pq by Theorem S2 (tier C: a written proof read only by AI agents; reviews z27, z28).`
- :108 `*(proved: the lemma;` → `*(a written proof, read by no person (review z36: holds): the lemma;`
- :135 `excluded by Theorem S2 (proved).` → `excluded by Theorem S2 (tier C).`

**F2 [fix] Prior art incomplete where a centre-prime result is described.**
- README.md:66 (the new Lean row, z40's text verbatim): replace `it was claimed earlier, with a different proof, in an AI-generated, unrefereed archive (github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026 by its git log; `REFERENCES.md`); this repository adds a kernel-checked proof.` by `it was claimed earlier, with a different proof, in an AI-generated, unrefereed archive (github.com/uwe-schwarz/magic-squares-of-squares, 20 August 2026 by its git log), restated by MagicNumbers (labs.ofertiber.com, 9 September 2026, AI-generated), and MathPages kmath417 claims more than two such primes in outline; Voronsbekher's Zenodo preprint (13 August 2026, unrefereed) has `p^k` and `pq` for seven squares (`REFERENCES.md`, run 15); this repository adds a kernel-checked proof.`
- README.md:70: after `a written proof for all exponents, nine squares, not checked here;` insert ` restated by MagicNumbers, 9 September 2026; MathPages kmath417 claims more than two such primes in outline;`
- LEDGER.md:108 (tier C T2): after `MagicNumbers (labs.ofertiber.com, 9 September 2026) restates it;` insert ` MathPages kmath417 claims more than two such primes `≡ 1 (mod 4)` in outline;`
- CHANGES.md:10: `(20 August 2026 by its git log), and more than two such primes by MathPages kmath417 in outline;` → `(20 August 2026 by its git log), restated by MagicNumbers (9 September 2026), and more than two such primes by MathPages kmath417 in outline; Voronsbekher (13 August 2026) has `p^k` and `pq` for seven squares;`
- CHANGES.md:11: after `20 August 2026: a descent on a genus-one curve)` insert `, restated by MagicNumbers (9 September 2026; MathPages kmath417 claims more than two such primes in outline)`
- LEDGER.md:168, 169, 173, 176 (tier D rows on centre roots, no prior-art sentence): append inside each row's status parenthesis `; prior art on the primes of the centre: REFERENCES.md, run 15 (Voronsbekher: p^k, pq for seven squares; the uwe-schwarz archive and MagicNumbers: two primes and squarefree pqr for nine squares; MathPages kmath417: more than two primes, in outline); nothing here is claimed as new`.

**F3 [fix] `.github/workflows/ci.yml`:921-922: a CI line writes into the tree** (`seven_rules.py` rewrites `residual_k*_l*.txt` in place; guarded only by `git diff`, against the block's own rule "every output ... to a temporary folder"). Replace the two lines by (tested on a clean archive copy: 17 s, equal outputs, nothing written into the tree):
```
          mkdir "$T15/rp"; cp -r $S7 $RP/sunit_r2 "$T15/rp/"                  # seven_rules.py rewrites its residual lists in place: run it on a copy
          for kl in "6 6" "16 1" "10 2"; do python3 -I -B "$T15/rp/seven_two_primes/seven_rules.py" $kl | diff - $S7/seven_rules_${kl// /_}.txt; done   # 17 s
          for f in residual_k6_l6 residual_k16_l1 residual_k10_l2; do cmp "$T15/rp/seven_two_primes/$f.txt" $S7/$f.txt; done
```
and in OUTPUTS.md:403 `it prints the first and rewrites the second in place, which CI checks with `git diff`` → `it prints the first and rewrites the second in place, so CI runs it on a copy of the folder (with ../sunit_r2/) in a temporary folder and compares both`.

**F4 [fix] Stale "not in Lean" for T2 (contradicts the new tier A row).**
- experiments/research-pairing/ROUND9_NOTES_2026-11-28.md:53 `not in Lean, not read by a person.**` → `kernel-checked since run 15 with Lemma R1 and without primitivity (MagicSquareOfSquares/NineTwoPrimes*.lean, build agent L3, review z40; LEDGER.md, tier A); not read by a person.**`
- experiments/research-pairing/nine_two_primes_all/NOTES.md:7 `Not done: Lean.` → `In Lean since run 15 (MagicSquareOfSquares/NineTwoPrimes*.lean, with Lemma R1, without primitivity; review z40; LEDGER.md, tier A).`
- experiments/research-pairing/nine_two_primes_all/NINE_TWO_PRIMES_ALL.md:170 `- Not done: Lean; a reader who is not an AI model.` → `- Kernel-checked since run 15 (MagicSquareOfSquares/NineTwoPrimes*.lean, build agent L3, review z40), by a partly different route (pattern BB without a factor table, Lemma H with cruder constants, a descent in place of primitivity). Not done: a reader who is not an AI model.`
- experiments/README.md:38: after `(tier C, scoped to nine squares; a necessary condition only;` insert ` kernel-checked since run 15 with Lemma R1, MagicSquareOfSquares/NineTwoPrimes*.lean, tier A;`

**F5 [fix] Stale "no review by a second agent" (z38 reviewed these folders).**
- experiments/research-pairing/seven_two_primes/NOTES.md:81 `- No review by a second agent; no Lean. Lemma X is itself tier D (round 9).` → `- Reviewed in run 15 by a separate hostile AI agent (z38: every written proof holds); read by no person; no Lean. Lemma X is part of round 9's Theorem T2 (tier C since review z34; tier D when this folder was written).`
- seven_two_primes/SEVEN_TWO_PRIMES.md:59 `; no review by a second agent.` → `; reviewed in run 15 by a separate hostile AI agent (z38: the proofs hold), read by no person.`
- hourglass_long_shots/NOTES.md:73 and LONG_SHOTS.md:185 `- No review by a second agent; no Lean;` → `- Reviewed in run 15 by a separate hostile AI agent (z38: the written proofs hold); no Lean;`

**F6 [fix] experiments/l7-two-prime-supports/NOTES_L7.md:34** `(e = pq is proved impossible, S2(d)).` → `(e = pq is excluded by Theorem S2(d); tier C, a written proof read only by AI agents).`

**F7 [fix] LEDGER.md:165 (L4 row) omits run 15's seventh two-prime range**, which NOTES_L4, `l4_runs.txt` and the L7 row (`L4's unconditional ranges (q < 10⁶, k, l ≤ 6)`) rely on. Replace `(six ranges, up to `q < 10⁶` with `a, b ≤ 4` and `q < 10⁵` with `a, b ≤ 30`)` by `(seven ranges, up to `q < 10⁶` with `a, b ≤ 6` and `q < 10⁵` with `a, b ≤ 30`; the seventh, `q < 10⁶` with `a, b ≤ 6`, run 15 (round 15): 767,320,725 prime pairs, 27,623,546,100 centres, 159 CASE3 flags decided exactly, its part files checked by z36 part B)`. In CHANGES.md:17 after `no relation with three primes in four ranges (...)` add `; the two-prime search extended to `q < 10⁶` with `a, b ≤ 6` (no relation; z36)`.

**F8 [fix] REPRODUCE.md:57 (job table, `research`)** stops at run 13 and says "about 37 minutes". Append to the contents cell `; since run 14 (not released): research round 8, the long-running session's round 14, agent N9's theorem, reviews z27–z33; since run 15 (not released): research rounds 9–11, the long-running session's rounds 15 and 16, reviews z34, z36–z39` and replace the time cell by `about 43 minutes on a clean dry run here (2586 s at dadebc1, the whole job; about 10 before run 13, noted as about 30 on GitHub's runner); limit 180`.

**F9 [fix, after the rebuild] Rebuild wording.** When the conductor's rebuild of dadebc1 ends with exit 0 and the same audit files: CHANGES.md:10 `the conductor rebuilds after the docstring edits.` → `rebuilt by the conductor after the docstring edits (build exit 0; the audit files unchanged).`; CHANGES.md:22 `a CI run of the Lean files after the docstring edits (the conductor rebuilds them);` → `a CI run of the Lean files;`. If it has not ended, LEDGER.md:45 `rebuilt by the conductor` → `a rebuild by the conductor pending`. (My check: the docstring edits after L3's build are comment-only, so the risk is a syntax slip only.)

**Nits.**
- N1 LEDGER.md:45 heading `has three distinct prime factors` → `has at least three distinct prime factors` (as the Lean `∃ p q r`).
- N2 ci.yml:956: `verify_flags.py` prints `# matches` with `sweep_9000000_10000000.txt` removed (tested; MANIFEST would catch a deletion). Append `; grep -q '^ranges: 0 to 10000000 contiguous ( 10 files )$' /tmp/hm.out; grep -q '^M 814182$' /tmp/hm.out`.
- N3 hourglass_fixed_cofactor_check/NOTES.md:5 `Tier D.` → `Tier D when written (a record of the check of revision 1; after review z37, run 15, Theorem HC is tier C; Theorem FC here is Theorem HC of FIXED_COFACTOR.md revision 3).`; :47 `Not proved by anyone else; tier D.` → `Re-derived since by review z37 (run 15: holds; tier C).`
- N4 ROUND11_NOTES_2026-11-28.md:5 `Tier D throughout:` → `Tier D throughout when written (the tiers after review: next paragraph);`
- N5 nine_ratios_sheets/CERTIFICATE_LIST.md:36 `It would be the first kernel-checked rank of a curve of an open ratio;` → `No curve of an open ratio has a kernel-checked rank in this repository yet;`
- N6 OUTPUTS.md:421 CI column `research (partly)` → `none (CI reruns compare_hgm.py 2000 and brute_and_control.py and checks # matches; these files are not compared)`.
- N7 OUTPUTS.md:370 (`l4_runs.txt`, changed in run 15): `review z31 audited every part file` → `review z31 audited every part file of run 14, review z36 the 32 parts of round 15's q < 10⁶, a, b ≤ 6`.
- N8 NineTwoPrimesFinal.lean module docstring: at the next Lean edit only, after `in outline;` add ` MagicNumbers (labs.ofertiber.com, 9 September 2026, AI-generated) restates the two-prime exclusion;`.
- N9 nine_two_primes/NOTES.md:40 `Not in Lean.` → `Not in Lean as stated; implied by NineTwoPrimes.centre_three_split (run 15, tier A).`
- N10 ci.yml:714-717 (comment): "about 52 minutes in all here" → "2586 s (43 minutes) for the whole job on the conductor's clean dry run at dadebc1 (exit 0, tree clean)"; at the comment's ratio (×3) about 130 of the 180 minutes on GitHub.

### Lens 2: formal (counts)
- `cat MagicSquareOfSquares/*.lean | grep -c '^theorem \|^private theorem '` = 1238 = `scripts/declared_theorems.txt`
  (CI ci.yml:36); 1192 `theorem` + 46 `private theorem`; the six files: 31 + 14 + 15 + 15 + 43 + 4 = 122 (all public).
- `audit_line.txt`: `AUDIT OK: 2236 theorems (including auxiliary ones), standard axioms only` = last line of
  `audit_output.txt` (1221 lines: 1219 names, one `axioms used: [Classical.choice, Quot.sound, propext]`, the AUDIT
  line); `audit_internal.txt`: 1017 lines + `AUDIT INTERNAL: 1219 theorems printed by Audit.lean, 1017 auxiliary, 2236
  in all`; 1219 + 1017 = 2236; from run 14: +122 printed (1097 → 1219), +244 auxiliary (773 → 1017). The 122 public
  names of the six files are exactly the 122 `NineTwoPrimes.` names of `audit_output.txt`. README:210's breakdown
  1192 + 1 + 5 + 3 + 13 + 5 = 1219 holds. The conductor's L3 build (`l3out/`): build exit 0; its `audit.txt`,
  `internal.txt` equal the committed files apart from the `exit 0` lines.
- No `sorry`, `admit`, `native_decide`, `axiom`, `implemented_by`, `extern`, `unsafe`, `opaque`, `maxHeartbeats` in the
  six files; `MagicSquareOfSquares.lean` imports all six; `Audit.lean` imports the root.

### Lens 3: reproducibility
- MANIFEST: `python3 -I -B scripts/verify_manifest.py` in the clean archive copy: `MANIFEST OK: 3002 files listed`;
  3002 files present.
- OUTPUTS.md: every one of the 96 new non-code files is named (ranges by `…`, `check_*.txt`); CI column "research" or
  "none" on each run-15 row; row 421 says "research (partly)" for files CI never compares (N6).
- CI: the run-15 lines compare outputs with `diff`/`cmp`/`# matches`, have negative controls (`neg`), count checks
  (`plant`), failing exits (z34's scripts `sys.exit(1)`); outputs and binaries in `$T15` except `seven_rules.py` (F3);
  `verify_flags.py` does not check the end of the range (N2). No new package (numpy was already imported by
  research-job scripts before run 15, e.g. `good_prime_mechanism/crt_check.py`; mpmath ships with sympy).
- Dry run: the conductor's whole research job at dadebc1: exit 0, 2586 s, tree clean (F8, N10 use the time).

### Lens 4: calibration
- z37: R1 (names), R2 (`H′ = ε₁W₁ω^{2h} + ε₂W₂ω^{2h} + ε₃W₃ …`, FIXED_COFACTOR.md:118), R3 (Remark, :136-141), R6
  (status line :14 and :5), R7 (NOTES.md:22): applied verbatim.
- z38: 1 (SEVEN_TWO_PRIMES.md:3-4), 4 (`< 2`, :181), 5 (`12k − 3`, :51, :342), 6 (`q ≤ 326`, :234), 8 (ROUND10:39-40,
  :89), 10 (LONG_SHOTS.md:48), 11 (PRIOR_ART_7.md:46): applied verbatim.
- z34: R1, R3 (corollary with or without a common factor), R5 (Lemma H hypothesis, :70), R6 (:75), R8 (`p ≡ 1 mod 8`,
  :121): applied. z40: module docstring, "four each" → 4/4/8/8, nits at NineTwoPrimes.lean:20, Patterns.lean:21,
  Endgame/LemmaH "but in NineTwoPrimesPatterns.lean": applied; its README row was taken verbatim, and that row is
  where MagicNumbers and kmath417 are missing (F2), although z40's own LEDGER row has them.
- Reruns (archive copy, `nice`, `python3 -I -B`): z38 `resid.py 6 6 --C` → byte-identical to `r66C.txt` (15 s);
  z37 `compare_hgm.py 2000` → `# matches` (1 s); z37 `lines.c 30000` + `brute_and_control.py` (six weights) →
  `# matches` (6 s).
- My own recomputations: 814,183 (814,182 with `M ≥ 5`), 25,425,302 (= 2,881,182 + 22,544,120 of the two sweep files),
  2,549 primes / C(2549,3), 50,021, `{5}`, 24 cases, 159 CASE3, C(39175,2).

### Not checked
- The mathematics line by line (the reviews did that); the Lean rebuild of the docstring version (the conductor's,
  outside this container); CI on GitHub; the full sweeps (HC1), (HC2) and the long L-runs; the sources of the prior art.

### Memory items
- None new.
