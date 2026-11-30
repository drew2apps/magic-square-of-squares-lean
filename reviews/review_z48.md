> Integrator's note (I16a, run 16): portable scripts in `experiments/referee_z48/` (the review names `reviews/referee_z48/`; both are two levels below the root, which is what the scripts assume), outputs in `experiments/referee_z48/outputs/`. Paths under `/home/claude/conductor/` are the reviewer's working copies. Written by an AI model, not read by a person.

# z48 report

Written by an AI model (z48), not read by a person.

Started: Sun Nov 29 04:51:09 UTC 2026

Task: hostile review of research round 13/13b (weak_form_tau LG, last_pair_ranks LP) and tool defect in rank_fisher_theta4_norm.py.

## Progress log
- 04:51 read briefs; starting.
- 04:59 wrote own exact local test `z48/z48_local.py` (residue discs, precision-tracked: an answer computed
  from (m,n) mod p^P holds for every lift). Cross-check `z48_xcheck.py` (57 s): LL-3/LL-5/LL-7 on 2,555 ratios, 0
  disagreements; vs z42's enumeration test (p = 5,11,13,17,19 at N=2; 29,37 at N=1): 636 agree, 14 z42-undecided, 0 disagree.
- read lg_sieve.c fully (lattice basis, CRT, region clipping, parity, residue tables): no defect found (details in Part LG-3).
- 05:04 `z48_tables.py` (30 s): every 0 entry of the 91 TEST tables (5,724 entries) and every residue left
  out of the wheel slots 13,17,29,37,41,61, in both prodA.cfg and prodB.cfg, is FAIL by an exact depth-1 decision that
  depends only on (m:n) mod p (so it holds at every valuation), except the two residues 13 | m²+n². No 1 entry is FAIL;
  the 90 all-ones primes have no FAIL residue. Depth-1 vs full test on 182 random lifts: 0 differ.
- `z48_13.py` (1.2 s): 13 ‖ m²+n²: all 24 classes mod 169 FAIL (proved by precision-tracked decision);
  v = 2..5: all classes PASS.
- sieve rebuilt from the read source (sha256 9379410f…e047db, gcc 13.3.0 -O2 -Wall, no warnings): 8 controls
  reproduce their survivor files exactly (sorted cmp), each < 1.3 s; `z48_ctl.py` (28 s, own tables): survivor sets for
  m ≤ 20,000 identical to the C controls at 17/29/41/61 (32,860/7,307/309/42 incl. degenerate; 32,779/7,250/290/40
  non-degenerate); 337,125 non-degenerate admissible ratios confirmed; to 1153 only (4,3).
- production: lattice 1469546 of prodA alone (0.2 s) outputs (224032728, 55281971); prodA lattices [0,1e5) (56 s):
  points 5,419,730,556, written 0 = their checkpoint; prodB full block to 3e8 (50 s): final counters identical to log_B.
- (before the 05:09 server stop) `z48_survivor.py` (125 s): (224032728, 55281971) fails with own code: exact test FAIL at
  3443893 (m−n, ≡ 5 mod 8) and 128221 (Q1, ≡ 5 mod 8); good prime 1277 is the only failing prime in 11..5000;
  closed forms also fail at 1208019733 (Q1), 1597570333 and the 24-digit prime of Q2; exact test = closed form at every
  bad prime < 4e6 (337, 643, 1289, 829, 13, 3443893, 128221).
- 13:42 resumed after the server stop; conductor added: review r18cp1 (L6 3e7..1e8, controls, L9 atlas vs LG-C,
  CI lines). New hard stop 17:00 UTC. Doing that first.
