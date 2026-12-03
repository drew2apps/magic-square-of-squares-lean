> Integrator's note (i21, run 21; an AI model, not read by a person): the report of REF21H, the separate hostile review of `lean_rank/LeanRank/Headline.lean` and `HeadlineCensus.lean` as i18 changed them after R18H's review (the version of 0.8.1–0.8.3), copied unedited from the conductor's reports folder (`reports/ref21h.md`, Final of 02:15 UTC 3 December 2026; sha256 fe179913cb304fa5…). Verdict: no FATAL; the statements are what LEDGER, README, CENSUS_TABLE and VERIFIED_BUILD say; MUST-1 (LEDGER's capstone row gave R18H's verdict and build for the changed version), SHOULD-1 to SHOULD-4 and nits, all applied in release 0.8.4 (see CHANGES.md, 0.8.4, "After the reviews REF21 and REF21H"): LEDGER's row, the two pins added to `lean_rank/scripts/VerifiedTargets.lean`, VERIFIED_BUILD §4 item 2, `lean_rank/scripts/Ref21hForge.lean` (F1–F6) and seven of its controls as `lean_rank/scripts/Ref21hChecks.lean` (its four list facts left out: 9.6 GB of memory), the docstrings. Its nit-5 (forge loops refusing "unknown identifier") was already in `ci.yml`. Paths below such as `/home/claude/conductor/…` are the review's working folders, not in this repository.

# REF21H: hostile review of lean_rank/LeanRank/Headline.lean and HeadlineCensus.lean (a2cdc25 = main 0f3cc52)

Written by an AI model (ref21h), not read by a person.

Started: Thu Dec  3 01:54:34 UTC 2026. Hard stop 16:00 UTC Thu 3 Dec 2026.
Working folder: /home/claude/conductor/ref21h (git). Object tree read-only: /home/claude/conductor/int21_i21.

## Log

- 01:54 Read BRIEF_COMMON20, BRIEF_LEAN17. int21_i21 HEAD is a154983 (branch run21_i21); the two files' blobs at HEAD,
  at a2cdc25 and in the worktree are identical: Headline.lean f8d438f5, HeadlineCensus.lean bc116dfe.
  aa7ddb1 (R18H's object) blobs: Headline.lean 5f8ebcae, HeadlineCensus.lean 4e9ed34c. aa7ddb1 is NOT an ancestor of
  a2cdc25 (k11's run-18 branch; i18's a009cc7/6726f22 also not ancestors; the release squash be84e3c is). The current
  blobs first appear in i18's a009cc7 (HeadlineCensus) and 6726f22 (Headline; a009cc7 had Headline eb658e37, 6726f22
  changed its docstring only), then be84e3c (release 0.8.1) carried them unchanged to a2cdc25.
- 01:55 Step 1 done: exact diff aa7ddb1 -> a2cdc25 of both files saved as
  /home/claude/conductor/ref21h/diff_aa7ddb1_a2cdc25.patch (279 lines; Headline +40/-21... see stat: Headline 61 lines
  changed, HeadlineCensus 78; 107 insertions, 32 deletions). Summary of the change:
  * HeadlineCensus: new `bh_df` (b²+h² = d²+f²), new `edge_sums_ne` (|b+d| ≠ |h+f| under Nodup), `census_capstone_ratio`
    loses hypothesis `hne : (b+d).natAbs ≠ (h+f).natAbs` (now derived from edge_sums_ne inside the proof),
    `capstone_ratio_needs_distinct` loses the same hypothesis, new control `capstone_needs_more_than_bd`; docstrings;
    three new #print axioms lines.
  * Headline: new wrapper `edge_sums_ne`; `census_capstone_ratio` without `hne`; `computationOnly192_facts` gains
    `Nodup` and the cover of CoverDescent.exceptions; docstrings (toolchain v4.36.0 vs main v4.33.1, trusted base,
    1:1 sentence, R18hForge pointer); one new #print axioms line.
- 01:56 Read R18H's review (`reviews/review_r18h.md`, 321 lines; G1 asked: add `bh_df`, `edge_sums_ne` to
  HeadlineCensus and either drop `hne` from `census_capstone_ratio` or add `census_capstone_ratio_all`; then replace
  Headline.lean:38-39 by its first replacement text).
