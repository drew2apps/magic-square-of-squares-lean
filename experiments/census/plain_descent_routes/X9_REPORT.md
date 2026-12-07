Written with Claude (an AI model) for this project (agent X9).

> Integrator's note (I16c, run 16): X9's log, unchanged. Review z46 (an AI agent): holds with stated gaps; (809,409)'s rank 0 now also by z46's own descent; corrections are in `LEANABLE_ROUTES.md`.

# X9 report: Lean-certifiable rank-0 routes

Started: Sun Nov 29 01:55:53 UTC 2026

## Log
- 01:55 read briefs; reading SECOND_DESCENT_CHAIN.md, LAST_PAIR.md, G1_FULL_SYSTEM.md, SECOND_DESCENT.md.
- 02:01 read SECOND_DESCENT_CHAIN.md, SECOND_DESCENT.md, LAST_PAIR.md §§1-10, G1_FULL_SYSTEM Result 3, lean_rank RankZeroGen (Cert = full 2-descent on y²=x(x-e2)(x-e3), needs Sel² = E[2] image, moduli p^k small).
  Observation: for the square-type member of each pair the class of a Q-quartic at the two degenerate solutions is automatically the same when rational (they are conjugate); for the twice-square member (809,409), (719,161), (991,263) every quartic has a rational class in each case (Q(0), lc(Q)), possibly different: a case split that second_descent.py did not use.
- writing x9/routes.py (cypari2 only): 24 quartics x cases x twists x 2-power isogeny class, PARI ellrank [r,R,s], 2-Selmer bound = R+s.
- 02:07 routes_main.jsonl done (6 open ratios + controls 223,167 / 861,620 / 195,28; ~3.5 min). PARI R+s:
  square-type members (609,200), (440,279), (627,364): least 2-Selmer bound over all 18 usable quartic-twists and their 2-power isogeny classes = 1 (no bound 0).
  twice-square members, per-case class (new: second_descent.py required equal class at t=0 and t=inf): bound 0 found in BOTH cases for
  (809,409) [1345 d=809 E^(-1) / 1236 d=809 E; member with Z/2 torsion only], (719,161) [+35,+45 d=322 / +15,+25 d=322], (991,263) [1235 d=263 E^(-1), full-2-torsion member / 1346 d=263].
  Controls recovered: (223,167) 1356 d=37241 E^(-1); (861,620) +23 d=713842 E^(-1).  Next: step-8 equation on the new curves; own descents.
- 02:22 verify_eq.py (own step 8 over Q(i)): all new curves closed, only t = 0, no identity; controls reproduce torsion 8,4,4 and t's.
  own 2-isogeny descent isog.py (80-curve control vs PARI ok): (719,161) +35/+25 class has 2-isogeny bound 0 (Lean-ready shape).
  own exact full 2-descent full2_exact.py (40/40 vs PARI): (991,263) curve y²=x(x-42978642333)(x+43697445792) has Sel² = E[2] image (4 classes).
  RankZeroGen-semantics test (lean_cert.py, selftest vs literal excludedAt 0/1794 disagreements): 109 classes survive with moduli <= 1e4 -> Cert.check would refuse; needs valuation-type exclusions at 5,11,19,29,263,991.
  (809,409): bound 0 only on a Z/2 leaf; all 2-isogeny edges 2. Not Lean-ready.
  LEANABLE_ROUTES.md written (full version). Started control run on the 22 ratios of LAST_PAIR §10.
- 02:29 models.py: explicit [u,r,s,t] from the chain's step-5 models to the certified models (models.jsonl). Quadratic fields of the Z/2 leaves: (809,409) leaf -> Q(sqrt 2) (lean_rank has Z[sqrt2] infrastructure, E1Descent), (719,161) +45 class -> Q(i), (991,263) leaves -> Q(sqrt 521266), Q(sqrt 395249137273).
  Wrote sextic.py (reciprocal sextics, quotients U = s+1/s) and close_all.py; queued result3_check.py (twelve Result-3 quotients).
