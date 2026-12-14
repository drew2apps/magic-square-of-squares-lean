> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report of rev010_A, the separate hostile AI review (8 December 2026) of Theorem 108, Theorem U (now Theorem 108-ρ (surface W)), NONARCH_PROOFS (Propositions NA-1..3) and push4_allclass's Lemmas A–C (now AC-A..AC-C), copied from the conductor's reports folder (`reports/rev010_A.md`; sha256 62aed70b3dc4ae91…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev010a/](checks/rev010a/README.md). Its MUST-1, MUST-2, MUST-3 and SHOULD-6 are applied in `degenerate_dm/harden/THEOREM_108.md` and `NONARCH_PROOFS.md`; MUST-1, MUST-3, MUST-4 and SHOULD-4 in `LEDGER.md`. Its proposed tiers (C for several items) are not applied: every new row is tier D in 0.10.0 (the conductor's decision; promotion is the owner's). Its verdicts are an AI review's, not a person's.

# rev010_A: hostile review of release 0.10.0 (Theorem 108, Theorem U, NONARCH_PROOFS, push4_allclass Lemmas A-C)

Written with Claude (an AI model). Reviewer A. Unrefereed. Work folder `next/r010/revA/`. Times UTC, 8 Dec 2026.

## VERDICT (final, 16:07 UTC)
**No FATAL error found. Every theorem under review holds as mathematics; the gaps are in citations, in one sketched
step, in wording, and in what rests on machine computation.** Per item:
- **NONARCH_PROOFS Theorems 1-3** (g_2 = 0 identically; v_p(s1) != v_p(s2) => g_p = 0; odd-p sups 2 v log p): **HOLD.**
  I re-derived every step by hand: the map (t, y) -> (mu0/t, i mu0 y/t^2) is an automorphism of D; it fixes the unique
  genus-1 point, so xi = t(zeta_D) is fixed by t -> mu0/t, and xi = 1/xi would make it fixed by t -> mu0 t, impossible
  for a type-II point when |mu0|_p != 1. The Shilov-point/local-degree argument, the harmonicity step (Delta g_p = 0 on
  the compact connected Y^an => constant => 0 by oddness), the skeleton at p | c_h, p | ab (branch-point distance p^-v,
  two annuli of length (v/2) log p per path, genus 1 + 1 + 3 = 5), m_c = 8 Re(c alpha) and g(x+) = -m L/4 all check.
  They apply to every primitive tau and both c. New exact tests with MY OWN code on 4 new fibres (8+i: v_2(s2) = 4,
  v_3(s1) = 2; 6+5i: v_7(ab) = 2; 5+2i; 12+5i: v_13(c_h) = 4), 5 informative points, 10 lindep identifications
  (residual < 1e-56):
  coefficient of log 2 and of log p, p | s1 s2, is 0 every time; c = 1 sees only p | c_h, c = i only p | ab, every value
  in [-2v log p, 2v log p]. Gap: two of the standard facts are verified only through secondary sources or indirectly
  (MUST-1).
- **Theorem 108: HOLDS WITH GAPS** (gaps: PARI ranks/generators; certified numerics by AI-written code; citations,
  MUST-1). The archimedean sups were re-certified by me on 11 of the 108 fibres on a different subdivision (all 0
  uncovered boxes), my independent evaluator agrees with theirs to 2.5e-14, and 2400 random ball enclosures of theirs
  contain my values (0 misses). Threshold arithmetic re-done: C0* <= 1.1523 (1/2) log(c_h/2) at 2+i; 11.42 < 11.4218.
- **Theorem U (rename: Theorem 108-rho (surface W)): HOLDS WITH GAPS.** Coverage of [0.06, 0.891125] re-aggregated
  independently (153 intervals, no gap, max 10.873 / 6.700); the hardest end [0.85, 0.891125] re-certified on 41 new
  cuts plus 5 other cuts (0 uncovered; max 1.75 / 6.71); 1600 rho-ball containment checks, 0 misses. Gaps: the
  rho <-> 1/rho step is a "sketch" (MUST-2; I supply the missing argument, and it holds numerically to 1.8e-15), "an
  infinite family" overstates (MUST-3), m = 0 is cited (acceptable), and as for Theorem 108.
