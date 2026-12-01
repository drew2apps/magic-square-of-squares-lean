> Integrator's note (i18, run 18; an AI model, not read by a person): the report of R18H, the separate hostile Lean review of build agent K11's `lean_rank/LeanRank/Headline.lean`, `HeadlineCensus.lean` and the census capstone (an AI agent that took no part in the build and wrote its verdicts before reading the builder's report), copied unedited from the conductor's reports folder (`reports/r18h.md`, Final of 20:20 UTC 30 November 2026). Verdict: no claim of K11's Headline files fails; gaps G1–G8 (wording and completeness; no theorem fails, no count changes). All eight were applied in run 18 by i18 with the review's replacement text: G1 `bh_df` and `edge_sums_ne` (its `R18hControls`) are now in `HeadlineCensus.lean` (with a wrapper `Headline.edge_sums_ne`), and `census_capstone_ratio` no longer has the hypothesis `hne` (its control likewise); its `capstone_needs_more_than_bd` is in `HeadlineCensus.lean` as a control; G4 `Headline.computationOnly192_facts` is the review's `computationOnly192_facts'`; G5 `scripts/check_counts.py` strips comments before reading the lists (the review's decoy is among its negative tests); G2, G3, G6, G7, G8 the docstrings, `LEDGER.md` and `README.md`; its forge file is `lean_rank/scripts/R18hForge.lean` (G8 rewritten for the new signature of `census_capstone_ratio`, so the lines listed in `ci.yml` differ from the review's). Its other controls (`computationOnly192_eq_filter`, `exceptions1000_nodup`, `exceptions_nodup`, `lean_census_count`, `computationOnly192_ordered`, `antidiag_needed`) and its scripts (`lists.py`, `table_cmp.py`, `mutate_counts.py`, under `/home/claude/conductor/r18h/`, outside the repository) are not in the repository. The two GitHub runs it reports as failures (46493701634, 46498357547: exit 143 inside `lake build`, no Lean error) led to the CI changes of run 18 (`CHANGES.md`, 0.8.1).

Written by an AI model (r18h), not read by a person.

# R18H: separate hostile review of K11's `Headline.lean` and the census capstone

Started: Mon Nov 30 19:08 UTC 2026. Tree under review: `/home/claude/conductor/int18_k11` (branch `run18_k11`, head aa7ddb1),
read-only. Scratch: `/home/claude/conductor/r18h/`. `reports/k11.md` not read before the verdicts.

## Log
- 19:08 UTC: read briefs (r18h, COMMON17, LEAN17), method model r17l; started report.
- 19:08–19:12 UTC: read `Headline.lean`, `HeadlineCensus.lean`, `HeadlineForge.lean`, K11's `check_counts.py` diff,
  README/MAP/LEDGER rows, CI diffs; `Defs.lean` (`IsMagic`, `IsMSS`), `G1Census1000.lean:233` (`ratio_ne_of_le_1000`),
  `CoverDescentTable.lean:827-870` (`exceptions` = `exceptions1000.filter (∉ ratios)`, `ratio_ne_of_le_1000_descent`),
  the nine `…_abs`/`…_abs_rev` statements, `CensusRows.ratiosAll`, `censusClosureRatios`, `CensusRowsCensus` helpers.
- 19:12 UTC: `r18h/lists.py` (own extractor of the Lean lists, recomputation): 425/119/306 distinct; 114 of the 306 in
  leanClosed (9 + 6 + 99, pairwise disjoint); the other 192 = `computationOnly192`, same set and same order;
  all pairs of every list coprime with `0 < n < m`; 304,191 coprime pairs `1 ≤ n < m ≤ 1000`. `r18h/table_cmp.py`:
  `docs/CENSUS_TABLE.md` (run18_d18, 81fd70b) has 425 rows = `exceptions1000` in order; its 192 "computation only" rows
  = `computationOnly192` (same order), "Lean" column empty exactly on those rows.
- 19:13 UTC: grep of Headline*, HeadlineForge and all of `lean_rank/LeanRank/*.lean`, `MagicSquareOfSquares/*.lean`
  for sorry/axiom/native_decide/implemented_by/extern/unsafe/opaque/debug/ofReduceBool/csimp/run_cmd: hits only in
  comments ("No `native_decide`"). No `set_option` in the Headline files. Searched every `theorem/def` named with a
  pair of the 192 (either order) in both libraries: none.
- 19:14 UTC: observation: the ratio 1:1 (`|b + d| = |h + f|`) is impossible for nine distinct squares (two lines of
  algebra from `b² + h² = d² + f²`); writing it as a Lean control (`R18hControls.edge_sums_ne`).
- 19:15 UTC: checked that the Mac's mirror of main (44bf07b) equals K11's tree on every `.lean/.toml/.json/lean-toolchain`
  file outside K11's five (aggregate sha256 4724ca1d… on both sides), so "mirror + my tarball" = K11's tree.
  Wrote `lean_rank/LeanRank/R18hControls.lean` (must compile) and `lean_rank/scripts/R18hForge.lean` (G1–G14, must fail
  at 14 17 20 23 28 31 34 40 46 52 58 62 65 67) in my copy `/home/claude/conductor/r18h/tree` (git archive of aa7ddb1).
- 19:17–19:20 UTC: started on GitHub **r18h-ctl** (`r18h_1.tgz`, sha256 7d4669ce…: K11's five files + my two; rank job, full mode,
  `.lean-ci/run` = HeadlineForge, R18hForge) and **r18h-fresh** (`r18h_2.tgz`, sha256 99a5b075…: all 78 `lean_rank/LeanRank`
  and 77 `MagicSquareOfSquares` modules with one comment line appended so nothing is replayed from the cache; targets
  `LeanRank.Headline`, `LeanRank.R18hControls`; same forges).
- 19:25 UTC: `r18h/mutate_counts.py`: K11's `check_headline` refuses 9 of 9 mutated `HeadlineCensus.lean` (a pair moved
  between `nineRatios` and the list, both ways; a reversed pair; a non-census pair; a duplicate; a cover-descent pair; a
  CensusRows pair; a wrong length theorem; a list defined by an expression) and accepts the unchanged file and a reordered
  one. It also accepts a decoy (the right list inside a `/- … -/` comment, a list without (15, 8) in the code): the parser
  reads the first textual `def computationOnly192`, comments included. Harmless for the capstone (the Lean
  `exceptions_cover` refuses such a list: H1), but the Python check is not a second guard against it.
  `check_counts.py` on my copy of K11's tree: OK (425/425/0; 233 Lean, 192 computation only; negative tests 35 of 35).
- 19:34 UTC: **r18h-ctl, first attempt: failure, not of the code**: run 46493701634, rank job killed after 940 s with
  "Process completed with exit code 143" (SIGTERM) inside `lake build`, no artifacts uploaded; the cache restored was main's
  of 1389045 (run 16), not 44bf07b, so most of run 17's modules were compiled. Restarted unchanged at 19:42 UTC.
- 19:41 UTC: **r18h-fresh: success** (GitHub run 46494062901, rank job 1267 s; `lake build LeanRank.Headline
  LeanRank.R18hControls`: exit 0, 1110 s; 89 `LeanRank`/`MagicSquareOfSquares` modules "Built", 0 "Replayed", i.e. the whole
  import closure compiled from source with the marker line). Every `#print axioms` line of `Headline.lean` (17),
  `HeadlineCensus.lean` (18) and `R18hControls.lean` (11) answered with ⊆ {propext, Classical.choice, Quot.sound}
  (`isMSS_iff`: [propext]; four list facts `computationOnly192_length`, `_nodup`, my `exceptions1000_nodup`,
  `computationOnly192_ordered`: no axioms); 1499 of 1604 lines answered (targets mode), 0 non-standard, no `sorry`.
  `HeadlineForge.lean`: exit 1, errors at 18 25 32 35 38 41 44 48 52 56 62 65 (= its header and ci.yml's spec), each for the
  stated reason (`decide` proved the proposition false, or the kernel refused `decide … = true`; H11 a type mismatch).
  `R18hForge.lean`: exit 1, errors at 14 17 20 23 28 31 34 40 46 52 58 62 65 67 (= its header), each for the stated reason
  (G1–G4, G6, G7, G13 decided false; G5, G8–G12 type mismatches at the argument named; G14 "unsolved goals, case anti ⊢ False").
- 19:50 UTC: added to my controls `computationOnly192_facts'` (the proposed replacement for `Headline.computationOnly192_facts`,
  with `Nodup` and the cover); started **r18h-ctl2** (`r18h_3.tgz`, sha256 e9b1f697…; targets `LeanRank.R18hControls`).
- 19:57 UTC: **r18h-ctl, second attempt: failure again, same way** (run 46498357547; rank job killed in `lake build` after
  790 s, exit code 143, no artifacts). K11's full-mode run 46487483209 restored the same cache (1389045) and passed (lake
  build 922 s); the difference is my `R18hControls.lean` built in full mode beside the other modules (in targets mode it
  built in 44 s). A runner fault (memory, or the "shutdown signal" K11's own full-mode run k11-2 met, read later), not a Lean
  error and not K11's code. Started **r18h-full** (`r18h_4.tgz`, sha256 05fb928e…: K11's five files + `R18hForge.lean`,
  without my controls; full rank mode, every ci.yml check, `.lean-ci/run` both forges) at 20:01 UTC.
- 20:04 UTC: **r18h-ctl2: success** (run 46499154668; `lake build LeanRank.R18hControls` 656 s; 1500 of 1605 lines
  answered, 0 non-standard). `R18hControls.computationOnly192_facts'` (the G4 replacement) compiles, standard axioms; the
  other eleven controls as in r18h-fresh. Verdicts below written; now reading `reports/k11.md`.
- 20:18 UTC: **r18h-full: success** (run 46501434221; K11's five files + my forge on main 44bf07b; rank job full mode:
  `lake build` exit 0 in 711 s, 18536 jobs, 1593 of 1593 `#print axioms` lines answered, 0 non-standard, `hard.txt`
  empty, every check and forge of main's `lean-ci.yml` passed (179 s); `HeadlineForge` at its 12 lines, `R18hForge` at
  its 14). An independent replay of K11's final run 46487483209.

## Verdicts (written before reading `reports/k11.md`)

Trusted base for every verdict: the Lean v4.36.0 kernel, Mathlib v4.36.0, M. Stoll's `EllipticCurves` 2164fb5 (the
`lean_rank` toolchain, `lean_rank/lakefile.toml`, `lean-toolchain`), and the main-library modules that `lean_rank`
compiles from the same source (`srcDir = ".."`). "Kernel-checked" = compiled in the GitHub rank job with every
`#print axioms` line answered ⊆ {propext, Classical.choice, Quot.sound}; here run **46494062901** (r18h-fresh: the whole
import closure of `Headline` and of my controls compiled from source, nothing replayed).

### V1. `isMSS_iff` and `Distinct` — **holds**
Plain statement: for integers `a, …, i, T`, `IsMSS a b c d e f g h i T` holds iff
`a²+b²+c² = d²+e²+f² = g²+h²+i² = a²+d²+g² = b²+e²+h² = c²+f²+i² = a²+e²+i² = c²+e²+g² = T`
(three rows, three columns, the diagonal `a e i`, the anti-diagonal `c e g`). Read against `Defs.lean:30-45`
(`IsMagic`, eight fields, `IsMSS` = `IsMagic` of the squares). Nothing is hidden in `T`: it is a free integer (that
`T = 3e²` is a consequence, `IsMagic.sum_eq`). Roots of any sign, `0` allowed, no distinctness inside `IsMSS`. Axioms:
`[propext]`. Control `R18hControls.antidiag_needed`: the roots `1 0 0 / 0 0 1 / 0 1 0`, `T = 1`, satisfy the other
seven lines (`seven_lines_hold`) and are refused; forge G14 (`IsMSS 1 0 0 0 0 1 0 1 0 1`) fails with "case anti ⊢ False".
`Distinct a … i := [a², b², …, i²].Nodup` (core `List.Nodup`, an `abbrev`) = the nine entries pairwise distinct: the
right reading of "nine distinct squares". It is stronger than what the main library's census theorems assume
(`b ≠ d`, `h + f ≠ 0`) and the capstone needs more than those: `R18hControls.capstone_needs_more_than_bd` proves the
capstone *false* with `Nodup` replaced by `b² ≠ d² ∧ h² ≠ f²` (which give `b ≠ d`, `b + d ≠ 0`, `h ≠ f`, `h + f ≠ 0`):
the square `53 73 17 / 17 53 73 / 73 −17 53` (ratio `45 : 28`, a pair closed in Lean); forge G11 refused.

### V2. The census ratio of `census_capstone` / `census_capstone_ratio` against the census — **holds, gap G1**
`census_capstone`, plain: let `a, …, i, T` be integers forming a magic square of squares (V1) with nine distinct
entries, and `m, n` natural numbers with `n < m ≤ 1000`, `gcd(m, n) = 1`, and `|b + d|·n = |h + f|·m` or
`|h + f|·n = |b + d|·m`. Then `(m, n) ∈ computationOnly192`. No other hypothesis.
`census_capstone_ratio`, plain: with `u = |b + d|`, `v = |h + f|`, `k = gcd(u, v)`: if `u ≠ v` and `max(u,v)/k ≤ 1000`,
then `(max(u,v)/k, min(u,v)/k) ∈ computationOnly192`.
The census's ratio (`README.md:22`, `docs/CENSUS_TABLE.md` "How to read a row") is `|b + d| : |h + f|` in lowest terms,
listed as `m : n` with `1 ≤ n < m ≤ 1000`, either order: exactly `hr` with `hcop` and `hnm`. The cases asked about:
* `n = 0` (then `m = 1` by coprimality): needs `h + f = 0` or `b + d = 0`; excluded inside the proof by distinctness
  (`facts_of_nodup`: `b² ≠ d²`, `h² ≠ f²`), not by a hypothesis. `b = d`: likewise excluded (`b² = d²`).
* `m = n` / the ratio `1 : 1`: not covered by `census_capstone` (`n < m`), and `census_capstone_ratio` assumes `u ≠ v`
  (`hne`). **G1:** this hypothesis is redundant: with nine distinct squares `|b + d| ≠ |h + f|` always
  (`R18hControls.edge_sums_ne`, kernel-checked: `b² + h² = d² + f²` and `b + d = ±(h + f) ≠ 0` force `b = ±f`). So
  `R18hControls.census_capstone_ratio_all` (no hypothesis but `max(u,v)/k ≤ 1000`) holds, and **every** magic square of
  nine distinct squares whose census ratio has `m ≤ 1000` is covered. The docstring "Nothing is claimed … for
  `|b + d| = |h + f|`" says less than is true (an understatement, not an error).
* Lowest terms: `census_capstone` takes `m, n` coprime; `census_capstone_ratio` divides by the gcd. Forge G8 (the
  undivided pair) refused at `hm`; G9 (`(n, m)` for `n < m`) refused at `hnm`; G10 (`|b + h| : |d + f|`) refused at `hr`.
  `computationOnly192_ordered`: every pair has `0 < n < m ≤ 1000`, coprime.
(Observation, not a gap: the other pairing of edges, `(d + h) : (b + f)`, is the census ratio of the square turned
through 90°, so the capstone constrains it too; not stated.)

### V3. The nine `no_mss_ratio_m_n` — **hold**
Plain (each): with `IsMSS` and `Distinct`, `|b + d|·n ≠ |h + f|·m` and `|h + f|·n ≠ |b + d|·m`, for `(m, n)` =
(195,28), (223,167), (991,263), (627,364), (719,161), (440,279), (861,620), (609,200), (809,409). Each is the pair
`⟨…_abs hs hd, …_abs_rev hs hd⟩` of the existing theorems with the same two hypotheses (no weakening: `Distinct` is
the same `Nodup` list; the type checker accepts each conjunction against its stated type). My script checked that each
name's numbers are the numbers in its statement and in the theorems it cites (9 of 9). The cited theorems are the
unconditional ones (`NoMSS861Final`, `NoMSS809Closed` discharge `hrank` by `Descent861.finrank_E861`,
`Descent809.finrank_E809`); `#print axioms` standard for all nine (run 46494062901). Forge G12 (`no_mss_ratio_991_263`
read for 991 : 236) refused; K11's H11 likewise.

### V4. The three family wrappers — **hold, gap G2 (wording)**
`no_mss_censusClosure` = `census_form_of_signed (CensusClosureMSS.no_mss_census p hp)`, same hypotheses as
`no_mss_census`; `no_mss_censusRows` = `CensusRowsCensus.no_mss_rows_census` verbatim. `no_mss_coverDescent` is the
census form of the main library's `IsMSS.ratio_ne_of_le_1000_descent`, which is the **congruence census**
(`ratio_ne_of_le_1000`, outside the 425) **plus** the cover descent (`ratio_ne_of_coverDescent`, 119 of the 425), and
which assumes only `b ≠ d`, `h + f ≠ 0` and states the signed form. **G2:** its docstring ("The main library's
descent") names only the descent, and does not say that the census form assumes nine distinct squares where the
main-library theorems need less. `census_form_of_signed` (negate `h, f`; turn through 180°) is correct: it applies the
signed exclusion to `(a,b,c,d,e,−f,g,−h,i)` and to `(i,h,g,f,e,d,c,b,a)`, both again magic squares of distinct squares
(`isMSS_neg_hf`, `nodup_neg_hf`, `isMSS_rot180`, `nodup_rot180`).

### V5. The decidable checks — **hold, gaps G3, G4**
Each check states what its docstring says (read against the statements; all `decide +kernel`, kernel-checked in run
46494062901): `computationOnly192_length` (192), `_nodup`, `_census` (each in `G1.exceptions1000`), `_disjoint` (none in
`CoverDescent.ratios`, `nineRatios`, `censusClosureRatios`, `CensusRows.ratiosAll`), `_not_leanClosed`,
`exceptions_cover` (every pair of `CoverDescent.exceptions` in `leanClosed` or in the list), `exceptions_leanClosed_length`
(114). My controls add: `computationOnly192_eq_filter` (the list *is*, entry for entry, `CoverDescent.exceptions`
filtered by `∉ leanClosed`), `exceptions1000_nodup`, `exceptions_nodup` (so 425, 306, 114 count distinct pairs; K11's
files do not prove this), `lean_census_count` (233 census pairs in `CoverDescent.ratios ∪ leanClosed`).
*Could the lists be wrong while the checks pass?* Not in a way that makes the capstone false. The cover is checked
against `CoverDescent.exceptions = exceptions1000.filter (∉ CoverDescent.ratios)`, i.e. against the very lists over
which the main library's exclusions are proved (`ratio_ne_of_le_1000` for everything outside `exceptions1000`,
`ratio_ne_of_coverDescent` for `ratios`), and every pair of `leanClosed` is excluded by a theorem (`no_mss_leanClosed`).
So the capstone's truth rests on Lean alone; a wrong list could only make it fail to compile (forges H1–H3, H8–H10,
G1–G7). What *is* single-sourced: the census's 425 (`docs/CENSUS_TABLE.md` and `check_counts.py` read them from
`G1Census1000.lean`) and the "computation only" label (`check_counts.py` defines it as "not in the Lean lists"), so the
Python comparison re-derives the same partition; it is a consistency check, not an independent one.
**G3:** "the 192 census pairs that no Lean theorem excludes" (`HeadlineCensus.lean:133`, LEDGER row) is a claim about all
Lean theorems, which no check makes; it holds for the lists combined. I searched every `theorem/def/lemma/abbrev` of
`MagicSquareOfSquares/`, `lean_rank/LeanRank/`, `scripts/`, `lean_rank/scripts/` whose name carries a pair of the 192
(either order): none. Wording fix below.
**G4:** `Headline.computationOnly192_facts` (the reader's summary of the list) omits `Nodup` and the cover, so "192
census pairs" there rests on `length = 192` alone; proposed replacement `computationOnly192_facts'` compiles (r18h-ctl2).

### V6. `computationOnly192` against `docs/CENSUS_TABLE.md` (run18_d18) and `check_counts.py` — **holds, gap G5**
`r18h/table_cmp.py`: the table's 425 rows are `exceptions1000` in order; its 192 "computation only" rows are exactly
`computationOnly192`, in the same order; the "Lean" column is "—" exactly on those rows. `r18h/lists.py` (my own
parse of the Lean lists): the 306 minus `leanClosed` = the 192 (same order); 114 = 9 + 6 + 99, pairwise disjoint;
`ratiosAll` has 144 pairs, 125 census pairs (26 also in `CoverDescent.ratios`), 19 with `m > 1000`.
`check_counts.py` (K11's `check_headline`): OK on the tree; refuses my 9 mutations (a pair moved between the nine and
the list in either direction, reversed, non-census, duplicate, cover-descent pair, CensusRows pair, wrong length theorem,
list as an expression). **G5:** it accepts a decoy with the right list in a `/- … -/` comment and a wrong list in the
code (`lean_list` reads the first textual `def computationOnly192`). The Lean checks refuse such a list; the Python check
should strip comments (code below).

### V7. Forbidden constructs, build from source, forges — **holds**
Grep (V0 log, 19:13 UTC): no `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `debug`,
`ofReduceBool`, `csimp`, `run_cmd` in `Headline.lean`, `HeadlineCensus.lean`, `HeadlineForge.lean` (and none outside
comments in all of `lean_rank/LeanRank/`, `MagicSquareOfSquares/`); no `set_option` in the Headline files.
Build from source: run 46494062901 (above: the import closure, 89 modules, compiled with nothing replayed); full mode
with every check and forge of `lean-ci.yml`: run 46501434221 (1593/1593 lines answered). K11's `HeadlineForge.lean` fails at its 12 lines for its stated reasons;
my `R18hForge.lean` (G1 a pair of the nine moved into the list; G2 a CensusClosure pair; G3 a CensusRows pair; G4 a
cover-descent pair; G5 (15, 8) moved the other way, into `leanClosed`; G6 a non-census pair; G7 a duplicate; G8 a ratio
not in lowest terms; G9 the wrong order; G10 a wrong pairing of edges; G11 `Nodup` dropped; G12 a uniform name read
for another ratio; G13 a wrong count; G14 seven lines taken for `IsMSS`) fails at its 14 lines, each for its reason.

## Gaps, with file:line and exact replacement text

All are wording or completeness gaps; no theorem fails, no count changes.

**G1 (the ratio 1 : 1; `Headline.lean:38-39`, `:138-146`; `HeadlineCensus.lean:238-246`).** Add to
`HeadlineCensus.lean` the two theorems of `lean_rank/LeanRank/R18hControls.lean` (`/home/claude/conductor/r18h/tree`),
`bh_df` and `edge_sums_ne` (kernel-checked, standard axioms, run 46494062901), and either drop `hne` from
`census_capstone_ratio` (body: `census_capstone_ratio_all`'s) or add `census_capstone_ratio_all` beside it. Then replace
`Headline.lean:38-39`
> Nothing is claimed for ratios with `m > 1000`, nor for `|b + d| = |h + f|` (the ratio `1 : 1`, which the census does not list).

by
> Nothing is claimed for ratios with `m > 1000`. The ratio `1 : 1` (`|b + d| = |h + f|`, not a census pair) cannot occur
> with nine distinct squares (`edge_sums_ne`: since `b² + h² = d² + f²`, it forces `b = ±f`), so every magic square of
> nine distinct squares whose census ratio has `m ≤ 1000` is covered (`census_capstone_ratio`).

If the theorem is not added, replace it instead by
> Nothing is claimed for ratios with `m > 1000`. The ratio `1 : 1` (`|b + d| = |h + f|`, not a census pair) is left out of
> the statements (`n < m`; `hne`); it cannot occur with nine distinct squares (`b² + h² = d² + f²` forces `b = ±f`), but
> that is not stated in Lean here.

**G2 (`Headline.lean:110`).** Replace the docstring of `no_mss_coverDescent` by
> /-- **The main library's census, in the census form**: no ratio `m : n` (coprime, `1 ≤ n < m ≤ 1000`) outside the 306
> pairs of `CoverDescent.exceptions`; by congruences (`IsMSS.ratio_ne_of_le_1000`) outside the 425 census pairs and by
> the cover descent (`IsMSS.ratio_ne_of_coverDescent`) for 119 of them. Those main-library theorems assume only `b ≠ d`
> and `h + f ≠ 0` and state the signed `(b + d)·n ≠ (h + f)·m`; this form assumes nine distinct squares. -/

**G3 ("no Lean theorem excludes").** `HeadlineCensus.lean:133-134`: replace
> /-- **The 192 census pairs that no Lean theorem excludes**: `CoverDescent.exceptions` without `leanClosed`. They are
> closed in the census by computations outside Lean (`LEDGER.md`, tier B). -/

by
> /-- **The 192 census pairs without a Lean exclusion**: `CoverDescent.exceptions` without `leanClosed` (no other Lean
> theorem of the repository names one of them: a search of the declarations, run 18, R18H). They are closed in the census
> by computations outside Lean (`LEDGER.md`, tier B; one row each in `docs/CENSUS_TABLE.md`). -/

and `Headline.lean:30-33` "The remaining 192 (`HeadlineCensus.computationOnly192`) are closed in the census by
computations outside Lean (PARI/GP, Sage, Magma; `LEDGER.md`, tier B)." by
> The remaining 192 (`HeadlineCensus.computationOnly192`) have no Lean exclusion; the census closes them by computations
> outside Lean (PARI/GP, Sage with eclib, Magma, and derivations read by no person; `LEDGER.md`, tier B;
> `docs/CENSUS_TABLE.md`, one row each).

**G4 (`Headline.lean:148-154`).** Replace `computationOnly192_facts` (docstring and statement) by (compiled as
`R18hControls.computationOnly192_facts'`, run of r18h-ctl2 below):
```lean
/-- **The list**: 192 distinct census pairs, none in `CoverDescent.ratios` or in `leanClosed` (the pairs a Lean theorem
of `lean_rank/` excludes), and with `leanClosed` they cover the 306 pairs of `CoverDescent.exceptions` (`decide +kernel`
in `HeadlineCensus`; `scripts/check_counts.py` compares the list with the census data). -/
theorem computationOnly192_facts : HeadlineCensus.computationOnly192.length = 192 ∧
    HeadlineCensus.computationOnly192.Nodup ∧
    (∀ x ∈ HeadlineCensus.computationOnly192, x ∈ G1.exceptions1000 ∧ x ∉ CoverDescent.ratios ∧
      ((x.1 : ℤ), (x.2 : ℤ)) ∉ HeadlineCensus.leanClosed) ∧
    (∀ x ∈ CoverDescent.exceptions, ((x.1 : ℤ), (x.2 : ℤ)) ∈ HeadlineCensus.leanClosed ∨
      x ∈ HeadlineCensus.computationOnly192) :=
  ⟨HeadlineCensus.computationOnly192_length, HeadlineCensus.computationOnly192_nodup,
    fun x hx => ⟨HeadlineCensus.computationOnly192_census x hx, (HeadlineCensus.computationOnly192_disjoint x hx).1,
      HeadlineCensus.computationOnly192_not_leanClosed x hx⟩, HeadlineCensus.exceptions_cover⟩
```

**G5 (`scripts/check_counts.py:248`, `:259`).** Add after `lean_list` (line 91):
```python
def strip_comments(text):
    """Lean source without its block comments `/- … -/` (docstrings included) and its line comments `-- …`."""
    return re.sub(r'--[^\n]*', '', re.sub(r'/-.*?-/', '', text, flags=re.S))
```
and in `check_headline` read `lst = lean_list(strip_comments(text), 'computationOnly192')` and
`nl = lean_list(strip_comments(text), 'nineRatios')`; add the decoy of `r18h/mutate_counts.py` to `hmut`.

**G6 (trusted base; `Headline.lean:22-24`, `:41-44`).** Replace "`lean_rank/` compiles `Defs.lean` and the other
main-library modules it uses from the same source files (`srcDir = ".."` in `lean_rank/lakefile.toml`), so every
theorem below is about the main library's `IsMSS`, not a copy of it; no script or other program links the two
libraries." by
> `lean_rank/` compiles `Defs.lean` and the other main-library modules it uses from the same source files
> (`srcDir = ".."` in `lean_rank/lakefile.toml`) with its own toolchain (Lean v4.36.0, Mathlib v4.36.0; the main library
> is built with Lean v4.33.1), so every theorem below is about the same definition `IsMSS`, compiled a second time, not a
> copy of it; no script or other program links the two libraries.

and, after "… use the standard axioms only (`propext`, `Classical.choice`, `Quot.sound`; the `#print axioms` lines at
the end).", add
> What must be trusted: the Lean v4.36.0 kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` at 2164fb5 (pinned in
> `lean_rank/lakefile.toml`). The kernel checks proofs, not that a statement says what is meant: read `isMSS_iff`,
> `Distinct` and the statement of `census_capstone` against the problem.

**G7 (`LEDGER.md:28`).** Replace the row's first cell from "**the census in Lean** (`census_capstone`): …" to its end by
> **the census reduced in Lean to 192 pairs** (`census_capstone`): if a 3×3 magic square of nine distinct squares has
> edge ratio `|b + d| : |h + f|` equal to `m : n` or `n : m`, coprime, `n < m ≤ 1000`, then `(m, n)` is one of the 192
> pairs of `computationOnly192`. Of the 425 census pairs, 233 have a Lean exclusion (119 by the cover descent; 114 by the
> nine, `no_mss_census` and `no_mss_rows_census`) and these 192 do not; the census closes them by computations outside
> Lean (tier B). The list is checked by `decide +kernel` (192 distinct census pairs, disjoint from every Lean-closed list,
> covering with `leanClosed` the 306 pairs the cover descent leaves) and by `scripts/check_counts.py` against the census data

and its second cell's "not reviewed by a separate agent" by
> separate review R18H (run 18; `reports/r18h.md`): holds, wording gaps G1–G7 (import closure rebuilt from source on
> GitHub, run 46494062901)

**G8 (`README.md:27`, `Headline.lean:130`).** "the census in Lean:" may be read as "all 425 closed in Lean". README:
replace "the census in Lean: if a magic square of nine distinct squares has edge ratio `m : n` (lowest terms, either
order, `n < m ≤ 1000`)" by
> the census reduced in Lean to 192 pairs: if a magic square of nine distinct squares has edge ratio
> `|b + d| : |h + f| = m : n` (lowest terms, either order, `n < m ≤ 1000`)

and `Headline.lean:130` "**The census in Lean.**" by "**The census, reduced in Lean to 192 pairs.**"

## After reading `reports/k11.md` (20:05 UTC, after the verdicts above)
- K11's statements (its "Exact statements") are the ones I reviewed; nothing in the report claims more than V1–V7.
- K11 knew the substance of G1 and G3 ("Nothing for … |b + d| = |h + f| … `census_capstone_ratio` needs `hne` for that
  reason"; "'closed by computation only' is a statement about which Lean theorems exist") but the first is an
  understatement (the case is impossible, `edge_sums_ne`) and the second is not in the Lean docstrings a reader sees.
- K11's own full-mode run k11-2 (46483690639) lost its rank job to "The runner has received a shutdown signal" in
  `lake build`; my r18h-ctl failures (exit 143 in `lake build`, no artifacts) look the same: a runner fault in long
  full-mode builds with the run-16 cache, not a Lean error. My controls compiled in two targets-mode runs.
- K11's point that no single Lean theorem goes from formal-conjectures' `OpenStatement` (main library, v4.33.1) to the
  capstone (v4.36.0) stands; `isMSS_iff` makes `IsMSS` readable on its own, so the capstone does not depend on that step.

## Files (all under `/home/claude/conductor/r18h/`, not in any repository; nothing committed, pushed or published)
- `lists.py` (own parse of the Lean lists and recomputation), `lists.json`, `table_cmp.py` (`docs/CENSUS_TABLE.md` of
  run18_d18 against the list), `mutate_counts.py` (mutation tests of `check_headline`).
- `tree/` = `git archive aa7ddb1` of K11's branch plus `lean_rank/LeanRank/R18hControls.lean` (12 theorems, each with
  its `#print axioms` line in the file; review scratch, to be merged only if G1/G4 are adopted, then as part of
  `HeadlineCensus`/`Headline`) and `lean_rank/scripts/R18hForge.lean` (G1–G14, must fail at
  14 17 20 23 28 31 34 40 46 52 58 62 65 67; can be added to the rank forge loop as
  `'R18hForge:14 17 20 23 28 31 34 40 46 52 58 62 65 67'` if the integrator wants it).
- Tarballs `/mnt/user-data/outputs/r18h_1.tgz` … `r18h_4.tgz`. GitHub runs: 46494062901 (fresh, success),
  46499154668 (controls incl. `computationOnly192_facts'`, success), 46501434221 (full mode, success),
  46493701634 and 46498357547 (full mode with my controls: runner killed `lake build`, exit 143, no Lean error).

## Final
20:20 UTC. **No claim of K11's Headline files fails.** `isMSS_iff` is the 3×3 magic square of squares (eight lines, free
`T`); `Distinct` (`Nodup` of the nine squares) is the right distinctness; `census_capstone` / `census_capstone_ratio`
use the census's ratio (`|b + d| : |h + f|`, lowest terms, either order, `n < m ≤ 1000`; `n = 0` and `b = d` excluded
inside the proof); the nine `no_mss_ratio_*` are exactly the existing `…_abs`/`…_abs_rev`, right numbers, both orders;
the family wrappers are the existing theorems in the census form; the `decide +kernel` checks check what they say, and
the capstone's truth rests on Lean alone (the cover is against the lists the main-library exclusions are proved over);
`computationOnly192` = the 192 "computation only" rows of `docs/CENSUS_TABLE.md` = `check_counts.py`'s set. Built from
source on GitHub (import closure, nothing replayed) and in full mode; standard axioms only; K11's forges and my 14 fail
for their stated reasons. Gaps (wording/completeness, replacement text above): G1 the ratio 1 : 1 is impossible
(`edge_sums_ne`, kernel-checked) so `hne` is redundant; G2 the cover-descent wrapper's docstring; G3 "no Lean theorem
excludes" is a claim no check makes (a declaration search found none); G4 `computationOnly192_facts` omits `Nodup` and
the cover (replacement compiled); G5 `check_counts.py` reads a list inside a comment; G6 trusted base not in the header;
G7 LEDGER row wording and "not reviewed"; G8 "the census in Lean" may be read as all 425. Not done: no rotation-by-90°
form of the capstone; no independent recomputation of the 425 (main-library census, reviewed earlier).
