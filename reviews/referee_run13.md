Written by an AI model (referee_run13), not read by a person.

# Referee report, run 13 (pre-publication)

Started Sat Nov 28 08:38:28 UTC 2026

Scope: `git -C int13 diff 90161ee run13` (run13 = 5f81f3d). Scratch: /home/claude/conductor/referee_run13/.
Ignored as instructed: scripts/audit_*.txt, scripts/declared_theorems.txt, MANIFEST.sha256.

## 1. Progress log

- 08:40 Read BRIEF_COMMON13; diffs of README, LEDGER, CHANGES, SECOND_DESCENT_CHAIN, G1_FULL_SYSTEM, GAUSS_DESCENT,
  LAST_PAIR, REPRODUCE, REFERENCES, OUTPUTS, ci.yml; the Final sections of reviews z18-z26; the conductor's notes
  at the top of ea_dm, r12a, r12c, r12e, theta4_440_279, five_form_pairing, family_theorem, note4, pairing_conjecture,
  sunit_theorem, xexc_geometry, ROUND6/ROUND7 notes.
- Θ₄ values of the LEDGER tier-C row checked against theta4_E1.txt (lines 11, 22) and r12e/e_theta.txt (lines 15, 31):
  kernel (0,0): Θ₄(521,719) (theta4) and Θ₄(719,521) (r12e phi2); kernel (−161²,0): Θ₄(719,521) (theta4) and
  Θ₄(521,∓719) (r12e phi1, both −1). Holds.
- OUTPUTS.md: 39 rows added (counted), classes 23 A / 9 B / 2 C / 5 D; 205 + 39 = 244 and 89+23, 67+9, 30+2, 19+5
  match the new totals line. Every new committed output file (173, explore/ folders by their B row) is named by a row
  or a wildcard (t11_r12.patch is a source patch, not an output). r12c's t11 copies are byte-identical to conductor-t11's.
- 08:45-08:55 Spot-ran 29 of the new CI lines of job `research` in a `git archive` copy of run13
  (`referee_run13/repo`, own git repo; helpers `d`, `dp`, `hm` copied from ci.yml with scratch files instead of
  /tmp/hm.out), PARI 2.17.4, nice, one process. All pass, and `git status --porcelain` in the copy is empty after
  them (z23_g.py rewrites `referee_z23/passers_5000.txt` with the same bytes). Times here: theta4_E1 17 s; e_theta
  --negative 3 s; lawb_check 4000 5 s; i8_tierA 1 s; laws_check 3 s; branch/qcheck/fibres 0/1/3 s; z21 my_local five
  6 s; dsets_check + dsets_neg 0 s; iso195_exact 10 s; ea_dm 11 s; ea_dm --negative 61 s; sunit_check 1 s; r1_check
  1 s; close_18313_exact 9 s; the twelve z23 hm lines 38 s together; brute4 1000 300 + diff 42 s; z23_brute_check
  0 s; ctrl_B_orient 0 202_9 16 s; local_bf.py four 79 s.
- Non-vacuity: appended a line to seven committed outputs in the copy (ea_dm.txt, dsets_check.txt,
  iso195_exact.txt, i8_tierA.txt, sunit_check.txt, close_18313_exact.txt, referee_z20/indep.jsonl) and reran the CI
  line: each refused. Restored.
- Lean (item 4): `git diff 67546cb run13 -- MagicSquareOfSquares/` (67546cb is the commit z25 audited) touches only two
  docstrings of GaussValuation.lean (9eb6056); no new line begins with `theorem`. The statements of
  `not_openStatement_of_brunori`, `BrunoriStatement`, `alpha0_mem_D0`, `gammaL_mem_DL` read in the code match the
  LEDGER rows and the README rows (unit times odd squarefree `d ∣ mn`, resp. `(1 + i)·d`, `d ∣ m² − n²`).