- **push4_allclass Lemmas A, B, C: HOLD** (re-derived; the 2-isogeny correction 2 phi_d(P) = psi_d(Rtilde(P)) and the
  factor 1/2 are right). The 575-class census reproduces on samples (10 boxes and 14 generators/(1+i)-indices re-run
  with own code: identical). **Upgrade:** with Theorem 108-rho, 467 of the 575 classes (rho* in [0.06, 0.891125]) are
  closed outright, not "modulo C0*" (the boxes tested contain the certified box); 108 stay modulo C0*.

## Findings
**FATAL: none.**

**MUST-1 (citations; replaces push4_harden's CITATIONS note, NONARCH_PROOFS "Not checked: ..." and THEOREM_108's
"partly from memory").** Replacement text:
> S1: Silverman, ATAEC (GTM 151) Ch. VI, Thm 1.1 (existence and uniqueness of lambda_v), Thm 2.1 (hhat = sum of local
> heights), Thm 4.1 (p. 470; v-integral Weierstrass equation, P with non-singular reduction) - numbering and content
> confirmed from several secondary sources quoting them, not from the book. S2: Thuillier, These (Rennes 2005, HAL
> tel-00010990): dd^c on lisse functions, Thm 3.2.10 (harmonic = its kernel); pull-back dd^c(g o f) = f^* dd^c g,
> Prop. 3.2.13 - both as quoted in secondary sources; maximum principle: Sec. 3.1-3.2 (section pointer, not checked).
> S3(d): for a finite morphism f of curves over C_p and a type-II point x, deg_x(f) = [H(x) : H(f(x))] = degree of
> the induced map of residue curves (H(x) is stable with value group |C_p^*|); standard, cf. Cohen-Temkin-Trushin,
> Adv. Math. (2016) Sec. 3 (n_f(y) = [H(y) : H(f(y))]) and ABBR Thm 4.23(2) with the balancing condition; not found
> verbatim. S4: (a) genus formula g(X) = sum_x g(x) + b_1(Sigma) for a skeleton Sigma (Baker-Payne-Rabinoff,
> arXiv:1404.0279; quoted so in arXiv:1801.02479, (3.1)), so a curve with good reduction has exactly one point of
> positive genus; (b) X^an - Sigma is a disjoint union of open balls (BPR Lemma 5.18(3), as cited in ABBR Sec. 3.11,
> read in arXiv:1303.4812v3). ABBR "Theorem 1.2" is the numbering of Res. Math. Sci. 2 (2015) 7; it is Theorem A in
> arXiv:1303.4812v3. Chan, arXiv:2004.03331: (2.3), Lemma 2.3 and (2.9) read in the PDF, as heights.md quotes them.

