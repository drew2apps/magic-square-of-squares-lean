# Referee report, run 14

Written by an AI model (referee_run14), not read by a person.

Started: Sat Nov 28 16:21:59 UTC 2026

Scope: branch run14 in /home/claude/conductor/int14, git log 261806c..e4f04be. Scratch: /home/claude/conductor/referee14/.

## Lens 2 (formal), done first (16:25 UTC)

- Read `MagicSquareOfSquares/FewSplitPrimes.lean` (690 lines): the five headline statements (`no_three_lines_of_le_one_split`,
  `brunori_of_le_one_split`, `centre_of_isMSS`, `centre_of_magic_square`, `centre_not_prime_pow`) are as README.md:65,
  README.md:161, LEDGER.md:44 and CHANGES.md:5 state them: hypotheses `a, b, a+b ≠ 0` (integers), six square equations,
  conclusion two distinct primes ≡ 1 (mod 4) dividing `c`; no primitivity/sign/distinctness of |a|,|b|; the
  `centre_of_magic_square` hypotheses are OpenStatement's six conjuncts (Statement.lean:33) with `m 1 1 = e²`;
  `centre_of_isMSS` needs only `Nodup` of the nine squares. Every docstring and the README/LEDGER rows say "necessary
  condition, decides nothing open". No `sorry`, `native_decide`, `axiom`, `set_option` in the file. Holds.
- Counts: my grep `cat MagicSquareOfSquares/*.lean | grep -c '^theorem \|^private theorem '` = 1116 =
  scripts/declared_theorems.txt (CI ci.yml:36 runs exactly this); private 46, so public 1070 (CHANGES.md:14). FewSplitPrimes
  has 25 theorems, all public; 1091 → 1116 (+25). audit_output.txt: 25 new names, AUDIT OK line 1870 = audit_line.txt;
  audit_internal.txt: 9 new auxiliary lines, last line "1097 printed, 773 auxiliary, 1870 in all" (1097+773 = 1870;
  1072+25 = 1097; 764+9 = 773). ci.yml:58-68 diffs all three files. README has no audit numbers (only "standard axioms",
  README:11). The files agree with each other and with CHANGES.md:14. I did not rebuild Lean (no log committed; build by L2
  in a container, as CHANGES says). Holds.
- Lean `#print axioms` lines (686-690) cover the five headline theorems.

## Lens 3 (reproducibility), 16:30 UTC

- OUTPUTS.md run-14 table: 20 rows (13 A, 4 B, 2 C, 1 D); the totals line "264 rows: 125 A, 80 B, 34 C, 25 D" = 244 + 20
  and 112+13, 76+4, 32+2, 24+1: holds. Every new committed output (`git diff --name-only 261806c..e4f04be` filtered to
  .txt/.jsonl/.svg, 52 files) is in a row; every class-A row has a CI line in the run-14 block (ci.yml:848-877), and the
  class-B/C/D rows say "none" truthfully (theorem_e t2a, the three long xexc scripts, my_t2.py a, l2_runs, l4_runs,
  uncovered25_list). z28_rules.py has no output: it is imported by z28_patterns.py (in CI).