- Census: tier B 268 + 122 + 18 + 6 + 2 = 416, 9 open, 425 in all; CHANGES' heading says the same and that counting
  is the owner's decision; no new text changes a count.
- 08:56 Note: run13 moved to 1674781 (the conductor's audit commit, [skip ci]) after my snapshot (5f81f3d). Its
  README/CHANGES text checked: the declared-theorem count 1091 equals CI's own recount
  (`cat MagicSquareOfSquares/*.lean | grep -c '^theorem \|^private theorem '` = 1091); 1045 + 46 = 1091.
- Paths: every file path in backticks on an added line of a `.md` (reviews excluded) resolves in the tree, allowing the
  folder-relative shorthands; the remaining names are Kepler71's files (xexc_prior_art, marked as a clone) and
  fragments (`_phi1.txt`, `_CP2.md`). No dangling link found.
- References spot-checked on the web: arXiv:1912.08908 is Bruin–Thomas–Várilly-Alvarado with Theorem 1.5 on the magic-
  square surface; Halbeisen–Hungerbühler JNT 233 (2022) 467–480 and HH–Shamsi Zargar Indag. Math. 36 (2025) 903–911
  (authors' PDFs); Shukla–Stoll arXiv:2302.01640 (Albanese–Albanese definition); FSS LMS JCM 13 (2010) 451–460,
  doi:10.1112/S1461157010000185. All as cited.

## 2. Findings

[fix] F1. CHANGES.md:15 ("*In Lean*"): "(`D_4` prime by prime; the unit class and three compositions by hand)"
contradicts LEDGER (tier A row), SECOND_DESCENT_CHAIN.md:29 and :68 and review z25 (only `α0` is composed with step
1; four forms are not). Replace by: "(`D_4` prime by prime; the unit class `iᵃ` and the compositions with step 1 for
`α8`, `γ4`, `γL`, `γU` by hand)".

[fix] F2. SECOND_DESCENT_CHAIN.md:70 ("4. Step 8: the special points and the torsion points of order 2, written in
prose only.") contradicts line 53 as changed in run 13 ("treated in code only ... `SECOND_DESCENT.md` §3 does not
treat them") and audit/SECOND_DESCENT_SHEET.md:59. Replace by: "4. Step 8: the special points (`P = O`, `x = 0`,
`2rx + A = 0`, `x(P) = x(T)`) and the torsion points of order 2: treated in code only (`second_exact.py`, lines
229–251); no written argument (W1, run 13)." (Checked: second_exact.py:229-251 adds `x(T)` and `−A/(2r)` as candidates,
skips `x = 0`, always tests `t = 0`, as line 53 says.)

[fix] F3. The audit sheets contradict run 13's own fixes (CHANGES.md:16 says W1's findings are applied), and cite
LEDGER line numbers of 90161ee (LEDGER.md:144 is now the `E_a` Demjanenko–Manin row).
- audit/SECOND_DESCENT_SHEET.md:84-89, replace from "6.2: `LEDGER.md` line 144, ..." to the end of the bullet by:
  "6.2: `LEDGER.md` tier E, row "The Cassels–Tate pairing on Sel²"; in `REFERENCES.md` since run 13 (W1's finding).
  T. Fisher, Higher descents on an elliptic curve with a rational 2-torsion point, Math. Comp. 86 (2017) 2493–2518,
  arXiv:1509.03234: tier E row "T. Fisher" and `REFERENCES.md`. Silverman, *AEC*, VII.3.1, X.4: tier E row
  "Cremona–Prickett–Siksek 2006". Modularity (Wiles; Breuil–Conrad–Diamond–Taylor), Carayol, Atkin–Lehner, Kolyvagin
  (with Gross–Zagier, Bump–Friedberg–Hoffstein, Murty–Murty): named in chain step 7 and in the tier-D row "`L(E,1) > 0`
  for the curve of (440,279)"; since run 13 a tier-E row ("Modularity of elliptic curves over ℚ") and a `REFERENCES.md`
  entry (W1's finding)."
- audit/THEOREM_A_SHEET.md:62-63: "`LEDGER.md` line 134; `REFERENCES.md` line 67 has the authors wrong (Creutz, Viray,
  Voloch)." → "`LEDGER.md` tier E, row "Explicit Mordell bound"; `REFERENCES.md` had the authors wrong (Creutz, Viray,
  Voloch), corrected in run 13 (W1's finding)." Line 65-66: "`LEDGER.md` lines 135, 143 (Silverman 1990 in
  `REFERENCES.md` line 74, CPS not). Kodaira–Néron (line 143)" → "`LEDGER.md` tier E, rows "Bounds between naive and
  canonical height" and "Cremona–Prickett–Siksek 2006" (Silverman 1990 in `REFERENCES.md`; CPS added there in run 13).
  Kodaira–Néron (the latter row)". Add to THEOREM_A_SHEET's head the line SECOND_DESCENT_SHEET has: "(Updated by the
  integrator I13 in run 13: W1's findings on references are applied; LEDGER rows named instead of line numbers.)"

[fix] F4. "uses no step of the chain" overstates (LEDGER.md:61, LEDGER.md:144, CHANGES.md:14,
SECOND_DESCENT_CHAIN.md:63 "without any step of this chain", experiments/ea_dm/NOTES.md:19). The `E_a` route still uses
chain step 1 (a square gives the five forms, `IsMSS.fullSquares`), step 11 (`t ∈ {0, ±1, ∞}` gives repeated entries,
by hand) and, for (195,28) through its partner, step 10 (`partner_forms`). Replace "uses no step of
`SECOND_DESCENT_CHAIN.md`" / "of that chain" / "of the second-descent chain" by "uses none of steps 2–9 of
`SECOND_DESCENT_CHAIN.md` (no class step, no local step, no curve of the second descent; it shares steps 1 and 11, and
step 10 for (195,28) through its partner)", and in SECOND_DESCENT_CHAIN.md:63 "are also closed without any step of
this chain (no class step, no curve of the second descent)" by "are also closed without steps 2–9 of this chain (no
class step, no curve of the second descent; steps 1 and 11 are shared)".

[fix] F5. OUTPUTS.md:332 labels `ctrl_B_orient_*_T*.txt` class A ("the CI job named reruns it and compares it byte
for byte", OUTPUTS.md:21), but CI runs `hm ... ctrl_B_orient.py` (ci.yml run-13 block), whose `# matches` is the
script's own verdict (ctrl_B_orient.py:117-118), and the files cannot be compared byte for byte: their SUMMARY line
carries a run time (22 s, 22 s, 21 s, 14 s, 48 s). Replace "`ctrl_B_orient_*_T*.txt`)" in that row by
"`ctrl_B_orient_*_T*.txt`; for these CI reruns the control and checks its verdict (`# matches`), not the file, whose
SUMMARY line carries a run time)". (Counts unchanged.)

[fix] F6. .github/workflows/ci.yml:714 `timeout-minutes: 120` for `research` is thin: 37 min here (dry run) at the
ratio the ci.yml note itself gives (10 min here ≈ 30 on GitHub's runner) is about 111 minutes there. A timeout on the
first public full CI would read as a failure. Use `timeout-minutes: 180` (descents has 240) and in the comment
(ci.yml:711) "so at that ratio the job could take about 110 minutes there: the limit was 90 minutes and is 180 now";
same number in CHANGES.md:18 and REPRODUCE.md (research row).

[nit] N1. CHANGES.md:19 "`OUTPUTS.md` (35 rows)": the run-13 table has 39 rows (counted; 205 + 39 = 244, as OUTPUTS'
totals line says). Replace by "(39 rows)".

[nit] N2. "proved" for written (non-Lean) proofs, against the integrator's own rule of 9ad13e9, in conductor's notes:
- experiments/research-pairing/ROUND6_NOTES_2026-11-27.md:5 "the root assignment of the class map is proved (z19)" →
  "the root assignment of the class map has a written proof (z19)";
- experiments/research-pairing/ROUND7_NOTES_2026-11-27.md:10 "`Jac(y² = F0F8F4) ~ E_a²` is proved" → "`Jac(y² =
  F0F8F4) ~ E_a²` has a written proof (two exact identities; z24)";
- experiments/research-pairing/xexc_geometry/NOTES.md:12 "is **proved** (two exact identities; tier C), not only
  tested" → "has **a written proof** (two exact identities; tier C), not only tests";
- experiments/research-pairing/explore_rev/NOTES.md:17 "is proved in `../family_theorem/`" → "has a written proof in
  `../family_theorem/`";
- experiments/research-pairing/note4/NOTES.md:16 "is proved in the review (§1.7)" → "has a written proof in the review
  (§1.7)";
- REFERENCES.md:156 "Lemma R1 proves it for hypotenuses" → "Lemma R1 (a written proof, review z22) gives it for
  hypotenuses".

[nit] N3. SECOND_DESCENT_CHAIN.md stale counts after run 13: line 67 "all three implementations include it" → "all
five include it (the brute force and review z21's enumerate, resp. refine with, the unit representatives)"; line 75
"In all seven, the class step (step 3) rests on three implementations of one specification that agree" → "rests on
five implementations of one specification that agree (three programs, `experiments/r12a/` and review z21's)"; in
sub-note (c) add after "and by Magma": "; since run 13 also by Fisher's `Θ₄` computed here (tier C, conditional on
Fisher 2017 as implemented; z18: holds with gaps)". Line 29 "both halves of the Lemma are **[Lean]**" → "both halves
of the Lemma are **[Lean]**, up to three one-line steps by hand (below)".

[nit] N4. LEDGER.md:99 "(new; what Demjanenko–Manin needs)" can read as a novelty claim (LEDGER says none is made).
Replace by "(not noted in this repository before run 13; what Demjanenko–Manin needs)".

[nit] N5. CI lines that pass on a script's own verdict with values written into the script, not on a committed file:
`ctrl_B_orient.py` (F5), `z19_sym.py`, `z19_thmA.py`, the twelve `z23_*.py`. They are not vacuous (each tests
computed values; z23_g.py's expected tuple (3566, 3566, 1851, 3082, ...) and z23_classes.py's (3566, 2388, 1178, ...,
1247, 2068) are the LEDGER numbers), but they are weaker than a diff. Acceptable; say so in OUTPUTS' run-13 intro.

[nit] N6. ci.yml: `git diff --exit-code` at the end of `research` does not see new untracked files; `test -z "$(git
status --porcelain)"` would. (In my runs `git status --porcelain` stayed empty.) `z23_g.py 5000 0` rewrites the
committed `referee_z23/passers_5000.txt` in CI (same bytes; OUTPUTS says so); a temp path would be cleaner.