**MUST-2 (rho <-> 1/rho is used by Theorem 108-rho for every tau with s2 > s1; THEOREM_108 calls it "proved here,
sketch").** Either restrict 108-rho to s1 > s2 or replace the sketch by:
> *Lemma S.* (a) The origin may be either point over t = 1: changing it to the other one replaces every Q_tau by
> (1+c) kappa - Q_{tau3 tau}; since lambda is even, chi(tau3) = 1, and Q_tau3 = (1+c) kappa - Q_1, Q_tau1 + Q_tau2 =
> (1+c) kappa, both sum_chi lambda(Q_tau) and Z_c are unchanged, so g is unchanged. (b) Over C let
> phi: D' = D_(s2,s1) -> D = D_(s1,s2), (t, v) -> (1/t, i v/t^2) (y scaled by sqrt(e0)); it maps t-fibres to t-fibres,
> in particular the fibre over t = 1 to itself; take O' := phi^-1(O) (allowed by (a)). Then phi: (D', O') -> (D, O)
> is an isomorphism of elliptic curves, so it commutes with the normalised [i] and sends kappa' to kappa; Phi = phi x phi
> maps Y' = {t1 t2 = 1} onto Y and commutes with the deck group; Q_tau o Phi = phi o Q'_tau, lambda o phi = lambda' +
> const, Phi^* Z_c = Z'_c, so F_c o Phi = const * F'_c and g o Phi = g' + const; both sides are odd under tau1, so the
> constant is 0 and sup|g'| = sup|g|.
(Checked with my independent evaluator: |g(t; rho)| = |g(t; 1/rho)| at 72 points, rho in {3/4, 0.07, 0.2, 0.45, 0.6,
0.8, 0.89}, max difference 1.8e-15; the base-point independence (a) also holds numerically.)

**MUST-3 (wording "an infinite family").** push4_harden verdict (C) and THEOREM_108 "Theorem U" say the result is "an
infinite family (when I has interior)". The SET of tau with rho* in I is infinite, but each tau still needs rank 1 and
the generator condition, checked per fibre by PARI; nobody knows that infinitely many tau satisfy them. Replacement:
> "Theorem 108-rho (surface W) applies to every primitive tau with rho* in [0.06, 0.891125] (infinitely many tau) that
> satisfies the per-fibre hypotheses rank E_n(Q) = 1 and S(Q(i)) = Z[i] G + E[2]; whether infinitely many tau satisfy
> them is not known."

**MUST-4 (tiers and LEDGER wording; see the table below).** The statements must name what is machine-checked (PARI;
ball arithmetic by AI-written code) and what is quoted.

**SHOULD-1 (support points).** THEOREM_108 step 3: add "for y outside the 16 points of supp Z_c (degenerate pairs over
t^4 = 1, all over Q(i)); a non-degenerate real point is never one of them, so steps 2-7 are unaffected" (the local
decomposition needs F_c(y) in K^* and Q_tau(y) != O).
**SHOULD-2 (certified numerics).** Say in THEOREM_108's dependency rows 9 and the 108-rho proof that the certifier is
AI-written and reviewed only by AI cross-checks, and list them: independent evaluator (agreement 1e-16 / 2.5e-14),
containment 4000 checks / 0 misses, re-runs on other subdivisions (11 fibres; 46 rho-cuts incl. [0.85, 0.891125]).
**SHOULD-3 (margin).** The interval [0.8795, 0.881] passes the 11.42 threshold with c = 1 bound 10.873 (margin 0.55);
on finer cuts it is 1.46 (my re-run). Quote the re-run, or state the margin.
**SHOULD-4 (allclass upgrade).** Replace "575 rank-1 classes closed modulo C0*" by: "467 of the 575 classes (those with
rho* in [0.06, 0.891125]) are closed given Theorem 108-rho's certified archimedean bound and Propositions NA-1..3 (the
tested boxes contain the certified boxes; `next/r010/revA/allclass_U.py`); the other 108 remain closed modulo C0*."
**SHOULD-5 (interior of the annuli).** Theorem 3's linear interpolation inside the annuli is tested only at depth 0
(and two cancelling depth-1 points); the proof does not need it (vertex values decide the sup), but say so.
**SHOULD-6 (labels).** "Theorem U" -> "Theorem 108-rho (surface W)"; NONARCH "Theorems 1-3" -> "Propositions NA-1..3
(surface W)"; allclass "Lemma A/B/C" -> "Lemmas AC-A..AC-C (surface W)" (collide with UNIFORM_RANK's Lemma B).
**SHOULD-7 (M2-U idea; section M2-U).** A crude explicit C0* <= A log n + B from height-machine bounds plus the
symbolic box (C0* < 110 h(G) suffices) may give the uniform statement without interval arithmetic.

