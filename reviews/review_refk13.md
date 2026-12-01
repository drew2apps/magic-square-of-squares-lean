> Integrator's note (i19, run 19; an AI model, not read by a person): the report of REFK13, the separate hostile audit of build agent K13's Lean modules `lean_rank/LeanRank/M3Identities.lean`, `M3Finite.lean`, `M3Rank.lean` against the M3-12 paper (posted as aiXiv:2612.00004v1; not in this release), copied unedited from the conductor's reports folder (`reports/refk13.md`, Final of 06:43 UTC 1 December 2026; sha256 0bc8cd9384bf0e16…). Verdict: every one of the 127 Lean statements is true and is about the paper's objects, kernel-checked with standard axioms only; K13's proposed public sentences overstate four things, so the paper and the aiXiv record may say "kernel-checked in Lean" only with its § "Wording, rewritten". Applied by K13 (run 19, commits b6287d7, cad9d33): L1 (`prop62` completed to every row), L2 (stale header), L3 (a non-degenerate control C7 on Γ+), W2 (`table1_ranks` on all seventeen rows), H1 in `ci_new.yml`, P1 (the paper pinned by SHA-256 and aiXiv id in the three headers), its forged claims R1–R12 (in `lean_rank/scripts/M3IdentitiesForge.lean`, 38 in all) and controls P1–P2 (in `M3IdentitiesChecks.lean`); by i19: H1 also in `.github/workflows/lean-ci.yml`, and its rewritten wording in `LEDGER.md` (the row on M3-12's Lean check). Its line numbers refer to K13's tree at 17ee1d9, before those changes. Paths in it (`/home/claude/...`) are the conductor's machine.

# REFK13: hostile audit of K13's M3-12 Lean modules against the paper

Written by an AI model (refk13), not read by a person.

Started: Tue Dec  1 06:25:00 UTC 2026. Worktree /home/claude/conductor/refk13_wt (detached at 17ee1d9). Hard stop 18:00 UTC 1 Dec 2026.

## Log
- 06:25 read BRIEF_COMMON17, BRIEF_LEAN17, k13.md; worktree created (detached 17ee1d9). Diff vs 272b373:
  7 files, new only (M3Finite 421, M3Identities 1031, M3Rank 172, Checks 67, Forge 97 lines, .lean-ci/run, .lean-ci/strict).
- 06:28 read the paper (tex, header "v5h"; numbering checked: eq (1)=eq:eta4, (2)=eq:eta4hom, (3)=eq:F; Lemma 2.1,
  3.2, 3.5, Computation 4.1, Lemmas 5.2-5.4, Prop 5.5, Lemma 6.1, Prop 6.2, Table 1 = tab:parity) and all five Lean
  files in full. Theorem counts: 88 / 27 / 12 = 127, one `#print axioms` line per theorem, names match one to one.
  No sorry/admit/native_decide/axiom/implemented_by/extern/unsafe/maxHeartbeats in the five files.
- 06:30 CI evidence (Mac, lean_ci/out/k13-full): run 46588726727 success; tarball k13_9.tgz files have the SAME
  sha256 as my worktree 17ee1d9 (38b19f45.. M3Identities, db9765ed.. M3Finite, 1b6785af.. M3Rank, f7f9e2ae.. Forge,
  04d00be3.. Checks); 1724/1724 axioms lines answered, the 127 M3 lines: 29 [propext, Classical.choice, Quot.sound],
  76 [propext, Quot.sound], 22 [propext]. Forge log read in full: 26 errors at the 26 lines, each a refusal
  (ring/unsolved goals 15, decide-false 6, kernel-rejected decide +kernel 2, norm_num False 3). Peak RSS M3Finite
  3858 MB, M3Identities 3611 MB (near the 4 GB chunking line of BRIEF_LEAN17).
- 06:33 independent SymPy (my own code, /home/claude/conductor/refk13_scratch/indep1.py, indep2.py):
  (a) at the 8 triple points, o computed in the paper's own coordinates A = l_P/L0, B = l_Q/L0 (not K13's (u,v)):
  o = 2,2,2,2 on E=0 and 1,1,1,1 off it; e = 4 / 3; nu computed DIRECTLY by pulling back to the xi-cover of (R2)
  (least xi-degree of numerator minus that of the denominator form): nu = 4 at all eight. Agrees with K13 and the paper.
  (b) Table 1 recomputed from scratch on rational parametrisations of all 17 curves (alpha=0, beta=0, the four
  sqrt3 lines, Gamma+, Gamma- via a rational point, the nine cell lines), orders = root multiplicities of the pulled
  back forms, rank over F2 by elimination: every (b, r, genus, components) equals Table 1 and K13's Lean data; the
  parity supports equal K13's lists point for point (Gamma+: two simple points each on cells (-1,-1), (0,0), (1,1)).
