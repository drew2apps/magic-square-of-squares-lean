> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report of rev010_B, the separate hostile AI review (8 December 2026) of the closure, Proposition L, the corner law, the twists, Theorem 1(d), Theorem T / Corollary F, E1234, push2_aprime and Conjecture J, copied from the conductor's reports folder (`reports/rev010_B.md`; sha256 2124972355160ea3…) with only the machine paths of the workspace written `<workspace>/`. Its programs are in [checks/rev010b/](checks/rev010b/README.md). Its FATAL 1, MUSTs 2–4 and SHOULDs 5–8, 10 are applied word for word in `LEDGER.md` (section "The surface W") and the docs page, SHOULD 9 in the tier-E row of Najman, SHOULD 11 by the "(surface W)" labels. Its verdicts are an AI review's, not a person's.

# rev010_B — hostile review of release 0.10.0 claims

Written with Claude (an AI model).

## VERDICT (written 15:52 UTC, 8 December 2026; the log below is the evidence)

Reviewer: an AI model (Claude), own code in `<workspace>/next/r010/revB/`, run with `python3 -I`, PARI via
cypari2. Nothing sent, pushed or committed. Every computation the claims rest on that I re-ran reproduces; the problems
are of meaning and novelty, not arithmetic.

| # | Claim | Verdict |
|---|---|---|
| 1a | Reduction to W (corner law at one ratio => W-form; corners N(Z1..Z4)) | **holds** (already in the repository: G1_FULL_SYSTEM "A primitive square", Lean) |
| 1b | Fermat closure (review_closure's corrected (3')) | **fails as a release claim (FATAL 1)**: the implication is correct, but (3') in its four-form version is false if Schinzel's Hypothesis H holds (M4-H, given its unreviewed inputs), and the five-form version is expected false (M4-H^5 outline; its small-prime step reproduced here in five-form coordinates) |
| 2 | Proposition L, gcd form, criterion; laws A, B on 202,861 fibres r <= 1000 | **holds** (0 violations on 257,944 random p-adic points of every prime type; own five-form descent on 30 fibres 300 <= r <= 1000 gives the two degenerate tuples) |
| 3a | Corner law: one-condition form; Lemma L1 | **holds** (45,736 signed configurations; 3,811 exact L1 cases); the two-ratio equivalence is Lean (cite) |
| 3b | W_k equivalence, no degenerate points, Lemma P, 62,513-fibre census | **holds with gaps** (60/60 fibres of W_5233, W_1513 reproduced by an independent descent with the same killing primes; local images exact against a sampler 112/112); local-solubility scope and the prime 17 need one sentence each (SHOULD 5, 6) |
| 4a | Theorem 1(d) (and 1(d)^k): no exceptions, n = core(kappa m), Najman torsion | **holds** (proof re-read; torsion over Q(i) for 27 N; 6,030 point counts incl. even classes; Lemma 3 on 32,335 tau, Lemma 3^k on 139,128 pairs) |
| 4b | Theorem T, Corollary F | **hold as stated, but are not new and are weaker than the repository's tier-C route (MUST 2)**; Corollary F's census reproduced exactly for r <= 60 (78 = 78); its rank-0 inputs rest on PARI's Cassels-Tate step on 22 of 50 sampled fibres (MUST 3); a sign glitch in Theorem T's statement (SHOULD 7) |
| 4c | Theorem E1234 | **holds with gaps** (Jacobian identification: 2,737 own point counts; the rest not re-derived) |
| 4d | push2_aprime Theorems 1, 2; descent lemma; (D1), (D2) | **holds** (proofs read line by line; Theorem 1 is Theorem 1(d) at d = 1); Theorem 2 probably also needs only one twist (X8's R3 argument), not checked |
| 5a | J refuted (tau = 10+7i, sigma = 468+379i) | **holds** (all 30 Legendre symbols +1, every prime certified; second example 23/23); wording (SHOULD 8) |
| 5b | Level-2 descent on V_T unobstructed; Cassels-Tate route dead | **hold as negative results within their stated scope** (not re-computed); M4-H now explains law A's non-uniformity (SHOULD 10) |

## Findings (numbered; severity FATAL / MUST / SHOULD; replacement text quoted)

**FATAL 1 (claim 1b). The Fermat closure's hypothesis (3') is false if Schinzel's Hypothesis H holds (four forms: given M4-H's inputs; five forms: expected, M4-H^5 is an outline).** Mapping
(derived by hand, checked on degenerate tuples): at the ratio (m, n) = (s2, s1) with (u, v) = (t1 + t2, t1 - t2),
round 16's forms are gamma0 = i conj(Z3), gamma8 = conj(Z4), gammaL = -2i Z2, gammaU = 2i Z1,
gamma4 = -2 conj(tau^2) conj(Z5), so (d0, d8, dL, dU; d4) = (2 d3, d4, d2, d1; 2 d5). M4-H's witnesses (2,1,1,7; 2),
(2,1,14,2; 1) are (d1..d5) = (7,1,1,1,1), (2,14,1,1,2): law B holds, law A fails (d1 d2 = 7 against core|ab| = 7 f4 f5).
The family m + in = i((s+1) - is)^2 is tau = (s+1) + is. My own exact local images (five forms) put the witness in the
local image at every prime <= P on nine family-shaped fibres (P = 7, 13, 23), killed first by primes just above P (good or bad, see log):
Proposition N (a) reproduced in (3')'s coordinates. M4-H (P >= 67,583, eight values prime by H) leaves nothing to kill
it. With review_closure finding 1 (the points form is circular) the closure has no hypothesis that is non-circular and
believed true. Replacement for the closure paragraph (docs page / LEDGER / moon_tower verdict):

> **Fermat closure (remark, tier D; not a route).** If the corner law holds and (3') for every non-special tau every
> tuple of the fake 2-Selmer set of F_tau has d1 d2 = |s1^2 - s2^2| and d3 d4 = 1 modulo squares, then every 3x3 magic
> square of squares is degenerate (swap tau <-> sigma, then x^4 - y^4 = z^2). **(3') is false if Schinzel's Hypothesis H
> holds:** in its coordinates, (d0, d8, dL, dU; d4) = (2d3, d4, d2, d1; 2d5), the witnesses of round 16's M4-H
> (`moonshot_m4_m5_scouting/SCOUTING_M4.md` section 2) are (7,1,1,1,1) and (2,14,1,1,2), which keep law B and break law A
> on the fibres tau = (s+1) + is of M4-H's family (four forms: proved given H, Proposition N and LG-1, 4, 5, 6, none
> reviewed; five forms: M4-H^5, an outline). Stated for rational points instead of Selmer sets, (3') is equivalent to
> the conclusion (review_closure, finding 1). So laws A and B, if true, are not consequences of the first 2-descent on
> single fibres.

**MUST 2 (claim 4b). Theorem T and Corollary F are special cases of the repository's X8 step C (R3) and of the route
XF-8 + R3 + XF-1/XF-4, with a stronger hypothesis.** F_tau: y^2 = x(x - b^2)(x + a^2), a, b = s1 +- s2, is X8's
E(a, b) up to the twist by -1. R3 needs rank 0 of EITHER summand; the Galois relation it uses holds for W-points: the
image P' of a W-point on F^(g) has x(P') = -iRu, |u| = 1, R = ab, so x(conj P') = R^2/x(P'); for g = 1 the equations
R^2/x = x(P' + T), T in E[2], give only u = +-1 (degenerate sigma) or u = +-i (impossible). So one rank-0 twist
suffices for f = 1. For d != +-1 the equation has two extra roots on |x| = R, admissible only if 4d^2 b^2 - a^2(d^2-1)^2
(or the same with a, b swapped) is a rational square; X8's log line 02:56 asserts "either" for twists without this check.
Effect (`either_count.py`, own K_B, ellrank + elltors): of the 737 primitive fibres with r <= 60 Corollary F closes 78,
"either for d = 1, both for d != 1" closes 431. Replacement text:

> **Theorem T (surface W) is X8's step C read on the f-class.** F_tau is E(a, b) of `exceptional_rank/X8_REPORT.md` up
> to the twist by -1; for the class f = 1, X8's R3 (tier C/D) already excludes non-degenerate sigma when F_tau^(1) OR
> F_tau^(-1) has rank 0. Theorem T assumes both; what it adds is the reading of Z1 Z2 as a curve in the other variable,
> the Q(i)-torsion bookkeeping, and a complete argument for the twisted classes d != 1 under the both-twists hypothesis
> (X8's log line 02:56 asserts the either-twist form for d != 1 without solving the extra torsion equation). **Corollary F** is a weaker form of the tier-C route XF-8 + R3 + XF-1/XF-4: with
> "either twist" for f = 1 it would close 431 of the 737 fibres with r <= 60 instead of 78. Its census, 1,889 of 18,281
> fibres with r <= 300, counts fibres closed by the "both twists" criterion; it is not a property of W.

**MUST 3 (claim 4b). State what the rank-0 inputs of Corollary F rest on.** My full 2-descent (own code) agrees with
ellrank's 2 + s on 100/100 curves; but dim Sel_2 = 4 on about half of them, so ellrank's bound 0 comes from PARI's
Cassels-Tate pairing. Replacement for push3_cong's "Rank-0 claims not independently re-checked":

> Rank-0 inputs: PARI 2.17.4 `ellrank` upper bound 0, using PARI's Cassels-Tate pairing whenever dim Sel_2 = 4. On 50
> random closed fibres an independent full 2-descent, L(E,1) != 0 (conductor < 2e12) or a Q-isogenous curve with
> 2-Selmer bound 0 certifies both twists on 28; on 22 the input is PARI's pairing alone. On the 23 closed fibres with
> K_B != {1} every twist F^(+-d), d != 1, has dim Sel_2 >= 4, so those closures rest on the pairing (one, 15 + 2i, is
> also certified by L-values).

**MUST 4 (claim 3b; push4_twist verdict).** Do not present the twisted census as evidence for a uniform law, and qualify
the open statement: "Open: whether every fibre of every admissible W_k has empty fake Selmer set. The M4-H mechanism
(family-shaped tau congruent to a fibre whose partial Selmer set is non-empty, with prime values by Hypothesis H) is
expected to produce non-empty Selmer sets under H; not computed." Also replace "100%, versus 10.3% on W with rank
inputs" by "100% of the 62,513 fibres computed (on W no fibre can close by descent alone, because of the degenerate
points)": the 10.3% belongs to Corollary F's weaker criterion (MUST 2).

**SHOULD 5 (claim 3b).** "W_k is everywhere locally soluble" is proved (push_corner Finding 6, hand Weil step) for the
family p = 1 mod 8, (2/p)_4 = 1, (p/7) = (p/23) = (p/31) = (p/47) = 1 (3761, 5233, 12377, ...), checked for 2753 to
20,000, and not established for 1513. My check (`wk_local.py`, own code, explicit soluble fibre): W_k(Q_l) is
non-empty for k = 3761, 5233 at every prime l | k and every l <= 400 with l = +-1 mod 8, (k/l) = -1, and for
k = 1513, 2753, 3761, 5233 at every such l <= 10^4 (296, 310, 306, 306 primes; all other l by Lemma P). Beyond 10^4 the Weil bound for a
genus-49 fibre with good reduction should finish it (not written out). Replace "W_k is everywhere locally soluble" by
"W_k is locally soluble at every place for the k of push_corner's family; for k = 1513 and 2753 at 2, infinity and every
prime <= 10^4 (rev010_B, explicit fibres), beyond that by the Weil bound (sketch)".

**SHOULD 6 (claim 3b; coordinator item c).** Add after the admissible set: "At 17 there is no condition on k: Lean's
mod-17 clause applies only when 17 does not divide m^2 + n^2, and 17-adic squares with a non-residue corner class have
17^2 | m^2 + n^2 (push_corner). For (k/17) = -1 (e.g. k = 5233) every point of W_k has 17 | m^2 + n^2."

**SHOULD 7 (claim 4b).** Theorem T's statement says "(for g != 1) both have torsion of order 4"; for g = -1 (the same
class over Q(i)) it would exclude the degenerate tau. Write "g > 0 squarefree, g != 1" (the proof's step (4) already
says g != +-1).

**SHOULD 8 (claim 5a).** Release wording: "Conjecture J (the joint bad-prime test, without the law at 5 and without
good primes, excludes pairs with g, g' both non-trivial) is false: (10+7i, 468+379i) passes all 30 symbols. The pair is
not a near-solution: the law at 5 and good primes kill it." (push2_joint says this; keep it in the release text.)

**SHOULD 9 (claim 4a).** Citations: arXiv 1005.0558 is Najman, "Torsion of elliptic curves over quadratic cyclotomic
fields" (the Q-coefficient list X8 quotes); 1005.0560 is "Complete classification of torsion ..."; push3_cong pairs
1005.0560 with Math. J. Okayama Univ. 53 (2011); check which one is the journal paper. Lemma 2's proof is self-contained.

**SHOULD 10 (claims 2, 5b).** push_lawAB's "Not uniform" and push2_ctp's "dead route" should cite M4-H: if Hypothesis H
holds, law A fails on the fake Selmer set of infinitely many fibres, so no local or first-descent argument can prove it.

**SHOULD 11.** Label collisions (Theorem T, R3, Lemma P, Theorem 1) as in PLAN.md overlap (vi): suffix "(surface W)".

## Proposed tiers and LEDGER rows (format `| Claim | Tier | Where | What has to be trusted | Review |`)

| Claim | Tier | Where | What has to be trusted | Review |
|---|---|---|---|---|
| W-form of a magic square of squares from the corner law at one edge ratio (special case of "A primitive square", Lean `IsMSS.primitive_factorization`, `two_mul_norms_isSquare`) | D | S/ (cite G1_FULL_SYSTEM.md) | identities, checked symbolically and on random edge pairs | rev010_B: holds |
| Fermat closure: corner law + (3') => only degenerate squares; (3') false under Hypothesis H (M4-H) | D (remark) | S/ | Fermat x^4 - y^4 = z^2 (tier E); M4-H's inputs for the caveat | rev010_B: implication holds; hypothesis false under H |
| Proposition L (local laws for e = d1 d2, f = d3 d4 at bad primes; gcd form; F2 criterion) | D | S/lawAB | hand proof by an AI model; random p-adic checks | rev010_B: holds |
| Laws A, B forced on every F_tau, r <= 1000 (202,861 fibres; good primes <= 337) | D (computed) | S/lawAB | PARI factorisations, unreviewed code; 30-fibre resample with an independent descent | rev010_B: holds on the sample |
| Corner law = "(2e+z2+z8)(2e+z4+z6) is a square or twice a square" | D (phrasing; equivalence of the two ratios is tier A, Lean) | S/corner_law | one identity | rev010_B: holds |
| Lemma L1 (odd pattern at split p: corners are 2e^2 times squares) | D (the p = 5 mod 8 consequence is tier A, `IsMSS.edge_norm`) | S/corner_law | three-line proof | rev010_B: holds |
| Corner law <=> W_k(Q) empty for every admissible k > 1; W_k has no degenerate points; Lemma P | D | S/corner_law | norm injectivity on Q(i)*/(Q* Q(i)*^2); four squares in AP | rev010_B: holds |
| Fake 2-Selmer set empty on 62,513 fibres of W_k (k = 5233, 2753, 3761, 12377, 1513) | D (computed) | S/corner_law | reviewer's descent code (sel.py); resample of 60 fibres with an independent code | rev010_B: holds |
| Theorem 1(d) (and 1(d)^k): a W-point with e-class d makes core(d m) (core(d m k)) congruent, no exceptions | D (C after a person reads it; Najman's method) | S/congruent | Lemma 2 (self-contained), Lemma 3 (Fermat) | rev010_B: holds |
| Theorem T (surface W) = X8's R3 for the f-class, assuming both twists | D, as a special case | S/congruent (cite X8_REPORT R3) | Najman/Mazur torsion; PARI ranks | rev010_B: holds, not new |
| Corollary F: 1,889 of 18,281 fibres r <= 300 closed by the both-twists criterion | D (computed), labelled "weaker form of XF-8 + R3" | S/congruent | Proposition L; PARI ellrank incl. Cassels-Tate on ~half the curves | rev010_B: reproduced r <= 60 |
| Theorem E1234 | D | S/congruent | Jacobian identification (point counts), torsion hypothesis | rev010_B: holds with gaps |
| push2_aprime Theorems 1, 2, descent lemma, (D1)-(D2) | D | S/congruent | short proofs | rev010_B: holds (Theorem 2 not re-checked) |
| J is false: (10+7i, 468+379i) passes the joint bad-prime test | D (computed, primes certified) | S/ | 30 Legendre symbols | rev010_B: holds |
| Level-2 descent on V_T unobstructed for p = 3761, 5233, 12377, 27409 | D (negative result) | S/ | hand Weil step; explicit local points | not re-checked |
| Cassels-Tate on E12/E34 cannot prove laws A, B | D (negative result) | S/ | explicit points on the quotients | not re-checked; M4-H supersedes it for law A |

## Do NOT release
- The Fermat closure as a conditional theorem or as a "route" (FATAL 1); only the remark above.
- Theorem T and Corollary F as new results; "10.3%, flat in r" as a statement about W (MUST 2).
- Any reading of the twisted census as evidence for a uniform law, or "W_k is everywhere locally soluble" for k outside
  push_corner's family (MUST 4, SHOULD 5).


## Log (times UTC, 8 Dec 2026)
- 15:19 start. Read NOTE.md, NOTE2.md, review_closure.md, push_corner.md, push4_twist.md, push3_cong.md, the
  "Local lemmas" section of push_lawAB.md, push2_joint.md (steps 1-2, the counterexample, 03:25).
- 15:22 `j_check.py` (own code, PARI factorisation, every prime isprime-certified): J counterexample tau = 10+7i,
  sigma = 468+379i: G1 = 89, G2 = 17, g = 89, g' = 17, h = 191, h' = 463*929*16433 = 7068276991; the four memberships
  h in K_A(tau), g' in K_B(tau), g in K_B(sigma), h' in K_A(sigma) hold; **30 Legendre symbols, all +1** (7 + 6 + 9 + 8,
  the same primes as the report). Supports checked (89 | s1 s2(sigma), 17 | s1 s2(tau), both = 1 mod 8). The gcd form
  of the classes re-derived from the contents of Z1, Z2, Z3, Z4 (content(Z1 Z2) has odd core 89, content(Z3 Z4) 17).
  Second example 25+8i / 552+91i: 23 symbols, all +1. **J refutation holds** (as a statement about the bad-prime test).
- 15:26 `mydesc.py` (own fake-2-Selmer descent on a fibre of W_k, written from the definitions: split primes by
  components X + iota Y, inert primes by valuation, 2 by 2(w+X); discs refined until each class is constant;
  common-unit closure; candidates = squarefree divisors of 2 det_j). Controls: k = 1 fibres 2+i, 4+i, 13+10i and the
  twisted code path with pi = 3+4i (k = 25): Selmer set = exactly the two degenerate tuples (e.g. 2+i: (7,1,1,1,1) and
  (2,14,1,1,2)).
- 15:27 `run_twist.py` -> `twist_rerun.jsonl`: 30 random fibres of W_5233 (15 locally insoluble, 15 globally pruned
  in the authors' census; r up to 299) and 30 of W_1513 (r <= 60), primes < 200 plus bad primes <= 3000, no
  resultant primes: **60/60 empty Selmer sets; on the 30 locally insoluble ones the killing prime is the same as the
  authors' (17, 41 / 73, 79, 103, 151)**. No prime dropped.
- 15:28 `sample_local.py` (independent l-adic sampler, PARI sqrt, class of 2(w+X); samples near the roots of the
  split components): 8 globally pruned fibres x 14 primes: sampled class sets equal the computed local images in
  112/112 cases (0 missing, 0 extra). `plant.py`: points of 2-form subsystems, 668 checks, 0 missing (weak: mostly
  trivial points).
- 15:31 `thm1d_check.py`: (a) PARI `elltors` over Q(i) for E_N, 27 values of N (squarefree, squares 4, 9, 25, twice
  squares 2, 8, 18, 32, 50, 98, and 1513, 5233): [4,2] exactly when N is a square, else [2,2] -- Lemma 2 (Najman)
  as stated. (1+i)^4 = -4, so the class-2d curve y^2 = x^3 + (dm)^2 x is Q(i)-isomorphic to E_{2dm}: n = core(kappa m)
  for even kappa is right. (b) own point counts #D_kappa(F_p) = p+1-a_p(E_core(kappa m)) at split p, 12 classes
  (odd and even), random tau: 6,030 agree, 0 disagree; the wrong twist core(2 kappa m) separated in 168/168.
  (c) Lemma 3 on all 32,335 primitive tau with r < 400 and Lemma 3^k on 139,128 (pi, tau) pairs for 8 values of k:
  |m| (|mk|) never a square or twice a square.
- 15:32 `corF_check.py` (own K_B from the criterion; own full 2-descent of F^(+-d) with exact local Kummer images;
  L(E,1) via PARI lfun when N < 2e12; torsion bounds by gcd of #E(F_p), #E(F_p^2)) on 50 random closed fibres of
  Corollary F (all had K_B = {1}): my dim Sel_2 = 2 + s(ellrank) on 100/100 curves; |F^(1)(Q(i))_tors| <= 8 (hence = 8)
  on 50/50; rank 0 of BOTH F^(1), F^(-1) certified without PARI's Cassels-Tate step on 28/50 fibres (20 by my plain
  2-descent alone, 3 with L(E,1) != 0, 6 curves via a Q-isogenous curve with ellrank s = 0, `corF_isog.py`).
  **On 22/50 fibres the rank-0 input rests only on ellrank's Cassels-Tate pairing (Sel_2 has dimension 4).**
- 15:34 `corF_kb.py`: the 23 closed fibres with K_B != {1}: my K_B agrees in dimension (23/23); torsion hypotheses hold
  (elltors 4 for d != 1, 8 over Q(i) for d = 1); **every one of the 46 curves F^(+-d), d != 1, has dim Sel_2 >= 4**
  (ellrank s = 2 or 4), so these closures rest entirely on PARI's Cassels-Tate step, except tau = 15+2i (L(E,1) != 0).
  This is structural: d in K_B means the class d passed all local tests, i.e. the 2-covering attached to d is
  everywhere locally soluble, so it is a non-trivial element of Sel_2(F^(d)) or Sel_2(F^(-d)); rank 0 can only come
  from Sha[2] (pairing / 4-descent / L-value). Not an error; must be stated.
- 15:36 `propL_check.py`: Proposition L (L1, L2, the two support statements, "v_p(f) odd => p = +-1 mod 8") on
  257,944 random p-adic points (own sampler: PARI sqrt, class of 2(w+X); near-root sampling) of F_tau for 40 random
  tau (r <= 400), every bad-prime type (2; p | s1, s2 in each class mod 8; p | N, W, a, b; good primes as control):
  **0 violations**. `lawAB_fibres.py`: own full five-form descent on 30 random W-fibres with 300 <= r <= 1000
  (primes < 340 and bad primes <= 3000): Selmer set = the two degenerate tuples on 30/30, laws A and B hold.
- 15:38 `twist_identity.py`: push4_twist Finding 1 on 3,000 random edge pairs (all units, 20 values of k): T = gcd,
  S = alpha'/T, beta' = u T conj(S), odd core N(T) = odd core N(S), corners = {N(Z_j(T,S))}: 0 failures.
  `e1234_ap.py`: push3_qiq's Jac D = G^(2c): 2,737 own point counts agree, 0 disagree; wrong twist separated 54/54.
  `corner_check.py`: push_corner Finding 1 (corner law <=> (2e+z2+z8)(2e+z4+z6) in {1,2}Q*^2) on 45,736 signed edge
  configurations: 0 mismatches, class independent of the signs of the four roots; Lemma L1 on 3,811 exact
  Gaussian cases (1,476 at p = 1 mod 8, 2,335 at p = 5 mod 8): 0 failures.
- 15:40 coordinator additions (a)-(d) received; working on them now.

## Coordinator items (a)-(d) (15:40-15:46)

### (a) M4-H against (3'): CONFIRMED (conditionally on Hypothesis H and M4-H's unreviewed inputs)
- Mapping, derived by hand and checked on the degenerate tuples: at the ratio (m, n) = (s2, s1) with
  (u, v) = (t1 + t2, t1 - t2), M4's forms are gamma0 = i conj(Z3), gamma8 = conj(Z4), gammaL = -2i Z2, gammaU = 2i Z1,
  gamma4 = -2 conj(tau^2) conj(Z5). Hence **(d0, d8, dL, dU; d4) = (2 d3, d4, d2, d1; 2 d5)** modulo squares. So
  d0 d8 = 2 <=> d3 d4 = 1 (law B = M4-W), and dL dU = d1 d2 = e (law A's class). Check: at tau = 2 + i (ratio 4:3)
  my own descent gives exactly (7,1,1,1,1) and (2,14,1,1,2), which map to M4's (2,1,1,7; 2) and (2,1,14,2; 1).
- M4-H's family m + in = i((s+1) - is)^2 is tau = (s+1) + is (s1 = 2s+1 = n, s2 = 2s(s+1) = m). Its witnesses are my
  tuples (7,1,1,1,1) and (2,14,1,1,2): d3 d4 = 1 (law B holds) but d1 d2 = 7 or 28, while |ab| = 7 f4 f5 with f4 > 1:
  **law A fails at the witness tuple**, in the five-form descent (d5 included) as well as the four-form one.
- `m4_witness.py` (own exact local images, five forms): family-shaped tau with s = 1 + N k, N = 2 M_P, P = 7, 13, 23,
  k = 1, 2, 3 (nine fibres, r up to 9.4e11): the witness tuples lie in the local image at EVERY prime <= P, and the
  first killing primes are just above P (13 for P = 7, 37 for P = 13, both bad primes of that tau; 29, a good prime, for P = 23). This is Proposition
  N (a) of GOOD_PRIME.md seen independently in (3')'s coordinates. M4-H takes P >= 67,583 (beyond the four-form
  Hasse-Weil window) and the eight f_j prime (Hypothesis H), and then nothing kills the witness.
- **Consequence: hypothesis (3') of the Fermat closure is false if Schinzel's Hypothesis H holds** (four-form version:
  M4-H, "proved given H, Prop. N (a), (c), LG-1, 4, 5, 6", none re-derived here or by M4; five-form version: M4-H^5, an
  outline whose small-prime step my computation confirms). With review_closure finding 1 (the points form of (3) is
  circular) this leaves the closure with no hypothesis that is both non-circular and believed true. See FATAL 1.
- The same mechanism probably applies to push4_twist's open "twisted analogue of (3')" (most W_k fibres have a non-empty
  partial Selmer set with the primes < 30, push4_twist log 14:46, so family-shaped tau would carry a tuple through every
  prime <= P). Not computed; say "open, expected to fail under H by the M4-H mechanism".

### (b) Theorem T / Corollary F vs X8 step C (R3) and XF-8: NOT NEW, and WEAKER than the repository's route
- F_tau: y^2 = x(x - b^2)(x + a^2) with a = s1 + s2, b = s1 - s2 is X8's E(a, b) up to the twist by -1 (X8: a = m + n,
  b = |m - n|, E: y^2 = x(x + a^2)(x - b^2), E^(-1) = E(b, a)); the pair {F^(1), F^(-1)} is {E, E^(-1)}.
- X8's R3 (tier C/D, review z45 "holds") uses the Galois relation of a point with rational parameter and needs rank 0
  of EITHER summand. The relation holds here: the image P' of a W-point on F^(g) has x(P') = -iR u, u = (sigma/conj
  sigma)^2, |u| = 1, so x(conj P') = R^2/x(P') (R = ab), X8's g(x) = a^2 b^2/x. Solving R^2/x = x(P' + T) by hand for
  g = 1: T = O gives u = +-i (impossible in Q(i)), T = (0,0) no solution, T = (b^2, 0) or (-a^2, 0) give x = +-iab,
  u = +-1, i.e. sigma degenerate. **So for the class f = 1 one rank-0 twist suffices; Corollary F's "both" is
  unnecessary.** For d != +-1 the same equation has the extra roots of g x^2 + a^2(g^2 - 1)x + g a^2 b^2 = 0, which lie
  on |x| = R; they give a sigma in Q(i) only if 4g^2 b^2 - a^2(g^2 - 1)^2 is a rational square (and the analogue with
  a, b swapped), so "either" needs that extra per-class check (X8's 02:56 log line asserts it without the check).
- `either_count.py` (own K_B; ellrank + elltors): primitive tau with r <= 60: **Corollary F closes 78 of 737 fibres; the
  R3 form ("either" for d = 1, "both" for d != 1) closes 431 of 737.** So Corollary F's census (1,889 of 18,281) is a
  weak lower bound for the existing XF-8 + R3 route; the "10.3%, flat in r" statistic describes the weaker criterion.
- Law B / K_B(tau) of Proposition L is XF-8's local laws at d0 d8 in other coordinates (PLAN overlap ii; not re-derived
  here). New in T/F relative to the repository: the reading of Z1 Z2 as a curve in the other variable, the Q(i)-torsion
  bookkeeping, and the statement for all tau in Q(i)* (not needed for W-points). See MUST 3.
- `either_test.py`: a direct search (|p|, |q| <= 60, r <= 16, 55 fibres) found no non-degenerate sigma with
  Z3 Z4(tau, sigma) a square on any fibre (both, one or no rank-0 twist): not discriminating, recorded only.

### (c) W_k admissibility at 17: RECONCILED, push4_twist is right, one sentence to add
G1_FULL_SYSTEM.md: "c a square modulo 7, 31, 47, and modulo 17 unless 17 divides m^2 + n^2". At 7, 31, 47 (= 3 mod 4)
a reduced ratio never has p | m^2 + n^2, so these are conditions on k. At 17 the exception is real: push_corner
(01:20) found 17-adic magic squares of squares whose corner class is a non-residue, with 17^2 | m^2 + n^2. So 17 gives
no condition on k alone; e.g. (5233/17) = (14/17) = -1, and 89% of W_5233's fibres die at 17, but W_5233 is locally
soluble at 17. Add: "for (k/17) = -1, every point of W_k has 17 | m^2 + n^2 (Lean `IsMSS.edge_norm`, mod-17 clause)".
The displayed admissible set is stated as a superset ("contained in"), so it is correct as written.

### (d) Independence of the twist rerun
My rerun (`mydesc.py`) imports nothing from the authors or the reviewer: own disc refinement, own class functions
(components at split primes, valuations at inert primes, 2(w+X) at 2), own candidate groups and enumeration. Its local
images agree exactly with an independent PARI sampler (112/112). So the 60/60 agreement on W_5233 and W_1513 is a
second implementation; push4_twist's own census (via sel_review.py) is not independent of review_closure's code.
- 15:50 Corollary F census cross-check: my own K_B + ellrank + elltors (both twists, torsion 4 / 8 over Q(i)) on all
  737 primitive fibres r <= 60 gives exactly the authors' closed set (78 = 78, same fibres).
- 15:51 Citations (arXiv abstract pages): 1005.0558 = Najman, "Torsion of elliptic curves over quadratic cyclotomic
  fields" (the Q-coefficient list used by X8's R3); 1005.0560 = Najman, "Complete classification of torsion of
  elliptic curves over quadratic cyclotomic fields"; 1005.1528 = Najman, "The Diophantine equation x^4 +- y^4 = iz^2 in
  Gaussian integers". push3_cong pairs 1005.0560 with "Math. J. Okayama Univ. 53 (2011) 75-82"; check which arXiv
  number that journal paper is before release (Lemma 2's proof is self-contained, so nothing depends on it).
- 15:58 `either_points.py`: on 43 fibres r <= 25 with exactly one positive-rank twist, enumerating n P + T in
  F^(1)(Q(i)) (|n| <= 12, all 8 torsion points) finds no non-degenerate point with |x| = R; but the control (20 fibres
  with both ranks positive, n1 P1 + n2 psi(P2) + T, |n_i| <= 5) finds none either, so the test does not discriminate.
  The "either" statement rests on the hand argument in (b) (X8's R3 transferred), not on this test.
- 15:54 `wk_local.py` 10^4 also for k = 5233 (306 open primes) and 3761 (306): all soluble, explicit fibres; this
  confirms push_corner's local solubility of the 5233/3761 twists to 10^4 in a second model (W_k fibres instead of the
  four-circle descent on V).
- 15:53 `wk_local.py` (own local images; a soluble fibre over a small tau is an explicit witness): W_k(Q_l) non-empty
  at every prime l | k and every l = +-1 mod 8 with (k/l) = -1, l <= 400, for k = 5233, 2753, 1513, 3761 (19-21 primes
  each), and l <= 10^4 for k = 1513 (296 primes) and 2753 (310 primes). Lemma P covers every other l. So the twisted
  surfaces of the census are locally soluble at every prime checked, including 1513 and 2753, which push_corner's
  family does not cover.

## Scripts (all in `<workspace>/next/r010/revB/`, written by the reviewer, labelled, run with `python3 -I`)
- `j_check.py` (J counterexample: gcd form, K_A/K_B memberships, all symbols; usage `j_check.py r s p q`).
- `mydesc.py` (independent fake-2-Selmer descent on fibres of W_k, k = 1 gives W); `run_twist.py` -> `twist_rerun.jsonl`
  (60 fibres of W_5233, W_1513 against the authors' census); `sample_local.py` -> `sample_local_out.txt` (independent
  l-adic sampler); `plant.py` (subsystem points).
- `thm1d_check.py` (Lemma 2 torsion over Q(i), even-class bookkeeping by point counts, Lemma 3, Lemma 3^k).
- `corF_check.py` -> `corF_check_out.jsonl` (own K_B, own full 2-descent with exact local Kummer images, L-values,
  torsion bounds; 50 closed fibres); `corF_isog.py` (isogenous curves); `corF_kb.py` -> `corF_kb_out.jsonl` (23 fibres
  with K_B != {1}); `either_count.py` (Corollary F vs the R3 "either" form, r <= 60); `either_test.py`,
  `either_points.py` (non-discriminating searches, recorded).
- `propL_check.py` (Proposition L on random p-adic points); `lawAB_fibres.py` -> `lawAB_fibres_out.jsonl` (laws A, B on
  30 fibres 300 <= r <= 1000).
- `twist_identity.py` (push4_twist Finding 1), `corner_check.py` (one-condition form, Lemma L1), `e1234_ap.py`
  (Jac D = G^(2c)), `m4_witness.py` -> `m4_witness.log` (M4-H witnesses in (3')'s coordinates),
  `wk_local.py` -> `wk_local_10000.log` (local solubility of W_k at the open primes).
- 15:56 `thm1dk_check.py`: Theorem 1(d)^k bookkeeping (Jacobian of d y^2 = s1^2 pi^2 U^4 - s2^2 conj(pi)^2 V^4 is
  E_core(d m k)) for k = 5233, 1513, 2753, 65, 17, six classes d (odd and even): 1,506 own point counts at degree-1
  primes agree, 0 disagree; the wrong twist core(2 d m k) separated 60/60.
- 15:57 Status: all items of the brief and coordinator items (a)-(d) addressed; verdict and findings at the top are
  final unless a later entry below says otherwise.