## Proposed tiers (A Lean / B computer algebra or certified computation / C written proof reviewed by AI / D)
| item | tier | rests on |
|---|---|---|
| NA-1..3 (non-arch sups; g_2 = 0; the criterion) | **C** | written proof (push4_harden), reviewed here: holds; quoted S1-S4 (MUST-1) |
| R3c (box from C0*) | **C** | review_r3c (holds); its MUSTs 1-3 discharged by NA-1..3 and the certifications |
| archimedean X_c, 108 fibres | **B** | arb balls (python-flint 0.9.0), AI-written code; AI cross-checks (SHOULD-2) |
| archimedean rho-interval bounds | **B** | as above, plus independent re-certification of [0.85, 0.891125] |
| rank 1, generator, saturation (108 fibres; 575 classes) | **B** | PARI ellrank / ellsaturation, BST-Chan index bound, (1+i) criterion; sample reproduced |
| Theorem 108 | **C** | C and B items above (D if the release requires primary-source citation checks) |
| Theorem 108-rho | **C** after MUST-2 and MUST-3 (else D) | as Theorem 108, rho-interval bounds instead of per-fibre |
| Lemmas AC-A..C | **C** | short exact proofs, reviewed here |
| census of the 575 classes | **B** (boxes, exact over Q(i)); closure **C** for 467, **D** (modulo the C0* estimate) for 108 | Lemma C + 108-rho bound |