- 13:56 r18cp1 L6: read l6_sieve.c RULE code (rec(0,100,1,32), rec(0,100,1,68) = {4|m, m≡7n or 18n mod 25}: exactly
  the rule for coprime pairs); the 86,486,400 wheel combinations are ≡ 0 mod 640 and mod 64, so part k of a RULE=1 run
  covers the same combinations as part k of a RULE=0 run (each split by the two rule classes): the part-0/640 control is a
  like-for-like comparison. `r18/z48_l6x.py` (22 s, own proved tables): all 45 survivors of survivors_1e8_rule.txt fail at a
  bad prime ≤ 37 by LG-C (13: 30, 17: 12, 37: 3); the 3 rule pairs of 1e7..3e7 fail at 13 (Q1), 17 (mn), 29 (m²−n²);
  none of the four files has a pair failing a good residue ≤ 1153 (L6 tables are sound there). CI lines rerun from int16
  root: gcc 0.4 s; s20k law check 2.4 s (0 differ); 3e7 law check 1.0 s; rule control H=1e5 NW=3 7.4 s (251 = 251,
  identical); e1 55 s (ok); e2 539 s (ok; output identical to the run's exact_3e7_1e8.txt). git status clean.
- 14:04 r18cp1 L9: `r18/z48_l9rows.py` (36 s): the shipped atlas (m ≤ 1000, 3,323 ratios) equals z48/LG-C
  row by row at every prime ≤ 1153 and every bad prime (0 of 3,323 differ); 150 sampled listed good failures > 1153
  all fail by z48_local; 150 random unlisted window pairs all pass. `r18/z48_l9.py` (297 s): full m ≤ 2·10⁴ recount from
  LG-C + own tables (PARI factorisations): 1,350,269 ratios; every comparable tally of tally_2e4.txt equal (7g 675,405;
  b≡1 8,230,533; b≡3 337,739; g≡3 2,016,473; all 16 q<60 cells; all six divisor classes). `r18/z48_mod8.py`: the
  "≡ 1 mod 4 or 7 mod 8" pattern is a theorem (two-point witness at p ≡ 3 mod 8; LG-2/LG-3 at bad p ≡ 3 mod 4);
  atlas: all 5,027 good failures at q ≡ 3 mod 4 have ((m²+n²)/q) = −1, none at q ≡ 3 mod 8.
- 14:15 z42's run conditions checked: (1) l6_sieve.c diff 0de5842d→232bcf7f is only the RULE argument
  (rec(0,100,1,32)+rec(0,100,1,68)) and the M0 argc fix; (2) the controls z42 named were not all run by L6 (its
  1153-table control is 0 = 0, vacuous); run here: 113 table H=2·10⁴, NW = 1,3,5,7: rule survivors = the 13 of 910
  (same hash 822ab036… for all NW); 1153 table, H = 10⁷, RULE=1 (332 s): exactly (4, 3), as z42 expected;
  (3) exact stage still tests 2, 5; (4) the result names LL-2/LL-5. L9 CI lines rerun: gcc 0.2 s; check 8.3 s (26,213
  masks + 27,861 values, 0 differ); atlas regen + zcmp 128 s (identical); tally 0.2 s (prints only, never exits 1).
  m ≤ 1000 tallies = z48's (g≡1: 61,803 to 1153 + 1,474 above = 63,277 exactly).
- 14:17 `z48_lgh.py` (31 s): Q1(x,3), Q2(x,3) irreducible; (4:3) residue PASS (depth-1) at all 187 primes
  11..1153; 2,000 random admissible ratios: m²+n², Q1, Q2 ≡ 1 mod 8 and the forced Jacobi products are all +1;
  LG-C = exact test at 31 random (q, class, valuation 1..3) cases with 1153 < q < 3·10⁴. LG-H hypotheses re-derived by hand.
  Next: Part LP.
- 14:20 LP: `lp/z48_lp_ranks.py` (6 s, own PARI script on the LP.md models and every curve of each isogeny class):
  E1: [1,1] on both curves (rank 1 given LP's exact point); E2, E1′: PARI lower bound 2 but with 1 point (PARI's r1 uses
  the conjectural evenness of dim Sha[2]: = LP's "2 unless Sha[2^∞] infinite"); E2′ [0,2]; E(14,d), E(23,−d) [0,2] (one
  curve of each class [0,4]); E(14,−d), E(23,d) [1,1]. −1 twists verified (E2 = E1^(−1), E2′ = E1′^(−1), ...). X9's
  rank-0 curve: N = 5.69·10¹⁸, [0,0] on all 4 curves of its class, root number +1; conductor/j differ from all 8 LP curves,
  root number differs from Ea..Ee (all −1): not an isogeny factor of LP's W or Z. No contradiction; LP's "only route"
  sentences need narrowing.
- 14:25 LP Θ₄: lp_theta4.py rerun on a copy of the tree (153 s): output identical to lp_theta4.txt (one PARI
  stack warning line differs), ends "# matches". Tool defect: read rank_fisher_theta4_norm.py; every candidate is an exact
  lattice vector, every point asserted on its conic in exact arithmetic and re-checked by rank_fisher5.analyse, so
  precision can cost points, not produce wrong ones. `tool/z48_emb_precision.py` (< 1 s): the module's rows give
  log10 of the small embedding of ε as +28.4 (exact −45.3) at Q(√5820647) and +177.2 (exact −193.7) at Q(√521266);
  wrapping in workdps does not help (emb() drops to ~50 digits for σ(w)); computing σ(w) and the rows at 50 + 2·digits
  gives the exact values (4 of 4). Writing final sections.
- 14:35 extra checks: `z48_octic.py` (0.2 s) recomputes LG-6's pair structure in ℚ(ζ12) independently (same
  four pairs and classes; each failing symbol kills two pairs; constants are units away from 2). `z48_density.py`:
  product 1.611·10⁻¹⁴ (LG's 1.552·10⁻¹⁴ leaves out configuration B's share at 13); expected 1.22, P(X ≤ 1) = 0.65.
  `z48_unif.py`: at m ≤ 2·10⁴ every prime is 1–3σ below its density, all of it in the class of the degenerate (4:3)
  (depleted 3–16% by its non-coprime lattice line); without that class |z| ≤ 1.05. Portable copies of all scripts in
  `z48/referee_z48/` (paths from MSS_REPO or reviews/referee_z48/ → root), every one rerun from a copy of the tree at
  c37a81a in that layout (times in the CI section). int16 git status clean.

