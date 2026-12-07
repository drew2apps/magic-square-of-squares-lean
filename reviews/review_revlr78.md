<!-- Written by an AI model (REV-LR78, hostile referee), not read by a person. -->
> Integrator's note (INT33, release 0.9.1; written with Claude (an AI model)): the report of REV-LR78, the separate
> hostile Lean review of build agent LR78's 60 census rows by 4-descents (`lean_rank/LeanRank/QF78/`), as the reviewer
> wrote it (6 December 2026), kept as the record. Its paths are those of the reviewer's scratch space: `revlr78/py/`
> and its outputs are in [reviews/checks/revlr78/](checks/revlr78/README.md) (what was left out: its README). Its
> must-fix items M1–M5 were applied in 0.9.1 (`CHANGES.md`, 0.9.1; M4's hand-off was solved another way: the job
> `census` of `.github/workflows/qf78.yml` compiles Census against the parts' `.olean` files without Lake's up-to-date
> check); of its should-fix items, S1 (the recursive scan of check_counts.py) and S4 (the match with
> `closing_curves_192.tsv` checked by check_counts.py) were applied, S2 (a note per row in the generated TSVs) and S3
> (renaming the isogeny classes' `finrank`) were not (the Lean files are LR78's, byte for byte).

# REV-LR78: hostile Lean review of the 60 QF78 census rows

Referee: REV-LR78 (an AI model). Started 14:35 UTC 6 Dec 2026. Hard stop 20:30 UTC.
Package reviewed: /home/claude/conductor/lr78/release091/ and lr78/lean/, lr78/logs/mac/, base int26 (0.9.0).
Scratch: /home/claude/conductor/revlr78/. Nothing pushed or sent.

## Progress log (appended as I go)

- ~14:38 Read brief, ledger_row.md, Leaf/Tree/Map/Coset/Assembly/Gen/Fast, Census, Rows1, C49_31.
  - `finrank_eq_zero_of_sha` (Assembly.lean:292) is a genuine argument: every rational point's descent class is
    proved (via the pre-existing `descent_gen`, `XCert.good_of_check`, `RCert.good_of_classOK`) to lie in `c.good`;
    each class of `c.good` is in `tor` or is `ξ·τ` (integer square witnesses) with `ξ ∈ reps`, `NoPt ξ`; the image of
    `Ψ∘μ` is a subgroup, so a point of class `ξ·τ` gives one of class `ξ`, refuted by `not_mem_range`; hence
    `#range μ ≤ #tor ≤ 4`, and Stoll's `card_range_μ` (`#range μ = 2^finrank · #E[2]`, under `IsAddFG`, supplied by
    `fg_point_of_numberField`) with `#E[2] = 4` gives `finrank = 0`. The Selmer group is NOT assumed: `c.good` is only
    a superset certified by local tests; completeness is proved, not assumed.
  - Stoll's `card_range_μ` statement checked in the local copy of EllipticCurves at 2164fb5
    (/home/claude/ext/EllipticCurves, SelmerGroup.lean:967).
  - Full build log r47_full: 320 QF78 modules "Replayed", 2499 axiom lines, union of axioms = {propext,
    Classical.choice, Quot.sound}; no sorry/error lines.
- ~14:41 Provenance: the Mac tarball of the full build (q78/q78_46.tgz, sha256 1c3168e6…) staged and unpacked:
  its `lean_rank/LeanRank/QF78/` (320 files) and the 3 forge scripts are byte-identical to lr78/lean; the rest of
  the tree (MagicSquareOfSquares, scripts, lean_rank/LeanRank outside QF78, lakefile, manifest, toolchain) is
  identical to int31 @ 5322aec; lean_rank and .github of 5322aec are identical to int26 HEAD (963da59).
- ~14:42 Independent recount (revlr78/py/match60.py, reading HeadlineCensus.lean, closing_curves_192.tsv and the
  Rows*.lean `ratios` lists as data):
  - computationOnly192 = the 192 pairs of closing_curves_192.tsv; per pair: 94 DM three curves, 18 DM F0 F8 GL,
    2 four points, 60 "rank 0 (ellrank)", 18 "rank 0 (L-value)" (so 78 rank 0 = 60 + 18).
  - ratiosQF78: 72 distinct coprime pairs, 60 with m ≤ 1000, ALL 60 = exactly the 60 "rank 0 (ellrank)" pairs
    (none of the 18 L-value pairs); 12 with m > 1000 = the 5 classes 1103:529, 1279:47, 1289:223, 1319:679, 1687:23
    and 7 partners (1031:217, 1057:593, 1081:119, 1153:457, 1169:431, 1343:113, 1447:457) of classes ≤ 1000.
  - 36 classes; every `Rows<B>.finrank_m_n` is on `curve (-m⁴) (-n⁴)`; each census ratio is a class (31) or the
    partner (m+n):(m−n)/gcd of a class (29); every class is used.
  - Note: for those 29 partner rows closing_curves_192.tsv records a DIFFERENT closing curve (the row's own `w*K`
    curve, run = the pair itself); the Lean route is the partner's `w·f0·f8` curve + the repository's
    `CensusClosure.ratio_ne_partner`. Valid, but the TSV note proposed in census_changes should say so.
  - Wording error: the ledger row says rank 0 "comes back along the isogeny (the repository's `isog_chain1`)".
    `isog_chain1` is a Python generator function (lean_rank/scripts/gen_census_closure_rows.py:479), not a Lean
    theorem. The Lean step is `LeanRank.RankZeroMaps.finite_of_isog` (with `finite_of_finrank`,
    `finrank_eq_zero_of_finite`), e.g. Rows11.lean:171-182.