**Proposed LEDGER wording (SW-10 row, tier column and dependencies):**
> SW-10. The degenerate class by Demjanenko-Manin over Q(i): R3c, Theorem 108, Theorem 108-rho (surface W). ...
> Theorem 108: on each of the 108 rank-1 fibres with r <= 40 the degenerate class is exactly the 8 degenerate points.
> Theorem 108-rho: the same for every primitive tau with rho* in [0.06, 0.891125] that satisfies rank E_n(Q) = 1 and
> S(Q(i)) = Z[i] G + E[2] (per-fibre hypotheses, checked by PARI; not known for infinitely many tau).
> [C: AI-written proofs (R3c; Propositions NA-1..3, among them g_2 = 0) reviewed by AI (review_r3c; rev010_A: holds with
> gaps), resting on B: certified ball arithmetic for the archimedean sups (python-flint; AI-written code, cross-checked by
> an independent evaluator and re-runs) and PARI ranks, generators and saturation; and on quoted standard theorems
> (Silverman ATAEC VI 1.1, 2.1, 4.1; Thuillier Thm 3.2.10, Prop. 3.2.13; Baker-Payne-Rabinoff genus formula and
> Lemma 5.18(3); ABBR Thm 1.2; "local degree = residue degree at type-II points", standard, not found verbatim),
> their numbering checked through secondary sources, not the books | surface_w/degenerate_dm/ | the proofs as read by
> AI models; PARI; the certifier's code | review_r3c, rev010_A]
> SW-11 (allclass): Lemmas AC-A..AC-C [C]; 575 rank-one classes boxed exactly [B]: 467 closed given Theorem 108-rho,
> 108 closed modulo C0* (estimate) [D].

## What I checked (own code in `next/r010/revA/`, all `python3 -I`; their code imported read-only where stated)
| item | result | script / log |
|---|---|---|
| p = 2 and odd p, new informative points | 10 exact lindep identifications on 8+i (2 orbits), 6+5i, 5+2i, 12+5i; log 2 and p \| s1 s2 coefficients 0; v = 4 at p \| c_h gives -(16/3) log 13 (edge length v log p) | `p2global.py`, `p2choices.py`, `p2_*.log` |
| m = 0 off the 108 fibres | g converges at distance 1e-3, 1e-6, 1e-9 from t0 = +-1, +-i for rho = 0.0613, 0.333, 0.7071, 0.8899 | `m0_check.py` |
| per-fibre C0* table | all 108 rows recomputed from X_c: max ratio 1.15226 (2+i); threshold holds on every row | inline (16:06) |
| independent g_oo evaluator | own quartic->Weierstrass map, sigma/eta; reproduces 0.208077 and 2 log 7 on 2+i | `my_ginf.py` |
| agreement with their evaluators | 1.1e-16 (rho-family, 332 pts), 2.5e-14 (7 fibres, 180 pts) | `agree_test.py` |
| containment of their balls | 4000 checks (6 fibres, 4 rho-intervals, all chart types), 0 misses | `contain_test.py`, `contain_*.log` |
| re-run, other subdivision, 11 fibres | 0 uncovered; all X_c below published | `rerun_fibres.py`, `.jsonl` |
| re-run rho-intervals, other cuts | 46 cuts incl. all of [0.85, 0.891125]; 0 uncovered | `rerun_rho.py`, `rerun_rho*.log`, `.jsonl` |
| coverage of [0.06, 0.891125] | 153 intervals, no gap, max 10.873 / 6.700 | `agg_check.py` |
| dense sampling, my evaluator | far below the certified bounds (e.g. rho = 0.5: 0.336 / 2.197 = 2 log 3) | `sample_rho.py`, `sample_*.log` |
| rho <-> 1/rho, base point | 72 points, 1.8e-15 | `t_sym.py`, `sym_check.py` |
| threshold 11.42, C0* <= 1.16 h(G) | 5.0711 log 25 - 4.9013 = 11.4218; 2+i ratio 1.1523 | by hand |
| allclass under Theorem 108-rho | 466 + 1 of 575 covered; boxes contain the certified box | `allclass_U.py` |
| allclass generators, (1+i)-index | 14 classes identical; 2 not reproducible at default effort | `gen_check.py` |
| allclass boxes | 10 classes identical (tested counts, circle hits) | `box_check.py` |
| Washington-type map | symbolic identity (sympy) | inline, log 15:33 |
Not done: the second-orbit points on 6+5i / 5+2i (nfinit too slow, stopped); no line-by-line audit of `cert.py`,
`driver.py`, `rho2.py` beyond the tests above; the Mordell-Weil sieve; Kulesz 1999 itself.

## Log
- 15:19 start; reading sources.
- 15:26 launched `rerun_fibres.py` (their per-fibre certifier, imported read-only, on a DIFFERENT subdivision: 12x12
  root grid, 48 arcs per circle, margin 0.5) on 11 fibres spanning rho* in [0.026, 0.9986].
- 15:28 own independent evaluator `my_ginf.py` (own quartic -> Weierstrass map with base (0,1), PARI ellpointtoz,
  sigma/eta Neron function, 40 digits; no push3/push4 code). Reproduces on 2+i: |g^(1)(t=+-1)| = 0.208077,
  |g^(i)(t->0)| = 3.891820 = 2 log 7. rho <-> 1/rho: |g(t; 4/3)| = |g(t; 3/4)| at 12 random t (difference 0).
- 15:30 rerun results (margin 0.5): 10 fibres done, all 0 uncovered; e.g. 2+i X1 <= 0.708, Xi <= 4.391; 12+5i
  X1 <= 0.507, Xi <= 11.449; consistent with (and below) the published X_c (margin 1.0).
- Citations so far: ATAEC VI Thms 1.1 (existence of lambda_v), 2.1 (decomposition), 4.1 (p. 470, formula at points with
  non-singular reduction, v-integral Weierstrass eq.) confirmed via several secondary sources quoting them. ABBR:
  "Theorem 1.2" is the PUBLISHED (RMS 2015) numbering; the arXiv v3 calls it Theorem A; content as cited (finite
  morphism -> finite harmonic morphism of skeleta; Cor 4.18, 4.28). Thuillier Thm 3.2.10 = the construction of
  dd^c : L^0 -> L^1 (harmonic = kernel), per a secondary source; pull-back of dd^c is Thuillier Prop 3.2.13.
- 15:31 rerun done: all 11 fibres re-certified on the 12x12/48-arc subdivision, 0 uncovered boxes, 0 errors
  (`revA/rerun_fibres.jsonl`): X1 <= 0.708 (2+i), 0.545 (39+38i), 0.624 (26+i), 0.698 (8+7i), 0.765 (10+i), 0.842
  (40+7i), 0.771 (24+13i), 0.666 (17+6i), 0.507 (12+5i), 0.593 (34+13i), 0.501 (29+12i); Xi <= 4.391, 0.604, 0.808,
  1.039, 1.319, 2.008, 3.610, 4.965, 11.449, 6.295, 14.978. All below the published X_c (margin 1.0).
- 15:36 independent re-aggregation of the rho records (`revA/agg_check.py`): [0.06, 0.891125] covered by 153 accepted
  intervals (uncovered 0, no error, max < 11.42), no gap; max sup1 = 10.873 (at [0.8795, 0.881]), max supi = 6.700.
  14 records rejected (loose bounds up to 2.9e9, re-run finer). Claim reproduced.
- 15:38-15:41 **p = 2 and odd p, own informative points (own code `revA/p2global.py`: own cubic points of H through
  4 Q(i)-points + one point at infinity, class d = ab, own Washington-type map with base (1,1), PARI global heights over
  nfinit(L), [L:Q] = 12; archimedean part from MY evaluator averaged over the 12 embeddings with c -> sigma(i)):**
  | fibre | v_2(s2) | c = 1 non-arch (lindep, residual < 1e-56) | c = i non-arch |
  |---|---|---|---|
  | 8+i (orbit A) | 4 | -(8/3)(log 5 + log 13) [p \| c_h, v = 2] | -2 log 47 + 2 log 79 [p \| ab] |
  | 8+i (orbit B) | 4 | -4 log 5 - 4 log 13 (extreme) | (4/3)(log 47 - log 79) |
  | 6+5i | 2 | -4 log 61 (extreme, v = 2) | (8/3) log 7 - (4/3) log 71 [v_7(ab) = 2] |
  | 5+2i | 2 | -4 log 29 (extreme) | -(4/3) log 41 |
  Coefficient of log 2 = 0 and of log p for p | s1 s2 (3, 5, 7, 11; incl. v_3(s1) = 2) = 0 at every point; c = 1 only
  p | c_h, c = i only p | ab; every value inside [-2 v log p, 2 v log p]. Consistent with Theorems 1-3, incl. v = 2 at
  p | ab (6+5i, p = 7) which no earlier test had.
- 15:43 Scope check (`revA/allclass_U.py`): of push4_allclass's 574 boxed classes (563 + 11; + the hunted (1047+644i,17)),
  **466 lie on fibres with rho* in [0.06, 0.891125]**, and for every one of them the box actually tested
  (N(gamma) hhat(B) <= max of the recorded bounds) contains the box N(gamma) hhat(B) <= 2 C0*_U with C0*_U from the
  certified interval bound of its rho* plus 2 log c_h, 2 log|ab| (Theorems 1-3). So these 466 closures no longer rest
  on an estimate of C0* (they rest on Theorems 1-3, the rho-interval certification, Lemmas A-C, PARI rank/generator/
  saturation). 108 classes have rho* outside I (0.0012 ... 0.9986) and stay "modulo C0*".
- 15:45 containment of THEIR ball enclosures by MY independent evaluator (`revA/contain_test.py`; random boxes in
  charts T, S, near t0 = +-1, +-i and in branch charts; their `eval_cf` imported read-only): first pass 120 checks
  each on 6 fibres (2+i, 12+5i, 29+12i, 39+38i, 8+7i, 17+6i) and 4 rho-intervals ([0.5,0.504], [0.8795,0.881] = the
  loosest interval, [0.06,0.062], [0.86,0.8615]; random rho in the interval for my evaluator): **0 misses**. Second
  pass with 400 checks, radius statistics and a power check running.
- M2-U comparison (coordinator's addition): see section "M2-U" below (written at the end).
- 15:47 containment, second pass (400 checks per case, 4000 in all; `revA/contain_*.log`): **0 misses** on the 6 fibres
  and the 4 rho-intervals; median ball radius 0.025-0.13 (so the test is not vacuous); power check (my value at a point
  3h OUTSIDE the box) falls outside the ball in 0-58 of ~290 cases per run (low power for rho-balls, as expected).
- 15:48 pointwise agreement (`revA/agree_test.py`): THEIR thin evaluators vs MY evaluator, 332 points of the rho-family
  (12 random rho in [0.06, 0.89], incl. points at distance 1e-4..1e-1 from t0 = +-1, +-i) and 180 per-fibre points (7
  fibres): max | |g_theirs| - |g_mine| | = 1.1e-16 resp. 2.5e-14. The certified function is the right function.
- 15:49 their rho-certifier re-run on DIFFERENT cuts and grid (`revA/rerun_rho.py`, 12x12, 48 arcs):
  [0.5,0.5025] 1.472/3.210, [0.5025,0.504] 1.494/3.218, [0.8795,0.8805] 1.461/6.511, [0.8805,0.881] 1.421/6.518,
  [0.06,0.0612] 1.453/1.245 (sup1/supi), all 0 uncovered. (Their [0.8795,0.881] c = 1 bound 10.873 is a loose box;
  1.46 on finer cuts.) Re-certification of the whole top end [0.85, 0.891125] in 41 new cuts running.
- 15:50 allclass generator sample (`revA/gen_check.py`, own PARI calls and own (1+i) criterion "x(P0 + T) a square in
  Q(i) for some T"): 14 classes (6 smallest n0, 6 random, 4 of the 34 index-2 classes; incl. 2+i): rank [1,1],
  hhat(P0) after ellsaturation(200) equal to the recorded value to 1e-6, (1+i)-index equal to the recorded index
  (3 of the index-2 classes reproduced as 2); 2 further random classes: ellrank (default effort, 60 s) found no point,
  not a mismatch. BST/Chan index bound k^2 <= 10.98 at worst in the sample, so saturation at primes <= 200 suffices.

## M2-U (coordinator's addition, written 15:52 UTC)
Read: `int32/experiments/curves_on_the_surface/round16_moonshot/moonshot_m2_surfaces/MOONSHOT_M2.md` §11, LEDGER row
"M2-U", `experiments/census/ea_dm/NOTES.md`.
- **Same template, different engine.** M2-U and ea_dm are Demjanenko-Manin on `E_a` over Q (three rational 2-torsion
  points, no CM used): two maps with `X(phi1) X(phi2) = c^2`, hence `|h(X(P)) - h(X(P'))| <= 2 log c`, hence with
  Silverman 1990's two-sided bounds `B, U` the inequality `|a^2 - a'^2| hhat(G) <= B + U + 2 log c` (K < 48), then the
  2-descent class to fix `a, a'` odd with no torsion, a finite list of `(a, a')` and exact polynomials over Q(T).
  R3c/Theorem 108/108-rho bound a different quantity: the **twisted** pairing `Psi_c = <R1 - kappa/2, [c](R2 - kappa/2)>`
  with the CM `[i]` over Q(i), whose size at a real point is `N(beta) h(G)` (the phase of `beta^2`). M2-U's quantity
  `|a^2 - a'^2|` has no analogue here: at a real point of F_tau the two points are complex-conjugate partners, so
  `hhat(R1) = hhat(R2)` and an M2-U-type inequality is VACUOUS. So no lemma of M2-U is re-proved, and M2-U's constant
  cannot be cited for C0*.
- **Shared steps (could be stated once):** (1) "rank one + a bounded quadratic form in the generator => a finite box"
  (generic DM; cite Kulesz JNT 76 (1999) for both, as push4_allclass already does); (2) the saturation hole (M2-U's
  hole 1 = our hypothesis "S(Q(i)) = Z[i]G + E[2]"): same status, a per-ratio/per-fibre certificate.
- **Where M2-U's style could help (not done, SHOULD for a later round):** M2-U gets its constant from generic
  height-difference bounds, no local analysis. An explicit (however crude) bound C0* <= A log n + B from a Weil-height-
  machine estimate for the explicit F_c, together with review_r3c's symbolic box (any C0* < 110 h(G) suffices, and
  h(G) >= (1/2) log(c_h/2)), might give the uniform statement for ALL tau (rank 1, G generating) without interval
  certification and without the rho*-ends. Not attempted; it is the one idea from M2-U worth transplanting.
- **Labels:** agree with the planner: "Theorem U" (push4_harden) collides with X8's Theorem U; use **"Theorem 108-rho
  (surface W)"**; also suffix push4_harden's "Theorems 1-3" (NONARCH_PROOFS.md), which collide with many "Theorem 1"s,
  e.g. **"Propositions NA-1, NA-2, NA-3 (surface W)"**, and push4_allclass's "Lemma B" (collides with UNIFORM_RANK's
  Lemma B): **"Lemmas AC-A, AC-B, AC-C (surface W)"** or "twist lemmas".