## Final

Written by an AI model (z48), not read by a person. Status words as in LEDGER.md. No census count changes; nothing
committed, pushed or sent. All z48 code: `/home/claude/conductor/z48/referee_z48/` (portable copies; originals and
outputs in `z48/`, `z48/r18/`, `z48/lp/`, `z48/tool/`, `z48/build/`). The untracked `int16/t_jac.py` is z49's, not mine.

### Bottom line

- **LG (weak_form_tau):** LG-1…LG-6 hold; the two "tested, not proved" exclusions of the sieve (`p² | Q1, Q2`;
  `13 | Q1`) and a third one LG did not list (`13 ‖ m² + n²`) are now **proved** by exact finite decisions, so
  "no non-degenerate ratio with 1 ≤ n < m ≤ 3·10⁸ passes every prime" is computed (exact), conditional only on
  LL-2/LL-5/LL-7 (z42: hold) — and it needs no Hasse–Weil window. Sieve code: no defect; controls and one block
  reproduce; the survivor fails with my code. LG-H holds conditionally; the reciprocity remark holds.
- **LP:** ranks hold as stated (E1 = 1; E2, E1′, E2′ = 2 iff Sha[2^∞] finite); LP-N holds; Theorem A uses only
  rank E1 = 1. X9's rank-0 curve is not among LP's curves: no contradiction, but LP's "only route" sentences must be
  narrowed. Θ₄ = 0 reproduced byte-identical; the level-4 argument holds with gaps.
- **Tool defect:** confirmed (two layers), cannot produce a wrong point; the (945,248) row is unaffected. Fix and test below.
- **r18cp1:** L6 to 10⁸ is sound under LL-2/LL-5 and is independently re-derived (all 45 survivors fail at a bad prime
  ≤ 37 by LG-C). L9 agrees with LG-C exactly. The "≡ 1 mod 4 or 7 mod 8" pattern is a theorem.

### Part LG — verdicts (hypotheses restated: `m, n` coprime, `mn(m² − n²) ≠ 0`, τ⁺ = (2,1,1,7), τ⁻ = (2,1,14,2), the exact four-form test of LOCAL_LAW §1, `q` odd)

