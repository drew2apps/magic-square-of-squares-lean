> Integrator's note (I25, release 0.8.5; an AI model, not read by a person): the report of REV25-C, the separate hostile review of the data of release 0.8.5 (the moonshot, the Selmer sessions, the parity barrier, genus 2, RECONCILE), of the candidate `87e5eed`, copied unedited from the conductor's reports folder (`reports/rev25c.md`; sha256 31a3123b67052a9f…). Its fixes were applied in the fix batch of 4 December 2026 (`CHANGES.md`, 0.8.5, "After the reviews REV25-A, REV25-B and REV25-C"); file:line citations in it are of `87e5eed`. Its programs are in the conductor's scratch folder `rev25c/`, not in this repository. Paths are those of the conductor's machine.

Written by an AI model (REV25-C), not read by a person.

# REV25-C report: hostile review of the labelled research notes in 0.8.5

Started: Fri Dec  4 14:34:44 UTC 2026. Object: /home/claude/conductor/int25 at 87e5eedb3bd75ad09dc3ce01eddca03362856011
(branch run25), compared with public d477b59 (v0.8.4). Own clone: /home/claude/conductor/rev25c/tree (read-only use).
Scratch: /home/claude/conductor/rev25c/ (git). Hard stop 22:00 UTC. Magma not reachable.

## Log
- 14:34 started; cloned int25 at 87e5eed into rev25c/tree.
- ~14:38 read BRIEF_COMMON25, brief_rev25 (REV25-C), the READMEs of moonshot_ms, selmer_e08, parity_barrier, genus2;
  MS.md §8; XEXC_GEOMETRY.md §1, §3 (lines 95-135); LEMMA_F_NOTE.md; G2.md §0, §10; RECONCILE rows on E_c1/E_c2.
  Plan: (4a) double fibre vs XEXC; (4b) E_c1 vs E_L4 by computation; (3) w_2 by an independent method;
  (2) recomputations; (1),(5) label/README checks; PRIOR_ART; pushthrough.
- ~14:40 item 4b computed (work/ec1_vs_el4.py, .out; PARI ellfromeqn over Q(r), r of lowest priority): E_c1 (EMIX_RANK.md
  §2.5 model) has the same j as Jac(y²=F0·F4) = Lemma F's E_04 and the c6-ratio is a square in Q(r): E_c1 ≅ E_04 over
  Q(r). E_c2 ≅ E_L4 (= Jac(F_L·F_4)) likewise. E_c1 vs E_L4: j differ, Φ_2(j,j') = 0 (2-isogenous up to twist).
  Controls: E_08 vs E_LU gives twist −1 (as the repository says); E_c1 vs E_c2 unequal j. So RECONCILE's by-hand
  "E_c2 = E04^(−2)" is wrong (E_c2 is 2-isogenous to E04^(−2)); XEXC's naming (E_c1 from F0F4, E_c2 from FLF4) is right.
  Consequence: generic rank 1 of E_04 and E_L4 over Q(m/n) is ALREADY IN REPO (EMIX_RANK.md:27, DES-28).
- ~14:42 item 4a computed (work/fibre_xi.py, .out): on x = i only F4 vanishes identically; at (±i,±i) the values of
  F0,F8,FL,FU are ±2, ±8: every node over these points is defined over Q(ζ8), not Q(i), and Frobenius-nontrivial-on-√2
  moves all of them: δ = 1/2 as MS says. div(x−i) = 2L + (2·E at the triple points (i,±1),(i,0),(i,∞)) + 1·E at the 32
  nodes over (i,±i): non-reduced, NOT multiple (gcd 1). No contradiction with XEXC:119-121 ("no multiple fibre");
  XEXC's reason ("absorbed by √(x²+1)") applies to X_exc only.
- ~14:44 item 3, independent w_2 (work/parity/w2check.py, .out): Sage's own Tate algorithm (algorithm='generic', over
  the degree-1 field because QQ.uniformizer is missing in this build) + Rohrlich's twist rule (E^d semistable at 2 for a
  ramified d ⇒ w_2(E) = (−1,d)_2; consistency d ~ 5d) + Rohrlich's p ≥ 5 rules; formula re-implemented from PARITY_NOTE's
  text (and formula.gp via cypari2: 0 transcription mismatches). Results: E08 60/60 agree (control; semistable at 2);
  ELU 60/60 additive at 2, all decided (potentially multiplicative), 60/60 agree with the formula and with PARI's w_2;
  E′ 31/60 decided, 31/31 agree, 29 undecided (potentially good, inertia of order > 2); E″ 0/60 decidable this way
  (always potentially good at 2, inertia > 2). Rizzo's Table III could only be read through a garbled extraction of the
  survey arXiv:2303.07883 App. A (not reliable enough to implement); so for E′, E″:
- ~14:46 analytic check (work/parity/analytic.py): sign of the functional equation by lfuncheckfeq on hand-built
  L-data (ellan, gamma [0,1], N from Sage's Tate = PARI's ellglobalred), both signs tried; controls 11a1 (+1), 37a1 (−1)
  OK. Running.
- ~14:48 analytic results so far: E″ 30/30 ratios (all additive at 2, potentially good, no semistable quadratic twist;
  N ≤ 10⁹) agree with the closed form (global sign, hence the 2-adic factor given my odd factors); E′ 8/8 at N ≤ 10⁹,
  run extended to N ≤ 3·10¹⁰ (running). Controls 11a1/37a1, E08/ELU 4+4 agree.
- ~14:49 FINDING (must): the restricted wording "cannot be closed by 2-descent on the four rank-0 elliptic quotients"
  is still too broad. E′ and E″ occur TWICE in the Jacobian (Lemma F), so Demjanenko–Manin needs only rank ≤ 1 there,
  which 2-descent can prove when w = −1. The repository itself has such a route at an all-four-minus ratio: (609,200)
  and (195,28) by DM on E_a (= Lemma F's E′, RECONCILE) with rank 1 (LEDGER.md:202; CENSUS_TABLE rows 59, 234).
  What 2-parity bars is a RANK-0 proof by 2-power descent of any of the four. Same defect in "only the four rank-0
  classes can close more than finitely many ratios" (README:58, RESULTS_INDEX R-085-GENRANK, RC-64, NOTE_PART3 §3,
  BEYOND_THE_WALL:72): classes of multiplicity k ≥ 2 close a ratio by DM whenever rank < k (e.g. (21,20) by DM on
  E04, CENSUS_TABLE row 6); the Silverman argument only limits rank-0 (one-map) closures.