- ~14:44 PARI 2.17.4 (cypari2, `python3 -I`, revlr78/py/pari36.py → revlr78/pari36.json):
  - `ellrank` on the curve of each Lean descent (`curve c.e₂ c.e₃` of the 36 class files): [0, 0, 2] for all 36, so
    dim Sel₂ = T + r₂ + s = 2 + 0 + 2 = 4, #Sel₂ = 16, Ш[2] ⊇ (ℤ/2)² (the 4-descent is really needed).
  - Lean `c.good`: 16 classes for 34 curves (= #Sel₂ exactly), 24 for 161_127 and 511_449 (a superset; fine:
    `finrank_eq_zero_of_sha` only needs a superset, and `hdec` covers all 24 with 7 resp. 5 reps).
  - `ellrank` on the census curve Y² = X(X+m⁴)(X+n⁴): rank 0 proved for 33; [0, 2, 0] (rank not decided by
    PARI) for 1103_529, 1279_47, 1289_223 — consistent with LR78 doing those on the 2-isogenous curve; for 983_73
    PARI decides rank 0 on the census curve too. For the 4 isogeny classes the Lean curve is exactly
    ((m²+n²)², (m²−n²)²) (checked).
  - `ellanalyticrank` running (revlr78/ana36.log).
- ~14:45 Emulator: revlr78/py/emu.py transcribes Tree.lean `Spec.run` (integer semantics) in Python. It re-checks
  all 16 witnesses of C49_31 `sp2_0` and all 128 of C1279_47 `sp1_0` independently of Lean (all pass), and was
  used to choose forged witnesses that it says do NOT refute.
- 14:47 Forge build 1 queued on the Mac: TAG rlr78, `rank` mode with ONE module target (the QF78 modules are in the
  lean_rank sub-project; the harness's `mod` mode builds only the main library, so `rank TAG TGZ Module` is the
  one-module mode here). Tarball rlr78_1.tgz (sha256 7057d98b…) = 5322aec + lr78/lean overlay + two forged copies
  `RevF49_31.lean` (C49_31 with sp2_0[15] `.tree 41 4` → `.tree 7 4`) and `RevF1279_47.lean` (C1279_47 with
  sp1_0[38] `.tree 71 4` → `.tree 13 4`), namespaces renamed, nothing else changed (diff checked).
  Build 1 = control: unaltered `LeanRank.QF78.C49_31`.
- 14:50 CI pins (item 6): every `uses:` pin of ci_qf78.yml equals a pin already in int26/.github/workflows
  (checkout fbc6f39 v5.1.0, cache/restore caa2961, lean-action ba3fdfe, upload-artifact cf430e0 v7.0.2) except
  `actions/download-artifact@37930b1c2abaa49bbe596cd826c3c89aef350131 # v7.0.0`, which is new to the repository.
  Verified online (read-only `git ls-remote --tags https://github.com/actions/download-artifact`): 37930b1c… is the
  commit of tags `v7` and `v7.0.0` (the only v7 tags). So the pin is correct as of today.