| claim | verdict | evidence (own) |
|---|---|---|
| LG-1 `q | mn`, `q ≡ 1 (4)`: pass iff `(7/q) = 1` (all valuations) | holds | proof re-derived line by line (identities γL = mα + nβ, γU = mα − nβ checked; the three explicit points); depth-1 exact decision at every residue of every prime 11–1153 (`z48_tables.py`); 31 random large-q cases (`z48_lgh.py` iv); atlas m ≤ 1000 at all bad primes > 1153 |
| LG-2, LG-3 (`q ≡ 3 (4)`, `q ≠ 7`): pass | holds | re-derived (conic counts; q = 3 by (1,1), (1,0)); same tables |
| LG-4 `q | m² − n²`, `q ≡ 1 (4)`: pass iff `q ≡ 1 (8)` | holds | re-derived (both pairs fail when χ(2) = −1); q = 17 point; tables |
| LG-5 `q | m² + n²`: iff `(14/q) = 1`, `q ≠ 5, 13` | holds | re-derived (component formulas checked by hand; the ι−1/ι+1 class identity) |
| LG-5 at 13: iff `169 | m² + n²` | **holds with gaps** (was: tested) | `z48_13.py`: `13 ‖ m² + n²` FAILS on all 24 classes mod 169 (precision-tracked decision: valid for every lift) — proved; `v₁₃ = 2…5` PASS on all classes; `v ≥ 6` untested |
| LG-6 octic: `q | Q1` iff `(2/q) = (7/q) = 1`, `q | Q2` iff `(14/q) = 1`, `q ≥ 37` | **holds, stronger** | pair structure recomputed independently in ℚ(ζ12) (`z48_octic.py`: same four pairs, same classes, constants units away from 2); **necessity at every valuation**: each failing symbol fails two pairs, and a point of ℙ¹(ℤ_q) is near the common root of at most one pair, so the units of the other failing pair decide (replaces the odd-valuation argument); `13 | Q1` fails and `13 | Q2` passes at every valuation (depth-1 decisions at 13) |
| Lemma LG-X (`q ≥ 29`) | holds | ≤ 4 points over each root, `(√q − 1)² > 16` |
| §4 complete local picture; LL-U for τ± | holds with gaps | proved everywhere except `13^v ‖ m² + n²`, `v ≥ 6`; good primes above 1153 quoted (GOOD_PRIME §1) |
| §5 every forced Jacobi product is +1 | holds | re-derived; 2,000 random admissible ratios (`z48_lgh.py` iii) |
| LG-H (conditional on Hypothesis H) | holds conditionally | `f₁…f₆ ∈ ℤ[k]`, irreducible (Q1(x,3), Q2(x,3) irreducible by sympy; f4 negative discriminant), positive leading coefficients, `fᵢ(0) = 1` ⇒ no fixed prime divisor; "pass everywhere" includes the good primes: `p ≤ P` by Proposition N (a) (z48: the residue of (4:3) is PASS at all 187 primes 11–1153), `p > P` by the quoted window; bad `p > P` are the `fᵢ`, by LG-1/4/5/6. Gaps: Prop. N (a) for 1153 < p ≤ 67,583 and the window are quoted |
| §10 "observed counts match the density product; no hidden law" | holds with a correction | LG's product omits configuration B's share at 13 (1.552 vs 1.611·10⁻¹⁴); with it, the m ≤ 2·10⁴ counts are 1.9–3.5σ low, **all of it in the class of the degenerate (4:3)**, depleted 3–16% by its non-coprime lattice line (finite size); without that class every prime has `|z| ≤ 1.05` (`z48_unif.py`) |
| §11 sieve (lg_sieve.c, sha256 9379410f…) | holds | code read (CRT, kernel basis, Lagrange, region clipping, parity, residue tables): no defect; 8 controls identical (sorted cmp); my own recount of the control survivor *sets* from my tables (`z48_ctl.py`): identical; prodA lattices [0,10⁵) and the full prodB block to 3·10⁸: counters identical; lattice 1469546 alone outputs the survivor |
| §11.3 "no ratio with m ≤ 3·10⁸ passes every prime" | **holds, computed (exact), conditional on LL-2, LL-5, LL-7** (not on tested rules) | every 0 of the 91 TEST tables (5,724 entries) and every residue outside the wheel slots is a depth-1 FAIL (`z48_tables.py`); the 13 classes by `z48_13.py`; the survivor (224032728, 55281971) fails at 3443893 (m − n, ≡ 5 mod 8) and 128221 (Q1) by my exact test, good 1277 the only failing good prime ≤ 5000 (`z48_survivor.py`) |
| §11.3 density "1 observed vs 1.18 expected" | holds (weak) | correct expectation 1.22; Poisson P(X ≤ 1) = 0.65: consistent, little power |