- 01:57 Own script `ref21h/lists21.py` (parses the Lean lists with comments stripped, nested-comment aware; parses
  `docs/CENSUS_TABLE.md`): on a2cdc25's files: exceptions1000 425 distinct, coprime, 0<n<m<=1000; CoverDescent.ratios
  119, all "no square"; the 306 others all square/twice a square; 114 of the 306 in leanClosed = 9+6+99, pairwise
  disjoint; ratiosAll 144 distinct (125 census, 26 in ratios, 19 with m>1000); the other 192 = `computationOnly192`
  **same set, same order**; table: 425 rows = exceptions1000 in order; its 192 "computation only" rows =
  `computationOnly192` in order; "Lean" column "—" exactly on those; every Lean cell names a family whose list
  contains the pair and every pair in a list has its family named; type column right on all 425 (119/179/127);
  methods of the 192: 78 rank 0, 94 DM three curves, 18 DM F0·F8·GL, 2 four points (= LEDGER line 92); methods of
  the 425: 268/122/18/6/2/9 (= README); coprime pairs 1<=n<m<=1000: 304191 (= Headline line 31).
  Negative controls: 9 of 9 mutations refused (drop/add/swap/reverse in the list, a pair out of ratiosAll, a tier
  flipped, a type flipped, a row dropped, the decoy list in a comment). (First run flagged rows 59 and 67: my regex
  did not know the `..._census` names that the table cites for 195:28 and 223:167; fixed in the script, not a defect.)
  Caveat (as R18H): the table's tier column is computed by `scripts/census_table.py` from the same Lean lists, so
  the agreement is a consistency check, not an independent one.
- 02:00 Declaration search (`ref21h/namesearch.py`, comments stripped) over all 232 .lean files of the tree
  (6537 declarations): names carrying a pair of the 192 (either order): one, `lean_rank/scripts/RankZeroCensusForge.lean`
  `c_15_8_forged` (a forged rank-0 certificate that must be refused, not an exclusion). Positive control: 35/21/17
  declarations named with 195_28 / 45_28 / 4_3. So HeadlineCensus's "no other Lean theorem of the repository names one
  of them" still holds at a2cdc25 (the docstring dates the search to run 18).
- Name resolution: no `LeanRank.IsMSS`, `LeanRank.Headline.IsMSS`, root `IsMSS`, `LeanRank.G1`, `LeanRank.CoverDescent`
  anywhere; the only `def IsMSS` is Defs.lean:44; root namespace `G1` (G1FourPoints.lean:47) defines no
  `exceptions1000`. So `IsMSS`, `G1.exceptions1000`, `CoverDescent.*` in the two files are the main library's.
- Toolchains: root lean-toolchain v4.33.1, lean_rank v4.36.0, Mathlib fc4f59e (v4.36.0), EllipticCurves 2164fb57 (lakefile
  and manifest): Headline's trusted-base sentence is right.