- Can a line fail? `d`/`dp` diff the whole stdout with the committed file; `l4_brute.py`, `exc_compare.py`,
  `l3_table.py` compare their whole output with the committed files themselves (read the code: `'matches' if
  open(f).read() == s`), and the CI `test` requires the last line(s) exactly, so a crash or a missing file fails; the
  committed files themselves end in "all checks agree" / "all runs agree", so a regression in the checks shows as a diff.
  `z31_plant` lines: `plant ... | diff - file` inside a for loop under `set -e -o pipefail`: fails on a difference.
  `exc_coverage_1e6.txt` is now compared (z31's fix). No new line compares against nothing.
- Writes into the tree: none of the new scripts writes without `--write` (l3_table.py:95, l4_brute.py:131,
  exc_compare.py:79) or an explicit 5th argument (z31_indep.py:68, not given in CI); `l4_brute`/`exc_compare` compile
  in `tempfile.TemporaryDirectory()`; `z31_plant.c` is compiled into `mktemp -d`, removed after; every new python line has
  `-B`; every `sys.path.insert` points into the tree (no /tmp folder); no `__pycache__` is tracked. Holds.
- Packages: new scripts import sympy, numpy, cypari2 only (and gcc). numpy is already used by the research job
  (`experiments/conductor-t13/covers.py`, `search.py`), cypari2 2.2.9 comes from scripts/g1_full/requirements.txt,
  sympy 1.14.0 is pinned. Note: the integrator's dry run (`i14/dryrun.sh`) replaces the `pip install` lines by `true`, so
  it ran with this container's packages, not the job's install; it does not test the install itself. Not a finding.
- N1 [nit] `experiments/referee_z29/my_t2a.txt:3-6`: the file ends with a blank line and the shell's `time` lines
  (`real 3m44.164s` …), which `my_t2.py a` does not print, so the OUTPUTS.md command (class B) does not reproduce it byte
  for byte. Fix: delete lines 3-6 of `my_t2a.txt` (keep `a {...} []` and `# matches`), or add to its OUTPUTS.md row
  after "in the folder": "(the last four lines are the shell's `time` output)".
- Dry run of the new lines (i14/dry2.log): TOTAL 394.8 s, tree clean; per-line times agree with the ci.yml comments.
  The conductor's whole-job dry run (`i14/dryrun.log`) started 16:21 UTC; checked again at the end.

## Lens 1 (claims editor), 16:35 UTC

Observation (not a finding on the run): the int14 working tree has two uncommitted modifications made at 16:27-16:28 UTC
by someone else (`experiments/referee_x6/g3_sample.py`, `samples/compare.py`: `glob.glob` → `sorted(glob.glob(...))`).
They are not in e4f04be; I did not touch them. My own runs in int14 (two reviewer scripts, `-I -B`) left nothing.

### Headline statements added by run 14, with tier and check

| # | Where | Statement (short) | Tier | Check (mine) | Verdict |
|---|---|---|---|---|---|
| 1 | README:65, README:161, LEDGER:44, CHANGES:5 | Lemma R1 in Lean: `a,b,a+b ≠ 0`, six squares ⇒ two distinct primes ≡ 1 (4) divide `c`; Brunori for `c` with ≤ 1 such prime; centre of `IsMSS`/`OpenStatement` square has two, so not 1, not a prime power; necessary condition only | A | FewSplitPrimes.lean:556-682 read against the prose; audit files; review_z32 §7 | holds |
| 2 | LEDGER:98 (R1 row), REFERENCES:156, LEDGER:43 | R1 "kernel-checked since run 14" | A | as 1 | holds |
| 3 | LEDGER:103, CHANGES:6, ROUND8:28-34, SUNIT_R1.md:16-19 | Theorem S1 of round 8: circle points never in `±i⟨ξ/ξ̄⟩`; rank ≥ 2; prime-power centre excluded | C (written proof, AI-read) | read the proof (SUNIT_R1.md:21-37; the antisymmetry step and Gauss's lemma check out); s1_check.txt: 43 prime powers = 12+8+7+6+5+5 for p ∈ {5,13,17,29,37,41}, p^k < 10⁹ | holds |
| 4 | LEDGER:104, CHANGES:7, ROUND8:35-37, ROUND8:57-60 | Theorem S2: no configuration with centre root `pq` (hence none with any product of two distinct primes, with R1) | C | review_z27/z28; s2_*.txt numbers below; non-primitive case reduces to R1 (checked by hand) | holds; status words F1 |
| 5 | LEDGER:104, CHANGES:7, sunit_r2/NOTES:37, SUNIT_R2:212-220 | 102,228 supports (k,l ≤ 6), 96,306 U, 2,268 C, 1,654 open, 845 / 435 up to symmetries | C/D | s2_patterns.txt:38; z28_patterns.txt (per-shape counts sum 846+808 = 1654; 0 differences); 845/435 taken from z27/z28 | holds |
| 6 | LEDGER:105, CHANGES:7, ROUND8:42-47 | `e = p²q`: one support up to σ↔σ̄; both sign types reduced to `σ⁴ = ±S`, `±T/δ`; open | C, open | ran `referee_z27/p2q_reduction.py` (output identical); s2_patterns.txt shows the two (2,1) supports, mirror images | holds |
| 7 | LEDGER:106, CHANGES:8, ROUND8:64-72 | Proposition N (a)-(c); `P ≥ 67,583`; 720/720 and 3,520 checks | C (+E: Hasse–Weil) | ran `referee_z29/hw_threshold.py` (identical: 67,583 / 66,562 / 2,370,560 / 1154); propN_check.txt 1440+2080 = 3520; crt_check.txt 720 | holds |
| 8 | LEDGER:107, ROUND8:93-98 | Theorem E over ℤ; 362/362 at 6,857 ratios, 50/50 at 548 | C | theorem_e_t1/t2a/t2b.txt | holds |
| 9 | LEDGER:157, ROUND8:76-87 | good-prime model: 10^−10.3, 2.2·10⁻⁹, 3.6·10⁻⁷, `3·10⁵`–`4·10⁶` | D (heuristic) | good_model.txt:34,36,39-40 (−10.30, −8.66, 2.19e−9, 3.56e−7, 3.8e6, 3.0e5) | holds |
| 10 | LEDGER:108, ROUND8:109-114 | genus formula; conditional Bombieri–Lang statement; cuboid analogue Question 7.5 / 19 | C | review_z30 §1, §5; REFERENCES:167 | holds; status word N |
| 11 | LEDGER:158, ROUND8:115-121, EMIX_RANK §1, §6 | ranks 1, 3, 1, 1 (Gusić–Tadić + PARI upper bounds); 94 rank 3; 248–288 | D | review_z30 §4; EMIX_RANK:194-197 | holds; F4 (stale "none: 83") |
| 12 | LEDGER:160, CHANGES:10, NOTES_L2:8-22 | L2′: none to ratio height 10⁷; 2,255,542,052,716 pairs; complete for e ≤ 35,357,344 | D | my own count (`referee14/l2count.py`, `l2cover.py`, exact): ratios 1,786,012, t 1,262,893, product 2,255,542,052,716; at 10⁶ 178,601 / 126,288 / 22,555,163,088; at 6000 813,775 = 811,674 + 270 + 1,831 (exc_compare.txt); least centre root outside: 3,536,585 (10⁶), 35,357,345 (10⁷) | holds |
| 13 | LEDGER:161, CHANGES:10, NOTES_L3:13-20 | L3: P ≤ 229 at 3,876 ratios, 20 values, 29 commonest (1,592), 132 sampled above 30000 | D | l3_table.txt summed by hand (29: 1,592; sampled rows ≥ 2¹⁵: 129, + 3 in row 14) | holds |
| 14 | LEDGER:159, CHANGES:10, NOTES_L4:14-37 | L4: none in the ranges; counts of pairs/centres; complete for cores < 5,000,165 | D | my own count: primes ≡ 1 (4) below 10⁴, 3·10⁴, 10⁵, 3·10⁵, 10⁶, 1.3·10⁶ = 609, 1611, 4783, 12980, 39175, 49961, so C(n,2) = 185,136 / 1,296,855 / 11,436,153 / 84,233,710 / 767,320,725 and the centre counts (×900, ×100, ×16) and 2,350,500 = 39175·60, 143,380,500 = 39175·3660, 3,197,504 = 49961·64; least two-prime core outside the union of the six ranges = 5·1,000,033 = 5,000,165 (script, exact) | holds |
| 15 | LEDGER:185 (tier E) | Fermat, Fermat–Euler, Gusić–Tadić 2.2, Amoroso–Viada 6.2, Faltings, Hasse–Weil | E | REFERENCES run-14 section consistent | holds |
| 16 | CHANGES:12, ci.yml:711-713 | 395 s for the new lines, about 44 min in all, limit 180 | — | i14/dry2.log: TOTAL 394.8 s, tree clean | holds |
| 17 | CHANGES:14 | audit 1,870 / 1,116 (1,070 + 46) / 1,097 / 773 | A | Lens 2 | holds |

Stale-string sweep (outside reviews/ and archive/): "25 + 8", "would cover all", "at most 248", "10³⁹⁰", "620 s", "not
reduced", "Question 19" (only as "19 in the author's PDF as read in run 13", REFERENCES:167, XEXC_CURVES:174, ROUND8:112,
and in run 13's PRIOR_ART.md:160, which run 14 did not touch), "P ≤ 1153" (only as withdrawn, NOTES_L3:22): none left as
a live claim. Two "Theorem S1"s: every run-14 mention says "of round 8" or points to `sunit_r1/`; the one old unqualified
use is LEDGER:88 (N5). No dangling path in the new text (script over every backticked path with a slash).

### Findings

- **F1 [fix] Status words: "Proved"/"impossible" for tier-C written proofs read only by AI agents, without saying so.**
  - `experiments/README.md:34`: "Theorem S2, `e = pq` impossible, and the two-prime classification" →
    "Theorem S2 (no seven-square configuration with centre root `pq`; a written proof) and the two-prime classification"
  - `experiments/research-pairing/sunit_r2/NOTES.md:23`: "## Proved (written out in SUNIT_R2.md; dependencies in brackets)" →
    "## Written proofs (tier C, read by no person; reviews z27, z28; in SUNIT_R2.md; dependencies in brackets)"
  - `sunit_r2/NOTES.md:29`: "- `e = pq` is impossible for seven-square configurations [" →
    "- No seven-square configuration has centre root `e = pq` (written proof) ["
  - `experiments/research-pairing/ROUND8_NOTES_2026-11-27.md:38`: "Proved for `e = p^k q^l`: every solution" →
    "Shown for `e = p^k q^l` by written proofs (tier C, read by no person; reviews z27, z28): every solution"
  - `ROUND8_NOTES_2026-11-27.md:57-59`: "So the unconditional statement today is:" → "So what is shown today without
    conditions is:"; and "the second a written proof, reviewed by z27 and z28 in run 14;" → "the second a written proof
    read by no person (tier C), reviewed by AI agents z27 and z28 in run 14;"
  - `ROUND8_NOTES_2026-11-27.md:109`: "- **The conditional statement** is proved from Faltings and non-density alone:" →
    "- **The conditional statement** (a written proof, tier C, read by no person) follows from Faltings and non-density alone:"
  - `ROUND8_NOTES_2026-11-27.md:125`: "two real unconditional statements (prime power; `pq`)" → "two unconditional
    statements (prime power, kernel-checked; `pq`, a written proof read by no person)"
  - `experiments/research-pairing/good_prime_mechanism/NOTES.md:44`: "## Proved (written out step by step in the two notes)" →
    "## Written proofs (tier C, read by no person; written out step by step in the two notes)"
  - `experiments/research-pairing/xexc_curves/NOTES.md:34`: "## Proved (arguments written in the two reports)" →
    "## Written arguments (tiers C and D, read by no person; in the two reports)"
  - `experiments/l4-few-primes/NOTES_L4.md:43`: "## How it works (each step proved here, elementary)" →
    "## How it works (each step a written proof here, elementary, read by no person; review z31: holds)"
  (LEDGER, README and CHANGES are correct: each carries the tier.)
- **F2 [fix] `xexc_curves/NOTES.md` contradicts itself after the review.** Line 5 says "Reviewed by z30"; lines 86-89
  still say "the exact rank statements rest on a criterion not re-read; nothing was certified by a second computer
  algebra system; no review." Replace from "the exact" to "no review." by: "the exact rank statements rest on Gusić–Tadić's
  Theorem 2.2 (read by review z30 through a summarising reader, hypotheses checked) and on PARI's upper bounds; nothing
  was certified by a second computer algebra system. Reviewed by z30 (run 14)." Also lines 68-69, "Stoll–Testa: abstract
  only; Question 19 is taken from `xexc_prior_art/PRIOR_ART.md`." → "Stoll–Testa: abstract only here; the question is
  numbered 7.5 in the arXiv PDF as read by review z30, 19 as read in `xexc_prior_art/PRIOR_ART.md`."
- **F3 [fix] ROUND8:120-121 states 248 as a count where review z30 gives a range.** "one of `E_mix ≤ 3`, `E_c1 ≤ 1`,
  `E_c2 ≤ 1` holds at 248." → "one of `E_mix ≤ 3`, `E_c1 ≤ 1`, `E_c2 ≤ 1` holds at 248 by PARI's upper bounds and at
  most at 288 (by its lower bounds; review z30)." (LEDGER:158 and CHANGES:9 already say "248 to 288" / "at least 248, at most 288".)
- **F4 [fix] `xexc_curves/EMIX_RANK.md:164`: "At least one of the three conditions: 248 of 331; none: 83."** "none: 83"
  is false as read (z30: of the 83, 40 are undetermined). → "At least one of the three conditions, by PARI's upper bounds:
  248 of 331; of the other 83, 40 undetermined and 43 surely not (by PARI's lower bounds; review z30)."
- **N2 [nit] `EMIX_RANK.md:158`**: "**94 of 331** proved by PARI's bounds" → "**94 of 331** by PARI's upper bounds (not
  certified by a second system)".
- **N3 [nit] `CHANGES.md:10`**: "the quoted cap 1153, withdrawn in run 7, is removed from the note" → "the quoted cap 1153,
  withdrawn in run 7, is now marked withdrawn in the note" (NOTES_L3:22 still names it, as withdrawn).
- **N4 [nit] `good_prime_mechanism/NOTES.md:41-42`**: "T2a was not rerun;" → "T2a was not rerun by the session (review z29
  reran it: identical, OUTPUTS.md);" (OUTPUTS.md already says so).
- **N5 [nit] `LEDGER.md:88`** (an old row, but run 14 adds a second Theorem S1): "the class 2 of Theorem S1 is not the
  image" → "the class 2 of Theorem S1 of `SELMER_SQUARE.md` is not the image".
- **N6 [nit] `ROUND8_NOTES_2026-11-27.md:115`**: "(bounds proved from computations;" → "(bounds from computations, tier D;"
  (this is z30's own replacement text; the tier word is mine).
- **N7 [nit] `NOTES_L2.md:26-29`** says twice that the run does not extend Chaffin's search; delete ", so it does not
  extend them as a complete search" (line 27) and keep the last sentence.

- **F1, continued (two more):** `CHANGES.md:10`: "z31 proved the pruning complete, planted relations" → "z31 gave a written
  argument that the pruning is complete (read by no person), planted relations"; `LEDGER.md:159`: "reviewed by z31:
  holds, the pruning proved and planted-tested" → "reviewed by z31: holds, the pruning argued complete in writing and
  planted-tested".
- **N8 [nit] `NOTES_L3.md:22`**: "how large P gets there; No small cap on P is known." → "how large P gets there. No small
  cap on P is known." (the splice of z31's replacement text).

## Lens 4 (calibration), 16:45 UTC

Applied fixes against the reviews' exact replacement texts (spot checks, all landed):
1. z27 §7, `SUNIT_R1.md` lines 23-24 (the antisymmetry `P(1/Z) = −P(Z)` and `|Q(0)| ≤ 3`): `SUNIT_R1.md:28-30`, verbatim.
2. z27 §7, `SUNIT_R2.md` Step U ("At `σ`, with `B = max|β_x| > 0` …") and "and `u ≤ 2`" → "and `u = 1`":
   `SUNIT_R2.md:87-89`, `:122`, verbatim; the conjugation sentence (`:103`), the Fermat–Euler sentence (`:128`) and the
   Lemma 3 cross-reference (`:92`) also landed; the counts paragraph (`:212-220`) merges z27's and z28's texts, correctly.
3. z30, `EMIX_RANK.md` 190-193 ("covers at most 248" → "at least 248 … at most 288; E_mix adds 31 to the 217"):
   `EMIX_RANK.md:194-197`, verbatim, with "certainly" → "by PARI's upper bounds"; the status column (`:19`, `:21`)
   verbatim.
4. z30, ROUND8 Stoll–Testa ("the remark after Stoll–Testa's question in §7 … (numbered 7.5 or 19 depending on the
   version read)"): `ROUND8:112-113`, verbatim.
5. z31, `NOTES_L3.md` 19-23 (the withdrawn 1153 cap): `NOTES_L3.md:21-27`, verbatim except that z31's "Proposition N
   (unreviewed)" became "(…, reviewed by z29)", which is right after z29; z31's `NOTES_L4` nits (620 → 616 s,
   10³⁹⁰ → 10³⁹¹, 30 → 40 s) at `NOTES_L4.md:99`, `:35`, `:106`.
6. z29 R11 heading and R12 ("might cover all 25 … not assured"): `GOOD_PRIME.md:214`, `:234`; R2 at `ROUND8:73-75`.
7. z32 docstrings: commit 38a1561 changes only comment lines of `FewSplitPrimes.lean` (diff read: 11+/10−, all inside
   `/-- … -/` or `/-! … -/`). Note: the container build and audit were of c5a93de, before these docstring edits; no build of
   the final file is recorded (CHANGES:14 says c5a93de, so the text is accurate). CI's build job will build it.
Misses: the reviewers' replacement lists did not cover the stale tail of `xexc_curves/NOTES.md` (F2), `EMIX_RANK:164`
(F4) or the bundles' "Proved"/"impossible" headings (F1); the integrator applied what was listed.

Reviewer scripts run by me (read first; both only print; `nice -n 10 python3 -I -B` in place; tree unchanged by them):
- `experiments/referee_z29/hw_threshold.py` (sympy, integers only): output identical to `hw_threshold.txt` (3.7 s).
- `experiments/referee_z27/p2q_reduction.py` (sympy identities, exact gcds over 2,250 Gaussian primes): identical to
  `p2q_reduction.txt` (a few seconds). It also confirms the sign slip z27 reported in S2(d)'s printed cos–sin direction
  (E = −1: False), which SUNIT_R2 now corrects.
Verdicts in the reviews look calibrated: where a review found a failing sentence it said "fails" and the text was changed;
"holds with gaps" for z30's ranks is carried into LEDGER:158.

## Own recomputations (exact; scripts in /home/claude/conductor/referee14/, written from the prose before reading the bundles' code where noted)

- `seven_brute.py N` (from the definition: `X(e) = {x > 0 : e² ∓ x squares}`, any `x₁ ≤ x₂` with `x₁ + x₂ ∈ X(e)`):
  e ≤ 20000, 27,175 deviations, 0 relations (90 s). Agrees with `l4_brute.txt` line 2 and with Lemma R1 / Theorem S2 /
  `seven_search.txt` in this range. With sympy: 13,211 centre roots e ≤ 20000 have a prime ≡ 1 (4), 13,027 have one or
  two such primes: both equal `l4_brute.txt`.
- `l2count.py`, `l2cover.py` (L2′ box, Euclid's parametrisation): see table row 12; every number matches.
- L4 ranges: see table row 14; every number matches.

## Additions (16:45 UTC)

- F1 scope: `SUNIT_R2.md:5`, `GOOD_PRIME.md:3`, `XEXC_CURVES.md:5`, `EMIX_RANK.md:5` and `THEOREM_E_LEAN_READY.md:3`
  define their status words in their headers ("Proved" = a written proof, not kernel-checked), so they need no change;
  the NOTES files and ROUND8 listed in F1 do not define them.
- **F2, continued [fix]**: `sunit_r2/NOTES.md:55`: "No second reading of the proofs; nothing in Lean." → "The proofs were
  read by two further AI agents (reviews z27, z28) and by no person; nothing in Lean." (line 3 of the same file already
  says they were reviewed).
- **Commit after the range**: run14 now has f7624e9 (16:30 UTC, the conductor, `[full ci]`): `referee_x6/g3_sample.py` and
  `samples/compare.py` read their stage files in `sorted(glob(...))` order (the descents job failed at 1558b2f on the
  runner's directory order). I checked that the new `g3_sample.txt` has exactly the same multiset of lines as at e4f04be
  (sorted diff empty) and that only the three files changed. **N9 [nit]**: CHANGES.md records run 13's analogous CI fix
  but not this one; add under *Fourteenth run*, after *CI*: "- *CI fix* (`descents`): at 1558b2f the job failed on
  GitHub's runner at `experiments/referee_x6/g3_sample.py`, whose input files were read in directory order; it and
  `samples/compare.py` now read them in sorted order, and `g3_sample.txt` is rewritten in that order (the same lines)."
  The integrator's and the conductor's dry runs are of e4f04be, before this commit (the research job does not run
  referee_x6).

- **N10 [nit] `CHANGES.md:7`**: "(845 up to `σ ↔ σ̄`, 435 up to `σ ↔ σ̄` and `p ↔ q`; reproduced by both reviews, support by
  support by z28)" → "(845 up to `σ ↔ σ̄`, 435 up to `σ ↔ σ̄` and `p ↔ q`; the 1,654 reproduced by both reviews, support by
  support by z28; the 845 by z27 and the 435 by z28)" (review_z27.md:87, review_z28.md:179).

- Forged-output tests of my own (scratch copy `referee14/forge/` from `git archive e4f04be`, with CI's `d` helper and
  CI's `test` line): `exc_coverage_1e6.txt` with 3536584 → 3536585 refused (clean copy passes); `l3_plot.svg` with one
  colour word changed refused (`# l3_plot.svg DIFFERS`; clean copy passes). (A first attempt lacked
  `roadmap-i/i2/i2_needgood_list.txt` in my copy and failed for that reason; redone.)

## Final (provisional, 17:10 UTC; updated below when the conductor's whole-job dry run ends)

Written by an AI model (referee_run14), not read by a person.

**Verdict: ready after fixes.** No blocker. Nothing found is wrong in the mathematics, the Lean statements, the counts or
CI; the fixes are wording.

- Formal: FewSplitPrimes.lean's five theorems are what README:65/161, LEDGER:44 and CHANGES:5 say (necessary conditions;
  nothing open decided). Counts agree: my grep 1116 = declared_theorems.txt (CI ci.yml:36), AUDIT OK 1870 in
  audit_line/audit_output, internal 1097 + 773 = 1870, 1070 public + 46 private. Holds.
- Claims: 17 headline statements tabulated with tier and check; every number I checked against the committed outputs or
  recomputed (L2′ box counts and coverage, L4 pair/centre counts and the 5,000,165 bound, seven-square brute force to
  e ≤ 20000, 13,211/13,027) matches. Fixes: F1 (status words "Proved"/"impossible"/"proved the pruning" for tier-C written
  proofs in experiments/README:34, sunit_r2/NOTES:23,29, ROUND8:38,57-59,109,125, good_prime NOTES:44, xexc NOTES:34,
  NOTES_L4:43, CHANGES:10, LEDGER:159); F2 (xexc_curves/NOTES:68-69, 86-89 and sunit_r2/NOTES:55 still say "no review",
  "not re-read", "no second reading"); F3 (ROUND8:120-121 "at 248" → 248 to 288); F4 (EMIX_RANK:164 "none: 83").
  Nits N1-N10.
- Reproducibility: every new output has an OUTPUTS row and, if class A, a CI line that can fail; nothing writes into the
  tree; no new package. My forged outputs (exc_coverage, l3_plot.svg) are refused.
- Calibration: nine applied fixes checked against the reviews' texts, all landed; two reviewer scripts rerun
  (hw_threshold.py, p2q_reduction.py): identical.
- Not checked: the Lean build itself (no log; built by L2 at c5a93de, docstrings changed after); review z30's uncommitted
  scripts; the 845/435 counts (taken from z27/z28); papers.

## Final (17:32 UTC)

Written by an AI model (referee_run14), not read by a person.

The conductor's whole-job dry run (`i14/dryrun.log`, a clean copy of e4f04be, the research block from ci.yml) ended
**EXIT 0 after 4092 s, tree clean** (no `git status` lines). 4092 s was measured on a container shared by seven agents,
so it does not test the 44-minute estimate in ci.yml:711-713; at the ratio of about 3 that ci.yml uses for GitHub's
runner, 44 minutes would be about 130 minutes, under the 180-minute limit. Not a finding.

**Verdict: ready after fixes** (F1-F4, all wording; nits N1-N10 optional). No blocker. The provisional Final above stands,
with the dry run now done.