### Part LP — verdicts

| claim | verdict | evidence |
|---|---|---|
| rank E₁(627) = 1 | holds | own PARI run: [1,1] on both curves of the class; LP's point; LAST_PAIR Lemma 1 |
| E₂(627), E₁′(991), E₂′(991): 1 ≤ rank ≤ 2, = 2 unless Sha[2^∞] infinite | holds | own PARI: upper bound 2 on every class; PARI's lower bound 2 on E2/E1′ comes with one point only: it is this parity statement, not a second point |
| LP-N: rank E₁(ℚ(i)) ≥ 2 (both ratios) | holds | E2 = E1^(−1), E2′ = E1′^(−1) verified by `elltwist(·, −4)` + minimal models; one point of infinite order on each |
| Theorem A uses only rank E₁(ℚ) = 1 | holds | LAST_PAIR Lemmas 1, 5, 6; §10 (the −d twist) needs rank E2 = 1: not available, as LP says |
| no contradiction with X9's route | holds; **three LP sentences overstate** | X9's curve: N = 5.69·10¹⁸, root number +1, ellrank [0,0] on all 4 curves of its class; differs in conductor from all 8 LP curves and in root number from Ea…Ee (all −1); its quartic uses γ4 and the case class 263, outside LP's four-form covers with class d |
| Θ₄ = 0 on E(14,d), E(23,−d) | holds with gaps (inherited from theta4_440_279, review z18) | `lp_theta4.py` rerun on a copy of the tree: byte-identical (153 s); same modules, so not independent; controls 7/7 rank-2 → 0; still no known-answer non-zero control through the norm finder |
| every level-4 pairing in the isogeny class equals this value | holds with gaps (argued) | the argument (⟨φa, b⟩ = ⟨a, φ̂b⟩, alternation on a 2-dim kernel) is sound given Fisher's identification of each Θ₄/Θ₃ with the Cassels–Tate pairing on Sha(F) and finiteness of Sha in the rank-0 branch; not machine-checked |
| LP-J (Jac(W) decomposition) | not reviewed in depth (argued, as LP says) | |

### Tool defect (`scripts/g1_full/rank_fisher_theta4_norm.py`)

- Two layers: `emb_rows` takes its products at mpmath's global precision (15 digits); and `Fld.emb` computes σ(w) at
  `max(digits of w, 30) + 20 = 50` digits whatever the size of the lattice coordinates, so wrapping the call in
  `workdps` does not help. `tool/z48_emb_precision.py`: for the unit ε the module's rows give log₁₀|σ₂(ε)| = +28.4
  (exact −45.3) over ℚ(√5820647) and +177.2 (exact −193.7) over ℚ(√521266); rows built at 50 + 2·(digits) give the
  exact values (4/4).