- 06:35 lean-ci refk13-1 started (rank only; targets the three modules; run K13's forge + checks and my
  RefK13Forge.lean R1-R12, RefK13Checks.lean P1-P2).
- 06:40 **lean-ci refk13-1, run 46591649052: success** (rank, targets M3Identities/M3Finite/M3Rank, base main
  be84e3c, changed files = the five K13 files (identical hashes) + my two scripts + .lean-ci). K13's forge again
  refused at exactly its 26 lines; K13's checks exit 0; **my RefK13Forge.lean: 12 errors at exactly lines
  20 23 26 29 32 35 38 41 44 47 50 53, every one a refusal** (unsolved goals / ⊢ False / decide proved false / kernel
  rejected decide +kernel; no unknown name, ambiguity, synthesis failure, timeout, parse error); my RefK13Checks.lean
  exit 0. Peak RSS M3Identities 3596 MB, M3Finite 3456 MB.
- 06:41 paper pinned: Carlson_rational_curves_magic_squares_v3.tex sha256 29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea
  (= M3_12_v3.tex; header says "v5h"; differs from v5h/M3_12_v5h_r1.tex in wording only in the lines I diffed). I did
  not check that aiXiv:2612.00004v1 is byte-identical to it.

## Verdict (one line)
Yes, with rewording: every one of the 127 Lean statements is true, checks the object the paper means (same (E, α, β),
same w = x × dx, same cell indexing, same sign of Γ±), and was kernel-checked with standard axioms only (CI runs
46588726727 and 46591649052); but K13's proposed sentences overstate four things (ν = 4, "r as a dimension", "genus and
components", "the" identities and counts), so the paper/aiXiv may say "kernel-checked in Lean" only with the wording
of § "Wording, rewritten" below.

## Ranked findings (none breaks a theorem; all but W5 are about what the words claim)
1. **W1 (medium) "ν = 4 (Computation 4.1(2))" is not a Lean fact.** ν (§3.4: least ξ-degree upstairs) is not defined in
   Lean, and Lemma 3.5's ν = 4o + 3m − 4e is not formalised. `M3Finite.comp41_e` proves 4·oAt x + 12 = 4·eAt x + 4 where
   `eAt` is computed from the incidences but `oAt x := if x.1 = 0 then 2 else 1` is a hand-typed table; its link to the
   expansions `M3Identities.tp_*` is by reading (eight cases; I checked it, and recomputed o in the paper's own A, B
   coordinates and ν directly on the ξ-cover in SymPy: ν = 4 at all eight). Say "the arithmetic 4o + 3m − 4e = 4".
2. **W2 (medium) "the rank r (as a dimension over F₂)".** `M3Rank.table1_ranks` proves finrank (ZMod 2) of the span
   of 1 and the v_P in (ZMod 2)⁹ equals r + 1. The paper's r is the dimension of the image in F₂^𝓘/⟨1⟩ (for a cell line,
   in F₂^{𝓘∖{c}}/⟨1⟩); r = (r + 1) − 1 is one unformalised line. `table1_ranks` covers only one of the four lines
   α ± β = ±√3E (the other three have only `spanCard` in `row_sqrt3_pm/mp/mm`; my control P1 derives their finrank, so
   this is a gap of statement, not of truth).
3. **W3 (medium) "the genus 1 + 2^{r−2}(b−4) and the number of components" (paper) / "genera and component counts"
   (aiXiv).** `table1` evaluates the formula `genus b r` and 2^(8−r), 2^(7−r) by `norm_num`; `genus_RH` shows the
   formula solves 2g − 2 = −2^{r+1} + b·2^{r−1}. Neither the genus of a curve nor a number of components is a Lean
   object (Lemma 6.1 is unformalised, as K13 says). Say "the values of the formulas of Lemma 6.1".
4. **W4 (medium) "for every row of Table 1, the parity vectors".** For the lines the supports are computed from
   incidences (`through`), with "order 1 at a transversal crossing" unformalised; for Γ± they are typed in
   (`gamParity` = two copies each of e(−1,−1), e(0,0), e(1,1)), supported by `gam_plus_restrict` (squares on six cell
   lines, quadratics on three), `gam_plus_discriminants` (96, 96, −48 ≠ 0) and `row_gamma` (Γ± avoid the 20 points);
   "order = root multiplicity" is unformalised. My SymPy recomputation of all 17 rows (orders on rational
   parametrisations) matches every support, b, r, genus, component count.
5. **W5 (low-medium) "The polynomial identities and the finite counts used in the proof are checked".** Not all are:
   the upstairs orders [2,1,0,1,0] / [2,1,2,1,0] of Computation 4.1(1)'s first paragraph, the chart (R1) cross-check and
   Appendix B, the 32/256 node counts of Lemma 2.2 (`node_conic_counts` is arithmetic 2⁶/2 = 32, 8·32 = 256, not a
   count), Lemma 5.4's "meeting in two points" (only the substitution `K_pm_meet`) and its Euler-number remark, the base
   points of K_λ at infinity (`Kc_base_converse` is the chart c₀ = 1, with the subtraction of two members already done),
   Remark 5.6. Say "the following identities and finite computations".