## Log, continued (after the 16:00 rewrite of the top)
- 16:00 report top rewritten: final verdict, findings FATAL/MUST/SHOULD, tiers, LEDGER wording, check table.
- 16:01 max-principle disc constant L checked with MY maps (`revA/disc_L.py`): rho in [0.5, 0.504], t0 = +-1,
  rhoD = 0.0967: my sup over the disc (3 rho values, 120 points) of (|dz1/dt| + |dz2/dt|)/|omega| = 0.508 <= their
  L = 0.700. (The containment test does not reach the disc bound; this does, for the L part.)
- 16:02-16:05 dense sampling with my evaluator (`revA/sample_rho.py`; 24 x 48 polar grid in both charts, rho at 1-3
  values per interval, pattern-search refinement of the top 3): sup|g^(1)|, sup|g^(i)| =
  [0.5, 0.504]: 0.336, 2.21862; [0.8795, 0.881]: 0.106, 5.52087; [0.06, 0.062]: 0.103, 0.24832; [0.8911, 0.891125]:
  0.096, 5.70897. The c = i sup equals 2 log((1+rho)/(1-rho)) (at t -> 0) to 1e-12 in every case; the c = 1 sup sits
  at t^4 = 1. All far below the certified bounds (1.40/3.22, 10.87 (1.46 re-run)/6.70, 1.42/1.28, ~1.75/6.71).