- **No wrong point is possible** (read): every candidate is `Lat·U·v` with integer `U, v` (a lattice vector); every
  descent step is exact; every point is asserted on its conic in exact PARI arithmetic (lines 344, 364, 430, 435, 437) and re-checked by `rank_fisher5.analyse`. Precision can only lose points or crash
  (LP's ZeroDivisionError). **The (945,248) row (LEDGER l. 73) is unaffected**: its points were found and re-checked
  exactly; no conclusion there rests on the finder failing.
- Fix: `emb_rows(K, wts, nblk, dps)` computing σ(1), σ(w) (w = a₀ + a₁√D₀ from `K.w`) and all products inside
  `mpmath.workdps(dps)`; callers (`descend`, `small_points`) pass `dps = 50 + 2·max digits of the lattice entries`;
  `short_vectors` works at that `dps` (not 150) and scales by `10^(dps//3)` (not 10⁴⁰). Regression tests:
  (1) `z48_emb_precision.py` (< 1 s; exits 1 if the small embedding of ε, ε² is wrong); (2) `--find` must still
  reproduce the committed (945,248) hints; (3) one LP conic over ℚ(√521266) (from `lp_conic_e14_points.json`'s
  inputs) solved by the fixed finder within 60 s, point re-checked exactly.

### Round 18 checkpoint 1 (conductor's addition)

| claim | verdict | evidence |
|---|---|---|
| L6, 3·10⁷ < m ≤ 10⁸ with the 2/5 rule: no τ± everywhere locally soluble at a non-degenerate ratio | **holds**, conditional on LL-2, LL-5 (z42: hold) | diff 0de5842d→232bcf7f is the RULE argument only (`rec(0,100,1,32)`, `rec(0,100,1,68)` = {4 | m, m ≡ 7n or 18n mod 25}); the 86,486,400 wheel combinations are ≡ 0 mod 640 and mod 64, so rule and no-rule parts cover the same combinations; the e2 CI line reproduces `exact_3e7_1e8.txt` (539 s); **independently: all 45 survivors fail at a bad prime ≤ 37 by LG-C** (13: 30, 17: 12, 37: 3; `z48_l6x.py`), so the conclusion does not need the good-prime window |
| z42's run conditions | (1), (3), (4) met; (2) not as specified, **completed here** | L6's 1153-table control is 0 = 0 (vacuous); z48 ran z42's: 113 table, H = 2·10⁴, NW = 1, 3, 5, 7: rule survivors = the 13 of 910, one hash (822ab036…); 1153 table, H = 10⁷, RULE = 1 (332 s): exactly (4, 3) |
| controls meaningful | yes, except the 1153 one | 113 table, part 0/640 at H = 10⁸: 356,601 of 32,203,866 = the rule run; H = 10⁵, NW = 3: 251 of 22,596 (rerun, 7 s). The note says "part 1/640"; the files say part 0 |
| L9 data agree with LG-C | **holds, exactly** | m ≤ 1000: 3,323 of 3,323 ratios equal at every prime ≤ 1153 and every bad prime (`z48_l9rows.py`); 150 listed good failures > 1153 fail, 150 unlisted pass; m ≤ 2·10⁴ recount from LG-C + own tables (297 s, `z48_l9.py`): every comparable tally equal (7g 675,405; b≡1 8,230,533; b≡3 337,739; g≡3 2,016,473; all 16 cells q < 60; all six divisor classes) |
| "every failing prime ≡ 1 (4) or ≡ 7 (8)" | **a theorem** (not just data) | bad q ≡ 3 (4), q ≠ 7: pass (LG-2, LG-3); 3: LL-3; good p ≡ 3 (8): one of (u:v) = (1:0) [F0 = n², F8 = m², L = U = 2(m² + n²)] and (1:1) [F0 = F8 = m² + n², L, U = 4(m ∓ n)²] is a witness since χ(2) = −1; good p ≡ 7 (8) can fail only if ((m² + n²)/p) = −1 (atlas: 5,027 of 5,027). 7 fails on 75% = LL-7 (2 of 8 classes); 337,125 pass = LG's count |
| proposed CI lines | mostly sound | see CI section; pin pair counts in the `l6_exact.py` lines; e2, e3 are 9 min each; `l9_tally.py` never exits 1 |

### Replacement text

1. LG.md §0 table, rows `m² + n²` and `Q1`, `Q2`, status column → "proved (13: `13 ‖ m² + n²` fails, exact decision on
   the 24 classes mod 169, review z48; `13^v`, 2 ≤ v ≤ 5, passes, exact; v ≥ 6 tested only)" and "proved for `q ≥ 37`
   and every valuation, necessity included (a failing symbol fails two pairs; review z48); at 13 and every table
   prime ≤ 1153, every residue decided exactly (review z48)".
2. LG.md §11.5 → "Every exclusion of the sieve is proved: review z48 decided every residue of every table prime
   11–1153 from `(m : n)` mod p alone (so at every valuation) and found each excluded class FAIL, and the classes
   `13 ‖ m² + n²` FAIL by an exact decision mod 169. The statement of 11.3 is computed (exact), conditional on LL-2,
   LL-5, LL-7 (review z42); it does not use the good primes above 1153."