[nit] N7. ci.yml `research` does not pin `SYMPY_GROUND_TYPES=gmpy` (descents does since the run-12 merge); the
committed outputs were made with gmpy ground types; pin it in `research` too.

## 3. The nine open ratios: routes now in the tree (item 2)

All nine stay open (tier B); counting is the owner's decision (LEDGER.md:61-63, CHANGES.md:3).

| Ratio | Second descent (SECOND_DESCENT_CHAIN steps 1–11; class step 3 by five implementations of one specification, step 2 Lean up to three one-line steps) | Rank 0 of the summand (step 7) | Other route |
|---|---|---|---|
| (195,28) | yes | `indep_rank.py` exact 2-isogeny descent (+ PARI, Magma, eclib) | DM on `E_a` (tier D): via partner (223,167) and `partner_forms` (Lean, `t ≠ 1`; `t = ±1` degenerate, `S = 197²`), and directly via a 2-isogenous curve of rank 1 (`referee_z26/iso195_exact.py`; Vélu, isogeny invariance quoted) |
| (223,167) | yes | full 2-descent over ℚ³ on an isogenous curve (exact, no per-class certificates) | DM on `E_a`: rank 1 by Sel² 5 + Cassels–Tate pairing of rank 2 (`rank_second.py`, quoted Cassels/Skorobogatov), exact generator, listing |
| (609,200), (809,409) | yes | `rank0_ct.py` (Cassels–Tate pairing, exact; z7) + PARI, Magma | DM on `E_a`: (609,200) Sel² 5 + pairing rank 2; (809,409) Sel² 3, 2-descent alone |
| (440,279), (719,161) | yes | `L(E,1) > 0` (`lball_exact.py`; modularity, Kolyvagin quoted, tier E) and Magma; since run 13 Fisher's `Θ₄` (tier C, conditional on Fisher 2017 as implemented, one implementation in two orientations; z18 holds with gaps) | none (`E_a` rank 2–4, resp. exactly 2: `ea_rank_table.txt`) |
| (861,620) | yes | full 2-descent over ℚ × ℚ(i) (exact) + PARI, Magma, eclib | none (`E_a` rank 1–3; its partner (1481,241) the same) |
| (627,364), (991,263) | no (Theorem A instead) | — | Theorem A of `LAST_PAIR.md` (tier C; checking sheet `audit/THEOREM_A_SHEET.md`); (991,263) by `partner_forms_half` for `t ≠ 1`, `t = ±1` no solution there (LAST_PAIR.md:25) |

