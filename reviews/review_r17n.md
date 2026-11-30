> Integrator's note (i17i, run 17): the report of R17N, the separate hostile Lean review of build agent K8's full 2-descents (an AI agent that took no part in the build and wrote its verdicts before reading the builder's report), copied unedited from the conductor's reports folder (`reports/r17n.md`, as of 14:50 UTC 30 November 2026; its Final is of 04:25 UTC). Verdicts: `LeanRank.Descent861.finrank_E861`, `finite_E861` (over `ℚ × ℚ(i)`) and `LeanRank.Descent809.finrank_E809`, `finite_E809` (over `ℚ × ℚ(√2)`) hold, with no hypothesis; trusted base Lean v4.36.0, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5. These discharge the one hypothesis `hrank` of the chains at 861:620 (K10) and at 809:409, 609:200 (K9), which R17M reviewed given `hrank` (`review_r17m.md`); on them the census counts (861,620), (609,200), (809,409) as closed since the third decision of run 17 (`docs/DECISIONS.md` §3). File names and line numbers in it are of the builder's branch (`run17_k8` a10ab35, 4895436, cf1081f; the merged files are byte-identical to these); paths under `/home/claude/conductor/`, `~/rh-replay/` and `reports/` are outside the repository, and its own controls and forged claims (`R17nControls*.lean`, `R17nForge*.lean`) are not in it. Its exact replacement texts (comments only) were applied in run 17 by i17i to `Descent861.lean`, `GaussDescent.lean`, `Descent809.lean`, `Sqrt2Descent.lean`; its LEDGER texts in `LEDGER.md`, tier A, the row of the two descents.

Written by an AI model (r17n), not read by a person.

# R17N: separate hostile review of K8's full 2-descent over Q x K in Lean

Started: Mon Nov 30 03:17:59 UTC 2026. Builder tree read: /home/claude/conductor/int17_k8 (branch run17_k8, HEAD a10ab35; not modified by me). Scratch: /home/claude/conductor/r17n/.

## Log
- 03:18 UTC: read briefs (r17n, COMMON17, LEAN17) and R17L's report for method. K8 HEAD a10ab35 (GaussDescent.lean 786 lines, Descent861.lean 652 lines).
- 03:18–03:22 UTC: read `GaussDescent.lean` and `Descent861.lean` in full; Stoll's `card_range_μ`, `card_ker_nsmul_two`, `μ`, `μ₀`, `μX`, `fg_point_of_numberField` at 2164fb5 (`/home/claude/ext/EllipticCurves`, the pinned commit); `Wc` (`lean_rank/LeanRank/E1RankGlue.lean:34`). Import closure of `Descent861` in the repository: 21 modules (17 LeanRank, 4 main-tree; list `r17n/closure861.txt`).
- 03:22 UTC: `r17n/curve861.py`: `Wc A B` ≅ (PARI `ellisisom`) the recorded `rank0_curve` of (861,620), curve `+23` of `second_123.jsonl`, and ≅ my own Weierstrass model of `Y² = 713842·q₊L2L3` at either rational root (`s = −861/620`, `−620/861`) twisted by −1; the untwisted model is *not* isomorphic (so the twist is the one the record names). `A = 2A'`, `B = A'² + c'² = k²`, `A² − 4B = −(2c')²`. PARI: conductor `2⁶·3·5·7·13·31·37·41·193·241²·1481²·17755657`, torsion ℤ/2, `ellrank` [0,0,0,[]], root number +1.
- 03:23 UTC: grep of the 21 closure files (9392 lines) for `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `opaque`, `debug`, `ofReduceBool`, `csimp`, `macro`, `syntax`, `elab`, `run_cmd`, `attribute [`, local instances: none (only `#print axioms` lines, `set_option maxRecDepth/maxHeartbeats` in two main-tree files, and proved instances: `E.IsCharNeTwoNF := ⟨rfl, rfl⟩`, `E.IsElliptic := Wc_isElliptic good`, `Fact (Irreducible g) := ⟨g_irr⟩`, `IsAddFG E.Point := fg_point_of_numberField`). Stoll's library at 2164fb5: no `sorry`/`axiom`/`native_decide`/`extern`/`implemented_by`/`unsafe` (one comment mentions `native_decide`).
- 03:24 UTC: **r17n-fresh** started (`r17n_1.tgz`, sha256 46adb0c1…5db5: the 21 closure modules of `Descent861` exported from K8's commit **a10ab35** (`git archive`), each with one comment line appended so that lake must recompile all of them; `.lean-ci/only = rank`, `.lean-ci/targets = rank:LeanRank.Descent861`).
- 03:29 UTC: **r17n-fresh: success**, GitHub run **46347003465** (rank job 188 s; `lake build LeanRank.Descent861` exit 0, 90 s, 18362 jobs). All 21 closure modules **Built** (none replayed): G1Sigma 3.9 s, LemmaB 4.6 s, G1SigmaGeneric 3.2 s, TwoDescentMap 7.6 s, RankZero 19 s, TwoDescentCertificates 8.8 s, EulerCrit 3.5 s, Rank 4.3 s, RankZeroGen 5.9 s, Theorem2Family 4.5 s, RankZeroGenCurve 6.8 s, RankZeroTwist 7.5 s, LemmaDEquiv 11 s, LemmaDReduction 4.8 s, TwoIsogenyMaps 4.2 s, LemmaDBridge 5.2 s, E1RankGlue 5.0 s, RankZeroMaps 3.8 s, RankZeroIsog 5.4 s, GaussDescent 4.8 s, Descent861 16 s. 105 `#print axioms` lines answered, 0 non-standard; `Descent861.lean:639-652` (`check1_ok`, `stage1`, `check2_ok`, `side_ok` [propext], `stage2`, `g_irr`, `hj`, `Ψ_injective`, `descent_main`, `mem_T3`, `card_two_torsion`, `finrank_E861`, `finrank_E861'`, `finite_E861`) all ⊆ {propext, Classical.choice, Quot.sound}; `GaussDescent.lean:774-786` likewise. Two deprecation warnings (`dif_neg`, lines 455, 461), no `sorry`.
- 03:30 UTC: conductor: K10 (run17_k10, cbcb3f2, `NoMSS861Final.lean`) uses `Descent861.finrank_E861`; checked: K10's `GaussDescent.lean` (sha256 2008e48a…ba2f) and `Descent861.lean` (b908e9f3…ff1c) are **byte-identical** to K8's a10ab35, and no other file of the 21-module closure differs between a10ab35 and cbcb3f2 (K10 adds 6 files only). So my fresh build is of exactly the version K10 uses. K8 has since committed 4895436 (deprecated names `dif_neg`/`if_neg`/`if_pos` replaced in proofs, `<;> ring` → `; ring` in two proofs, `scripts/Descent861Forge.lean`, `Descent861Checks.lean`; statements unchanged) — not the version K10 uses; not reviewed as a build here (proof-script changes only).
- 03:31–03:41 UTC (server restart in between): **`r17n/selmer861.py`**, my own full 2-descent in exact arithmetic (no PARI): `K(S,2)` with 21 generators (`i`, `1+i`, `3`, `7`, `31`, both Gaussian primes above 5, 13, 37, 41, 193, 241, 1481, 17755657), `d = N(δ)`, local images at the 12 primes of `2·disc` generated by sampled points of `E(ℚ_p)` and accepted only at the size `#E(ℚ_p)[2]·|2|_p⁻¹` (2 at 3, 7, 31; 4 at 2 and at the eight split primes; all reached), real place `d > 0`; Selmer group by linear algebra over 𝔽₂. Result: **`Sel²(E0) = {(1, 1), (1, 241·1481·i)}`** (δ = `i·π₂₄₁π̄₂₄₁π₁₄₈₁π̄₁₄₈₁`), so `dim Sel² = 1 = dim E0(ℚ)[2]`; the class of `(0,0)` is `(B, −θ) ≡ (1, −θ)` and `−θ ≡ 241·1481·i` (exactly: `A' − c'i = 356921i·(1125721 − 1424561i)²`, checked in integers; PARI `nfroots` agrees). The first-component (x-map) Selmer set is **`{1, 92833, 17755657, 92833·17755657}` = K8's `D1`** exactly. So K8's two survivors `(d, δ) ∈ {(1,1), (1, 241·1481·i)}` are exactly the 2-Selmer group, i.e. exactly the image of `E0(ℚ)[2]`; stage 1 is sharp. PARI (`r17n/pari861.py`): `ellrank` [0,0,0,[]], `ell2cover` 1 covering (a basis of one element), torsion ℤ/2 generated by (0,0), class number of ℚ(i) 1.
- 03:44 UTC: started **r17n-ctl** (`r17n_2.tgz`, sha256 3242b4e0…90bf: K8's a10ab35 tree unchanged + `lean_rank/LeanRank/R17nControls.lean` (8 controls, must compile) + `lean_rank/scripts/R17nForge.lean` (15 forged claims H1–H15, must fail); `.lean-ci/only = rank`, `.lean-ci/run = rank:scripts/R17nForge.lean`, full mode: every module, every `#print axioms` line, every ci.yml check and forge). GitHub run 46349024898.
- 03:46–03:49 UTC: `r17n/descent_quad.py`, the same descent written generically for `K = ℚ(√m)`, `m ∈ {−1, 2}` (units `i`, resp. `−1, 1+√2`; prime above 2 `1+i`, resp. `√2`; the two real places for `m = 2`). On 861's curve it reproduces `selmer861.py` exactly (Sel² = {1, 356921·i}, x-map set = `D1`). Prepared for the ℚ(√2) part: on `Wc 3729952748 286616173619549764` (`a' = 1864976374`, `m' = 1263234084`, bad primes 2, 3, 7, 29, 409, 641, 809): **Sel² = {(1,1), (1, 809)}**, `−θ ≡ 809`, dim 1 (= dim E(ℚ)[2]), x-map Selmer set `{1, 818, 1618, 330881}` (`r17n/descent809.out`).
- 03:47–03:52 UTC: `r17n/curve809.py` (for the ℚ(√2) part, in advance): `Wc 3729952748 286616173619549764` ≅ K1's ℤ/2 curve `[0,−1,0,−4350899660484700737,3487581724270396365227526273]`; *not* isomorphic to, and not in the isogeny class of, the recorded `rank0_curve` `+14` of (809,409) (a different route: K1's "summand of `Y² = 809·L1L3L4L5`", 2-isogenous to W); isogeny class of 4 curves; conductor `2⁶·3·7·29·409·641·809²`; torsion ℤ/2; `ellrank` [0,0,0,[]].
- 03:52 UTC: **r17n-ctl: success**, GitHub run **46349024898** (rank job, full mode, 18458 jobs, `lake build` 238 s, checks and forges 82 s; **370 of 370** `#print axioms` lines answered, 0 non-standard; every ci.yml check and forge passed, `hard.txt` empty). `LeanRank.R17nControls` Built (5.7 s), its 8 lines ⊆ standard (`step_three`, `neg_theta_class`: propext, Quot.sound). `scripts/R17nForge.lean`: exit 1, errors at **23 28 33 41 50 57 66 70 74 77 82 85 88 94 99** = one per forged claim H1–H15, each for the stated reason (table below).
- 03:54 UTC: SendMessage to main: the one-line 861 verdict (holds; wording gaps only).
- 03:55 UTC: started **r17n-k8b** (`r17n_3.tgz`, sha256 ce688926…67ee): K8's *newer* commit 4895436 (`Descent861.lean` sha256 7d2cfd25…b9e5, `GaussDescent.lean` 889db97e…bc59: deprecated lemma names replaced in proofs; statements unchanged) — in case the integrator takes K8's branch rather than K10's copy; targets `LeanRank.Descent861`, `LeanRank.R17nControls`; run my `R17nForge.lean` and K8's `Descent861Forge.lean` (12 claims) and `Descent861Checks.lean`.
- 03:59 UTC: **r17n-k8b: success**, GitHub run **46350045142** (targets `Descent861`, `R17nControls` on K8's 4895436; `lake build` 55 s; 113 axiom lines answered, 0 non-standard): my `R17nForge.lean` errors at the same 15 lines (23 … 99), my controls compile; K8's `Descent861Forge.lean`: 12 errors at 27 33 38 44 47 50 59 69 72 75 78 83 (F1–F12: `decide` false ×7, kernel rejection of `decide +kernel` at 59, 69 (tests at 17755657 and 31 removed: an extra class survives), unsolved goal at 72 (`241 ∣ 176² + 1`), type mismatch at 83 (`B + 1`)); `Descent861Checks.lean` no error. So both versions (a10ab35 = K10's copy, and 4895436) hold.
- 04:08 UTC: K8 committed the ℚ(√2) part (cf1081f; conductor's message received). Read `Sqrt2Descent.lean` (final, 856 lines) and `Descent809.lean` (581 lines) in full. Exported cf1081f (`git archive`); import closure of `Descent809`: 22 modules (the 861 closure without `Descent861`, plus `Sqrt2Descent`, `Descent809`; external adds `Mathlib.NumberTheory.Real.Irrational`); grep: no forbidden token (only the four proved instances in `Descent809.lean`, as in 861). The other 20 closure files are byte-identical to 4895436 (built in r17n-k8b).
- 04:10 UTC: `r17n/curve809.py`: the twist by −1 of the Jacobian of `Y² = 809·L1L3L4L5` at (809,409), at any of four rational roots, is ≅ a curve 2-isogenous to `W` (the untwisted one is not in `W`'s isogeny class): `W` is the 2-isogenous partner of `E⁽⁻¹⁾` of that quartic, as K1 said. `−θ = a' − m'√2 = 809·(1218 − 641√2)²` (exact).
- 04:11 UTC: started **r17n-fresh809** (`r17n_4.tgz`, sha256 4bfddff2…f00b: cf1081f, comment marker in all 22 closure files, targets `rank:LeanRank.Descent809`) and **r17n-ctl809** (`r17n_5.tgz`, sha256 21dc3d08…9562: cf1081f unchanged + `LeanRank.R17nControls809` (8 controls) + `scripts/R17nForge809.lean` (14 forged claims J1–J14); full rank job; also runs K8's `Descent809Forge.lean`, `Descent809Checks.lean`). `Descent809.lean` sha256 2920e99e…a481, `Sqrt2Descent.lean` 3db7ca10…a563.
- 04:17 UTC: **r17n-fresh809: success**, GitHub run **46351684098** (targets `LeanRank.Descent809`, `lake build` 125 s, 18364 jobs): all 22 closure modules **Built** (none replayed; Sqrt2Descent 10 s, Descent809 19 s); 116 axiom lines answered, 0 non-standard; `Sqrt2Descent.lean:859-869` and `Descent809.lean:568-581` (`finrank_E809`, `finite_E809`, …) ⊆ {propext, Classical.choice, Quot.sound} (`sqMask_ok`, `side_ok`: propext only).
- 04:20 UTC: **r17n-ctl809: success**, GitHub run **46351667692** (full rank job, 18462 jobs, `lake build` 273 s, checks and forges 89 s; **395 of 395** axiom lines answered, 0 non-standard; `hard.txt` empty): `R17nControls809` Built, 8 lines standard; `R17nForge809.lean` exit 1, errors at **23 28 33 41 50 59 63 67 70 74 77 83 88 91** (J1–J14, one each, reasons below); K8's `Descent809Forge.lean`: 13 errors at 30 35 39 42 45 53 61 69 77 80 83 86 91 (as K8 states); `Descent809Checks.lean`: no error. PARI: `ell2cover(W)` one covering; `nfroots` gives `√(−θ/809) = ±(1218 − 641√2)`.
- 04:22 UTC: SendMessage to main: the one-line ℚ(√2) verdict (holds; wording gaps only). Verdicts of both parts written; now reading reports/k8.md.

## Verdicts, part 1: (861,620), K8 a10ab35 (written before reading `reports/k8.md`)

Trusted base: Lean v4.36.0 kernel; Mathlib v4.36.0 (`fc4f59e`); M. Stoll's `EllipticCurves` 2164fb5 (`μ` and its homomorphism property, `ker μ = 2E(ℚ)`, `card_range_μ`, `card_ker_nsmul_two`, `fg_point_of_numberField` = Mordell–Weil over number fields); GitHub's runner and the conductor's lean-ci helper. "Kernel-checked" = compiled from source in my runs (all 21 closure modules Built, none replayed, run 46347003465; full rank job run 46349024898) with `#print axioms` ⊆ {propext, Classical.choice, Quot.sound}.

### D1. `LeanRank.Descent861.finrank_E861` — **holds**
Plain statement: for `E0 : y² = x³ + 2289517201409088004x² + 1384466520307932706250913766056326404x` over ℚ
(`Wc a b = ⟨0, a, 0, b, 0⟩`, `E1RankGlue.lean:34`), `Module.finrank ℤ E0(ℚ) = 0`, where `E0(ℚ)` is Mathlib's
`WeierstrassCurve.Affine.Point` (origin + nonsingular rational solutions; `E0` is elliptic, `Δ = 16B²(A² − 4B) ≠ 0`)
with Mathlib's group law. No hypothesis. Axioms: propext, Classical.choice, Quot.sound.
- *Stronger form also proved*: `finite_E861 : Finite E0(ℚ)` (so the finrank-0-of-a-non-f.g.-group reading is excluded;
  finite generation is Stoll's `fg_point_of_numberField`, used as the instance `IsAddFG E.Point` (`Descent861.lean:606`),
  consumed by `card_range_μ [IsAddFG W.Point]` and by `AddCommGroup.finite_of_fg_isAddTorsion`).
  `finrank_E861'` is the same statement with the structure literal; my `R17nControls.finrank_plain` restates it with
  named fields `a₁ … a₆`, and `eq_iff` shows the equation is `y² = x³ + Ax² + Bx`.
- *The curve*: `r17n/curve861.py`: ≅ the recorded `rank0_curve` of (861,620) (`second_123.jsonl`, curve `+23`,
  `d = 713842`, `rank0_twist −1`), and ≅ my own Weierstrass model of `Y² = 713842·q₊L2L3` at either rational root,
  twisted by −1 (untwisted: not isomorphic). It is K1's `E0` (`k1/d861.py`, same `A`, `B`).
- *Argument, read line by line* (`Descent861.lean`, `GaussDescent.lean`):
  1. `card_range_μ`: `#im μ = 2^rank · #E0(ℚ)[2]` (Stoll; μ the `x − T` map into `(ℚ[T]/f)ˣ/□`, a homomorphism by
     Stoll's `μ : Multiplicative W.Point →* W.M`). `card_two_torsion`: `#E0(ℚ)[2] = 2` from `card_ker_nsmul_two` and
     `card_roots` (the only rational root of `f = X·g` is 0, since `g(x) = (x + A')² + c'² > 0`).
  2. `Ψ = (ev₀, ev_θ)` into `ℚˣ/□ × Kˣ/□`, `K = ℚ[X]/(g)`; `Ψ_injective` by interpolation (`X`, `g` coprime; an
     explicit square root `L` is built from the two local square roots). Sound as written.
  3. `mem_T3`: `O ↦ (1,1)`; `(0, y) ↦ Ψ(μX 0)` (put in `T3` as is, no computation); `x ≠ 0 ↦ (cls x, clsK(x − θ))`,
     and `descent_main` gives `x = w²`, `x − θ = δv²`, `δ ∈ {1, ι(241·1481·i)}`.
  4. Stage 1 (`stage1`): `descent_isog'` (`x = n/e²`, `n = du²`, `d` a signed product of primes of `S1 ⊇ primes(B)`,
     the quartic a square); tests: real place (`d < 0` impossible since the quartic is positive), `eulC` at 3, 41
     (`p ∣ A² − 4B`, `p ∤ 2Ad`; from `4dN² = W² − (A² − 4B)e⁴`: `d` or `−2Ad` is a residue — the right residues),
     `eulZ` at 241 (`p ∣ d, A, B/d`), the table of squares mod 32 at 2 (`iexcl`, `sq32_ok` by the kernel). `check1_ok`
     by the kernel. Euler's criterion: `qrI p z` is `z^((p−1)/2) mod p` by repeated squaring (`pmA`, `pmA_modEq`),
     and `qrI_of` proves `qrI = true` from `z·w² ≡ m²`, `p ∤ m`; each test uses it in the contrapositive direction
     (`qrI = false` refutes the residue the lemma derives). Correct.
  5. Stage 2 (`stage2`): `descent2` (`α·η̄_d = δβ²`, `δ ∈ {r, r·i}`, `r ∈ prods L2`; Mathlib's Pythagorean
     classification, no UFD), `side_ok` (norms of `η_d`, non-divisibility side conditions, by the kernel), tests
     `cluster` at 5, 7, 31 (`p ∥ c'`, `p ∤ A'd`), `typeI` at 13, 37, 193, 17755657 (`p ∣ B`, `π ∣ θ`, `ρ ∤ θ`, the two
     residue maps `i ↦ rρ, rπ`), `typeIV` at 241, 1481 (`p ∥ A'`, `p² ∣ c'`); `check2_ok` by the kernel.
     The cover hypotheses (`hcovB`, `hcpS`, `hdS`: every prime of `B`, `c'`, `d` is in the list) are kernel-checked
     factorisations (`cover_of_factor`).
  6. `#im μ ≤ #T3 ≤ 3` and `2^r·2 ≤ 3 ⇒ r = 0`.
- *Completeness of the primes* is not needed for soundness (each test is a proved implication; a missing test can
  only weaken the bound). As it happens every prime of `2·disc` is used: stage 1 at ∞, 2, 3, 41, 241; stage 2 at
  5, 7, 13, 31, 37, 193, 241, 1481, 17755657 (union = all twelve bad primes); and the survivors are already exactly
  the 2-Selmer group (below). K8's own forges F7, F8 (run 46350045142) show the tests at 17755657 and at 31 are each
  needed (without either, an extra class survives: the kernel rejects `check2` then).
- *Independent recomputation* (`r17n/selmer861.py`, `r17n/descent_quad.py`, exact arithmetic, no PARI): `Sel²(E0)` over
  `ℚ × ℚ(i)` = `{(1,1), (1, 241·1481·i)}` = image of `E0(ℚ)[2]` (the class of `(0,0)` is `(B, −θ) ≡ (1, 241·1481·i)`,
  since `A' − c'i = 356921i·(1125721 − 1424561i)²`, kernel-checked as `R17nControls.neg_theta_class`); the x-map
  Selmer set is exactly K8's `D1 = {1, 92833, 17755657, 92833·17755657}`. So K8's survivors are exactly the
  2-Selmer group, `Ш(E0)[2] = 0`, and `T3` has in fact two elements (the bound 3 is not sharp but is enough).
  PARI: `ellrank` [0,0,0,[]], `ell2cover` one covering, torsion ℤ/2. Kernel controls agree: `surv_pass` (both
  survivors pass all nine stage-2 tests), `D1_pass` (the four classes of `D1` pass every stage-1 test).
- *Forged variants refused* (H1–H15, run 46349024898), including the four the brief names: a class removed from the
  table (H1; also both survivors, H2, H3), a wrong prime (H4 cluster at 11, H5 `eulC` at 43), the curve with `B`
  changed (H8, `B + 5`; PARI rank bounds [1,1] there) and `A` changed (H9), `#im μ ≤ 4` (H6 abstract, H7 on `E0`).
- *Gaps (wording only)*: G1 `Descent861.lean:6` and `GaussDescent.lean:9` say "Experiment, not counted" — stale once
  the owner counts (861,620). G2 `Descent861.lean:22` "`Ψ(im μ)` has at most three elements (the two classes and that
  of `(0, 0)`)": true, but the class of `(0,0)` *is* the second class (`neg_theta_class`); say so. G3 the trusted base
  (Stoll's library, Mordell–Weil) is named nowhere in the two files.

### D2. `finite_E861`, `finrank_E861'` — **hold** (same statement, see D1).
### D3. The generic lemmas of `GaussDescent.lean` (`iota_mul`, `pmA_modEq`, `qrI_of`, `split_beta`, `pyth`, `strip_all`, `descent2`, `cluster`, `typeI`, `typeIV`, `descent_isog'`, `eulC_sound`, `eulZ_sound`) — **hold** as stated (each statement read; all kernel-checked, standard axioms).

### Forged claims and controls for part 1 (files `r17n/lean/R17nForge.lean`, `r17n/lean/R17nControls.lean`)

`R17nForge.lean` (run as `lean_rank/scripts/R17nForge.lean`, run 46349024898, log
`lean_ci/out/r17n-ctl/logs-rank/run_scripts_R17nForge.lean.txt`): exit 1, errors at 23 28 33 41 50 57 66 70 74 77 82 85 88 94 99.

| # | forged claim | line | Lean's refusal | false? |
|---|---|---|---|---|
| H1 | stage-1 table without the class 92833 passes `check1` | 23 | `decide` proved it false | yes (92833 is in the x-map Selmer set; `D1_pass`) |
| H2 | survivors without `(1, 241·1481·i)` pass `check2 1 1` | 28 | `decide` proved it false | yes (`surv_pass`) |
| H3 | survivors without `(1, 1)` pass `check2 1 0` | 33 | `decide` proved it false | yes (`surv_pass`) |
| H4 | cluster test at 11 (`11 ∤ c'`) via `cluster` | 41 | `hcp : c' = 11·c₁` reduces to `False` | proof attempt |
| H5 | `eulC` at 43 (`43 ∤ A² − 4B`) via `eulC_sound` | 50 | `h1 : 43 ∣ A² − 4B` reduces to `False` | proof attempt |
| H6 | `2^r·2 ≤ 4 ⇒ r = 0` | 57 | omega: counterexample `r ≥ 1` | yes (`r = 1`) |
| H7 | K8's last step from `#im μ ≤ 4` on `E0` | 66 | omega: counterexample `finrank ≥ 1` | proof attempt |
| H8 | `finrank_E861` for `B + 5` | 70 | type mismatch | PARI: rank bounds [1,1] |
| H9 | `finrank_E861` for `A + 1` | 74 | type mismatch | — |
| H10 | `#E0(ℚ)[2] = 4` | 77 | unsolved `1 + 1 = 4` | yes |
| H11 | squares mod 32 without 17 | 82 | `decide` proved it false | yes (`7² ≡ 17`) |
| H12 | `qrI 241 (−1) = false` | 85 | `decide` proved it false | yes |
| H13 | `qrI 41 3 = true` | 88 | `decide` proved it false | yes |
| H14 | `μ(O)` in a set without the class `(1,1)` | 94 | unsolved `1 = (cls 1, clsK c1) ∨ 1 = Ψ …` | yes |
| H15 | stage 1 alone excludes every class of `D1` | 99 | `decide` proved it false | yes (`D1_pass`) |

`R17nControls.lean` (module `LeanRank.R17nControls`, compiled in run 46349024898, 8 `#print axioms` lines, all
standard): `eq_iff`, `finrank_plain`, `T_ns`, `T_ne_zero`, `step_three`, `neg_theta_class`, `surv_pass`, `D1_pass`.

### Exact replacement text, part 1 (comments only; editing them changes olean hashes, so apply with the next real change)
1. `lean_rank/LeanRank/Descent861.lean:6` and `lean_rank/LeanRank/GaussDescent.lean:9`: replace
   "`Written by an AI model (k8, run 17); not read by a person.  Experiment, not counted.`" with
   "`Written by an AI model (k8, run 17); not read by a person.  Reviewed by a separate AI agent (r17n, run 17: holds). Used by `NoMSS861Final.lean` (K10); counted only if the owner so decides (`docs/DECISIONS.md`). Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5 (Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).`"
2. `lean_rank/LeanRank/Descent861.lean:22-23`: replace
   "`* hence `Ψ(im μ)` has at most three elements (the two classes and that of `(0, 0)`), and`"
   with
   "`* hence `Ψ(im μ)` has at most three elements (the two classes and that of `(0, 0)`; in fact the class of `(0, 0)` is the second class, since `A' − c'i = 241·1481·i·(1125721 − 1424561i)²`, so the image has exactly two elements, review r17n), and`"
3. Wherever LEDGER/DECISIONS state the (861,620) rank-0 step as tier A, add: "`(full 2-descent over ℚ × ℚ(i) in Lean, K8, `LeanRank.Descent861.finrank_E861` and `finite_E861`; separate review r17n: holds, all 21 modules of its import closure compiled from source in GitHub run 46347003465; its two surviving classes are exactly the 2-Selmer group, recomputed in exact arithmetic by the review)`".

## Verdicts, part 2: the ℚ(√2) descent, K8 cf1081f (written before reading `reports/k8.md`)

### Q1. `LeanRank.Descent809.finrank_E809` — **holds**
Plain statement: for `W : y² = x³ + 3729952748x² + 286616173619549764x` over ℚ (`Wc a b`), `Module.finrank ℤ W(ℚ) = 0`;
also `finite_E809 : Finite W(ℚ)`. No hypothesis. Axioms: propext, Classical.choice, Quot.sound. Same trusted base as part 1.
- *The curve*: `W` ≅ K1's ℤ/2 curve `[0,−1,0,−4350899660484700737,3487581724270396365227526273]` (the minimal model K9's
  `hrank_of_min` uses, `x_min = x + 1243317583`); `W` is 2-isogenous to the twist by −1 of the Jacobian of
  `Y² = 809·L1L3L4L5` at (809,409) (PARI, `r17n/curve809.py`; the untwisted Jacobian is not in `W`'s isogeny class).
  `W` is *not* in the isogeny class of the recorded `rank0_curve` `+14` of `second_123.jsonl` (that is the other route,
  `q₊L1L4`, `d = 661762`); the link from the chain to `W` is K9's, reviewed by R17M given `hrank`.
  `a = 2a'`, `b = a'² − 2m'²`, `a' = 1864976374`, `m' = 1263234084 = 2²·3·7·29·641·809`, `b = (2·409·809²)²`;
  conductor `2⁶·3·7·29·409·641·809²`; torsion ℤ/2; PARI `ellrank` [0,0,0,[]].
- *Argument*: as part 1, with `ℤ[√2]` for `ℤ[i]`: `pyth2` (`x² − 2y² = c²` ⇒ `x + y√2 = k·β²`, proved by parity and
  coprime factorisation, no UFD; units of norm −1 cannot occur since the norm is a square, and `2 = (√2)²` is folded
  in `descent2'`); stage 1 `{1, 409·809, 2·809, 2·409}` by `eulC` at 29 and the mod-16 table (`check1_ok`); stage 2 by
  the real place (`real2`: the conjugate embedding `√2 ↦ −√2` makes `σ(α) > 0` and `σ(η̄_d) > 0`, so `r > 0`),
  `cluster2` at 3, 7, 641, `typeI2` at 409, `typeIV2` at 809 (skipped when `809 ∣ d`; then the other tests decide), and
  `t64` (squares of `ℤ[√2]` modulo 64 as a bit mask, `sqMask_ok` by the kernel; `t64_of` reduces a solution to `e = 1`
  or `u = 1` by multiplying by `e^15`, resp. `u^15`, which is sound since odd `t` has `t^16 ≡ 1 mod 64`), `check2_ok`;
  `Ψ` injective; `#T3 ≤ 3`; `#E(ℚ)[2] = 2` (`g` has no rational root because `√2 ∉ ℚ`, `irrational_sqrt_two`).
  Every bad prime is used: 2 (mod 16, mod 64), 3, 7, 641 (cluster), 29 (eulC), 409, 809, and the real place.
- *Independent recomputation* (`r17n/descent_quad.py`, exact, no PARI, validated on part 1): `Sel²(W)` over `ℚ × ℚ(√2)` =
  `{(1,1), (1, 809)}` (dim 1 = dim W(ℚ)[2]); the class of `(0,0)` is `(1, −θ) ≡ (1, 809)` (`−θ = 809·(1218 − 641√2)²`,
  kernel-checked as `R17nControls809.neg_theta_class`); x-map Selmer set `{1, 818, 1618, 330881}` = K8's `D1`. So K8's
  survivors are exactly the 2-Selmer group (Ш(W)[2] = 0), as for 861. Kernel controls `surv_pass`, `D1_pass` agree.
- *Forged variants refused* (J1–J14, run 46351667692): a class removed from `D1` (J1), each survivor removed (J2, J3),
  wrong primes (J4 cluster at 5, J5 `eulC` at 31), `#im μ ≤ 4` (J6), `b` changed (J7), `a` changed (J8), `#W(ℚ)[2] = 4`
  (J9), `3` a square mod 64 (J10), `2` a residue mod 29 (J11), the image without the identity (J12), stage 1 excluding
  `D1` (J13), `r = −1` passing the real place (J14).
- *Gaps (wording only)*: `Descent809.lean:7`, `Sqrt2Descent.lean:6` "Experiment, not counted" (stale if counted);
  `Descent809.lean:21` "at most three elements" — exactly two (`neg_theta_class`); the trusted base is not named.
  `Descent809.lean:9`/`:261` call `W` "809's `ℤ/2` curve (K9's model)": add that it is 2-isogenous to `E⁽⁻¹⁾` of
  `809·L1L3L4L5` (not the recorded `+14` curve), so readers do not look for it in `second_123.jsonl`.

### Q2. `finite_E809` — **holds** (see Q1). Q3. The lemmas of `Sqrt2Descent.lean` (`iota2_mul`, `pyth2_prim`, `pyth2`, `descent2'`, `cluster2`, `typeI2`, `typeIV2`, `real2`, `sqMask_ok`, `sq64_of`, `t64_of`) — **hold** as stated.

### Forged claims for part 2 (`r17n/lean/R17nForge809.lean`, run 46351667692)

| # | forged claim | line | Lean's refusal |
|---|---|---|---|
| J1 | stage-1 table without 818 passes `check1` | 23 | `decide` proved it false |
| J2 | survivors without `(1, 809)` pass `check2 1` | 28 | kernel rejects `decide +kernel` (evaluates to false) |
| J3 | survivors without `(1, 1)` pass `check2 1` | 33 | kernel rejects `decide +kernel` |
| J4 | `cluster2` at 5 (`5 ∤ m'`) | 41 | `hcp : m' = 5·c₁` reduces to `False` |
| J5 | `eulC_sound` at 31 (`31 ∤ a² − 4b`) | 50 | `h1` reduces to `False` |
| J6 | last step from `#im μ ≤ 4` | 59 | omega: counterexample `finrank ≥ 1` |
| J7 | `finrank_E809` for `b + 1` | 63 | type mismatch |
| J8 | `finrank_E809` for `a + 2` | 67 | type mismatch |
| J9 | `#W(ℚ)[2] = 4` | 70 | unsolved `1 + 1 = 4` |
| J10 | `sq64 ⟨3, 0⟩ = true` | 74 | kernel rejects `decide +kernel` |
| J11 | `qrI 29 2 = true` | 77 | `decide` proved it false |
| J12 | `μ(O)` in a set without `(1,1)` | 83 | unsolved `1 = (cls 1, clsK 809) ∨ 1 = Ψ …` |
| J13 | stage 1 excludes every class of `D1` | 88 | `decide` proved it false |
| J14 | `ok2 1 (−1) = true` (real place) | 91 | `decide` proved it false |

Controls (`LeanRank.R17nControls809`, all standard axioms): `eq_iff`, `finrank_plain`, `T_ns`, `T_ne_zero`, `neg_theta_class`, `surv_pass`, `D1_pass`, `sq64_one`.

### Exact replacement text, part 2 (comments only)
1. `lean_rank/LeanRank/Descent809.lean:7` and `lean_rank/LeanRank/Sqrt2Descent.lean:6`: replace "`Experiment, not counted.`" with "`Reviewed by a separate AI agent (r17n, run 17: holds). Counted only if the owner so decides (`docs/DECISIONS.md`). Trusted base: the Lean kernel, Mathlib v4.36.0 and M. Stoll's `EllipticCurves` 2164fb5 (Mordell–Weil `fg_point_of_numberField`, `card_range_μ`, `card_ker_nsmul_two`).`"
2. `Descent809.lean:9-10`: after "`(K9's model `Wc 3729952748 286616173619549764` of 809's curve)`" insert "`; with `x = X − 1243317583` it is exactly K1's minimal model `[0, −1, 0, −4350899660484700737, 3487581724270396365227526273]`, 2-isogenous to the twist by −1 of the Jacobian of `Y² = 809·L1L3L4L5` at (809,409) (not the curve `+14` recorded in `second_123.jsonl`)`".
3. `Descent809.lean:21`: replace "`* hence `Ψ(im μ)` has at most three elements, and`" with "`* hence `Ψ(im μ)` has at most three elements (in fact two: the class of `(0, 0)` is `(1, 809)`, since `a' − m'√2 = 809·(1218 − 641√2)²`, review r17n), and`".
4. Where LEDGER/DECISIONS state the 809/609 rank-0 step as tier A, add: "`(full 2-descent over ℚ × ℚ(√2) in Lean, K8, `LeanRank.Descent809.finrank_E809`, `finite_E809`; separate review r17n: holds, all 22 modules of the import closure compiled from source in GitHub run 46351684098; the two surviving classes are exactly the 2-Selmer group, recomputed in exact arithmetic by the review)`".

### After the verdicts: K8's report read (04:23 UTC)
`reports/k8.md` agrees with every finding above (its own Selmer groups `{1, i·241·1481}` and `{1, 809}`, the x-map sets,
the survivors, run ids 46345617266, 46346344952, 46349673211, 46350781038). One item it lists as not done — "that the Lean
`Wc 3729952748 286616173619549764` is the minimal model of 809's curve" — is checked here exactly: substituting
`x = X − 1243317583` gives `X³ − X² − 4350899660484700737X + 3487581724270396365227526273`, K1's minimal model, coefficient
by coefficient (no scaling). Nothing in K8's report changes a verdict.

## Files (all in `/home/claude/conductor/r17n/`)
`curve861.py`, `curve809.py` (curve identification, PARI); `selmer861.py`, `descent_quad.py` (my exact descents; outputs
`selmer861.out`, `descent809.out`); `pari861.py`; `posrank.py` (rank bounds of the B+5 forge curve); `lean/R17nControls.lean`,
`lean/R17nForge.lean`, `lean/R17nControls809.lean`, `lean/R17nForge809.lean`; `closure861*.txt`, `closure809_files.txt`;
the exported trees `tree/` (a10ab35), `tree_4895436/`, `tree_cf1081f/` and the build trees `build1`–`build5`. Lean CI logs:
`~/rh-replay/mss/scratch/lean_ci/out/{r17n-fresh,r17n-ctl,r17n-k8b,r17n-fresh809,r17n-ctl809}/` on the Mac.
`#print axioms` lines added (in my own control modules only, not in any builder's tree): 8 in `LeanRank.R17nControls`,
8 in `LeanRank.R17nControls809`. I edited no builder file and committed nothing.

## Final

Written 04:25 UTC 30 Nov 2026 (hard stop 18:00; nothing left that needs the time).

**Bottom line: both descents hold.** `LeanRank.Descent861.finrank_E861` / `finite_E861` (K8 a10ab35, byte-identical to
K10's copy in cbcb3f2; also K8's 4895436) and `LeanRank.Descent809.finrank_E809` / `finite_E809` (K8 cf1081f) say, with no
hypothesis, that `E0(ℚ)` resp. `W(ℚ)` is finite (rank 0) for exactly the chain's curves (861: ≅ the recorded `+23`
rank-0 curve and the twisted Jacobian of `713842·q₊L2L3`; 809: K1's minimal ℤ/2 curve, 2-isogenous to `E⁽⁻¹⁾` of
`809·L1L3L4L5`). Every module of both import closures was compiled from source on GitHub (runs 46347003465,
46351684098), full rank jobs with my controls and forges green (46349024898: 370/370; 46351667692: 395/395 standard axiom
lines); 29 forged claims refused, one error each, for the stated reasons. My own exact descents give 2-Selmer groups
`{1, 241·1481·i}` and `{1, 809}`, exactly K8's survivors (= the images of the 2-torsion), and x-map sets equal to K8's
`D1`. Trusted base: Lean v4.36.0, Mathlib fc4f59e, Stoll's EllipticCurves 2164fb5 (Mordell–Weil). Gaps: wording only
(stale "Experiment, not counted", "at most three" where it is two, trusted base unnamed). Not done: K9's use of
`finrank_E809` (not yet in K9's branch when I finished); no person has read any of this.