- axioms_targets.txt (34 lines) = VB's verbatim block; covers census_capstone(_ratio)(_of_cover), length, isMSS_iff,
  the nine; NOT edge_sums_ne, computationOnly192_facts, _nodup, exceptions_cover (those are audited only by the
  rank job's per-file #print axioms). sha256 of the two files = VB §3's (2a33afd2…, aeb687fb…).
- VB's verbatim diffs (§4) equal mine up to hunk-header context and one equivalent hunk alignment.
- 02:06 Build **ref21h-1** started on GitHub (lean_ci_build.sh, path 1): tarball `/mnt/user-data/outputs/ref21h_1.tgz`
  (sha256 4dd530f5…) = my two new files + `.lean-ci` (only rank; targets `rank:LeanRank.Ref21hControls`; run
  `scripts/Ref21hForge.lean`, `scripts/R18hForge.lean`, `scripts/HeadlineForge.lean`, the last two to read their error
  messages on the current files). Mac mirror's Headline.lean / HeadlineCensus.lean / R18hForge / HeadlineForge sha256 =
  the object's (2a33afd2…, aeb687fb…, 8c923141…, 41055b0a…). New files (in /home/claude/conductor/ref21h/tree):
  `lean_rank/LeanRank/Ref21hControls.lean` (11 theorems, each with its #print axioms line: sallows_seven,
  sallows_not_isMSS, capstone_needs_diag, capstone_needs_anti, capstone_ratio_needs_diag,
  edge_sums_ne_needs_more_than_bd, one_one_not_census, exceptions1000_nodup, exceptions_nodup, exceptions1000_ordered,
  computationOnly192_eq_filter) and `lean_rank/scripts/Ref21hForge.lean` (F1-F6, must fail at 13 15 20 22 24 26).
- 02:13 **ref21h-1: success**, GitHub run 47017095125 (commit 161c196 on main 0f3cc52; rank job only, targets mode,
  195 s; `lake build LeanRank.Ref21hControls` exit 0 in 55 s; Headline and HeadlineCensus *replayed* from main's cache,
  not recompiled). All 11 controls compile; axioms: sallows_seven, sallows_not_isMSS [propext]; exceptions1000_nodup,
  exceptions1000_ordered none; the other 7 [propext, Classical.choice, Quot.sound]. Warnings only: the unused
  `(norm_num; done)` alternatives (decide +kernel did the Nodup). **Peak resident memory of the Ref21hControls lean
  process 9.6 GB** (the list facts: exceptions_nodup / computationOnly192_eq_filter): over BRIEF_LEAN17's ~4 GB, so the
  file is review scratch and must not be merged as is (drop or chunk the four list facts).
  Replayed messages of the object (from main's cache): every #print axioms line of Headline (18) and HeadlineCensus (21)
  answered with a subset of {propext, Classical.choice, Quot.sound}; isMSS_iff [propext]; computationOnly192_length and
  _nodup none; edge_sums_ne, bh_df, census_capstone_ratio, computationOnly192_facts [propext, Classical.choice, Quot.sound].
  Ref21hForge: exit 1, errors at 13 15 20 22 24 26 = its header, each for its stated reason (F1 "unsolved goals case
  diag ⊢ False"; F2 "case anti ⊢ False"; F3 decide proved [5²,1²,7²,7²,…].Nodup false; F4 decide proved |1+7| ≠ |7+1|
  false; F5 (1,1) ∈ exceptions1000 false; F6 (11,3) ∈ computationOnly192 false).
  R18hForge on the current files: exit 1 at 16 19 22 25 30 33 36 42 48 54 60 64 67 69 (= ci.yml's list), each for its
  reason (G1, G7, G13 kernel refused decide; G2-G4, G6 decide proved false; G5 type mismatch no_mss_leanClosed; G8 (i18's
  rewrite) application type mismatch at `hm : max (b+d).natAbs (h+f).natAbs ≤ 1000`; G9 at hnm; G10 at hr; G11 at hbd;
  G12 type mismatch; G14 unsolved goals case anti). HeadlineForge: exit 1 at 18 25 32 35 38 41 44 48 52 56 62 65
  (= ci.yml), decide false / kernel refused / type mismatch (H11) as stated.

## Statements, in plain mathematics (current files, a2cdc25 = main 0f3cc52)

Throughout: `a, …, i, T` are integers (any sign, 0 allowed); `IsMSS a … i T` (Defs.lean:44, a `def` over the
structure `IsMagic`, eight fields) = the squares `a² b² c² / d² e² f² / g² h² i²` have all three rows, three columns,
the diagonal `a e i` and the anti-diagonal `c e g` summing to `T` (`T` free; `T = 3e²` is a consequence);
"distinct" = `[a², b², …, i²].Nodup` = the nine entries pairwise different. This is the classical problem (3×3, nine
distinct perfect squares, eight equal line sums), slightly more general (0 and signs allowed), so every exclusion is
at least as strong as the classical one. No name is shadowed (only `def IsMSS` is Defs.lean:44; no
`LeanRank.G1`/`LeanRank.CoverDescent`).

Headline.lean
- `isMSS_iff`: IsMSS ⟺ the eight equations. Holds as stated ([propext]).
- `Distinct` (abbrev): the nine squares pairwise distinct.
- `no_mss_ratio_m_n` (9): IsMSS ∧ Distinct ⟹ `|b+d|·n ≠ |h+f|·m` and `|h+f|·n ≠ |b+d|·m`, for (m,n) = (195,28),
  (223,167), (991,263), (627,364), (719,161), (440,279), (861,620), (609,200), (809,409); numbers in name, statement
  and cited `…_abs`/`…_abs_rev` agree (script, 9/9); cited theorems take only `hs hd` (861/809: rank discharged by
  `Descent861.finrank_E861`, `hrank_809`, theorems).
- `no_mss_coverDescent`: coprime `0<n<m≤1000`, `(m,n) ∉ CoverDescent.exceptions`, IsMSS ∧ Distinct ⟹ both
  orientations ≠. Docstring right (G2 applied).
- `no_mss_censusClosure` (p in the six), `no_mss_censusRows` (p in the 144 of ratiosAll, 125 with m ≤ 1000): both
  orientations ≠. Right.
- `edge_sums_ne` (new): IsMSS ∧ Distinct ⟹ `|b+d| ≠ |h+f|`. True (hand check: `b+d = ±(h+f)` with `b²+h² = d²+f²`
  gives `2(b+d)(b∓f) = 0`; `b+d ≠ 0`, `b² ≠ f²` by distinctness).
- `census_capstone`: IsMSS ∧ Distinct, `n < m ≤ 1000`, gcd(m,n)=1, `|b+d|·n = |h+f|·m` or `|h+f|·n = |b+d|·m` ⟹
  `(m,n) ∈ computationOnly192`. Both orientations; all coprime `n < m ≤ 1000` incl. n = 0 (m = 1), which the proof
  excludes from distinctness. No other hypothesis.
- `census_capstone_ratio` (changed): with u = |b+d|, v = |h+f| (ℕ), k = gcd(u,v): IsMSS ∧ Distinct ∧
  `max(u,v)/k ≤ 1000` ⟹ `(max(u,v)/k, min(u,v)/k) ∈ computationOnly192`. The division is exact; u ≠ v, u,v > 0 are
  proved inside; so every labelled, signed square of nine distinct squares whose reduced edge ratio has larger term
  ≤ 1000 is covered, as Headline:43-45, LEDGER:31, README:28 say.
- `computationOnly192_facts` (changed, G4): length 192 ∧ Nodup ∧ each in exceptions1000, not in ratios, not in
  leanClosed ∧ every pair of CoverDescent.exceptions is in leanClosed or in the list. With these, the list is, as a
  set, exactly `exceptions \ leanClosed` (my script: also as a sequence).
- `census_capstone_needs_distinct`: the capstone without Distinct is false (control; witness 53 73 17 / 17 53 73 /
  73 −17 53, ratio 45:28).

HeadlineCensus.lean
- `facts_of_nodup`: Distinct ⟹ b ≠ d ∧ b+d ≠ 0 ∧ h+f ≠ 0. `bh_df` (new): IsMSS ⟹ b²+h² = d²+f². `edge_sums_ne` (new),
  as above. `census_form_of_signed`: (∀ MSS distinct, (b+d)·n ≠ (h+f)·m) ⟹ (∀ MSS distinct, both |·| orientations ≠)
  (negate h,f; rotate 180°). `no_mss_coverDescent` as above (docstring still names only the cover descent: S4).
- `nineRatios` (9 pairs), `no_mss_nine`, `leanClosed = nine ++ six ++ ratiosAll` (159 entries, ℤ×ℤ),
  `no_mss_leanClosed`: every pair of leanClosed excluded in both orientations. Right.
- `computationOnly192` (192 pairs) and its checks `_length` (=192), `_nodup`, `_census` (⊆ exceptions1000),
  `_disjoint` (∉ ratios, nine, six, ratiosAll), `_not_leanClosed`, `exceptions_cover`, `exceptions_leanClosed_length`
  (=114): each says what its docstring says (all `decide +kernel`).
- `mem_exceptions`, `census_capstone_of_cover` (for any list L covering exceptions with leanClosed), `census_capstone`,
  `census_capstone_ratio` (hne now derived internally exactly as in R18H's `census_capstone_ratio_all`).
- Controls (negations, proved): `capstone_needs_distinct`, `capstone_ratio_needs_distinct` (hne removed from the
  quantified statement, still the same witness), `capstone_needs_more_than_bd` (R18H's, verbatim).
- Nothing vacuous beyond the unavoidable: no hypothesis is unsatisfiable on its own (IsMSS ∧ Distinct is the open
  problem itself; my controls show nine distinct squares with seven of the eight lines exist and that the capstone is
  false for them, with either diagonal dropped).

## Verdicts

(1) Diff: `ref21h/diff_aa7ddb1_a2cdc25.patch` (107 insertions, 32 deletions); VB's §4 diffs equal it.
(2) Every statement is what LEDGER:31, README:28, CENSUS_TABLE and VERIFIED_BUILD say, up to the wording below;
`computationOnly192` = the 192 "computation only" rows of docs/CENSUS_TABLE.md, same order (own script, 9/9 negative
controls refused); the ratio statements cover both orientations and all coprime n < m ≤ 1000; `isMSS_iff` is the
classical problem's eight lines. (3) G1 is resolved as R18H asked (its first option): `bh_df`, `edge_sums_ne` verbatim,
`hne` dropped from `census_capstone_ratio` in both files and proved inside, control adjusted, Headline:38-39 replaced by
R18H's first replacement text verbatim; also G2 (Headline only), G3, G4, G6, G8 as R18H wrote them. (4) Forge and
controls written and built (run 47017095125).

## Findings (ranked; exact replacement text)

FATAL: none. No statement is false, vacuous by construction, or other than the docs say; no count changes.

**MUST-1 (LEDGER.md:31, second cell).** The row gives R18H's verdict and run for the current statements: "separate
review R18H (run 18; `reviews/review_r18h.md`): holds, wording gaps G1–G8, all applied by i18 (import closure rebuilt
from source on GitHub, run 46494062901)". Run 46494062901 built K11's `aa7ddb1`; i18 then changed two statements and
added three theorems; no separate review read that version before this one. Replace that sentence by:
> separate review R18H (run 18; `reviews/review_r18h.md`) of K11's version (`aa7ddb1`; import closure rebuilt from
> source on GitHub, run 46494062901): holds, wording gaps G1–G8, all applied by i18, who changed two statements
> (`census_capstone_ratio` without its hypothesis `u ≠ v`, now proved inside by `edge_sums_ne`;
> `computationOnly192_facts` with `Nodup` and the cover) and added `bh_df`, `edge_sums_ne` and
> `capstone_needs_more_than_bd`; that version was compiled from source in lean-ci run 47010938105 (job `verify-fresh`)
> and read by the separate review REF21H (run 21; `reviews/review_ref21h.md`): holds, gaps in wording and controls

**SHOULD-1 (VerifiedTargets.lean, axioms_targets.txt, VERIFIED_BUILD.md §1).** The pinned targets omit `edge_sums_ne`
(the basis of Headline:43-45 and LEDGER:31's "needs no hypothesis but…") and `computationOnly192_facts` (what the list
*is*; only its length is pinned, so the capstone's conclusion is pinned against a list whose content is not). Add, inside
the `section` of `lean_rank/scripts/VerifiedTargets.lean`, after the capstone examples:
```lean
example : |b + d| ≠ |h + f| := LeanRank.HeadlineCensus.edge_sums_ne hs hd
example : |b + d| ≠ |h + f| := LeanRank.Headline.edge_sums_ne hs hd
```
after `end` of the section:
```lean
/-- What the list is: 192 distinct census pairs, outside the cover descent and `leanClosed`, which with `leanClosed`
cover the 306 pairs of `CoverDescent.exceptions`. -/
example : LeanRank.HeadlineCensus.computationOnly192.length = 192 ∧ LeanRank.HeadlineCensus.computationOnly192.Nodup ∧
    (∀ x ∈ LeanRank.HeadlineCensus.computationOnly192, x ∈ G1.exceptions1000 ∧ x ∉ CoverDescent.ratios ∧
      ((x.1 : ℤ), (x.2 : ℤ)) ∉ LeanRank.HeadlineCensus.leanClosed) ∧
    (∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ LeanRank.HeadlineCensus.leanClosed ∨
      x ∈ LeanRank.HeadlineCensus.computationOnly192) :=
  LeanRank.Headline.computationOnly192_facts
```
and at the end `#print axioms LeanRank.HeadlineCensus.edge_sums_ne`, `#print axioms LeanRank.Headline.edge_sums_ne`,
`#print axioms LeanRank.Headline.computationOnly192_facts`, with these three lines appended to
`lean_rank/scripts/axioms_targets.txt` (values as replayed in run 47017095125):
```
'LeanRank.HeadlineCensus.edge_sums_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.edge_sums_ne' depends on axioms: [propext, Classical.choice, Quot.sound]
'LeanRank.Headline.computationOnly192_facts' depends on axioms: [propext, Classical.choice, Quot.sound]
```
(not compiled by REF21H in that file: the integrator builds it; VERIFIED_BUILD §1's target list and "34 lines" then
need the two names and "37 lines").

**SHOULD-2 (VERIFIED_BUILD.md §4, "The four code differences", item 2).** Inexact (`hne` was `(b + d).natAbs ≠ (h +
f).natAbs`, not `|b + d| ≠ |h + f|`) and incomplete (omits the wrapper `Headline.edge_sums_ne` and the changed
statement of `Headline.computationOnly192_facts`). Replace item 2's text after the file names by:
> the integrator i18 applied R18H's findings after the review: R18H's theorems `bh_df` and `edge_sums_ne` (with a
> wrapper `Headline.edge_sums_ne`) and its control `capstone_needs_more_than_bd` brought in; the hypothesis
> `hne : (b + d).natAbs ≠ (h + f).natAbs` dropped from `census_capstone_ratio` in both files (proved inside from
> `edge_sums_ne`), so the statement is stronger, and `capstone_ratio_needs_distinct` adjusted; `Headline.
> computationOnly192_facts` strengthened by `Nodup` and the cover of `CoverDescent.exceptions` (R18H's G4); docstrings
> (G1–G3, G6, G8; CHANGES.md, 0.8.1). This version was compiled in every CI run since 0.8.1 and in vb-2 from source; the
> separate review REF21H (run 21) read it.

**SHOULD-3 (controls/forges for the new headline statement and the diagonals).** BRIEF_LEAN17 asks a forged negative and
a non-vacuity control for every headline theorem; `edge_sums_ne` (now in Headline.lean) has neither, and the only
control touching a diagonal (R18hForge G14) uses a square with repeated entries. Add
`lean_rank/scripts/Ref21hForge.lean` (in `/home/claude/conductor/ref21h/tree/`) to the forge loops of ci.yml and
lean-ci.yml as `'Ref21hForge:13 15 20 22 24 26'`, and the seven light controls of
`lean_rank/LeanRank/Ref21hControls.lean` (`sallows_seven`, `sallows_not_isMSS`, `capstone_needs_diag`,
`capstone_needs_anti`, `capstone_ratio_needs_diag`, `edge_sums_ne_needs_more_than_bd`, `one_one_not_census`) to
HeadlineCensus or a module of their own. The four list facts of that file (`exceptions1000_nodup`, `exceptions_nodup`,
`exceptions1000_ordered`, `computationOnly192_eq_filter`) made the file peak at 9.6 GB resident: chunk them (one per
module) or leave them out. Built: run 47017095125.

**SHOULD-4 (HeadlineCensus.lean:113-114).** R18H's G2 was applied to Headline's wrapper only. Replace
> /-- **The main library's cover descent in the census form**: for coprime `1 ≤ n < m ≤ 1000` outside the 306 pairs
> of `CoverDescent.exceptions`. -/

by
> /-- **The main library's census, in the census form**: for coprime `1 ≤ n < m ≤ 1000` outside the 306 pairs of
> `CoverDescent.exceptions` (congruences outside the 425 census pairs, the cover descent for 119 of them:
> `IsMSS.ratio_ne_of_le_1000_descent`, which assumes only `b ≠ d`, `h + f ≠ 0` and states the signed ratio). -/

**nit-1 (HeadlineCensus.lean:163-165).** The declaration search is dated run 18. It still holds at 0.8.3 (REF21H's
`namesearch.py`: 232 .lean files, 6537 declarations, the only name with a pair of the 192 is the forged certificate
`c_15_8_forged`, `lean_rank/scripts/RankZeroCensusForge.lean`). Replace "(no other Lean theorem of the repository names
one of them: a search of the declarations, run 18, R18H)" by "(no other Lean theorem of the repository names one of
them: a search of the declarations, run 18 (R18H), rerun on 0.8.3 by REF21H (run 21); the only declaration named with
one of them is the forged certificate `c_15_8_forged` of `lean_rank/scripts/RankZeroCensusForge.lean`, which must be
refused)".
**nit-2 (LEDGER.md:31, first cell, end).** "needs no hypothesis but `max(u, v)/gcd(u, v) ≤ 1000`" → "needs, beside a
magic square of nine distinct squares, no hypothesis but `max(u, v)/gcd(u, v) ≤ 1000`".
**nit-3 (Headline.lean:44).** "(`edge_sums_ne`: since `b² + h² = d² + f²`, it forces `b = ±f`)" → "(`edge_sums_ne`:
with `b² + h² = d² + f²` and `b + d ≠ 0`, `|b + d| = |h + f|` forces `b = ±f`, so `b² = f²`)".
**nit-4 (HeadlineCensus.lean:146).** "Every pair excluded by a Lean theorem of `lean_rank/`:" → "The pairs excluded by
the Lean theorems of `lean_rank/` named here:".
**nit-5 (CI forge loops).** Only error lines are compared; a forge failing for another reason at its line (e.g. a
renamed constant, "unknown identifier") would pass. Today all 12 + 14 (+ my 6) fail for their stated reasons (run
47017095125 logs). Suggest the loop also refuse "unknown identifier"/"unknown constant" in a forge's output.
**nit-6.** Kernel-checked distinctness of `exceptions1000` (425) and `exceptions` (306) is not in the repository (the
counts rest on `length`); proved in Ref21hControls (see SHOULD-3 on memory). My script confirms both are distinct.

## Files (nothing in any repository; nothing pushed or published but the helper's temporary lean-ci/ref21h-1 branch)
- /home/claude/conductor/ref21h/ (git): diff_aa7ddb1_a2cdc25.patch, lists21.py (+ --negative), namesearch.py,
  tree/lean_rank/LeanRank/Ref21hControls.lean (11 #print axioms lines, listed above), tree/lean_rank/scripts/Ref21hForge.lean.
- Tarball /mnt/user-data/outputs/ref21h_1.tgz (sha256 4dd530f5…); GitHub run 47017095125 (success); logs on the Mac in
  ~/rh-replay/mss/scratch/lean_ci/out/ref21h-1/.

## Final
02:15 UTC. **No FATAL.** The current Headline.lean / HeadlineCensus.lean state what LEDGER, README, CENSUS_TABLE and
VERIFIED_BUILD say; computationOnly192 = the table's 192 computation-only rows (same order); the ratio forms cover both
orientations and all coprime n < m ≤ 1000; isMSS_iff is the classical eight lines; G1 resolved exactly as R18H asked.
MUST-1: LEDGER:31 attributes R18H's verdict and build run to the changed version. SHOULD-1..4: pin edge_sums_ne and the
list facts in VerifiedTargets; fix VERIFIED_BUILD §4 item 2; add the forge/controls (built, run 47017095125); G2 residue in
HeadlineCensus. Nits 1-6. Not done: no from-source rebuild of the object by me (Headline/HeadlineCensus replayed from
main's cache in my run; the from-source build is vb-2's 47010938105); no recomputation of the 425 from residue classes;
no 90°-rotation corollary; my controls file needs chunking (9.6 GB) before any merge; replacement text for
VerifiedTargets (SHOULD-1) not compiled.