6. **W6 (low) "The identities are proved over every commutative ring, the counts over ℤ and ℤ[√3]".** Lemma 5.2's
   solution set, `K_smooth`, `K_singular_affine`, `conK_smooth`, `gam_smooth`, `kappa_first_integral` are over a field
   (of characteristic 0 where needed). Reword.
7. **L1 (low) `prop62` is not the "collected" Proposition 6.2 its docstring says:** it omits row β = 0's LineRow, all
   four √3 LineRows, the centre-line `rows_cells` part and the component counts 2^(7−r). The parts exist as separate
   theorems; rename or complete before citing `prop62` by name.
8. **L2 (low) stale docstring:** M3Finite's header says "a subgroup with 2^(r+1) elements has dimension r + 1" is not
   checked; M3Rank now checks it.
9. **L3 (low) non-vacuity control C3 is degenerate:** it instantiates `kappa_first_integral_ring` with p = u = κ = 0
   (the line β = 0, Dr p = 0). The hypotheses are consistent, so the theorem is not vacuous, but no control exercises a
   non-linear integral curve. SymPy: on Γ+ (rational parametrisation) F = 0, κ = 1, u² − 1 ≠ 0, p′ ≠ 0, so such a
   control exists (optional).
10. **H1 (low, harness) the forge harness's breakage filter is incomplete:** ci.yml greps only unknown name / recursion /
    timeout / parse error. A single "ambiguous, possible interpretations" or "failed to synthesize" error at a forge's
    line would pass as a refusal (K13's own F26 bug was caught only because it gave three errors on one line, and
    duplicates break the line list). Add `ambiguous|failed to synthesize|function expected` to the grep (not "type
    mismatch": `decide +kernel` refusals print "(kernel) application type mismatch", F19, F20, my R3).
11. **M1 (info) memory:** peak RSS M3Finite 3.46-3.86 GB, M3Identities 3.6 GB per process, near BRIEF_LEAN17's ~4 GB
    line. Not a correctness issue.
12. **P1 (info) pin the paper:** the Lean headers cite "v3 of 30 November 2026"; the file's own header says v5h and
    Lemma 3.5 exists only from v5h on. Cite it by SHA-256 29f99be6…bc1ea and check the numbering against the posted
    aiXiv:2612.00004v1 (I did not see the posted file).

## Task 1: every theorem, in plain maths, against the paper
Notation: Ñ = formula (2); N(x, dx) := Ñ(x; x × dx) (`NtX`); identities are for every commutative ring R, hence
polynomial identities over ℤ (take R a polynomial ring), so displayed coefficients of distinct monomials in (df, ds) etc.
are the coefficients. Verdict per item: H = holds as the paper uses it; HG = holds with the stated gap.

### M3Identities (88)
- **(1)/(2), §4 symmetry, 19 theorems — H.** `NtX_eq_cross` (rfl: N is Ñ at w = x × dx with w = (αdβ − βdα, βdE − Edβ,
  Edα − αdE), the paper's w), `prodNC_eq` (∏_{c≠0} ℓ_c written out), `eq1_eq2` (N(1,a,b; 0,da,db) = Q(a,b;da,db): (2) at
  E = 1 is (1); w₁ = −db carries the sign of the 4αβ term), `prodNC_one`, `denom_one` (denominator at E = 1 is D),
  `NtX_weight` (N(λx; λdx + dλ·x) = λ¹⁰N), `cross_scale` ((λx) × d(λx) = λ² x × dx), `denom_weight` (weight 10),
  `cross_negAlpha` (α ↦ −α sends w to (−w₀, w₁, −w₂)), `cross_swap` (α ↔ β sends w to (−w₀, −w₂, −w₁)), `Nt_negAlpha`,
  `Nt_swap` (Ñ fixed with those w-actions), `Nt_neg_w` (Ñ even in w), `NtX_negAlpha`, `NtX_swap`, `ell_negAlpha`
  (ℓ_(i,j) ↦ ℓ_(−i,j)), `ell_swap` (ℓ_(i,j) ↦ ℓ_(j,i)), `denom_negAlpha`, `denom_swap`. Exactly §4's sentences. (That
  the two maps generate a group of order 8 is not stated; not needed.)