- ~14:51 item 2(i) (work/dm/dm_height.py, dm_enum.py): row (12201,7360), E″. Rebuilt the model from the five forms
  (F_L F_U F_4 = g(t²), g palindromic): identical to item17's a-invariants. x(G) = c3 = ∛a6 (G is the image of t=±1),
  so C = 2 log c3. My own b2, Δ, j (= PARI's), my own exact 150·G, Silverman 1990 Thm 1.1 in mpmath iv (256 bits):
  B_up ≤ 128.878, B_lo ≤ 119.635, C ≤ 118.932, ĥ(G) ∈ [9.87174, 9.88278], a_max = 37 — equal to MS.md §17.1.
  PARI's ellheight inside my interval. My enumeration a ≤ 37 with both torsion points and the relation roots: only
  t = ±1 (degenerate). Not rechecked: rank 1 and saturation (Magma/PARI/eclib), as MS says. Verdict: holds.
- 14:54 (times above marked ~ were estimated and corrected from `date -u` now). item 2(ii) (work/lemf/lemf_check.py):
  j(E′) = 256(r²−r+1)³(r²+r+1)³/(r⁴(r²+1)²) (degrees 12/8 as lemf_j.out) and j(E_τ1) (degrees 36/34 as lemf_j.out),
  by my own sympy route (quotient cubic → Weierstrass → c4, c6), equal to PARI's ellfromeqn at r = 7/3, 12201/7360;
  non-constant and distinct from each other and from E_04, E_L4. Section X = 0 of E_τ1: g(0) = (2(r−1)(r²+1))²; at
  r0 = 7/3 and 11/5 the point has kP ≠ O for k ≤ 12 (exact), so infinite order (Mazur) ⇒ generic rank ≥ 1. Negative
  control: a 2-torsion point is detected. Verdict: holds (lower bound only; the upper bound by Gusić–Tadić not rechecked).
- 14:54 item 3 analytic, E′: 21/21 more ratios (no semistable quadratic twist; N ≤ 3·10¹⁰) agree. Totals for the
  2-adic factor at additive-at-2 ratios: ELU 60 (twist rule), E′ 31 (twist) + 21 (functional equation), E″ 30
  (functional equation); 0 disagreements; PARI's ellrootno(E,2) agrees with my twist-rule w_2 on all 91 decided.
- ~14:57 item 2(iii): G2 §10.8, two parallel totally even rows, case (deg τ_a, deg τ_b) = (2,1) (16 configurations).
  Reran q6/par21_explicit.py from /tmp (python3 -I, 7 s): output identical to par21_explicit_out.txt. My own sympy
  enumeration over Q(i) (work/g2/par21_mine.py): 8 τ_b × 8 μ, 64 solutions of the PL identity, 384 (solution × row
  placement) maps, all with f(−t,s) = λ f(t,s) (composite); negative controls fail as they should. Also checked by
  hand the step "only y = ±ix": the harmonic conditions give u = y/x = ±i or u = ±3 ± 2√2, the latter with
  x²/y² = 17 ± 12√2 ∉ {−1, 2, 1/2}. Verdict: holds (tier D; the case reduction is G2's prose, read and found right).
- ~14:59 item 4b supplement (work/ec2_isog.py, sympy, own Vélu): E_c2 ≅ (E_04/C₂)^(−2) (kernel x0 = −12(r²+1)² on
  Jac(F0F4); c6 ratio −8/729), consistent with Lemma F's E_L4 ≅ (E_04/C₂)^(−8) and with E_c2 ≅ E_L4.
- ~14:59 item 5: G2 README vs G2.md §10.8: the table's 81 configuration numbers partition 0..80 (script in report);
  47 exact (16 centre star, 20 parallel, 11 off-diagonal), 22 mod p, 12 open: matches README. Lemma CB (a), (b) read:
  the differential/dominance step, the general net, CB7 with s = 2, k = 2, len(Y′) ≥ 2 (≥ 3): holds. "In progress,
  not a theorem" in title and first line. Nit: §10.8's "running" (starP over Q) is stale since the agent was stopped.
- ~15:01 PARITY_NOTE Result 2 recounted with my own code (work/parity/joint_mine.py; sieve factoriser, Jacobi symbols,
  no PARI): 96,219 admissible ratios m ≤ 1500; pattern shares 6.04%–6.40%; all four −1: 6,052; max |mean of a
  product| 0.0078. All as claimed.
- ~15:02 FINDING (should): row3_chabauty is summarised as "would not give a second closure (blocked by rank, not by
  software)" (selmer README:31-32, LEDGER:331, CHANGES:9, MAP:192); the note's own item 5 leaves rank 1 possible on
  the last pair (root number −1; needs dim Sha[2] ≥ 6), and ten curves have rank ≥ 2 only if Sha is finite. Accurate:
  "cannot be run with ranks that 2-descent proves".
- ~15:05 Rizzo's Table III: read exactly from the TeX source of arXiv:2303.07883, App. A (downloaded to
  /home/claude/untrusted/rev25c/as2303/, data only). Transcribed as work/parity/rizzo2.py (80 rows). Validation against
  PARI's ellrootno(E,2) on 20,000 random integral models incl. non-minimal ones (rizzo2_validate.py): all 80 rows hit,
  survey's three worked examples right, 11 mismatches, ALL in the two rows (C_Δ,C_6,C_4) = (0,5,2) with c4' ≡ 1 (4):
  as printed their signs are inverted against PARI (diagnosis rizzo2_052.py: PARI's sign depends on c4' mod 16 only,
  +1 for c4' ≡ 1, 13; equivalent to reading c_{6,4} as 4c6'). Ratios landing there are flagged, not used.
  Applying the table to E″, E′, ELU (rizzo_apply.py, m < 60 all + 150 random m < 10⁵): running.
- 15:14 Rizzo table applied to E″ (work/parity/rizzo_apply.out): 871 of 871 ratios (all m < 60 and 150 random
  m < 10⁵; all additive at 2; triples (6,8,4), (0,6,2), (6,10,4), …; none at (0,5,2)) agree with the formula-implied w₂
  and with PARI. E′, ELU running. The (0,5,2) rows settled by the functional equation on four curves
  (rizzo052_settle.out): PARI is right, the survey's table as printed has those two signs swapped (incidental; not in
  the release).
- 15:15 fixes written as data (fixes/fixes.py: 41 replacements, ranked) and checked (fixes/check.py): every old string
  occurs exactly once at 87e5eed; all applied cleanly to a scratch clone (rev25c/applied, git-ignored), 16 files.
- 15:19 E′ via Rizzo's table: 871 of 871 agree (triples (2,3,2), (≥4,3,2)); ELU running. Conductor's optional item
  received (PRIME2_NOTE.md, Steps 2 and 5): starting it now.
- 15:24 Rizzo's table: ELU 871 of 871 agree too (E″, E′, ELU: 871 each, all additive at 2, 0 disagreements, none at the
  (0,5,2) rows). S2a filled in.