Common to all routes: step 1 (Lean) and step 11 (by hand). Checked against ea_dm.txt, ea_rank_table.txt, theta4_E1.txt,
e_theta.txt. LEDGER.md:61 and SECOND_DESCENT_CHAIN.md (table, step 7, "A second route", "What a reader has to check",
Recommendation) say this consistently except for F2, F4 and N3. G1_FULL_SYSTEM.md (Result 4 table; line on the nine)
agrees.

## Final

Written by an AI model (referee_run13), not read by a person. 09:00 UTC.

**Bottom line: ready after fixes.** No blocker. Six [fix], seven [nit] (section 2, each with file:line and text).

| Item | Verdict |
|---|---|
| 1. Claims (README, LEDGER, CHANGES "Unreleased"/"Thirteenth run", SECOND_DESCENT_CHAIN, G1_FULL_SYSTEM, OUTPUTS, REFERENCES, bundle notes) | holds with gaps: status words match the reviews' verdicts (z18 holds with gaps; z19–z24, z26 hold; z25 holds / holds with gaps; z20 "not yet refereeable"), counts per partner class where z19/z21/z23 asked, census 416/9 everywhere, counting the owner's decision, no claim that a person read anything, no "first". Gaps: F1 ("three compositions"), F3 (stale audit sheets), F4 ("uses no step of the chain"), N1, N2 (six "proved"), N4 |
| 2. Routes for the nine | holds with gaps (section 3): LEDGER and the chain agree; F2 (chain line 70 contradicts line 53), N3 (stale "three implementations", (c) without Θ₄) |
| 3. Reproducibility | holds with gaps: every new output has a row (39 rows, counts add up); 29 new CI lines run here, all pass, copy clean; 7 forged outputs refused; no /tmp import (guards present; /tmp/t10, mix, rn, z12 absent). F5 (ctrl_B_orient files called class A but not compared), F6 (timeout 120 thin), N5–N7 |
| 4. Lean | holds: since z25 (67546cb) only two docstrings of GaussValuation.lean changed; statements match LEDGER/README; 1091 declared = CI's recount |
| 5. Other | F3; no dangling path; six references checked on the web, correct |

Not checked: the whole `research` job (I13's three dry runs exist), its long lines (local_bf_compare, family_verify,
shapes_family, hensel_recheck), the proofs themselves (taken from the reviews), the Lean build, GitHub-runner times.