- **Computation 4.1(1), 13 theorems — H.** `comp41_corner`: N((f − s, s, 1); (df − ds, ds, 0)) = Σ C_k df^k ds^{4−k} with
  C₀ = −2f(s − f)(f² − 1), C₁ = 6f(s − f)(f² − 1) as printed (chart β = 1, f = E + α, L_(1,0)); `comp41_edge` likewise
  on L_(1,1) with the printed −2f(f−1)(f−2)(s+1−f), 6f(f−1)(f−2)(s+1−f); `comp41_corner_edge_dvd` (f divides the four;
  trivial once displayed); `comp41_line_i_j` ×8: on every non-central L_(i,j), chart β = 1, x = (f − is − j, s, 1),
  N = f·(C₀′ds⁴ + C₁′df ds³) + df²·R, i.e. the ds⁴ and df ds³ coefficients vanish on f = 0, which is what Lemma 3.2 asks
  for a simple pole (k = 0, 1 need ord ≥ 0; the other ℓ_c and E² are units at the generic point of L_c in this chart);
  `comp41_centre`: chart α = 1, x = (E, 1, γ), the five printed coefficients E²(1 − E²), 0, 3E²(E² + γ² − 1),
  2γE(1 − γ² − 3E²), 3E²γ² of dγ⁴, dEdγ³, …, dE⁴; `comp41_centre_dvd` (E², E², E², E, E², more than the E², E², E, E,
  1 Lemma 3.2 asks for the pole E²). Not checked: the upstairs orders [2,1,0,1,0], [2,1,2,1,0] (program-only, depend on s).
- **Computation 4.1(2) and Lemma 3.5's inputs, 17 theorems — HG (W1).** `tp_110, tp_m110, tp_101, tp_10m1` (chart E = 1,
  X = (1, ±1 + tu, tv) resp. (1, tu, ±1 + tv)) and `tp_001, tp_010, tp_011, tp_01m1` (charts β = 1, α = 1): N(X(tu, tv);
  dX) = Σ_{d ≥ o} t^d N_d with every N_d written; the t⁰ (and on E = 0 the t¹) coefficient is absent. Read in
  ℤ[t,u,v,du,dv], N_d is the degree-d part of N in (u, v). `tp_lowest_ne_zero`: each lowest part takes the value
  ±2 or 1 at an integer point, so is a non-zero polynomial; together: o = 1 off E = 0, o = 2 on it, exactly (not just a
  bound). Lemma 3.5 defines o in the coordinates A = ℓ_P/L₀, B = ℓ_Q/L₀; Remark 3.6 makes (u, v) legitimate; my SymPy in
  (A, B) gives the same o. `tp_110_display`, `tp_001_display`, `tp_001_display2`, `tp_011_display` (incl.
  w₁⁴ + 6w₁²du² − 4w₁du(w₁² + du²) + du⁴ = δ⁴), `tp_011_display2`: every printed display of Computation 4.1(2) is an
  identity. `lemma35_cone` (2y_M² = y_P² + y_Q² for the (R2) forms), `lemma35_partials` (their partials as Taylor
  coefficients), `lemma35_jacobian` (det ∂(y_P, y_Q)/∂ξ = 8y_M; Jacobian of (y_P², y_Q²) = 32y_P y_Q y_M). The formula
  ν = 4o + 3m − 4e itself is not formalised.
- **Lemma 5.2 and identity (3), 9 theorems — H.** `F_eq` (identity (3)), `Q_on_line` (on b = pa − u, Q = da⁴(2pu(p²−1)a
  + (u²−1)(u²−3p²))), `Q_vertical` (Q(a,b;0,db) = a²(a²−1)db⁴), `NtX_centre` (N ≡ 0 on E = 0), `line_integral_iff` (over a
  field of char 0: Q vanishes for all a iff the two coefficients vanish; "identically" read as "for all a ∈ K", same for
  infinite K), `lines_solutions` (exactly (0,0), (0,±1), (±1,±1), (±1,u) with u² = 3), `m3_sq_eq_three`, `m3_sq_eq_one`,
  `vertical_iff` (a ∈ {0, ±1}). With `M3Finite.fifteen_lines` (below): the paper's Lemma 5.2. The list `fifteenLines` is
  typed in; I checked by hand that its 15 vectors are the (u₀, −p₀, 1) of the eleven solutions, (−a₀, 1, 0), (1, 0, 0).
- **Lemma 5.3 and κ′ = 0, 4 theorems — H (caveat: exclusions).** `kappa_parts_partials` (P = p(p²−u²), S = u²−1: P_p =
  3p²−u², P_u = −2pu, S_u = 2u as Taylor coefficients), `kappa_cleared` (S²(κ_p + aκ_u) = −F: Lemma 5.3 times S²),
  `kappa_first_integral_ring` / `kappa_first_integral`: in a field K with a derivation D, D a = 1, D b = p, u = ap − b,
  F(a,p,u) = 0, u² ≠ 1 ⇒ D(p(p² − u²)/(u² − 1)) = 0 — exactly the step "κ′ = 0" of Proposition 5.5 (K = k(Γ), D = d/da).
  Not formalised: u² ≠ 1 (from p′ ≠ 0), Γ not vertical, and "κ′ = 0 ⇒ κ ∈ k".