3. LG.md §11.3 → "…no non-degenerate coprime ratio with `1 ≤ n < m ≤ 3·10⁸` (4 | m is forced by LL-2) has τ± passing
   at every prime… observed 1 against 1.22 expected (the product including configuration B's share at 13;
   1.18 omitted it)". ROUND13B Goal 2: "observed 1 against 1.18" → "1 against 1.22".
4. LG.md §10.3 "the observed counts follow the product…" → "…follow the product at every prime once the class of the
   degenerate ratio (4:3) is set aside (it is depleted at m ≤ 2·10⁴ because its lattice line through the origin carries
   only non-coprime pairs); with it, the cumulative counts are 2–3.5σ low (review z48, `z48_unif.py`)".
5. LP.md §2 "This agrees with the record 'no summand of rank 0' (`second_123.jsonl`)" → "… (a record that used a
   quartic only when `d0 = d∞`; X9's case split, run 16, finds rank-0 summands outside the four-form covers)". LP §7
   last sentence and ROUND13B Goal 3 / "For the conductor" 4 → "Theorem A remains the only argument through the
   four-form covers with class d; X9 (`x9/LEANABLE_ROUTES.md`, under review z46) proposes a rank-0 route at
   (991,263) through quartics with γ4 and the case class 263."
6. NOTES_L9 "Why only primes ≡ 1 (mod 4) or ≡ 7 (mod 8) fail is not explained here (open)." → "This is a theorem
   (review z48): bad q ≡ 3 (mod 4), q ≠ 7, never fail (LG-2, LG-3); at a good p ≡ 3 (mod 8) one of (u:v) = (1:0),
   (1:1) is a witness (exactly one of m² + n², 2(m² + n²) is a square mod p); at a good p ≡ 7 (mod 8), (1:0) is a
   witness when ((m² + n²)/p) = 1, so a failure there needs ((m² + n²)/p) = −1."
7. NOTES_L6 round-18 controls: "part 1/640" → "part 0 of 640"; add "(the 1153-table comparison is 0 = 0 and tests
   nothing; review z48 ran review z42's controls: 113 table, H = 2·10⁴, NW = 1, 3, 5, 7: the 13 of 910; 1153 table,
   H = 10⁷: exactly (4, 3))". Result bullet: add "review z48: all 45 survivors fail at a bad prime ≤ 37 by LG-C".
8. `rank_fisher_theta4_norm.py` docstring, THE FINDER: add "(6) known defect (review z48): the embeddings are taken to
   about 15 significant digits (emb_rows) and σ(w) to 50 digits (Fld.emb), too few when the lattice coordinates have
   more digits (fields with a large fundamental unit); this can lose points, never produce a wrong one."

### LEDGER rows (proposals)

- **LG-C** (τ±, every odd prime): the closed forms of LG.md §0 | tier C (written proofs) + D (every residue of every
  prime 11–1153 decided exactly; the octic pairs in ℚ(ζ12) by two programs) | `research-pairing/weak_form_tau/LG.md` |
  run 16, research round 13 (`llg`); review z48: hold (13^v ‖ m² + n², v ≥ 6: tested).
- **τ± sieve to 3·10⁸**: no non-degenerate coprime ratio with 1 ≤ n < m ≤ 3·10⁸ has τ± everywhere locally soluble |
  tier D (computed, exact), conditional on LL-2, LL-5, LL-7 | `lg_sieve.c`, `lg_exact.py`; review z48: holds (own
  tables, controls, a block, the survivor).
- **LG-H**: under Schinzel's Hypothesis H infinitely many non-degenerate ratios with τ± everywhere locally soluble |
  conditional | review z48: holds conditionally (Prop. N (a) above 1153 and the window quoted).
- **L6 row**: add "3·10⁷ < m ≤ 10⁸ with the 2/5 rule in the wheel (round 18): 45 survivors → 0 (22 at good primes,
  23 at 13, 17, 37), conditional on LL-2/LL-5; review z48: holds; all 45 also fail at a bad prime ≤ 37 by LG-C".