- 16:05 launched a fifth informative point: 12+5i (v_13(c_h) = 4, tests the edge length v log p at p | c_h with my
  own code; push4_harden tested v = 4 only on 4+3i).
- 16:07 12+5i (v_2(s2) = 3, v_13(c_h) = 4, ab = -239; `revA/p2_12_5_A.log`): c = 1 non-arch = -(16/3) log 13
  (inside [-8 log 13, 8 log 13]; the same 2/3 average of the vertex value 2v log p as the v = 2 points, so the edge
  length is v log p, not (v/2) log p); c = i: +2 log 239 (extreme); log 2 and 3, 5, 7, 17 (| s1 s2): 0. Consistent.
- 16:06 all 108 rows of `certified_table_m1.0.md` recomputed from X_1, X_i: C0* agrees (< 2e-4), max
  C0*/((1/2) log(c_h/2)) = 1.15226 at 2+i, and max(X_1, X_i) < 5.0711 log c_h - 4.9013 on every row.
- 16:06 m = 0 off the fibres (`revA/m0_check.py`): at rho = 0.0613, 0.333, 0.7071, 0.8899 and t0 = +-1, +-i, |g| at
  distance 1e-3, 1e-6, 1e-9 converges (e.g. rho = 0.8899, t0 = 1: 0.097503, 0.097512, 0.097512): no log term.
- 16:07 final. Nothing sent, pushed or committed. All scripts and logs in `next/r010/revA/`; nothing else written
  except this report.