- **Lemma 5.4, 14 theorems — H except "two points", base points at infinity (W5).** `Kc_puz` (K_λ in (p:u:z) =
  (−c₁:c₀:c₂) is u²(p + λz) = p³ + λz³), `tangent_line_kappa` (the tangent line at (1:a:b) is (u:−p:1) and κ =
  c₁(c₁²−c₀²)/c₂(c₂²−c₀²) there), `Kc_base` (the nine (1:i:j) lie on every K_λ), `Kc_base_converse` (chart c₀ = 1 only),
  `K0_lines`, `Kinf_lines` (three lines c₁ ∈ {0, ±c₀}, resp. c₂, through one point), `K_plus_one`, `K_minus_one`
  ((c₁ ∓ c₂)(c₁² ± c₁c₂ + c₂² − c₀²): signs as printed), `K_pm_meet` (substitution only), `Kc_partials`,
  `K_singular_affine` (the printed affine argument, by the certificate), `K_smooth` (homogeneous, all of ℙ², fewer
  hypotheses than "all partials vanish": λ ≠ 0, λ² ≠ 1, K = 0, ∂₁ = ∂₂ = 0 ⇒ c = 0; this is smoothness by ideal
  membership, the usual Jacobian notion, over any char-0 field, hence over k), `conK_taylor`, `conK_smooth` (the conics
  of K_{±1} smooth).
- **Γ± (Prop. 5.5, Table 1), 11 theorems — H.** `gam_taylor` (tangent of Γ_σ at x is Ax = ∇Γ_σ/2), `gam_plus_dual`,
  `gam_minus_dual` (C_±(A_±x) = 3Γ_±(x), Γ_±(B_±c) = 12C_±(c): Γ± is the dual of c₁² ± c₁c₂ + c₂² = c₀², matching
  "K_{+1} gives Γ+"), `gam_adjugate` (M·G = 6·1 for both signs), `gam_plus_integral`, `gam_minus_integral`
  (Ñ(x; A_±x) = q_±(x)·Γ_±(x), so Ñ(x; T_xΓ±) = 0 on Γ±: the integral-curve condition of §5.1 with c = T_xΓ),
  `gam_smooth`, `gam_plus_restrict`, `gam_minus_restrict` (restrictions to the nine cell lines in the chart E = 1 and to
  E = 0; the cell attributions in the docstrings are right: a + b = 1 is L_(−1,−1), a − b = 1 is L_(−1,1)),
  `gam_plus_discriminants`, `gam_minus_eq` (Γ− = Γ+ ∘ (β ↦ −β)).
- **`bremner` — H** (§2.4's parametrisation; not in K13's sentences).

### M3Finite (27)
- **Lemma 2.1, 11 theorems — H (ℤ vs k: one unformalised line, as K13 says).** `cross_cross` (x × (a × b) = (x·b)a −
  (x·a)b: a common point of two lines is proportional to a × b), `cells_spec`, `pair_counts` (48/24 ordered = 24/12
  pairs), `meet_unique` (every meet of two distinct cell lines is proportional to exactly one listed point),
  `allPts_spec` (20 pairwise non-proportional points, each a meet), `through_counts` (3 / 2 lines), `line_counts`
  (corner 2+4, edge 3+2, centre 4+0), `concurrent_iff_collinear` (det(1,i,j) = 0 ⇔ on a common triple point),
  `triple_midpoint`, `ell_mid` (2ℓ_M = ℓ_P + ℓ_Q). The triple points listed are the paper's. `node_conic_counts`: pure
  arithmetic (W5).
- **Computation 4.1(2), `comp41_e` — HG (W1).** e from incidences is right (4 on E = 0, 3 off); o is the typed `oAt`.
- **Parity data, 13 theorems — H for the finite data (W2, W4 for the words).** `idx_spec` (bit indices 0..8, 1 = 511),
  `row_alpha0`, `row_beta0`, `row_sqrt3_pp/pm/mp/mm` (`LineRow`: n is not a cell line, the listed points lie on n, are
  pairwise distinct, each cell line passes through exactly one of them, their supports are as listed, b = #points, the
  span of 1 and the v_P has 2^{r+1} elements; over ℤ resp. ℤ[√3]), `fifteen_lines` (15 distinct lines = 9 cell lines +
  the 6 others), `rows_cells` (each other cell line meets L_c at exactly one arrangement point; b = 6, 5, 4; span sizes
  2⁶, 2⁵, 2⁴ in the vectors supported off c, with 1 = 1_{𝓘∖c}), `rows_cells_printed` (the three printed cell-line
  rows of Table 1, point by point: I compared them with the .tex row by row), `row_gamma` (Γ± avoid all 20 points; the
  six printed tangency points of Γ+, each on exactly one cell line; transversal cells (−1,−1), (0,0), (1,1); b = 6,
  span 2⁴), `row_gamma_minus` (the same for Γ− with (−1,1), (0,0), (1,−1)). The printed √3 row matches `row_sqrt3_pp`
  point by point.