- 02:54 wide-22 quartic control: 15 square-type ratios no bound 0 (as SECOND_DESCENT found); case split closes 4 of the 7 twice-square partners (1487,641), (1927,863), (2303,1913), (2383,1831) with 2-isogeny-bound-0 curves (consistent with LAST_PAIR §10's CVV closures; only degenerate t).
  Result-3 twelve quotients at the six ratios: least 2-Selmer bound 1 everywhere (points of infinite order found): no route.
  sextic.py (reciprocal sextics, U = s+1/s quotients): (440,279) CLOSES directly: L1L4q+q- quotient E+ (d=2, E^(-1)) has full-2-torsion member, PARI [0,0,0]; own full2_linear.py (F2 linear algebra over local images, 40/40 vs PARI) dim Sel2 = 2; step 8 returns t = ±1 only. (719,161) also closes by L1L2L3L4q± quotients. (609,200), (627,364): least 1; (809,409), (991,263) sextics: least 1.
  full2_linear.py confirms (991,263) curve dim Sel2 = 2 and (809,409) full-2-torsion member dim 4.
- 02:57 LEANABLE_ROUTES.md rewritten (full table, K1 data, controls, what is not checked). Waiting for sextic_wide22.
- 03:05 sextic on the 22: routes at (2331,1300), (2752,825). In all, 10 of the 22 have plain-2-descent routes (directly or via partner). (440,279) sextic classes: own 2-isogeny bounds 2-6 with undecided big-prime branches (upper bounds only).
  Started (extension, not in brief): quartic search on the 45 ratios left by LAST_PAIR §10, two halves <= 19 min each.
- 03:24 extension: quartic case split on the 45 ratios left by LAST_PAIR §10 (PARI bounds; step 8 by verify_eq.py via close_all.py): 18 twice-square ratios closed directly in both cases, 30 of 45 with partners in the list; 15 left before sextics: 1161,560 1672,1575 1721,601 2077,1764 2257,1176 2303,96 2337,784 2399,2207 2400,1679 2583,1144 2624,657 2775,2128 2793,424 2805,212 2993,1824. Sextic run on the 45 started.

## Final

Written with Claude (an AI model) for this project (agent X9). Deliverable: `<workspace>/x9/LEANABLE_ROUTES.md`.

Bottom line: every one of the three open pairs has a route whose only rank input is rank 0 by a plain 2-descent,
with step 8 closing (only degenerate t), PARI R+s = 0 plus an own exact descent (except (809,409): PARI only).
- (440,279)/(719,161): (719,161), case split (S twice a square: the class of a Q-quartic is Q(0) in case t=0 and
  lc(Q) in case t=inf; second_descent.py required them equal), q+L3L5 / q+L2L5, d=322: 2-isogeny descent bound 0 on
  y² = x(x² − 179676x + 408405464644), 32+32 classes, exclusions inf, mod 11, 16, 32, 25, 157, 241², 719². Most
  Lean-ready. Also (440,279) directly via the quotient U = s+1/s of Y² = 2·L1L4q+q-(s) (full 2-torsion, dim Sel² = 2,
  but 2^22 classes).
- (627,364)/(991,263): (991,263), case split, L1L2L3L5 / L1L3L4L6, d=263: y² = x(x − 42978642333)(x + 43697445792),
  dim Sel² = 2 (own brute force, own F2 linear algebra, PARI): RankZeroGen shape, but 131,072 classes and Cert.check
  with prime powers <= 1e4 leaves 109 classes: needs valuation-type exclusions (5, 11, 19, 29, 263, 991).
- (609,200)/(809,409): (809,409) case split, d=809: bound 0 only on a Z/2 leaf (cubic algebra Q × Q(sqrt 2)), PARI only;
  all 2-isogeny edges 2, full-2-torsion member dim 4. Not Lean-ready with present tools.
- Square-type members alone: no quartic route (least 1); Result-3 quotients: none (least 1).
- Controls: known summands of (195,28), (223,167), (861,620) recovered; on the 22 ratios of LAST_PAIR §10, 10 have such
  routes (directly or by partner), no conflict. Extension: on the 45 left there, 19 closed directly, 31 with partners
  (PARI bounds only), 14 left.
Not done: literature search for the case split / sextic quotient; planted negative control; no person has read it.