- 14:50 CI timing (Mac module times, q78/builtlines.txt staged read-only; revlr78/py/times.py, latest measured run
  per module; 295 of 320 measured, C624_407's 15 modules and 9 framework modules unmeasured): total 10.8 h; part
  `large` 139 modules, 6.54 h, critical path 2.63 h (the C673_239 chain); part `rest` 189 modules, 4.22 h,
  critical path 0.67 h. LR78's figures are reproduced.
- 14:51 CI gaps found: (a) ci.yml `rank`: the proposal moves the whole lean_rank build out of lean-action (150 min
  budget) into the next step, which has `timeout-minutes: 60` (ci.yml:152) — on a cold or stale cache that step
  would be killed; the proposal does not raise it. (b) check_counts.py's comment scan (C rules) lists
  `lean_rank/LeanRank` with `os.listdir` (check_counts.py:554-560), not recursively: the comments of the 320 QF78
  files (which mention 60 / 78 / 132 / 192) would never be scanned. (c) lean_theorems.py walks recursively
  (os.walk): LEAN_THEOREMS_RANK.md will grow by every QF78 declaration (census_changes does list its regeneration).
- 14:51 Census changes (item 7): files with 233 / 192 / 78 / 114 in count context that census_changes.md does NOT
  list: CITATION.cff (lines 25-26), CONTRIBUTING.md (27, 52, 55, 80, and 155 "The 78 computed rank-0 rows in Lean
  (planned for 0.9.1)"), docs/GLOSSARY.md (40-41: "the 233 / the 192", "114 in lean_rank/", capstone "among the
  192"), docs/RESULTS_INDEX.md (64, 69, 98), scripts/tools/census_table.py (the generator of docs/CENSUS_TABLE.md:
  reads only CensusRowsB*/CensusRowsCensus for the "Lean" tier and stops on 233/192 — must learn the QF78 batches,
  else CENSUS_TABLE.md cannot be regenerated with 293/132 and the rank-0 row 268 | 190 | 78 → 268 | 250 | 18),
  LEDGER.md:409 ("B → A for the 192 … 78 rank 0"; corrected below: LEDGER.md:81 needs no change), README.md:202 ("the other 18 of the
  78"). And the PINNED Lean files keep docstrings that become false: HeadlineCensus.lean:24 "the other 192 …: no
  Lean exclusion", :30 "233 … have a Lean exclusion and 192 do not", :164 "The 192 census pairs without a Lean
  exclusion"; Headline.lean:33-41 ("remaining 192 … have no Lean exclusion", "reduced to the 192 pairs"),
  lean_rank/scripts/VerifiedTargets.lean:26; docs/VERIFIED_BUILD.md quotes them.
- 14:53 Build 1 (control, TAG rlr78, rank mode, target LeanRank.QF78.C49_31): build exit 0 in 307 s;
  my project copy compiled Leaf, Tree, TreeR, Map, Coset, Chunk, Assembly, Fast, Gen and C49_31 itself (20 s)
  from source; 191 axiom lines, C49_31's four lines [propext, Classical.choice, Quot.sound]. Kept as
  r16_k/rlr78/b1.build.txt on the Mac. Build 2 (forged RevF49_31) started.
- Item 3 grep (all 320 modules + 3 forge scripts): no `axiom`/`opaque`/`constant` declaration, `sorry`, `admit`,
  `native_decide`, `implemented_by`, `extern`, `unsafe`, `partial def`, `@[...]` attribute, `attribute`,
  `notation`/`macro`/`syntax`/`elab`, `#eval`/`#exit`/`run_cmd`, `import Lean`, `ofReduceBool`, `Decidable`
  instance. The only options: profiler, Elab.async false, maxHeartbeats 4000000, maxRecDepth 10000 (two BLK
  assemblies). Instances declared: IsElliptic / Fact (Nat.Prime p) / Finite, each proved (by decide, norm_num, the
  card bound). Every first line carries the AI-written header. External imports only LeanRank.{QuadDescent,
  RankZeroNode, RankZeroGenCurve, RankZeroMaps, CensusTorsion, CensusClosure, CensusClosureMSS, HeadlineCensus}.
  All generated data are consumed through `decide +kernel` (kernel evaluation) on Boolean checkers whose soundness
  is a Lean theorem (Spec.run_sound, Spec.runR_sound, checkSc/checkPc/check3c_sound, noPt1c/2c/3c,
  finrank_eq_zero_of_sha). Nothing generated is trusted.
- rows_0_9_1.tsv: all 60 rows' theorem names exist in the sources (script check). Naming hazard (not an error):
  for the 4 isogeny classes `LeanRank.QF78.C983_73.finrank_983_73` is the rank of the 2-ISOGENOUS curve
  (curve 944041537924 923444121600) and `LeanRank.QF78.Rows10.finrank_983_73` the rank of E_{983,73}; the TSV says
  so ("on E2; E1 by Rows10…").
- 14:54 Build 2 (forge A, direct row 49:31; target LeanRank.QF78.RevF49_31 = C49_31 with ONE Spec changed:
  sp2_0[15], class k = −434 of field F2_0 (D = 31) for ξ = (−31, 1), `.tree 41 4` → `.tree 7 4`; 7 is in
  ctx.primes, my emulator says the tree at 7 does not refute this class): build exit 1, exactly one error:
  `RevF49_31.lean:209:2: Tactic decide proved that the proposition checkSc ctx F2_0 sp2_0 = true is false`
  (the theorem chk2_0). Downstream, `#print axioms` of nopt_2 and finrank_49_31 show `sorryAx`, so both the build
  status and the CI axiom check would refuse it. REFUSED as it must be.
- 14:55 Build 3 (forge B, isogeny row 663:616 via E_{1279,47}; target LeanRank.QF78.RevF1279_47 = C1279_47, the
  4-descent on the 2-isogenous curve (2683207802500, 2668753511424), with ONE Spec changed: sp1_0[38], class
  k = 25702 of field F1_0 (D = 42535) for ξ = (1810, −42535), `.tree 71 4` → `.tree 13 4`; 13 is in ctx.primes;
  emulator: does not refute): build exit 1, exactly one error, `RevF1279_47.lean:176:2: (kernel) application type
  mismatch … id (Eq.refl true)` — the kernel's own evaluation of `checkSc ctx F1_0 sp1_0` (chk1_0, by
  `decide +kernel`) is not `true`. nopt_1 and finrank_1279_47 then show `sorryAx`. REFUSED.
  Build 4 (control: unaltered LeanRank.QF78.C1279_47) started.
- lean-action at the pinned commit ba3fdfe (fetched read-only into revlr78/ext/lean-action): its build step runs
  `lake build $BUILD_ARGS` with no flags by default and has an input `build-args`; `leanchecker` and the axiom
  audit inputs default to false; test/lint only run with a driver (lean_rank has none). So `build: false` in ci.yml
  loses nothing but the build itself — and the 150-minute budget (see the gap (a) above).
- 14:56 Build 4 (control: unaltered LeanRank.QF78.C1279_47): build exit 0, Built in 71 s, its four axiom lines
  standard. So in my own project copy the two original certificates pass and the two one-entry forgeries fail at
  the forged check. Build 5 (control: LeanRank.QF78.Rows11, the isogeny transfer `finite_of_isog` for 1103:529 and
  1279:47 and the rows 816:287, 663:616) started.
- CI hand-off risk (item 6): the census job downloads only `lean_rank/.lake/build/lib/lean/LeanRank/QF78/` from the
  two parts. Lake (v4.36) also runs an `irArts` facet per module (the logs show `Ran …:irArts` jobs), whose outputs
  live under `.lake/build/ir/`; if the census job's Lake finds them missing or the traces stale it may rebuild
  QF78 modules (11 h) inside a 100-minute step. The hand-off was never run (the Mac builds are one project copy).
  Not a soundness problem (a failed or timed-out job is not a pass), but the proposal is untested on this point.
- 14:57 Forge files: LR78's forged claims were run as module copies in run 43 (ForgeTest, RowsForgeTest) on
  q78_43.tgz and in run 47 (CensusForgeTest) on q78_45.tgz. I staged q78_43.tgz: its QF78 folder equals the final
  one except Census.lean (added later) and the two test copies, whose bodies (line 2 on) equal
  scripts/QF78Forge.lean and scripts/QF78RowsForge.lean. Error counts in the logs: 12, 83, 3, one per claim
  (lines 29…71 for QF78Forge). So the 12/83/3 refusals hold for the final tree.
- 14:59 Build 5 (control: LeanRank.QF78.Rows11): build exit 0 in 185 s; built RankZeroPoints, RankZeroCensus,
  CensusClosure, CensusClosureMSS, CensusTorsion, C1103_529 (155 s), Rows11 (21 s); all 19 axiom lines of Rows11
  (finrank/points/card/affine/tau/ratio_ne/no_mss for 1103_529 and 1279_47, the partners 816:287 and 663:616,
  no_mss_batch) are [propext, Classical.choice, Quot.sound]. So the isogeny transfer
  (`RankZeroMaps.finite_of_isog`) and the two isogeny rows rebuild in my copy. Build 6 (control: Rows1, the direct
  row 49:31 and its partner 40:9) started.
- 15:00 Build 6 (control: LeanRank.QF78.Rows1): build exit 0, Built Rows1 (14 s), all 10 axiom lines standard.
- 15:01 Build 7 queued (tarball rlr78_2.tgz, sha256 293229db…, = rlr78_1 + one new module RevSel49_31.lean): a
  direct test that the 2-Selmer list is certified, not assumed. `control` = the committed check `c_rows` of
  C49_31 (must pass); `forged_S1` / `forged_S2`: the same check with the class (31, 41), resp. (−1, 5) (the class of
  the 2-torsion point (e₂, 0)), dropped from `c.good`, i.e. claimed refuted by the local tests. Both classes are in
  Sel₂ (PARI: dim 4 = 16 classes = #c.good), so no sound local test can refute them: both must fail.
- 15:02 Build 7: build exit 1 with exactly two errors, at forged_S1 (line 22) and forged_S2 (line 26), each
  "Tactic decide proved that the proposition … is false"; `control` passes with standard axioms. So the 2-Selmer
  list `c.good` is a certified superset, not an assumption: dropping a genuine Selmer class is refused.
  The Mac slot is free again; no further Mac builds planned. All my Mac files are in r16_k/rlr78/ (tarballs,
  b1–b7 logs and build.txt copies).
- 15:18 `ellanalyticrank` (PARI) on the 36 census curves Y² = X(X+m⁴)(X+n⁴): analytic rank 0 for all 36
  (L(E,1) from 0.0259 (1319_679) to 25.2 (952_495); revlr78/ana36.log; 805_348 and 911_391 rerun in the
  foreground after the background job stopped). Rank is an isogeny invariant, so this covers the 4 E2 curves too.

## Item-by-item findings

### 1. Statements — holds with gaps (wording)
In plain mathematics, with every hypothesis:
- `no_mss_qf78_census` (Census.lean:93): for each of the 72 pairs (m, n) of `ratiosQF78`, and all integers
  a, …, i, T such that the 3×3 array a² b² c² / d² e² f² / g² h² i² has its three rows, three columns and two
  diagonals summing to T (`IsMSS`) and the nine squares are pairwise distinct (`Nodup`):
  |b + d|·n ≠ |h + f|·m and |h + f|·n ≠ |b + d|·m.
- `census_capstone_qf78` (Census.lean:124): for such a square and natural numbers n < m ≤ 1000 with gcd(m, n) = 1,
  if |b + d|·n = |h + f|·m or |h + f|·n = |b + d|·m, then (m, n) is one of the 132 pairs of the explicit list
  `computationOnly132` (= `computationOnly192` minus the 60 batch pairs; length 132 by `decide +kernel`). It is
  exactly `HeadlineCensus.census_capstone` (192) plus `no_mss_qf78_census`: 132 = 192 − 60.
- `finrank_eq_zero_of_sha` (Assembly.lean:292): for integers e₂, e₃ with e₂, e₃, e₂ − e₃ ≠ 0 and
  E: y² = x(x − e₂)(x − e₃) over ℚ: if S₁ ⊇ primes of e₂e₃, S₂ ⊇ primes of e₂(e₂ − e₃) (all prime), the
  x-certificate `ci` (a = −(e₂+e₃), b = e₂e₃, S = S₁) passes, every class (d₁, d₂), d₁ ∈ ci.good,
  d₂ ∈ ±prods(S₂), is in the list `c.good` or refuted by a valid local test of `c`, (1, 1) and the three 2-torsion
  classes are in `c.good`, `tor` (≤ 4 classes) is realised by rational points, every `ξ ∈ reps` is not the
  trivial class and has no rational (x, u, v, w) with x = d₁u², x − e₂ = d₂v², x − e₃ = d₁d₂w² (`NoPt`; u, v, w
  may be 0), and every class of `c.good` is in `tor` or is ξ·τ up to squares — then
  `Module.finrank ℤ E(ℚ) = 0`.
- "rank 0" means `Module.finrank ℤ (curve e₂ e₃).Point = 0`, where `curve e₂ e₃` is the affine Weierstrass model
  [0, −(e₂+e₃), 0, e₂e₃, 0] over ℚ (RankZeroGenCurve.lean:25) and `.Point` is Mathlib's group E(ℚ) (with O).
  Together with Stoll's `fg_point_of_numberField` (E(ℚ) finitely generated, used inside the proof) this is the
  Mordell–Weil rank; the proof in fact shows #(E(ℚ)/2E(ℚ)) ≤ 4 = #E(ℚ)[2], via `card_range_μ`. For the census
  curve Y² = X(X+m⁴)(X+n⁴) the Lean curve is `curve (−m⁴) (−n⁴)` (checked for all 36 by script).
- Vacuity: none detected. The hypotheses of the two headline theorems are those of the open problem (no
  instance is known); `IsMSS` is the repository's reviewed definition. `NoPt` is not trivially true
  (`Controls.need_nopt`); the checkers are not trivially true (`Controls.tests_refuse`, my forges).
- `ratiosQF78` recount: 72 distinct coprime pairs; 60 with m ≤ 1000 = exactly the 60 "rank 0 (ellrank)" rows of
  closing_curves_192.tsv (of its 78 rank-0 rows; none of the 18 L-value rows), all in `computationOnly192`;
  12 with m > 1000 (5 classes + 7 partners). 31 census ratios use their own curve, 29 their partner's.
- Gaps: (a) "(the repository's `isog_chain1`)" names a Python generator function, not a Lean theorem;
  (b) "every nonzero class of the 2-Selmer group" is slightly off: what is certified is a list `c.good` that
  contains the 2-Selmer group (equal to it, 16 classes, for 34 curves; 24 classes for 161:127 and 511:449),
  each of whose classes is a torsion class or a torsion translate of a rep with `NoPt`; (c) Lean checks
  membership in `computationOnly192`, not membership among "the 78 rank-0 rows" (that is checked against the TSV).

### 2. The 4-descent logic — holds
- Leaf/Tree/TreeR: each local test (`splKill`, `nrmKill`, `ramKill`, the disc tree `treeTop`, the tables
  `tabTest`/`tabPTest` with kernel-verified square masks, `maskOK`) has a soundness theorem; `Spec.run_sound`,
  `Spec.runR_sound`: a passing test leaves no coprime (r, s) satisfying the conditions.
- Map: `map_quartic` sends a point of the 2-covering of (d₁, d₂) through a rational point (p₀, p₁, p₂) of the
  conic d₁u² − d₂v² = e₂ to a primitive point of Y² = G(r, s) (the case B = 0 is excluded by `NotSq` side
  conditions); `FieldData.step` (Hilbert 90 in ℤ[√D], `qf_class`) gives a class k ∈ ±prods(S) with
  k·Q(r, s)·η̄ a square, with S proved to contain every prime of 2·D·N(η)·Res (`cover_of_factor`).
- Coset/Fast: `noPt1c/2c/3c` combine one, two or three fields; survivors are recomputed by the kernel
  (`survOf … = L` by `decide +kernel`), pairs and triples only over survivors.
- Assembly: as restated in item 1; the image of Ψ∘μ is a subgroup, so a point of class ξ·τ would give one of
  class ξ (τ realised by a rational point), refuted by `not_mem_range` (which also covers O and the three points
  of order 2 through u, v or w = 0). Then #im μ ≤ #tor ≤ 4 and Stoll's `card_range_μ` give finrank 0.
- Completeness of the Selmer list is PROVED, not assumed: every rational point's class (d₁, d₂) is shown (by the
  pre-existing `descent_gen`, `XCert.good_of_check`, `RCert.good_of_classOK`) to lie in `c.good`. My build 7
  confirms: dropping the genuine Selmer classes (31, 41) or (−1, 5) from `c.good` of C49_31 is refused.
- Isogeny step (983:73, 1289:223, 1103:529, 1279:47): the descent runs on curve((m²+n²)², (m²−n²)²) (checked:
  e₂, e₃ are exactly these); Rows10/11 prove `curve (−m⁴) (−n⁴) = Wc a b` and
  `curve (m²+n²)² (m²−n²)² = Wc (−2a) (a² − 4b)` (a = m⁴+n⁴, b = m⁴n⁴) and transfer finiteness by
  `RankZeroMaps.finite_of_isog` (pre-existing), then `finrank_eq_zero_of_finite`. Rows11 rebuilt in my copy.

### 3. Certificate trust — holds
Grep of the 320 modules and 3 forge scripts: no axiom/opaque/constant declarations, no sorry/admit,
native_decide, implemented_by, extern, unsafe, partial, attributes, notation/macro/syntax/elab, #eval/run_cmd,
`import Lean`, `ofReduceBool`, no Decidable instances. Every generated datum (contexts, square roots, masks,
Spec lists, survivor lists, conic points, field data, factor lists, square witnesses, point lists) is consumed by
`decide +kernel`, `decide`, `norm_num` or `ring` inside theorems; all axiom lines of the final build are
{propext, Classical.choice, Quot.sound}. Trusted: the Lean v4.36.0 kernel (including its GMP-accelerated Nat
operations used by `decide +kernel`), the definitions of Mathlib v4.36.0 and of Stoll's EllipticCurves 2164fb5.

### 4. Forge one yourself — holds
TAG rlr78, `rank` mode with ONE module target per build (the `mod` mode only builds the main library; QF78 lives
in lean_rank), one build at a time:
- control C49_31: passes; forge A (direct row 49:31, sp2_0[15] `.tree 41 4` → `.tree 7 4`): refused at chk2_0;
- control C1279_47: passes; forge B (isogeny row 663:616 via E_{1279,47}, sp1_0[38] `.tree 71 4` → `.tree 13 4`):
  refused at chk1_0 (kernel type mismatch);
- extra: two forged Selmer lists refused, control passes; Rows11 and Rows1 rebuild with standard axioms.
- LR78's own 12/83/3 forged claims: one error per claim in the logs, on a tree whose QF78 folder equals the final.

### 5. Independent mathematics — holds
PARI 2.17.4: `ellrank` = [0, 0, 2] on all 36 descent curves (rank 0; dim Sel₂ = 4; s = 2, so Ш[2] ⊇ (ℤ/2)²
and a 4-descent is genuinely needed); on the census curve PARI proves rank 0 for 33 and returns [0, 2, 0] for
1103_529, 1279_47, 1289_223 (exactly where LR78 used the isogenous curve); analytic rank 0 for all 36.
#c.good = #Sel₂ = 16 for 34 curves, 24 ⊋ 16 for 161_127 and 511_449; #reps = #c.good/4 − 1 except 161_127
(7 reps for 24 classes; harmless). 60 rows matched independently (31 direct, 29 partner, every class used).
My Python transcription of `Spec.run` re-validates every test of C49_31 sp2_0 (16) and C1279_47 sp1_0 (128).

### 6. CI proposal — holds with gaps
- The two rank-job exclusions are necessary (the `LeanRank.+` glob would put 320 QF78 modules and ~11 h into the
  rank jobs; their non-recursive `glob('LeanRank/*.lean')` axiom check would also fail on QF78's answered
  lines). `find LeanRank -name '*.lean' -not -path 'LeanRank/QF78/*'` gives exactly today's module set
  (0.9.0's lean_rank/LeanRank has no subfolder), so no existing check loses a target.
- QF78 axioms are checked: in each part and again in the `census` job (every `#print axioms` line of the 320
  files answered, standard only, no sorry); `#print axioms` is itself recursive over dependencies.
- Pins: all equal to the repository's except download-artifact 37930b1c… # v7.0.0, which I verified (tags v7
  and v7.0.0 point to that commit).
- Gap (a), must fix: in ci.yml the proposal sets lean-action `build: false` and moves the full lean_rank build
  into the next step, whose `timeout-minutes` is 60 (ci.yml:152) instead of lean-action's 150. Use lean-action's
  `build-args` input (exists at ba3fdfe) with the target list from a preceding step, or raise that step's limit.
- Gap (b): time. `rest`: 4.2 h of module time, critical path 0.67 h — fits easily. `large`: 6.54 h of module
  time, critical path 2.63 h (C673_239's chain), ≈ 2.7–2.9 h with 3 processes at the Mac's speed; it fits the
  350-min job / 330-min step only if a GitHub runner process is at most ~1.9× slower than the Mac's, and memory
  with 3 parallel kernel checks on 16 GB is unmeasured. Not demonstrated.
- Gap (c): the census job's artifact hand-off (only `.lake/build/lib/lean/LeanRank/QF78/`, not
  `.lake/build/ir/…`) has never been run; if Lake rebuilds QF78 there, the 100-min step fails.
- Gap (d), minor: check_counts.py's comment scan is not recursive (os.listdir of lean_rank/LeanRank), so QF78
  comments (which state 60 / 78 / 132 / 192) are never scanned.
None of these weakens soundness: a failed or timed-out job is not a pass. They concern whether CI can pass.

### 7. Census changes — holds with gaps
The numbers are right: lean 233 → 293, computation_only 192 → 132, computation_only_by_method.rank0 78 → 18,
census 425/425/0 and tier_b_rows.rank0 268 unchanged; check_counts_data.json has exactly the keys named. Missed
files (count context): CITATION.cff:25-26; CONTRIBUTING.md:27, 52, 55, 80 and 155 (the "planned for 0.9.1" item);
docs/GLOSSARY.md:40-41 (incl. "114 in lean_rank/" → 174); docs/RESULTS_INDEX.md:64, 69, 98;
scripts/tools/census_table.py (the generator of CENSUS_TABLE.md: reads only CensusRowsB*/CensusRowsCensus and
stops unless 233/192; must learn the QF78 batches; the method row "rank 0 | 268 | 190 | 78" → "268 | 250 | 18");
LEDGER.md:409 ("B → A for the 192 … 78 rank 0 … none of the 78 rank-0 curves … closed by a 2-descent alone");
README.md:202 ("the other 18 of the 78 computation-only rank-0 rows"). (LEDGER.md:81, the tier-B method row 268,
needs no change.) And pinned Lean files whose docstrings become false once the 60 have Lean exclusions:
HeadlineCensus.lean:24, :30, :164; Headline.lean:33-36 ("remaining 192 … have no Lean exclusion"); while
Headline.lean:40-41, 147-148 ("reduced to the 192") stay true but are no longer the sharpest;
lean_rank/scripts/VerifiedTargets.lean:26 (quoted in docs/VERIFIED_BUILD.md). The plan keeps them unchanged; the owner must decide (dated wording in the
docs, or a re-pin).

## Verdicts
1. Statements: holds with gaps (wording only).
2. The 4-descent logic (incl. Selmer completeness and the isogeny step): holds.
3. Certificate trust: holds.
4. Own forgeries: holds (2 forged witnesses + 2 forged Selmer lists refused; 4 controls pass).
5. Independent mathematics: holds.
6. CI proposal: holds with gaps (one definite bug, timing of `large` not demonstrated, hand-off untested).
7. Census changes: holds with gaps (numbers right; file list incomplete; pinned docstrings).

## Must fix (before the counts change)
M1. LEDGER row: replace "(the repository's `isog_chain1`)" by the Lean lemmas
    (`LeanRank.RankZeroMaps.finite_of_isog`, `finite_of_finrank`, `finrank_eq_zero_of_finite`); `isog_chain1` is a
    Python generator function. Same fix in ci_qf78.yml's header comment and plan_18.md.
M2. LEDGER row: say what is certified — a list of 2-descent classes containing the 2-Selmer group (equal to it for
    34 curves, 24 classes for 161:127 and 511:449), not "every nonzero class of the 2-Selmer group".
M3. ci.yml `rank` job: with `build: false` the full lean_rank build lands in a step limited to 60 minutes
    (ci.yml:152). Pass the target list to lean-action's `build-args` (computed in a step before it) or raise the
    step's limit to the 150 minutes the build has today.
M4. CI must actually run green (owner's condition) before 293/132: run qf78.yml once (e.g. on a lean-ci/** branch).
    If `large` does not fit, regenerate C673_239 in the BLK layout (LR78's own fallback) and/or give C673_239 and
    C967_881 their own matrix entries; include `lean_rank/.lake/build/ir/LeanRank/QF78/` in the hand-off artifact
    or build Census in the job that built the modules.
M5. census_changes.md: add CITATION.cff; CONTRIBUTING.md (27, 52, 55, 80, 155); docs/GLOSSARY.md (40-41);
    docs/RESULTS_INDEX.md (64, 69, 98); scripts/tools/census_table.py (generator; its 233/192 stop; the rank-0
    method row 268 | 190 | 78 → 268 | 250 | 18); LEDGER.md:409; README.md:202; and an owner's decision on the
    pinned docstrings that become false (HeadlineCensus.lean:24, :30, :164; Headline.lean:33-36;
    VerifiedTargets.lean:26; their quotations in docs/VERIFIED_BUILD.md).

## Should fix
S1. check_counts.py: scan lean_rank/LeanRank recursively (or add LeanRank/QF78) so QF78 comments are checked.
S2. The note planned for closing_curves_192.tsv / second_program.tsv: for 29 rows the TSV's closing curve is the
    row's own `w*K` curve while the Lean route is the partner's `w·f0·f8` curve + `CensusClosure.ratio_ne_partner`;
    say so per row.
S3. Rename `C<m>_<n>.finrank_<m>_<n>` to `…_iso` in the 4 isogeny class files (same name, different curve as
    `Rows10/11.finrank_<m>_<n>`).
S4. LEDGER: "(checked in Lean, ratiosQF78_census)" covers membership in computationOnly192 only; that the 60 are
    the census's 60 `ellrank` rank-0 rows is checked against closing_curves_192.tsv (by me, and to be added to
    check_counts.py as census_changes proposes).

## Replacement LEDGER row (tier A table; for the LR78 slot)
| **60 more census ratios excluded end to end in Lean, by 4-descents** (LR78, run 28, 6 December 2026; release 0.9.1; second proofs of closures the census already counts by rank 0 on computations only; counts change only after CI): no 3×3 magic square of nine distinct squares has edge ratio `\|b + d\| : \|h + f\|`, in either order, equal to one of the 72 ratios of `LeanRank.QF78.Census.ratiosQF78` (`no_mss_qf78_census`): 60 census pairs, all in `computationOnly192` (checked in Lean, `ratiosQF78_census`) and exactly the 60 rows that the census closes by rank 0 with `ellrank` (of its 78 rank-0 rows; the other 18 rest on `L(E,1) ≠ 0`), and 12 ratios with `m > 1000`, outside the census. For each, rank 0 of `Y² = X(X + m⁴)(X + n⁴)` (the curve `w·f0·f8` of the pair, 31 rows, or of its partner `(m + n) : (m − n)`, 29 rows by `CensusClosure.ratio_ne_partner`; 36 curves), `Module.finrank ℤ E(ℚ) = 0`, by a 4-descent (`LeanRank.QF78.finrank_eq_zero_of_sha`): Lean certifies by local tests a list of 2-descent classes that contains every class of a rational point (the 2-Selmer group, 16 classes, for 34 curves; 24 classes for 161:127 and 511:449); each class is the class of a torsion point or a torsion translate of a representative whose 2-covering has no rational point, shown by mapping the covering to a quartic (`QF78.map_quartic`) and refuting the quartic by local conditions over one, two or three quadratic fields; then `#E(ℚ)/2E(ℚ) ≤ 4` and Stoll's `card_range_μ` give rank 0. For 4 curves (983:73, 1289:223, 1103:529, 1279:47) the descent is on the 2-isogenous curve `Y² = X(X − (m² + n²)²)(X − (m² − n²)²)` and finiteness comes back along the 2-isogeny (`LeanRank.RankZeroMaps.finite_of_isog`). Then, as in `CensusRowsB*`: `E(ℚ)` the listed points (reduction at a good prime), no torsion point gives a non-degenerate square, `ratio_ne_m_n`, `no_mss_m_n`. The census capstone sharpened: a magic square of nine distinct squares with census ratio `m : n`, `n < m ≤ 1000`, has `(m, n)` among the 132 pairs of `computationOnly132` = `computationOnly192` without the 60 (`census_capstone_qf78`, from `HeadlineCensus.census_capstone`) | `lean_rank/LeanRank/QF78/` (320 modules: the framework `Leaf`, `Tree`, `TreeR`, `Map`, `Coset`, `Assembly`, `Gen`, `Chunk`, `Fast`, `FastT`, `RowChunk`; 36 class certificates `C<m>_<n>*`, generated by `py/gen_lean.py` of LR78 from certificates found with PARI (untrusted; every datum is re-checked by the kernel); the batches `Rows1`–`Rows11`; `Controls`; `Census`). Theorem names per row: `release091/rows_0_9_1.tsv`. Forged claims: `lean_rank/scripts/QF78Forge.lean` (12), `QF78RowsForge.lean` (83), `QF78CensusForge.lean` (3), each refused at its own claim. What must be trusted: the Lean v4.36.0 kernel, the definitions of Mathlib v4.36.0 and of M. Stoll's `EllipticCurves` 2164fb5 (the group `E(ℚ)`, its 2-descent map `μ` with `card_range_μ`, and Mordell–Weil `fg_point_of_numberField`), the statements as written. Build agent LR78; built end to end on the owner's computer (rhreplay container, one Lean process at a time, ~11 h of module time; every `#print axioms` line propext / Classical.choice / Quot.sound; no `sorry`, no `native_decide`, no new axiom); CI job `qf78` (proposed, not yet run); review: REV-LR78 (an AI model; 6 December 2026): statements and the 4-descent hold, certificates trusted nowhere, own forgeries refused, ranks and Selmer sizes rechecked with PARI; CI and census wording to be fixed | 0.9.1 (run 28) |

## The tier I would give
Tier A (kernel-checked end to end on the stated trusted base), effective when the qf78 CI job has run green and
M1–M5 are applied. The mathematics is not in doubt; what is open is CI and wording. Until CI is green the rows
should stay "computation only" as the owner decided.

## What a person must still check
- Read the three restated statements against the Lean text (Census.lean:93-137, Assembly.lean:292-311, the
  definition of `NoPt`, Coset.lean:25) and `IsMSS` (MagicSquareOfSquares/Defs.lean).
- Accept the trusted base: Lean 4.36 kernel, Mathlib's `WeierstrassCurve.Affine.Point`, and Stoll's definitions
  of μ and the two cited theorems (my check of `card_range_μ`'s statement used a local copy at 2164fb5).
- Watch the first qf78 CI run (time of `large`, memory, the artifact hand-off) and the ci.yml timeout fix.
- Decide what happens to the pinned docstrings that will say "192 … no Lean exclusion".
- Nobody has read the 320 files line by line; the review relies on the kernel for every generated datum. I read
  Leaf, Tree, Map, Coset, Assembly, Gen, Fast, Census, Rows1 and C49_31 in full, C1279_47 and Rows11 in part, and
  TreeR, Chunk, FastT, RowChunk by their definitions and soundness statements (TreeR's `*_imp` lemmas reduce
  `runR` to `run`; FastT's code collisions can only demand more tests; the chunk glue needs contiguous chunks and
  the length equation).

## Footprint
- Cloud container: /home/claude/conductor/revlr78/ (scripts py/, results cert36.json, pari36.json, ana36.log,
  cmp/ unpacked tarballs, build/tree the forge tree, ext/lean-action read-only fetch) and this report. The two
  forge tarballs were written to /mnt/user-data/outputs only to hand them to the Mac (removed afterwards); the
  staging tool put read-only copies of q78_43/45/46.tgz and builtlines.txt under /mnt/user-data/uploads/.
- Mac: ~/rh-replay/mss/scratch/r16_k/rlr78/ (rlr78_1.tgz, rlr78_2.tgz, b1–b7 logs and build.txt copies) and the
  harness's project copy /work/mss/r16_rlr78_rank inside the rhreplay container. Seven one-module builds, one at a
  time, through build_k.sh only; no docker/colima command; nothing of LR78's (q78) touched. Slot free at 15:02.
- Nothing pushed, nothing sent, no GitHub connector (one read-only `git ls-remote` and one read-only `git fetch`
  of public action repositories).
- Incident (mine, harmless): one append to this report used an unquoted heredoc, so the shell tried to run the
  back-quoted words as commands (all "command not found"; ImageMagick's `import` failed to open an X display and
  wrote nothing — checked). The garbled block was removed and rewritten. No file outside revlr78/ and this report
  was changed by it.

Finished 15:22 UTC (hard stop 20:30 not reached).