- **Genus/components, 3 theorems — HG (W3, L1).** `genus_RH`, `table1` (0/64, 49/4, 5/32, 17/4, 5/8, 1/16),
  `prop62` (partial collection).

### M3Rank (12) — H (W2).
`toVec_zero`, `toVec_xor` (XOR = addition in (ZMod 2)⁹), `ZMod2_cases`, `toVec_inj` (below 2⁹), `vecSet_nil`,
`vecSet_cons`, `xorSpan_cons`, `mem_span_iff` (the F₂-span is exactly the set of XORs of sub-lists),
`two_pow_finrank_span` (2^finrank = spanCard), `finrank_span_eq`, `LineRow_span`, `table1_ranks` (finrank = r + 1 for
α=0, β=0, α+β=√3E, Γ+, Γ−, the 4 corner, 4 edge lines and the centre line).

Nothing vacuous: every hypothesis set used is inhabited (C1-C6; K_smooth's and the smoothness lemmas' hypotheses hold
at 0; C1 shows λ² ≠ 1 is needed). Nothing checks a different object: I verified conventions for w (= x × dx, sign
immaterial since Ñ is even in w), the order (E, α, β) of coordinates (my forge R7 shows a swap would be caught), the
cell index (i, j) ↦ E + iα + jβ (my R2 shows a transposition would be caught), corners (±1,0),(0,±1) and edges (±1,±1)
as in §1, and the ± of K_{±1}, C_±, Γ±.

## Task 2: forges
- K13's 26 (F1-F26): all false (I read each; CI log shows one refusal per line in both runs). Real near-misses of real
  claims: F1-F6, F8, F9, F11-F20, F23-F26. Weak: F7 (forges the definition `low110`, not N's expansion), F10 (a numeral
  instance, (p,u) = (1,0)), F21, F22 (arithmetic of a plugged-in formula: 2^(7−5) = 8). None is a broken forge.
- Gaps K13's forge leaves: Γ+/Γ− mix-ups, transposed cell indices, the ambient space of a cell-line rank, the
  (E, α, β) ordering, certificate coefficients, the centre's exponent in e, finrank of the other √3 rows.
- Mine, `lean_rank/scripts/RefK13Forge.lean` (worktree /home/claude/conductor/refk13_wt, not committed), R1-R12, each
  checked false in SymPy (refk13_scratch/forgecheck.py) and refused by Lean at exactly its own line (run 46591649052,
  spec `'RefK13Forge:20 23 26 29 32 35 38 41 44 47 50 53'`): R1 Γ−'s tangent at a point of Γ+ (Ñ = −163072 ≠ 0);
  R2 transposed indices in the printed row of L_(1,0); R3 edge-line rank in F₂^𝓘 instead of F₂^{𝓘∖c} (2⁶ ≠ 2⁵);
  R4 Γ+'s tangency points with Γ−'s transversal cells; R5 (0:1:1) lowest part with +4uv; R6 e with the centre's
  exponent 1 (ν = 4 fails on E = 0); R7 chart α = 1 read as E = 1 in (1) = (2); R8 Lemma 5.4 certificate 9 → 3;
  R9 α + β = −√3E counted as a cell line; R10 κ with u² + 1; R11 Γ+ with Γ−'s inverse polarity; R12 finrank 6 for row
  α − β = √3E. Controls `RefK13Checks.lean` P1 (finrank = 7 for the three √3 rows missing from `table1_ranks`) and P2
  (Ñ(x; A₊x) = 0 at (2:2:1) ∈ Γ+, via `gam_plus_integral`): compile.
- Harness: matches error lines exactly and rejects duplicates; breakage filter incomplete (H1).

## Task 3: axioms and forbidden tools
No sorry / admit / native_decide / axiom / implemented_by / extern / unsafe / heartbeat options in the five files (grep).
127 `#print axioms` lines answered: 29 with {propext, Classical.choice, Quot.sound}, 76 {propext, Quot.sound}, 22
{propext}. `decide +kernel` only on closed list computations over ℤ, ℤ[√3] (Mathlib `Zsqrtd 3`, derived DecidableEq),
ℕ bit masks of < 2⁹ elements, with bounded quantifiers over ≤ 72-element lists; plain `decide` only on 3×3 integer
matrices (`gam_adjugate`), ZMod 2 and Bool. Built in 22-27 s; peak 3.5-3.9 GB (M1).