- 15:33 OPTIONAL ITEM (conductor): PRIME2_NOTE.md (intake_4dec/parity_prime2, SHA256SUMS verified; its scripts read,
  none run). Step 2: (F1) re-derived by hand (the substitution, integrality, Δ' = Δ/2¹², c4' odd ⇒ multiplicative when
  32 | β, node at (0,0) with tangent cone T²+T+ā2) and tested with Sage's own Tate algorithm on 600 random (α ≡ −1 mod 4,
  16 | β): 0 mismatches. (F2) re-derived (ε(σ⊗χ) = ε(χ)²·det σ(…) for unramified σ; sp(2)⊗ψ for multiplicative) and
  tested against Rizzo's table (my transcription, independent of the rule) on 300 pairs (201 good, 40 split, 59 non-split
  F; ramified d): 0 disagreements; negative control with the unramified d = −3: the rule fails as theory says (non-split
  becomes split), 33/33 as expected. Step 5: both cases re-derived (n even: D itself, α = −m², β = −n²; m even: D^(−1),
  α = −n², β = −m²; ab resp. −ab ≡ 1 mod 16); checked at 154 ratios with 4 | mn incl. (12201,7360), (609,200): the
  D-model is semistable at 2 (Sage), E′ ≅ D-model^(±2ab) exactly at the ratio, w₂(E′) = +1 by Rizzo's table. Verdict:
  Steps 2 and 5 hold; one should-level wording fix (F2's "ramified" made explicit).

# REV25-C final sections (written 15:30 UTC)

## Already in the repository

Searched (Rule 0): `docs/RESULTS_INDEX.md`, `docs/RECONCILE_0.8.5.md`, `NOVELTY.md`, `LEDGER.md`, `MAP.md`, `docs/*.md`,
the experiment READMEs, `grep -rn "^theorem\|^lemma"` over the Lean trees, for: "E_c1", "E_c2", "E04", "E_L4", "centre
curves", "multiple fibre", "double fibre", "Stein", "R-XG-STEIN", "RC-37", "parity", "root number", "cannot be closed",
"finitely many ratios", "Demjanenko–Manin on E_a", "edge_norm", "edge_params", "kappa_first_integral",
"fullSquares_partner", "Rizzo", "Halberstadt", "w_2".

- **E_c1 ≅ E_04, E_c2 ≅ E_L4** (item 4b): already in the repository, `experiments/research-pairing/xexc_geometry/
  XEXC_GEOMETRY.md:126-127` ("the ten pair curves are Q(x)-isomorphic (same j and same twist …) … E_c1 ×2 (F0F4, F8F4),
  E_c2 ×2 (FLF4, FUF4)"), consistent with review z30 (`reviews/review_z30.md:252`: E_c1 2-isogenous to E_c2^(−2)).
  `EMIX_RANK.md:221` left the identification "not checked"; RECONCILE's by-hand "E_c2 = E04^(−2)" contradicts XEXC.
  My computation: **already in repo** (confirms XEXC; withdraws RECONCILE's by-hand identity).
- **The fibre over x² + 1 = 0** (item 4a): `XEXC_GEOMETRY.md:119-121` (no multiple fibre; review z24 restricted it to
  the rulings and (1,1)-pencils, `xexc_geometry/NOTES.md:21`); `docs/PRIOR_ART_2026-12.md:180-181` (this release)
  already says the fibre has a multiplicity-one component (so it is not multiple). My decision: **already in repo** in
  substance (no conflict); the field data (δ = 1/2) **extends** MS §8.3 by a computation.
- **Rank-1 Demjanenko–Manin on E′ at all-four-minus ratios**: already in the repository: `LEDGER.md:202` (DM on `E_a`
  = Lemma F's `E′`, rank 1, at (609,200) and (195,28), two of the 20 ratios), `docs/CENSUS_TABLE.md` rows 59, 234;
  `NOTE_4DEC_PART3.md:102-104` itself says those ratios "need a rank-1 method". So the restriction of the barrier to
  rank-0 proofs is **already in repo** in substance; the release's summaries lost it.
- **DM closures by rank-1 classes of multiplicity ≥ 2**: Result 4 of `docs/G1_FULL_SYSTEM.md`; 122 + 18 census closures by
  Demjanenko–Manin (`docs/CENSUS_TABLE.md`, e.g. row 6, (21,20) by `E04`).
- **2-adic root numbers of the four quotients**: only the conductor's checks (`parity_barrier/
  parity_barrier_check_results.txt`; no additive case at 2). My check **extends** them (142 additive-at-2 ratios by two methods, 2,613 by Rizzo's table).
  Nothing in the repository uses Rizzo's or Halberstadt's table.
- **Recomputations** (i)–(iii): they reproduce `moonshot_ms/item17/heights_rigorous.out`, `selmer_e08/e08_selmer/
  lemma_f_j/lemf_j.out` and `generic_rank/`, `genus2/q6/par21_explicit_out.txt`: **already in repo** (confirmed).

## Verdicts (claim, with its hypotheses → verdict)

| # | claim (where) | verdict | why |
|---|---|---|---|
| V1 | moonshot README: tier D and a label on every row; matches 0.8.4 | holds with gaps | §8.3 row still "flagged, not decided" (decided below); §10 row labels E_04, E_L4 "extends" but they are already in repo (V12) |
| V2 | MS §8.3: over the closed point x²+1 = 0 of the ratio fibration of Ṽ (= X5), the only multiplicity-one components are 32 exceptional curves defined over ℚ(ζ₈), none over ℚ(i); δ = 1/2 there | holds (that fibre) | `work/fibre_xi.out`: on x = i only F4 vanishes identically; F0, F8, FL, FU = ±2, ±8 at (±i, ±i); local A1 analysis div(x−i) = 2L + E. Other fibres (δ = 1) not checked |
| V3 | MS §8.3 vs XEXC_GEOMETRY.md:119-121 (flagged) | holds, no conflict | see Decision A |
| V4 | MS §17.1: rigorous a_max = 37 at (12201,7360) on E″, given rank 1 and G a generator | holds | recomputed independently (`work/dm/`); rank 1 and saturation not rechecked (Magma unreachable) |
| V5 | LEMMA_F_NOTE / lemf_j: j(E′) and j(E_τ1) non-constant, degrees 12/8 and 36/34, distinct | holds | `work/lemf/lemf_check.out` |
| V6 | NOTE_4DEC_PART3 §3: E_τ1 has generic rank ≥ 1 (section X = 0 of infinite order at r = 7/3) | holds | exact kP ≠ O for k ≤ 12 at r = 7/3 and 11/5, Mazur; the upper bound 1 (Gusić–Tadić) not rechecked |
| V7 | PARITY_NOTE Result 1: closed forms of w(E08), w(ELU), w(E′), w(E″), incl. the 2-adic factors | holds (checked, not proved) | additive-at-2 ratios: 142 by the twist rule and the functional equation, 2,613 by Rizzo's table; 0 disagreements; E08 60/60 as control |
| V8 | PARITY_NOTE Result 2: 96,219 admissible, shares 6.0–6.4%, 6,052 all −1, means ≤ 0.008 | holds | recounted with my own code (`work/parity/joint_mine.out`) |
| V9 | "a ratio with all four −1 cannot be closed by 2-descent on the four rank-0 elliptic quotients" (selmer README:34, :72; parity README:10; PARITY_NOTE:11, :67; NOTE_PART3:102; LEDGER:331; CHANGES:9; MAP:192; NOVELTY:429; RESULTS_INDEX:394; BEYOND_THE_WALL:75, :87) | **fails** as worded | 2-parity bars only a proof of **rank 0**; E′ and E″ occur twice in the Jacobian, so 2-descent proving rank 1 + Demjanenko–Manin can close; the repository does so with E_a = E′ at (609,200), one of the 20 (LEDGER.md:202) |
| V10 | "only the four rank-0 classes can close more than finitely many ratios" (selmer README:58; RESULTS_INDEX:392; NOVELTY:428/RECONCILE:186 RC-64; NOTE_PART3:64; BEYOND_THE_WALL:72) | **fails** as worded | Silverman's theorem limits only rank-0 (one-map) closures; a class of multiplicity k ≥ 2 closes a ratio by DM wherever rank < k (census: (21,20) by E04, row 6). selmer README:70 ("by rank 0") holds |
| V11 | RECONCILE:82-83, :185, :226, :234 and NOVELTY:427: "E_c2 is the quadratic twist by −2 of E04"; "E_c1 vs E_L4 not checked" | **fails** | E_c1 ≅ E_04, E_c2 ≅ E_L4 over ℚ(r) (equal j, square c₆-ratio); E_c2 ≅ (E_04/C₂)^(−2) (`work/ec1_vs_el4.out`, `work/ec2_isog.out`) |
| V12 | labels "extends" for the generic rank 1 of E_04, E_L4 (selmer README:58; RC-63) and for the Pythagorean bridge of E_04, E_L4 (moonshot README:54; RC-43) | **fails** | already in repo: EMIX_RANK.md:27 (rank E_c1 = E_c2 = 1 over ℚ(x); over ℚ(y), y = s, the same, §2.5); what PART3 adds is exact sections (EMIX's lower bound for the centre curves was floating, review z30) |
| V13 | row3_chabauty summarised as "would not give a second closure (blocked by rank, not by software)" (selmer README:31-32, LEDGER:331, CHANGES:9, MAP:192) | holds with gaps | the note's item 5 leaves rank 1 possible on the last pair (root number −1; needs dim Sha[2] ≥ 6); ten curves have rank ≥ 2 only if Sha is finite. Accurate: no closure with ranks 2-descent proves |
| V14 | genus-2 README: d = 8 accounting 47 / 22 / 12 of 81 = G2.md §10.8 | holds | the table's 81 numbers partition 0..80; 16 + 20 + 11 = 47; 12 + 10 = 22; 12 open |
| V15 | G2 Lemma CB (a), (b): rewritten dominance step | holds | rank-4 (injective) differential at a general q ⇐ three general points of Γ not collinear; general net finite; CB7 with s = 2, k = 2; push-through strand 2's objection is met |
| V16 | G2 §10.8: two parallel rows, case (2,1): 64 solutions, all 384 maps composite (16 configurations exact) | holds | script rerun identical; my own enumeration (`work/g2/`); the "only y = ±ix" step checked by hand |
| V17 | genus-2 README: "in progress, not a theorem" unmissable; tier D throughout | holds | title, first line, status paragraph |
| V18 | PRIOR_ART A3: "for the double fibre, the right modern frame is Browning–Lyczak–Smeets (multiple fibres)" | holds with gaps | the fibre is non-reduced, not multiple (A3 itself notes the multiplicity-one component for LS Conj. 1.6); whether BLS's notion adds anything here is not determined |
| V19 | pushthrough README: records, stale points named | holds | — |

Counts: holds 12 (V2–V8, V14–V17, V19); holds with gaps 3 (V1, V13, V18); fails 4 (V9–V12).

## Recomputations (scripts and outputs in /home/claude/conductor/rev25c/work/, git; all `python3 -I`, nice 10)

1. **(i) DM interval height bound, row (12201, 7360), E″** (`dm/dm_height.py`, `dm/dm_enum.py`). Model rebuilt from
   F_L·F_U·F_4 = g(t²), g palindromic: equal to item17's a-invariants. x(G) = c₃ = ∛a₆. Own b₂, Δ, j (equal to PARI's),
   own exact 150·G, Silverman 1990 Thm 1.1 in mpmath iv at 256 bits: B_up ≤ 128.8784, B_lo ≤ 119.6351, C ≤ 118.9322,
   ĥ(G) ∈ [9.871739, 9.882784], **a_max = 37** (MS §17.1: 37). Enumeration |a| ≤ 37 (75 candidates, both torsion points)
   and the relation roots: only t = ±1. Not rechecked: rank 1, saturation.
2. **(ii) j-invariants and a section** (`lemf/lemf_check.py`): j(E′) = 256(r²−r+1)³(r²+r+1)³/(r⁴(r²+1)²) (12/8);
   j(E_τ1) degrees 36/34; equal to PARI's ellfromeqn at r = 7/3 and 12201/7360. Section of E_τ1: g(0) =
   (2(r−1)(r²+1))²; at r = 7/3 and 11/5, kP ≠ O for k = 1..12 ⇒ infinite order (Mazur) ⇒ generic rank ≥ 1. Negative
   control: a 2-torsion point is found torsion.
3. **(iii) G2 degree 8, parallel rows (2,1)** (`g2/par21_rerun.txt`, `g2/par21_mine.py`): rerun of
   `q6/par21_explicit.py` (7 s) byte-identical to `par21_explicit_out.txt`; my sympy enumeration over ℚ(i): 8 τ_b, 8 μ,
   64 PL solutions, 384 maps, all with f(−t,s) = λf(t,s); controls fail as they should.
4. **Item 3, 2-adic factors** (`parity/`): reduction types by Sage's own Tate algorithm (algorithm='generic', run over
   the degree-1 number field because `QQ.uniformizer` is missing in this passagemath build); local root numbers by
   Rohrlich's rules; formula re-implemented from PARITY_NOTE's text (0 transcription differences with formula.gp).
   (a) twist rule (E^d semistable at 2 for a ramified d ⇒ w₂ = (−1,d)₂; d and 5d agree): E08 60/60 (control,
   semistable), **ELU 60/60**, **E′ 31/31** agree with the formula-implied w₂ and with PARI's w₂; E″ 0/60 and E′ 29/60
   not decidable this way (potentially good, inertia of order > 2). (b) sign of the functional equation
   (lfuncheckfeq on hand-built L-data; both signs; N from Sage's Tate = ellglobalred; controls 11a1 +1, 37a1 −1):
   **E″ 30/30** (N ≤ 10⁹), **E′ 21/21** (N ≤ 3·10¹⁰) agree with the formula. (c) Rizzo's Table III as restated in
   arXiv:2303.07883 App. A, read from its TeX source (`parity/rizzo2.py`; validated against PARI on 20,000 random models,
   all 80 rows hit; its two rows (C_Δ,C_6,C_4) = (0,5,2) with c4' ≡ 1 (4) have the signs swapped as printed, settled for
   PARI by the functional equation on four curves, `rizzo052_settle.out`): **ELU, E′, E″ 871 ratios each** (every
   coprime opposite-parity ratio m < 60 and 150 random m < 10⁵; all additive at 2; none at (0,5,2)) agree with the
   formula-implied w₂ and with PARI. Totals: (a)+(b) 142 ratios, (c) 2,613; 0 disagreements.
5. **PARITY_NOTE Result 2** (`parity/joint_mine.py`): 96,219; 6.04–6.40%; 6,052; 0.0078: as claimed.
6. **Item 4** (`ec1_vs_el4.py`, `ec2_isog.py`, `fibre_xi.py`): see Decisions.

## Decision A (flagged): MS §8.3's "double fibre" against XEXC_GEOMETRY.md:119-121 ("no multiple fibre")

**No conflict; both hold; the word "double" is loose.** On X5 = Ṽ (the five forms; F4 = 2(x²+1)(t²+1); no √(x²+1)),
the ratio map's fibre over the closed point x² + 1 = 0 (residue field ℚ(i)) is non-reduced but **not multiple**:
div(x − i) = 2·L + 2·(exceptional curves over the triple points (i, ±1), (i, 0), (i, ∞)) + 1·(the 32 exceptional
curves over the A1 points (i, ±i), where w² = (x − i)(t − i)·unit gives div(x − i) = 2L + E); the gcd of the
multiplicities is 1. XEXC's "no multiple fibre after Stein factorisation" is therefore true for X5 as well; its reason
("absorbed by the constant √(x²+1)") is true only on X_exc, where √(x²+1) is a function and the x-pencil factors through
the conic y² = x² + 1. The 32 multiplicity-one curves are defined over ℚ(ζ₈) and none over ℚ(i): F0, F8, FL, FU take
the values −2, 2, ±8, ∓8 at (±i, ±i), all in ±2·ℚ(i)^{×2}, so the element of Gal(ℚ(ζ₈)/ℚ(i)) changes all four signs at
once and moves every node (`work/fibre_xi.out`). Hence δ = 1/2 at that point, as MS says. Replacement text: fixes M4.

## Decision B (flagged): is E_c1 = E_L4?

**No. E_c1 ≅ E_04 and E_c2 ≅ E_L4 over ℚ(r), r = m/n** (isomorphic, no twist): j(E_c1) = j(Jac(y² = F0·F4)) and
c₆(E_c1)/c₆(E_04) is a square in ℚ(r); the same for E_c2 and Jac(y² = F_L·F_4) (PARI `ellfromeqn` over ℚ(r) with r of
lowest priority; controls: E_08 vs E_LU gives the twist −1, E_c1 vs E_c2 unequal j). E_c1 and E_L4 have different j
with Φ₂(j, j′) = 0. The by-hand identity "E_c2 = E04 twisted by −2" is wrong: E_c2 ≅ (E_04/C₂)^(−2) (my own Vélu
over ℚ(r): kernel x₀ = −12(r²+1)², c₆-ratio −8/729), i.e. 2-isogenous to E_04^(−2), consistent with Lemma F's
E_L4 ≅ (E_04/C₂)^(−8) and review z30's E_c1 ~ E_c2^(−2). This is what XEXC_GEOMETRY.md:126-127 already says.
**Consequence:** generic rank 1 of E_04, E_L4 over ℚ(m/n) is already in repo (EMIX_RANK.md:27, DES-28), and so is the
"Pythagorean bridge" rank 1 for them (EMIX over ℚ(y), y = s). Replacement text: fixes M3.

## Optional item (conductor, 15:19): PRIME2_NOTE.md, Steps 2 and 5

File: `/home/claude/conductor/next/intake_4dec/parity_prime2/PRIME2_NOTE.md` (SHA256SUMS verified; scripts read, none
run). Script and output: `work/prime2/prime2_check.py`, `.out`.
- **Step 2, (F1): holds.** Re-derived: x = 4X, y = 8Y + 4X gives the stated integral model (α ≡ −1 mod 4, 16 | β);
  Δ′ = Δ/2¹² = α²β²(α+β)²/2⁸, a unit iff β ≡ 16 (32); for 32 | β, b₂ = 1 + 4a₂ is odd so c₄ is a unit
  (multiplicative), the node is (0,0) and its tangent cone T² + T + ā₂ splits over 𝔽₂ iff ā₂ = 0. Sage's own Tate
  algorithm on 600 random (α, β): 0 mismatches with good / split / non-split as predicted.
- **Step 2, (F2): holds.** Re-derived (unramified σ: ε(σ⊗χ) = ε(χ)²·det σ(…), so w = χ(−1); multiplicative:
  sp(2)⊗ψ with ψ ramified, w = ψ(−1) = χ(−1)). Against Rizzo's table (independent of the rule) on 300 pairs (F good
  201, split 40, non-split 59; d ramified): 0 disagreements. Negative control: for the unramified class d = −3 ≡ 5 the
  rule fails exactly as theory says (non-split F becomes split), 33 of 33 as expected; so the word "ramified" is load-bearing.
- **Step 5 (E′, 4 | mn): holds.** Both cases re-derived (n even: D with α = −m², β = −n²; m even: D^(−1) =
  x(x − m²)(x + n²) with α = −n², β = −m²; χ_{±2ab} ramified as v₂ = 1; ab, resp. −ab, ≡ 1 mod 16 so w₂ = +1). At 154
  ratios with 4 | mn (incl. (12201,7360), (13348,3795), (609,200), (21,20)): the D-model is semistable at 2 (Sage),
  E′ ≅ D-model^(±2ab) exactly at the ratio (equal j, square c₆-ratio), w₂(E′) = +1 by Rizzo's table. Agrees with my
  item-3 run (E′ semistable after the twist by 2 or 10 whenever 4 | mn).
- **Replacement text (should):** `PRIME2_NOTE.md:39` old «(F2) Twists. Let F/Q_2 have good or multiplicative reduction
  and chi a ramified quadratic character. Then» → new «(F2) Twists. Let F/Q_2 have good or multiplicative reduction and
  chi a ramified quadratic character, chi = chi_d with d not in Q_2^{×2} ∪ 5Q_2^{×2} (v_2(d) odd, or the odd part of
  d ≡ 3 mod 4); for the unramified chi_5 the statement fails (a non-split multiplicative F becomes split). Then».
  (nit) `PRIME2_NOTE.md:34` old «Let y^2 = x(x - alpha)(x + beta) with alpha ≡ -1 mod 4 and 16 | beta.» → new «Let
  y^2 = x(x - alpha)(x + beta) with alpha, beta in Z_2, alpha ≡ -1 mod 4 and 16 | beta.»
- Not reviewed by me: Steps 1, 3, 4, 6 (the conductor covered 1, 3, 4).

## Fixes (exact text; file:line at 87e5eed; old → new)

All 44 replacements are also in `/home/claude/conductor/rev25c/fixes/fixes.py` as data; `fixes/check.py` verified that
every old string occurs exactly once at 87e5eed and applied them all to a scratch clone (`rev25c/applied`, 16 files,
+62/−41). After applying: regenerate MANIFEST.sha256; the integrator headers of PARITY_NOTE.md, NOTE_4DEC_PART3.md and
MS.md should mention the REV25-C brackets (N3 does it for MS.md); the selmer README's "byte-identical … before the
I25 completion" sentence (line 83) then needs "and REV25-C's brackets".
Ranks: **must** = M1 (parity-barrier wording, 13 places), M2 ("finitely many ratios", 6), M3 (E_c1/E_c2 and the labels
of E_04, E_L4, 8), M4 (Decision A, 4); **should** = S1 (row-3 Chabauty wording, 5), S2 (record of the 2-adic checks,
2), S3 (the fibre wording in MS, XEXC, PRIOR, 3); **nit** = N1–N3.

### MUST

**M1a** `experiments/selmer_e08/README.md:34`

- old: «A ratio at which all four root numbers are −1 cannot be closed **by 2-descent on
  the four rank-0 elliptic quotients** (`E_08`, `E_LU`, `E′`, `E″`; 2-parity, quoted); it can be closed otherwise.»
- new: «At a ratio where all four root numbers are −1, **2-descent (or any 2-power descent) cannot prove rank 0 for any of
  the four rank-0 elliptic quotients** (`E_08`, `E_LU`, `E′`, `E″`; 2-parity, quoted). Nothing else is barred: `E′` and
  `E″` occur twice in the Jacobian, so Demjanenko–Manin with rank 1 on one of them can close such a ratio (the
  repository's route on `E_a` = `E′`, which closes (609, 200) and, through its partner (223, 167), (195, 28), is of this
  kind: `LEDGER.md`, row "Demjanenko–Manin on `E_a`"), and so can every method that does not need rank 0 of these four.»

**M1b** `experiments/selmer_e08/README.md:72`

- old: «−1 and cannot be closed by 2-descent on the four rank-0 elliptic quotients;»
- new: «−1, and there 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients (Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred);»

**M1c** `experiments/selmer_e08/parity_barrier/README.md:10`

- old: «A ratio at which all four signs are −1 cannot be closed by 2-descent on the four rank-0 elliptic quotients
(2-parity, quoted); it can be closed by other methods:»
- new: «At a ratio where all four signs are −1, 2-descent (or any 2-power descent) cannot prove rank 0 for any of the four
rank-0 elliptic quotients (2-parity, quoted); such a ratio can be closed by other methods, among them Demjanenko–Manin
with rank 1 on `E′` or `E″` (each twice in the Jacobian):»

**M1d** `experiments/selmer_e08/parity_barrier/PARITY_NOTE.md:11`

- old: «cannot close such a ratio (2-parity) [I25: the 20 such ratios»
- new: «cannot close such a ratio (2-parity) [REV25-C: precisely, 2-descent cannot prove rank 0 for any of the four; Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred] [I25: the 20 such ratios»

**M1e** `experiments/selmer_e08/parity_barrier/PARITY_NOTE.md:67`

- old: «alone cannot close all ratios.»
- new: «alone cannot close all ratios [REV25-C: that is, cannot prove rank 0 of one of the four at every ratio; Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred].»

**M1f** `experiments/selmer_e08/e08_selmer/NOTE_4DEC_PART3.md:103`

- old: «[I25: by 2-descent on the four rank-0 elliptic quotients]»
- new: «[I25, corrected by REV25-C: that is, none of the four rank-0 quotients has a rank 0 that 2-descent can prove; Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred]»

**M1g** `LEDGER.md:331`

- old: «about 1 ratio in 16 has all four −1 and cannot be closed by 2-descent on the four rank-0 elliptic quotients;»
- new: «about 1 ratio in 16 has all four −1, and there 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients (Demjanenko–Manin with rank 1 on `E′` or `E″` is not barred);»

**M1h** `CHANGES.md:9`

- old: «about 1 ratio in 16 with all four −1, which 2-descent on the four rank-0 elliptic quotients cannot close;»
- new: «about 1 ratio in 16 with all four −1, where 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients;»

**M1i** `MAP.md:192`

- old: «about 1 ratio in 16 with all four −1, which 2-descent on the four rank-0 elliptic quotients cannot close;»
- new: «about 1 ratio in 16 with all four −1, where 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients;»

**M1j** `NOVELTY.md:429`

- old: «2-descent on the four rank-0 elliptic quotients cannot close them)»
- new: «at them 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients; Demjanenko–Manin with rank 1 on `E′`, `E″` is not barred)»

**M1k** `docs/RESULTS_INDEX.md:394`

- old: «where all four are −1, 2-descent on the four rank-0 elliptic quotients cannot close the ratio;»
- new: «where all four are −1, 2-descent cannot prove rank 0 for any of the four rank-0 elliptic quotients (Demjanenko–Manin with rank 1 on `E′`, `E″` is not barred);»

**M1l** `docs/BEYOND_THE_WALL.md:75`

- old: «1 ratio in 16 all four are −1 and 2-descent on these four quotients cannot close the ratio.»
- new: «1 ratio in 16 all four are −1, and there 2-descent cannot prove rank 0 for any of these four quotients (Demjanenko–Manin with rank 1 on `E′` or `E″`, each twice in the Jacobian, is not barred).»

**M1m** `docs/BEYOND_THE_WALL.md:87`

- old: «the parity barrier limits 2-descent on all four rank-0 quotients»
- new: «the parity barrier: on about 1 ratio in 16, 2-descent proves rank 0 for none of the four rank-0 quotients»

**M2a** `experiments/selmer_e08/README.md:58`

- old: «so only the four rank-0 classes can close more than finitely many ratios |»
- new: «so only the four rank-0 classes can close more than finitely many ratios by rank 0 (with one map); a class of multiplicity `k ≥ 2` still closes a ratio by Demjanenko–Manin wherever its rank is below `k` (e.g. (21, 20) by `E04`, `docs/CENSUS_TABLE.md`) |»

**M2b** `experiments/selmer_e08/e08_selmer/NOTE_4DEC_PART3.md:64`

- old: «positive rank at all but finitely many ratios, and can close at most finitely many ratios.»
- new: «positive rank at all but finitely many ratios, and can close at most finitely many ratios [REV25-C: by rank 0, with one map; a class of multiplicity k ≥ 2 closes a ratio by Demjanenko–Manin whenever its rank there is below k, which generic rank 1 does not prevent (Result 4 of `docs/G1_FULL_SYSTEM.md`; (21,20) by E04)].»

**M2c** `docs/RESULTS_INDEX.md:392`

- old: «only the four can close infinitely many ratios.»
- new: «only the four can close infinitely many ratios by rank 0 (one map); Demjanenko–Manin on classes of multiplicity ≥ 2 is not limited this way.»

**M2d** `NOVELTY.md:428`

- old: «so only four classes can close infinitely many ratios»
- new: «so only four classes can close infinitely many ratios by rank 0 (one map)»

**M2e** `docs/RECONCILE_0.8.5.md:186`

- old: «so only four classes can close infinitely many ratios»
- new: «so only four classes can close infinitely many ratios by rank 0 (one map)»

**M2f** `docs/BEYOND_THE_WALL.md:72`

- old: «Silverman's specialisation theorem each rank-1 class can close only finitely many ratios.»
- new: «Silverman's specialisation theorem each rank-1 class can close only finitely many ratios by rank 0; with two or more
  maps (multiplicity ≥ 2) Demjanenko–Manin needs only rank below the multiplicity, which rank 1 does not prevent.»

**M3a** `docs/RECONCILE_0.8.5.md:82`

- old: «`E_c2` is the quadratic twist by −2 of `E04` (same
   `λ = x²`; by hand, `X = −8x`), so PART3's generic rank of `E_04`, `E_L4` is close to, not the same as, the release's.»
- new: «`E_c1` ≅ `E_04` and `E_c2` ≅ `E_L4`
   over `ℚ(x)` (`XEXC_GEOMETRY.md:126-127`, "same j and same twist"; recomputed by REV25-C: equal `j`, square `c₆`-ratio;
   `E_c2` ≅ (`E_04`/C₂)^(−2), so the by-hand "`E_c2` = `E04` twisted by −2" was wrong), so PART3's generic rank 1 of
   `E_04`, `E_L4` is the release's rank of `E_c1`, `E_c2` (`EMIX_RANK.md:27`); PART3 adds exact sections.»

**M3b** `docs/RECONCILE_0.8.5.md:165`

- old: «| **already in repo** (`E_08`, `E_LU`, `E_0L`) / extends (`E_04`, `E_L4`) | R-EMIX, R-DES-25 | `EMIX_RANK.md:16-27` (over `ℚ(y)`, the base of X_exc: `E_mix` = `E_0L` rank 3; the centre curves `E_c1`, `E_c2` rank 1, which are constant twists of `E_L4`, `E_04` (RC-63));»
- new: «| **already in repo** (all five) | R-EMIX, R-DES-25 | `EMIX_RANK.md:16-27` (over `ℚ(y)`, the base of X_exc: `E_mix` = `E_0L` rank 3; the centre curves `E_c1` ≅ `E_04`, `E_c2` ≅ `E_L4` rank 1: `XEXC_GEOMETRY.md:126-127`, recomputed by REV25-C);»

**M3c** `docs/RECONCILE_0.8.5.md:185`

- old: «| **extends** | R-EMIX, R-DES-07 | `E_c1`, `E_c2` (rank 1, `EMIX_RANK.md:27`) are constant twists of these (for `E_c2`: by −2 of `E04`, by hand); `E⁺`, `E⁻` (= `E_τ1`, `E_τ2`) have rank ≥ 1 at every ratio in Lean (`UNIFORM_RANK.md` Thm 1); new: the upper bound 1 |»
- new: «| **extends** | R-EMIX, R-DES-07 | `E_c1` ≅ `E_04` and `E_c2` ≅ `E_L4` over `ℚ(x)` (`XEXC_GEOMETRY.md:126-127`; recomputed by REV25-C), so generic rank 1 of `E_04`, `E_L4` is already in repo (`EMIX_RANK.md:27`; its lower bound there was floating, review z30); `E⁺`, `E⁻` (= `E_τ1`, `E_τ2`) have rank ≥ 1 at every ratio in Lean (`UNIFORM_RANK.md` Thm 1); new: the upper bound 1 for `E_τ1`, `E_τ2`, and exact sections for `E_04`, `E_L4` |»

**M3d** `NOVELTY.md:427`

- old: «**extends**: `E_c1`, `E_c2` (rank 1, `EMIX_RANK.md:27`) are constant twists of these (for `E_c2`: by −2 of `E04`, by hand); `E⁺`, `E⁻` (= `E_τ1`, `E_τ2`) have rank ≥ 1 at every ratio in Lean (`UNIFORM_RANK.md` Thm 1); new: the upper bound 1 |»
- new: «**extends**: `E_c1` ≅ `E_04` and `E_c2` ≅ `E_L4` over `ℚ(x)` (`XEXC_GEOMETRY.md:126-127`; recomputed by REV25-C), so generic rank 1 of `E_04`, `E_L4` is already in repo (`EMIX_RANK.md:27`); `E⁺`, `E⁻` (= `E_τ1`, `E_τ2`) have rank ≥ 1 at every ratio in Lean (`UNIFORM_RANK.md` Thm 1); new: the upper bound 1 for `E_τ1`, `E_τ2`, and exact sections for `E_04`, `E_L4` |»

**M3e** `docs/RECONCILE_0.8.5.md:226`

- old: «`E_c2` is `E04` twisted by −2 (by hand); `E_c1` vs `E_L4` not checked | state the twists in R-EMIX |»
- new: «`E_c1` ≅ `E_04`, `E_c2` ≅ `E_L4` over `ℚ(x)` (`XEXC_GEOMETRY.md:126-127`; REV25-C: equal `j`, square `c₆`-ratio); `E_c1` and `E_L4` are 2-isogenous up to the twist by −2 | state the identification in R-EMIX |»

**M3f** `docs/RECONCILE_0.8.5.md:234`

- old: «the generic-rank and twist identifications of RC-63 (`E_c2` = `E04^(−2)`) are by
  hand from the printed models; `E_c1` vs `E_L4` was not checked.»
- new: «the generic-rank and twist identifications of RC-63 were made by hand from the printed
  models, and `E_c2` = `E04^(−2)` was wrong; REV25-C computed `E_c1` ≅ `E_04`, `E_c2` ≅ `E_L4` (as `XEXC_GEOMETRY.md:126-127` says).»

**M3g** `experiments/selmer_e08/README.md:58`

- old: «for `E_08`, `E_LU` (rank 0) and `E_0L` (rank 1): **already in repo** (`XEXC_GEOMETRY.md` §3 over `ℂ(x)`; `EMIX_RANK.md`, `E_mix` = `E_0L`, by the same Gusić–Tadić method); for the other thirteen classes: **extends**»
- new: «for `E_08`, `E_LU` (rank 0) and `E_0L`, `E_04`, `E_L4` (rank 1): **already in repo** (`XEXC_GEOMETRY.md` §3 over `ℂ(x)`; `EMIX_RANK.md`: `E_mix` = `E_0L`, and `E_c1` ≅ `E_04`, `E_c2` ≅ `E_L4` by `XEXC_GEOMETRY.md:126-127`, by the same Gusić–Tadić method; PART3's explicit sections make the lower bounds for `E_04`, `E_L4` exact); for the other eleven classes: **extends**»

**M3h** `experiments/research-pairing/moonshot_ms/README.md:54`

- old: «the bridge: **already in repo** for `E_08`, `E_LU`, `E_0L` (`XEXC_GEOMETRY.md`, `EMIX_RANK.md`), **extends** for `E_04`, `E_L4`;»
- new: «the bridge: **already in repo** for all five (`XEXC_GEOMETRY.md`, `EMIX_RANK.md`: over the base `y` of X_exc, `x = (y² − 1)/(2y)`, `E_0L` = `E_mix` has rank 3 and `E_04` ≅ `E_c1`, `E_L4` ≅ `E_c2` rank 1; the identification `XEXC_GEOMETRY.md:126-127`, recomputed by REV25-C);»

**M4a** `experiments/research-pairing/moonshot_ms/README.md:52`

- old: «| §8.3 | `Δ = 1/2` for the ratio fibration (the double fibre over `x² + 1 = 0`) | D (written) | **new** (the computation; the frame is Loughran–Smeets'); **flagged, not decided**: `XEXC_GEOMETRY.md` (§ on the pencils, lines 119–121) says no pencil of the family has a multiple fibre after Stein factorisation; a referee must reconcile the two (`docs/RECONCILE_0.8.5.md`, RC-37) |»
- new: «| §8.3 | `Δ = 1/2` for the ratio fibration (the fibre over `x² + 1 = 0`: non-reduced, a double component plus 32 multiplicity-one exceptional curves defined over ℚ(ζ₈), none over ℚ(i)) | D (written; the fibre's field data recomputed by REV25-C) | **new** (the computation; the frame is Loughran–Smeets'); **consistent with** `XEXC_GEOMETRY.md:119-121` (no *multiple* fibre: this fibre has multiplicity-one components, so the gcd of its multiplicities is 1; the absorption by √(x²+1) there holds on X_exc, not on X5 = Ṽ) (`docs/RECONCILE_0.8.5.md`, RC-37) |»

**M4b** `docs/RECONCILE_0.8.5.md:159`

- old: «To be reconciled by a referee: `XEXC_GEOMETRY.md:119-121` says no pencil of the family has a multiple fibre after Stein factorisation, the branch members `x = ±i` being "absorbed by the constant √(x²+1)"; MS uses a double fibre over `x² + 1 = 0` of the ratio fibration of `Ṽ` (perhaps a different model or base).»
- new: «Reconciled by REV25-C, no conflict: on X5 = Ṽ (five forms, no √(x²+1)) the fibre of the ratio map over `x² + 1 = 0` is non-reduced, not multiple (`div(x − i)` = 2·(the curve over `x = i` and the exceptional curves of the triple points (i, ±1), (i, 0), (i, ∞)) + 1·(the 32 exceptional curves over (i, ±i)); gcd 1); `XEXC_GEOMETRY.md:119-121` denies multiple fibres, which is true, and its absorption by √(x²+1) holds on X_exc only. The 32 multiplicity-one curves are defined over ℚ(ζ₈), none over ℚ(i) (F0, F8, FL, FU take the values ±2, ±8 at (±i, ±i)), so `δ = 1/2` as MS says.»

**M4c** `NOVELTY.md:414`

- old: «To be reconciled by a referee: `XEXC_GEOMETRY.md:119-121` says no pencil of the family has a multiple fibre after Stein factorisation, the branch members `x = ±i` being "absorbed by the constant √(x²+1)"; MS uses a double fibre over `x² + 1 = 0` of the ratio fibration of `Ṽ` (perhaps a different model or base).»
- new: «Reconciled by REV25-C, no conflict: on X5 = Ṽ the fibre over `x² + 1 = 0` is non-reduced, not multiple (a double component plus 32 multiplicity-one exceptional curves over (±i, ±i), defined over ℚ(ζ₈), none over ℚ(i)); `XEXC_GEOMETRY.md:119-121` denies multiple fibres, which is true, and its absorption by √(x²+1) holds on X_exc only.»

**M4d** `docs/RESULTS_INDEX.md:387`

- old: «(the fibre over `x² + 1 = 0` is double; its multiplicity-one components are over ℚ(ζ₈)); flagged against `XEXC_GEOMETRY.md`'s "no multiple fibre after Stein factorisation", not decided.»
- new: «(the fibre over `x² + 1 = 0` is non-reduced, with a double component; its only multiplicity-one components, 32 exceptional curves, are defined over ℚ(ζ₈) and none over ℚ(i)); consistent with `XEXC_GEOMETRY.md`'s "no multiple fibre": the fibre is not multiple (REV25-C).»


### SHOULD

**S1a** `experiments/selmer_e08/README.md:32`

- old: «`row3_chabauty` shows that
  elliptic Chabauty over ℚ(i) would not give a second closure (blocked by rank, not by software).»
- new: «`row3_chabauty` shows that
  elliptic Chabauty over ℚ(i) cannot be run with ranks that 2-descent proves (ten of the twelve quartic quotients have
  rank ≥ 2 if Sha is finite; rank 1 on the last pair would need `dim Sha[2] ≥ 6`), so it gives no second closure with
  present tools.»

**S1b** `LEDGER.md:331`

- old: «row (13899, 1180): elliptic Chabauty over ℚ(i) would not give a second closure»
- new: «row (13899, 1180): elliptic Chabauty over ℚ(i) gives no second closure with ranks that 2-descent proves»

**S1c** `CHANGES.md:9`

- old: «row (13899, 1180) (why elliptic Chabauty over ℚ(i) does not close it;»
- new: «row (13899, 1180) (why elliptic Chabauty over ℚ(i) cannot close it with ranks that 2-descent proves;»

**S1d** `MAP.md:192`

- old: «why elliptic Chabauty over ℚ(i) does not close it;»
- new: «why elliptic Chabauty over ℚ(i) cannot close it with ranks that 2-descent proves;»

**S1e** `docs/RESULTS_INDEX.md:395`

- old: «elliptic Chabauty over ℚ(i) would not give a second closure (rank obstructions; the cubic models are unsound).»
- new: «elliptic Chabauty over ℚ(i) gives no second closure with ranks that 2-descent proves (rank ≥ 2 on ten quotients if Sha is finite; rank 1 on the last pair would need `dim Sha[2] ≥ 6`; the cubic models are unsound).»

**S2a** `experiments/selmer_e08/parity_barrier/README.md:32`

- old: «`lball_exact.py` through a path line added by I25 (marked `# I25`); nothing else in them was changed.»
- new: «`lball_exact.py` through a path line added by I25 (marked `# I25`); nothing else in them was changed.

**A third check of the 2-adic factors (REV25-C, hostile review of 0.8.5; scripts and outputs in its scratch folder,
not in this tree).** At ratios with additive reduction at 2, where the checks above stop: `w₂` from Sage's own Tate
algorithm and Rohrlich's twist rule (a ramified quadratic twist semistable at 2 gives `w₂ = (−1, d)₂`) agrees with the
closed forms for `E_LU` on 60 of 60 ratios and for `E′` on 31 of 31; where no quadratic twist is semistable (potentially
good reduction: every `E″`, the rest of `E′`), the sign of the functional equation (PARI's `lfuncheckfeq` on
hand-built L-data, both signs tried) agrees at 30 ratios for `E″` and 21 for `E′`; Rizzo's Table III (as restated in
arXiv:2303.07883, Appendix A) agrees on 871 ratios each for `E_LU`, `E′` and `E″` (every coprime
opposite-parity ratio with `m < 60` and 150 random ones with `m < 10⁵`; all additive at 2; its rows (0, 5, 2), whose signs
as printed there disagree with PARI and with the functional equation, are not hit). No disagreement. This checks the closed forms; it does not prove them.»

**S2b** `LEDGER.md:331`

- old: «the conductor's checks of the closed forms without PARI (`parity_barrier/`: no disagreement where computable);»
- new: «the conductor's checks of the closed forms without PARI (`parity_barrier/`: no disagreement where computable); REV25-C's check of the 2-adic factors at ratios with additive reduction at 2 (Rohrlich's twist rule, the sign of the functional equation, Rizzo's Table III; no disagreement);»

**S3a** `experiments/research-pairing/moonshot_ms/MS.md:329`

- old: «makes the fibre double, and its only multiplicity-one components»
- new: «makes the fibre non-reduced (a double component; not a multiple fibre) [REV25-C: wording], and its only multiplicity-one components»

**S3b** `experiments/research-pairing/xexc_geometry/XEXC_GEOMETRY.md:121`

- old: «constant √(x²+1), resp. √(1+s²)).»
- new: «constant √(x²+1), resp. √(1+s²)). [0.8.5, REV25-C: on X5, which has no √(x²+1), the members x = ±i are not absorbed: the
fibre there is non-reduced, a double component plus multiplicity-one exceptional curves over the nodes (±i, ±i), hence
still not multiple; `experiments/research-pairing/moonshot_ms/MS.md` §8.3 uses it.]»

**S3c** `docs/PRIOR_ART_2026-12.md:8`

- old: «> - **G1E** (Part A1.1, A2) is in this release, tier D:»
- new: «> - **The fibre over `x² + 1 = 0`** (Part A3, "the double fibre") is non-reduced but not multiple: it has the 32 multiplicity-one exceptional curves, as A3 itself notes for Conj. 1.6; whether the notion of multiplicity of Browning–Lyczak–Smeets (abstract only) gives anything beyond `Δ = 1/2` here was not determined (REV25-C).
> - **G1E** (Part A1.1, A2) is in this release, tier D:»


### NIT

**N3** `experiments/research-pairing/moonshot_ms/MS.md:3`

- old: «(nothing else was edited; no statement was strengthened):»
- new: «(nothing else was edited; no statement was strengthened; two wording brackets of the hostile review REV25-C, marked `[REV25-C …]`/`[I25/REV25-C …]`, were added later):»

**N1** `experiments/genus2/README.md:29`

- old: «A
curve of genus 2 with `d = 8` is therefore not excluded:»
- new: «The runs over ℚ that §10.8 calls "running" (six-cell `K0`
without the centre, `starP`) stopped with the agent; those configurations stay "modulo a prime only". A
curve of genus 2 with `d = 8` is therefore not excluded:»

**N2** `experiments/research-pairing/moonshot_ms/MS.md:1122`

- old: «**two of the six open rows remain: (11165, 7548), (13899, 1180)**.»
- new: «**two of the six open rows remain: (11165, 7548), (13899, 1180)** [I25/REV25-C: "open" in MS's count; in the extended census both are closed at tier D through their partners].»


## LEDGER rows

- `LEDGER.md:331` (Selmer sessions, tier D): text wrong in two phrases (M1g, S1b); checks column gains REV25-C's
  2-adic check (S2b). Tier stays D. No row missing for my scope.

## What is not done

- Magma unreachable: rank 1 / saturation of the DM generators (MS §15–17) not rechecked; G2's Magma-over-ℚ steps
  (§10.5) not rerun; MS §1's order 2¹⁵ (Todd–Coxeter, Magma) not rechecked.
- δ = 1 at the other closed points of the ratio line (MS §8.3) not checked; only x² + 1 = 0.
- Gusić–Tadić upper bounds of the generic ranks not rechecked (only a lower bound, E_τ1).
- G2: only the parallel-row case (2,1) recomputed; the centre-star, starJ and starP runs, Theorem 9.6 counts,
  Corollary 10.6′ not rerun. CB7 not read against Eisenbud–Green–Harris.
- PRIOR_ART_2026-12.md: only its A3 paragraph and integrator header read; pushthrough files: README only.
- PRIME2_NOTE Steps 1, 3, 4, 6 not reviewed (outside the request).
- The closed root-number forms are checked (2,613 + 142 additive-at-2 ratios, three methods), not proved.

## Final

Verdicts: holds 12, holds with gaps 3, fails 4 (all four are wording/label failures; no computation in scope failed
to reproduce). Must before release: M1 (the parity barrier bars only rank-0 proofs by 2-descent; E′, E″ have
multiplicity 2 and the repository itself closes (609,200) by DM on E_a = E′ at rank 1), M2 ("only four classes can
close infinitely many ratios" holds only for rank-0 closures), M3 (E_c1 ≅ E_04, E_c2 ≅ E_L4: generic rank 1 of
E_04, E_L4 is already in repo; RECONCILE's "E_c2 = E04^(−2)" is wrong), M4 (Decision A replaces "flagged, not
decided"). Recomputed and holding: DM a_max = 37 at (12201,7360); two Lemma F j-invariants and E_τ1's section; G2's
parallel-row (2,1) exclusion; the 1/16 statistics; the 2-adic factors of all four closed forms (twist rule,
functional equation, Rizzo's table; 0 disagreements). Optional PRIME2 item: Steps 2 and 5 hold (one should fix).
- 15:31 report complete; Final written. Stopping (hard stop 22:00 not needed).