- **L9**: failure atlas m ≤ 2·10⁴ (1,350,269 ratios) | tier D | review z48: agrees with LG-C exactly; the mod-8
  pattern is a theorem (replacement text 6).
- **Last pair ranks (LP)**: rank E₁(627) = 1; E₂, E₁′, E₂′: 1 ≤ r ≤ 2 (2 if Sha[2^∞] finite); E(14,d), E(23,−d):
  0 or 2, Θ₄ = 0 (no information) | tier D (+ C for Θ₄, gaps of z18) | review z48.
- **Tool defect** (`rank_fisher_theta4_norm.py`): low-precision embeddings; finder only; no result affected.

### CI lines (times from one run each here, 14:2x–14:3x UTC 29 Nov, from a copy of the tree at c37a81a with `reviews/referee_z48/` in place; 2 shared cores)

```
R=reviews/referee_z48; T=$(mktemp -d)
python3 -I -B $R/z48_local.py                                   # 0.3 s; prints "self-check ok"
python3 -I -B $R/z48_tables.py                                  # 21 s; every sieve exclusion FAIL at depth 1; "# matches"
python3 -I -B $R/z48_13.py                                      # 1.1 s; 13 | m^2+n^2 by valuation; "# matches"
python3 -I -B $R/z48_octic.py                                   # 0.2 s; LG-6 pairs in Q(zeta12); "# matches"
gcc -O2 -Wall -o $T/lg_sieve experiments/research-pairing/weak_form_tau/lg_sieve.c -lm && for S in A B; do for P in 17 29 41 61; do $T/lg_sieve experiments/research-pairing/weak_form_tau/lg_sieve_cfg/ctl${S}_$P.cfg 0 20000 $T/ctl_${S}_$P.txt $T/ctl_${S}_$P.log || exit 1; done; done && python3 -I -B $R/z48_ctl.py $T   # 18 s
$T/lg_sieve experiments/research-pairing/weak_form_tau/lg_sieve_cfg/prodA.cfg 0 300000000 $T/one.txt $T/one.log 1469546 1469547 && grep -qx '224032728 55281971 1 0' $T/one.txt   # 0.2 s
python3 -I -B $R/z48_lgh.py                                     # 17 s; "# matches"
python3 -I -B $R/z48_l6x.py                                     # 9 s; L6 survivor files vs LG-C; "# matches"
python3 -I -B $R/z48_l9rows.py                                  # 16 s; L9 atlas m <= 1000 vs LG-C; "# matches"
python3 -I -B $R/z48_l9.py 1000                                 # 9 s; tallies m <= 1000 = L9's; "# matches"
python3 -I -B $R/z48_mod8.py                                    # 0.8 s; "# matches"
python3 -I -B $R/z48_lp_ranks.py                                # 12-14 s; PARI; "# matches"
python3 -I -B $R/z48_emb_precision.py                           # 0.6 s; FAILS ("# DIFFERS") only if the fixed rows are wrong
```
Each script exits 0 even on "# DIFFERS" (as the repository's research scripts do); a CI line should add
`| tail -1 | grep -qx '# matches'`. REPRODUCE only: `z48_survivor.py` (125 s), `z48_l9.py` (B = 2·10⁴, 297 s),
`z48_density.py` (9 s), `z48_unif.py` (6 s), `z48_xcheck.py` (75 s; needs z42's code, `Z42_DIR`), the prodB block
(50 s) and the prodA slice (56 s). Of the proposed L6/L9 lines (run here): L6 gcc 0.4 s, s20k law check 2.4 s, 3e7
law check 1.0 s, rule control 7.4 s, e1 55 s, **e2 539 s** (claimed 6.5 min), e3 not rerun (claimed 9 min);
L9 gcc 0.2 s, check 8.3 s, atlas + zcmp **128 s** (claimed 75 s), tally 0.2 s. Changes: in each `l6_exact.py`
line also test the pairs row (e.g. `grep -c '^  pairs    \[45, 0\]' = 2` for `survivors_1e8_rule.txt`), since an
empty file passes; move e2/e3 to a slow job (or use `z48_l6x.py`, 9 s, for the same conclusion); `l9_tally.py`
is a print, not a test.

### Memory note for the main session

Nothing new about the user was learned in this task.