## Task 4: K13's proposed wording, phrase by phrase
| phrase (K13) | backed? | fix |
|---|---|---|
| "The polynomial identities and the finite counts used in the proof are checked" | no: not all (W5) | "Some of the algebra and finite computations … are checked" + explicit list |
| "formulas (1) and (2) and their symmetry" | yes | keep (say what: (2) restricts to (1), weight 10, invariance) |
| "the coefficients of Computation 4.1(1) and their divisibility, on all nine cell lines" | yes (printed coefficients on 3 lines, the needed divisibility on 9) | sharpen as below |
| "the expansions of Ñ at the eight triple points, the orders o" | yes, o read off a non-zero lowest part | keep |
| "the integers e read off the incidences" | yes | keep |
| "and ν = 4 (Computation 4.1(2))" | **no** (W1) | "and the arithmetic 4o + 3m − 4e = 4" |
| "identity (3) and the solutions of Lemma 5.2, with the fifteen line integral curves" | yes (field of char 0; list typed in, checked distinct and identified) | keep, say "over any field of characteristic 0" |
| "Lemma 5.3, and the step of Proposition 5.5 that uses it" | yes for κ′ = 0 given F = 0, u² ≠ 1 | say exactly that |
| "the factorisations of K_{±1} and the absence of singular points of K_λ for λ ∉ {0, ±1} (Lemma 5.4)" | yes | keep (+ K₀, K_∞, smooth conics) |
| "the dual conics Γ± and the fact that they are integral curves" | yes | keep |
| "the twenty intersection points of the cell lines and their incidences (Lemma 2.1)" | yes (over ℤ) | keep |
| "for every row of Table 1, the parity vectors" | partly (W4) | "the branch points with the supports of their parity vectors (from incidences; for Γ± from the restrictions)" |
| "the number b" | yes | keep |
| "the rank r (as a dimension over F_2)" | **no as worded** (W2) | "the dimension r + 1 of the F₂-span of 1 and the parity vectors" (and add P1's three rows to `table1_ranks`, or say "the size 2^{r+1} of that span") |
| "the genus 1 + 2^{r-2}(b-4) and the number of components" | **no as worded** (W3) | "the values of 1 + 2^{r−2}(b − 4) and 2^{8−r} (2^{7−r})" |
| "The identities are proved over every commutative ring, the counts over ℤ and ℤ[√3]" | partly (W6) | add "solution sets and smoothness over any field of characteristic 0" |
| the "not formalised" list | right but incomplete | add Lemma 3.5's formula, the exclusions of Prop. 5.5, κ′ = 0 ⇒ κ constant, r + 1 → r |
| aiXiv "every row of Table 1 with its ranks as F₂-dimensions, genera and component counts" | **no as worded** (W2, W3) | as below |

## Wording, rewritten (exactly true of the Lean at 17ee1d9 plus, for "r + 1" on all rows, P1's three statements)

**For the paper** (§1.4 or §8; ⟨SHA⟩ = the main commit that contains the three modules, ⟨run⟩ = the CI run on it):

> Some of the algebra and the finite computations of the proof are also checked by the kernel of the proof assistant
> Lean 4 (version 4.36.0, with Mathlib; modules `LeanRank.M3Identities`, `LeanRank.M3Finite` and `LeanRank.M3Rank` of
> [Repo] at commit ⟨SHA⟩, CI run ⟨run⟩; no axioms beyond Lean's standard three). Checked are: that formula (2)
> restricts to (1) at E = 1, has weight 10, and is invariant under α ↦ −α and α ↔ β, which permute the cell forms; in
> Computation 4.1(1), the coefficients printed for L_(1,0), L_(1,1) and E = 0, and on each of the nine cell lines the
> divisibility that Lemma 3.2 asks for; in Computation 4.1(2), the expansion by degree of Ñ(X; X × dX) at each of the
> eight triple points, whose lowest part (the printed one at the three points treated) is non-zero, of degree o = 1
> off E = 0 and o = 2 on it, the integers e from the incidences, and 4o + 3m − 4e = 4; identity (3), and, over any
> field of characteristic 0, the solutions of the equations in the proof of Lemma 5.2, with the fact that the fifteen
> resulting lines are distinct and are the nine cell lines, α = 0, β = 0 and α ± β = ±√3E; Lemma 5.3 with its
> denominators cleared, and that F(a, p, u) = 0 and u² ≠ 1 give κ′ = 0 for any derivation with a′ = 1 and b′ = p; the
> factorisations of K₀, K_∞ and K_{±1}, the smoothness of the conics in K_{±1}, and, by an ideal-membership
> certificate, that K_λ has no singular point for λ ∉ {0, ±1}; that Γ± are the dual conics of the conics in K_{±1},
> are smooth, and satisfy Ñ(x; T_xΓ±) = 0, so are integral curves; the twenty intersection points of the cell lines
> and their incidences (Lemma 2.1); and, for every row of Table 1, the branch points with the supports of their parity
> vectors (read off the incidences for the lines, off the restrictions of the equation to the cell lines for Γ±), the
> number b, the dimension r + 1 of the F₂-span of 1 and the parity vectors, and the values of 1 + 2^{r−2}(b − 4) and
> of 2^{8−r} (2^{7−r} over a cell line). Polynomial identities are proved over every commutative ring, the statements
> about solutions and smoothness over every field of characteristic 0, and the finite facts over ℤ and ℤ[√3]. Not
> formalised: the cover and its resolution (Lemmas 2.2 and 2.3); Lemmas 3.1–3.3 and Lemma 3.5, in particular its
> formula ν = 4o + 3m − 4e, of which only the inputs o, e and the arithmetic are checked; Propositions 4.2 and 5.1; in
> Proposition 5.5, the exclusion of u² = 1 and of vertical curves, the constancy of κ, the exclusion of λ ∈ {0, ∞},
> biduality and the Gauss map; Lemma 6.1 (Kummer theory, Riemann–Hurwitz, and the passage from r + 1 to r); the
> equality of the orders of vanishing with the multiplicities read off; and the deductions of Theorem 1.1 and
> Corollary 1.2.

**For the aiXiv record:**

> Lean: some of the algebra and finite computations in the proof of Theorem 1.1 are kernel-checked in Lean 4.36.0
> with Mathlib (`lean_rank/LeanRank/M3Identities.lean`, `M3Finite.lean`, `M3Rank.lean` of [Repo] at ⟨SHA⟩; 127
> theorems, standard axioms only; 26 forged variants refused; CI run ⟨run⟩): formulas (1)–(2) and their symmetry; the
> printed coefficients and the required divisibility of Computation 4.1(1), on all nine cell lines; the expansions at
> the eight triple points that give the orders o, the e from the incidences, and the arithmetic 4o + 3m − 4e = 4;
> identity (3), the solutions of Lemma 5.2 and its fifteen lines; Lemma 5.3 and the deduction κ′ = 0; the
> factorisations and smoothness statements of Lemma 5.4; that Γ± are dual to the conics in K_{±1} and are integral
> curves; Lemma 2.1; and, row by row in Table 1, the branch points with their parity supports, b, the F₂-dimension
> r + 1 of the span of 1 and the parity vectors, and the values of the genus and component formulas of Lemma 6.1.
> Not formalised: all the geometry (the cover and its resolution; the regularity of ω₄, including Lemma 3.5's formula
> for ν; the vanishing of symmetric differentials on rational curves; the exclusions, duality and Gauss-map steps of
> Proposition 5.5; Kummer theory and Riemann–Hurwitz in Lemma 6.1; orders of vanishing as the multiplicities
> computed). The Lean statements were written by an AI model and compared with the paper by a separate AI review; no
> person has compared them.

Conditions: (i) cite ⟨SHA⟩/⟨run⟩ only after the integrator lands the files on main and CI passes there (now only on
lean-ci candidate trees, branches deleted); (ii) for "r + 1 … for every row", add P1's three finrank statements to
`table1_ranks` (they compile, run 46591649052), or write "the size 2^{r+1} of that span"; (iii) if R1–R12 are
integrated, "38 forged variants" (spec `'RefK13Forge:20 23 26 29 32 35 38 41 44 47 50 53'`); (iv) check Lemma and
Table numbers against the posted aiXiv:2612.00004v1.

## For the integrator (not done by me)
- Optional: copy `lean_rank/scripts/RefK13Forge.lean` and `RefK13Checks.lean` from /home/claude/conductor/refk13_wt
  (uncommitted, detached at 17ee1d9) into the tree; ci.yml spec above; checks must compile.
- ci.yml forge loop: extend the breakage grep with `ambiguous|failed to synthesize|function expected` (H1).
- M3Finite header: drop the stale "not checked: subgroup of size 2^(r+1) has dimension r+1" (L2); `prop62`: rename or
  complete (L1); `table1_ranks`: add the three √3 rows (P1); pin the paper by SHA-256 in the three headers (P1-info).
- LEDGER row M3-12: K13's proposed line is fine if it says "some of the polynomial identities and finite counts".

## Not done
- No Lean of my own beyond the two review scripts; no stronger κ control on Γ+ in Lean (SymPy only, L3).
- Not checked: that aiXiv:2612.00004v1 is this .tex; the main-job (library) part of run 46588726727 beyond its summary
  (K13 changed no main-library file: changes.txt lists only lean_rank files and .lean-ci).

## Final
Done at 06:43 UTC 1 Dec 2026. Verdict and ranked findings above. Worktree /home/claude/conductor/refk13_wt
(detached at 17ee1d9; my two scripts and .lean-ci edits uncommitted, nothing committed or pushed except the lean-ci
branch lean-ci/refk13-1, deleted by the helper). Scratch: /home/claude/conductor/refk13_scratch (indep1.py, indep2.py,
forgecheck.py). Builds: lean-ci run 46591649052 (success).
