> Integrator's note (INT094, 23 December 2026 (UTC); written with Claude, an AI model): **not reviewed.** The report `wildA.md` of the research of 22–23 December 2026 (structural ideas (22 ideas, 19 killed); the closed forms of M4a and M6 (used by `surface_w/parity/inputs/`, re-derived by rev_parity)), copied from the research reports folder (sha256 79bca4a2b41a4f32…) with only the machine paths of the workspace written `<workspace>/`; its programs are not in the repository. No separate review has read it, so no row of `LEDGER.md` rests on it, except where a row names it as an input, and it is not evidence for any tier. Tier D at most; not read by a person.

# wildA: wild structural ideas toward "no 3x3 magic square of nine distinct squares"

Written with Claude (an AI model). Research agent WILDA, 23 December 2026 (UTC). **Tier D throughout**: AI-written
arguments and PARI/sympy/numpy computations; nothing here has been read by a person or reviewed. Work folder
`<workspace>/next/wildA/`; everything else only read; nothing sent or pushed.

## SUMMARY (final, 05:50 UTC)
1. **22 ideas, each with a kill test** (tables below): 19 killed, 2 survived (13 and 22), 1 untested (16, low payoff).
   Ideas 17-22 came out of the work itself; 17-21 were killed and 22 survived.
2. **Survivor 13, the parity law (R6): `w(M4a^ab) w(M4a^-ab) w(M6^2ab) w(M6^-2ab) = -1` for every tau tested.**
   WILDB found the same law independently from BACKWARDS' root-number file (wildB.md, 05:04), and RANKSTONES now
   reports a written proof (rankstones.md, S1) that uses the closed forms derived here. What this report adds:
   - the closed-form Q-models: `M4a^{+-} = (y^2 = x^3 - 27 I4 x - 27 J4)^{(+-ab)}` and
     `M6^{+-} = (y^2 = x^3 + 27 I6 x + 27 J6')^{(+-2ab)}`, with their discriminants;
   - the local split: the odd part is +1 by resultants, and the 2-adic part reduces to the M4a pair, because
     M6^(2ab) is always split multiplicative at 2;
   - verification on 6,082 fibres (all 4,582 with r <= 150, plus 1,500 random ones with r <= 3000), and 2-adic checks
     on 238,861 samples (every class mod 2^9 with r - s odd, and v2(rs) up to 80).

   Consequence: no fibre is ever parity-blocked on the degenerate class cover. What remains is a rank question:
   rank jumps, not parity, stop the route.
3. **Deep experiment 2 (ideas 17, 18 and 22) on the quadruple M4a(+-ab), M6(+-2ab)** (447 fibres: all 331 with
   r <= 40, plus 116 random ones with r in [107, 1192]):
   - **Descent certification.** A Demjanenko-Manin route is certified by PARI `ellrank` on 229/331 fibres (69%) and
     87/116 (75%). By pure 2-Selmer it is certified on only 16% and 11%: Sha[2] of dimension 2-8 is common. Raising
     the search effort to 4 certifies 0 of 25 failures. **Idea 17 (uniform descent) is killed.**
   - **Rank blocking.** 13+12i and 28+11i are rank-blocked for the quadruple: the only odd twist, M6^(2ab)
     (multiplicity 4), has proved rank 5. **Idea 18 (minimalism for the quadruple alone) is killed.**
   - **Rank jumps.** Jumps of distinct factors look independent (62 co-jumps observed vs 59 expected). Each fibre
     has 9-35 routes that parity allows (233 fibres).
   - **Survivor 22 (a non-CM Theorem 108 for the quadruple).** On fibres where a twist has rank exactly mu - 1:
     - the saturated Mordell-Weil lattices are strikingly regular: `h^(G)/log N(tau)` lies in [3.000, 3.140] for M4a
       (159 cases) and in [3.80, 4.00] for M6- (68 cases); `Reg^(1/3)/log N` lies in [1.32, 1.464] for M6+ (rank 3,
       109 cases). No index jump was seen.
     - The forced point itself (the image of the degenerate point, constructed exactly on the piece y^2 = L1L2L3L4
       over Q(i)) has trace exactly 2 x generator: height ratio 4.000 on 57/57 rank-1 eigenspaces. So the forced
       lattice is saturated: the analogue of Theorem 108-sym's hypothesis `E(Q(i)) = Z[i]G + E[2]` held on every
       fibre where M4a had rank 1.
4. **Ranked recommendation (at most two directions for a focused agent).**
   - **(1) "Theorem 108 for the quadruple" (bridge B3, made concrete).** Goal: a uniform Demjanenko-Manin box for
     M4a^(+-ab) and M6^(+-2ab), using the closed forms, the saturation just observed, h^(G) ~ 3 log N, and the
     explicit bounds of Checcoli-Veneziano-Viada for curves in E^2 with E non-CM (arXiv:1602.04097). Together with
     R6, this would close the degenerate class on every fibre where the odd twist of the quadruple has its parity
     minimum. **Fastest falsifier:**
     - (i) a rank-1 M4a fibre whose forced-point trace ratio is not 4 (i.e. not saturated); none in 57;
     - (ii) then the small exact box: a non-degenerate real point of the degenerate class among `R = a G+ + b G-`,
       |a|, |b| <= 6, on rank-1 M4a fibres. Run (ii) before any archimedean work.
   - **(2) A bad-fibre hunt for B2 on the whole class cover** (cheap insurance). Rank fibres by how few routes parity
     allows (root numbers are cheap; closed forms now exist for M4a and M6), then run `ellrank` only on those routes.
     One fibre on which every route of the cover is rank-jumped would show that B2 must move to the next cover.
     Independence predicts such fibres are astronomically rare. **Fastest falsifier of the programme:** that fibre.
5. **What this does not change.** No census count, tier or Lean. Every fibre here has r <= 3000, far inside the
   searched region; none of it excludes a square. Non-existence still needs a uniform rank statement (B2/B4), which
   no method gives.

**Memory note for the main session:** nothing about the user was learned. The project facts used (notation, the
census and searched regions) came from the repository files, not from memory.

## Log
- 04:45 start; hard stop 09:00.
- 04:50-05:05 reading; idea table; kill tests 1, 4, 10, 12, F2 relations (R6 found in BACKWARDS' 737-fibre file).
- 05:05-05:25 closed forms; local split; resultants; 2-adic sampling; 6,082-fibre check; M6 split at 2.
- 05:11-05:40 Selmer/rank batches (447 fibres); escalation; co-jump correlation; lattice regularity.
- 05:42-05:48 exact forced point: trace = 2 x generator on 57/57. Learned of WILDB's independent R6 and RANKSTONES'
  written proof (both read-only). Report finalised 05:50; nothing left running.

## Idea table (kill tests; each <= 10 min)
| # | Idea | What it would prove | Kill test | Result |
|---|---|---|---|---|
| 1 | Genus-1 fibration with MW rank 0 on a K3 quotient (Shioda-Tate confinement) | V(Q) in finitely many fibres | W has four K3 quotients `y^2 = N(Zj)` (double covers of P1xP1 branched on (4,4)); on `W_1` the tau-fibre `y^2 = N(Z1)(p,q)` has rank >= 1 on 47/47 fibres r <= 15 (rank 1 iff w = -1, rank 2 iff w = +1; the degenerate points are torsion of order 4 there) | KILLED: `W_1(Q)` Zariski-dense, so no genus-1 fibration of it confines points; generic rank 0 over Q(t) never confines anyway (`k3dense.py`) |
| 2 | Etale descent through all of pi_1 at once (Chevalley-Weil + Faltings) | finitely many twists, each finite | The abelian etale covers of W over Q(i) given by adjoining each sqrt(Zj) separately ARE the class decomposition (the class cover is a fibre); Pardini: every L_chi = O(k,k), k >= 1, so q = 0 for that cover; pi_1(V_smooth) finite => every finite etale cover of V has q = 0 | KILLED: no irrational pencil on any etale cover (Castelnuovo-de Franchis needs q >= 2); abelian 2-covers restrict to fibre 2-coverings, non-empty fake Selmer under H (M4-H) |
| 3 | Height-decreasing correspondence on the surface (Fermat descent on V, not on fibres) | infinite descent => only small points | Kobayashi-Ochiai: dominant self-maps of general-type surfaces are finite-order birational; for an etale cover T -> V and a second finite map p2: T -> V, K_T = p1*K_V = p2*K_V + R gives only h(p2) <= h(p1) + O(1), and no second map is known (Aut is the deck group x arrangement symmetries) | KILLED (argument, not computed) |
| 4 | Constant-root-number factor family (uniform Heegner/Gross-Zagier, bridge B2) | rank exactly mu-1 forced | 48 factor-twists x 233 fibres: no column constant (odd fractions 0.46-0.59) | KILLED as stated; but a PRODUCT of four columns is constant -> survivor 13 |
| 5 | Uniform minimal 2-Selmer (Monsky matrices in tau) for the CM curve E_n | rank E_n = 1 whenever w = -1 | backwards' batch r <= 26: 67 CM factor-twist instances with PROVED rank 3 (e.g. 4+3i, n = 22134) | KILLED for any single family |
| 6 | Uniform Chabauty (Katz-Rabinoff-Zureick-Brown) / uniform Mordell-Lang (Dimitrov-Gao-Habegger, Kuhne) on the genus-769 class cover | #F~(Q) <= bound < orbit of a non-degenerate point + 8 | KRZB bound 84g^2-98g+28 = 4.96e7 at g = 769 (needs rank <= g-3, itself uniform); orbit of a non-degenerate point under sign changes alone >= 2^9 = 512 | KILLED (bound 5 orders too big; DGH/Kuhne constants far larger) |
| 7 | Hilbert irreducibility in reverse (tau-image of non-degenerate points thin) | thinness | thin is not empty; the bad set is cut out by congruence/root-number conditions, not thin | KILLED (logic) |
| 8 | Chabauty-Kim on V or on the etale covers of W | p-adic finiteness | q(V) = 0, pi_1 finite => unipotent pi_1 trivial, Selmer varieties are points | KILLED (logic) |
| 9 | Integral points (Corvaja-Zannier / subspace theorem) on V minus the degenerate divisor | non-density of integral points | a primitive square is not integral w.r.t. the degenerate divisor (z_i^2 - z_j^2 has arbitrary primes); integral BM with ramified classes defeated by Harari's formal lemma (repository's A2c) | KILLED |
| 10 | Odd congruences between factor families (Mazur-Rubin parity transfer) | link Selmer ranks across factors | a_p mod 3, 4, 5 of all 16 Q-models on 2+i, 3+2i, 5+2i (`cmp46.py`) | KILLED: only the trivial mod-4 congruences (full rational 2-torsion); no mod-3/5 congruence |
| 11 | Multi-Frey / modularity (Frey-Hellegouarch on a ternary equation) | non-existence by level lowering | all relations are signature (2,2,2) or (2,2,4), e.g. a^2 + (z1 z9)^2 = z5^4, solvable over Z[i]; x^4 - y^4 = z^2 only under the (false under H) Fermat closure | KILLED (logic) |
| 12 | V is a Shimura surface (ball or H x H quotient: Hecke correspondences for descent) | moduli interpretation | smooth model: 8 triple + 12 double points; c1^2 = 576, c2 = 768, chi(O) = 112, c1^2/c2 = 0.75 (`chern.py`) | KILLED (neither 3 nor 2; n = 2 Kummer covers give no ball quotients) |
| 13 | **Root-number rigidity: F2 identities forbid parity blocking** | every fibre has an odd-parity DM route | F2 affine relations among 48 factor-twist signs | **SURVIVED**: 20 relations; one with constant -1: `w(M4a+)w(M4a-)w(M6+)w(M6-) = -1` |
| 14 | Transcendental Brauer-Manin on W against non-degenerate points | obstruction | local constancy + degenerate rational points => non-degenerate adelic points satisfying BM | KILLED (logic) |
| 15 | Swap class transfer (a point of the degenerate class of F_tau is non-degenerate on F_sigma) | removes the zero-slack crux | in the repository already (search/joint: e_tau = f_sigma; (H1)/(H2) reduction) | KILLED as new (prior work) |
| 16 | Tian-Yuan-Zhang-type unconditional rank-1 families of E_n (infinitely many fibres closed by Theorem 108-sym) | infinitely many fibres closed outright | not run: n(tau) = core(s1 s2 (s1^2-s2^2)) has >= 6 polynomial factors; payoff toward non-existence low | UNTESTED (low payoff) |

## Deep experiment 1 (survivor 13): the root-number identity on the degenerate class cover
**Closed forms (derived here, sympy; checked against the trace-matched Q-models of agent BACKWARDS: root numbers agree
on 80/80 twist pairs, r <= 14).** With `a = r^2+2rs-s^2`, `b = r^2-2rs-s^2`, the pieces `y^2 = L1L2L3L4` (M4a) and
`y^2 = L1L2L3L3b` (M6) of the degenerate class cover have quartic invariants (I4, J4) in Q[r,s] and (I6, i*J6') with
I6, J6' in Q[r,s] (`sym46.py`). Q-models:
- `M4a(+-) = (y^2 = x^3 - 27 I4 x - 27 J4)` twisted by `+-ab` (the normalisation prod L_k(1) = i*2ab(a-ib)^2 = ab mod squares);
- `M6(+-) = (y^2 = x^3 + 27 I6 x + 27 J6')` twisted by `+-2ab` (descent from Q(i) is a twist by i = 2 mod squares).
- Discriminants (`sym46b.py`): `Delta(M4a) = -2^16 3^12 r^2 s^2 (r-s)^2 (r+s)^2 (r^2+s^2)^4 P8-^2 P8+^2`,
  `Delta(M6) = -2^20 3^12 r^4 s^4 (r-s)^4 (r+s)^4 P8-^2 P8+^2`, `P8-(r,s) = r^8-4r^7s+4r^6s^2+28r^5s^3+6r^4s^4-28r^3s^5+4r^2s^6+4rs^7+s^8`, `P8+(r,s) = P8-(r,-s)`.
- The dominant (Q-multiplicity 4) twist of M6 is the one with multiplicative reduction at 2 (143/143 fibres r <= 26
  against BACKWARDS' `splits_r26.jsonl`).

**Identity (computed).** `w(M4a+) w(M4a-) w(M6+) w(M6-) = -1`, i.e. `w(M4a/Q(i)) w(M6/Q(i)) = -1`:
- all 4,582 primitive tau with r <= 150 (closed forms, full `ellrootno`; `glob46.py`): 4,582/4,582; the number of odd
  twists among the four is 1 (2,307 fibres) or 3 (2,275); also 294 fibres r <= 38 with the trace-matched models.
- Equivalent statement: `M4a x M6` is (over Q(i)) the Jacobian of the genus-2 curve `D: y1^2 = L1L2L3L4, y2^2 = L1L2L3L3b`
  ((Z/2)^2 cover of P^1 branched at 5 points; third quotient `y^2 = L4L3b` of genus 0), and `w(Jac D / Q(i)) = -1`
  for every tau (computed, not proved).

**Local split, with what is proved (tier D, AI-written argument).**
- Archimedean: four factors -1, product +1.
- Odd p: for chi = chi_{-4} unramified at p, `w_p(E) w_p(E^chi) = chi(p)^{a_p(E)}`. Resultants (`odd46.py`) of c4/5184
  with r-s, r+s, N = r^2+s^2, P8+-, a, b are powers of 2 (times 3^2 for a, b and for N in M6), and c4/5184 = s^16 at
  r = 0, r^16 at s = 0; the factors r, s, r+-s, N, P8+-, a, b are pairwise coprime away from 2. Hence at odd p != 3:
  p | r s (r^2-s^2) P8-P8+ => both curves multiplicative (exponent 1 + 1); p | N => only M4a, multiplicative, and
  p = 1 (mod 4); p | ab => both additive, exponent 2 + 2 (the twist). So the odd part is
  `chi_{-4}(3)^{a_3(M4a)+a_3(M6)}`, and a_3 = 1 for both (3 always divides r s (r^2-s^2); c4/81 is a 3-unit; checked by
  `elllocalred` on 12,920 samples). **Odd part = +1: proved modulo the minimal-model step at 3.**
- 2-adic: `W2 = -1`, and more finely `w2(M4a+) w2(M4a-) = -1`, `w2(M6+) w2(M6-) = +1` (the multiplicative twist of M6
  is split at 2). Computed (`w2test.py`, `w2exh.py`): 12,920 random 2-adic samples with v2(rs) = 1..80 and all
  8,192 classes (r, s) mod 2^7 with r - s odd (26,359 lifts): no violation. **2-adic part: computed, not proved** (a
  proof is Tate's algorithm on the closed forms per residue class, plus the tail v2(rs) -> infinity).

**Consequences (given the identity).**
1. By Monsky's 2-parity theorem over Q, the four 2-Selmer ranks (mod torsion) have odd sum on every fibre,
   unconditionally once the identity is proved.
2. All four twists have even Q-multiplicity mu (2, 2, 4, 2) and forced rank >= mu - 1 (BACKWARDS' zero-slack law), so
   a twist with w = -1 has odd rank >= mu - 1 and is the Demjanenko-Manin candidate. **Every fibre has one; no fibre is
   ever parity-blocked on this cover.** BACKWARDS' heuristic of a tiny positive-density "wrong parity everywhere" set is
   wrong for this cover: the signs are not independent.
3. Under the minimalist hypothesis (rank = the least value allowed by parity and the forced points) for the odd
   twist(s) of this quadruple alone, every fibre's degenerate class closes by Demjanenko-Manin. B2 is still a rank
   statement for every tau; the identity removes its only parity obstruction, not the rank question.
4. Every fibre also has at least one even-w twist in the quadruple (1 or 3 odd ones), whose rank is >= mu: so
   rank_Q(i)(M4a) + rank_Q(i)(M6) >= 7 on every fibre (parity conjecture), one more than the forced 6.

Prior art (one web search, "magic square of squares elliptic curve root numbers parity Demjanenko-Manin genus 2 ...";
the general theory of root numbers in families, Helfgott, Desjardins, Love; Auel-Singer arXiv:2609.09351 on the
geometry of V): nothing on this identity found. No novelty claimed.
- **2-adic part, refined (computed, `m6tate.py`, 2,421 samples v2(rs) = 1..40):** the twist M6+ = M6^(2ab) is the one
  with multiplicative reduction at 2, always **split** (w2 = -1), with unit part of Delta/c4^3 = 3 (mod 4); M6- is its
  ramified chi_{-4}-twist, so w2(M6-) = chi_{-4,2}(-1) = -1 by the standard formula. Hence the M6 pair contributes
  +1 once "M6^(2ab) is split multiplicative at 2" is proved (one 2-adic congruence on the closed form), and
  **the identity is equivalent to `w2(M4a^(ab)) w2(M4a^(-ab)) = -1`** (two additive curves, conductor exponent 6 at 2),
  the one remaining unproved step. Also: 1,500 random fibres with r <= 3000 (closed forms, full root numbers): 1,500/1,500
  satisfy the identity (odd count 1: 793, 3: 707). Total: 6,082 fibres, no exception.

## Ideas added during the work (kill tests)
| # | Idea | Kill test | Result |
|---|---|---|---|
| 17 | Selmer-level rigidity: on every fibre some twist of the quadruple is descent-certified (rank = mu - 1 by 2-descent) | quadruple on all fibres r <= 40 (`sel46.py`) | KILLED: certified (PARI `ellrank` effort 1) on 175/250 fibres, by pure 2-Selmer on 40/250; Sha[2] of dimension 2-6 is common |
| 18 | Minimalism for the quadruple alone (the odd twist always has the least rank) | proved rank >= mu + 1 on the only odd twist | KILLED: 13+12i and 28+11i, M6^(2ab) (mu = 4) of proved rank 5 (agrees with BACKWARDS' batch). Rank jumps, not parity, are what remain |
| 19 | The parity-forced extra point (rank >= mu on the even twist) has a geometric source (a hidden section or curve) | LLL-reduced heights of PARI's points on 10 fibres (`extra.py`) | KILLED: forced points have small regular heights (3-8, growing like log N), the extra point is irregular (13-41); generic ranks over Q(r,s) equal the forced values (1, 1, 3, 1), so the quadruple is a Cassels-Schinzel-type family (constant root number, even generic rank) |
| 20 | Rank jumps of the quadruple lie on a curve in the tau-plane (e.g. M4-H's line r - s = 1) | M6^(2ab) ranks on r - s = 1, r <= 20 | KILLED: rank 5 on 8+7i, 9+8i, 13+12i, 14+13i, 15+14i but rank 3 on 2+i, 3+2i, 11+10i: enriched, not generic |
| 21 | Rank jumps of distinct factors are correlated (a common hidden source of points) | co-occurrence of proved rank >= mu + 1 over 15 factor-twists, 143 fibres r <= 26 (`corr.py`) | KILLED (reassuring): 62 co-jumps among distinct curves vs 59 expected under independence; marginal jump rates 1-17% |
| 22 | Uniform Theorem-108-type closure for the non-CM quadruple (bridge B3 made concrete by the closed forms) | generator heights on rank-(mu - 1) fibres: regular (index 1) or erratic? | SURVIVED the quick test: h^(G)/log N(tau) = 3.02, 3.10, 3.11, 3.02, 3.01 on 3+2i, 4+1i, 8+1i, 11+4i, 20+9i (M4a, rank 1): the generator behaves like a specialised section of Shioda height about 6 per log max(r, s); no index jump seen |

## Deep experiment 2 (ideas 17, 18, 22): the quadruple at the Selmer, rank and lattice level
Programs: `sel46.py` (per fibre and twist: mu, w, s2 = dim Sel_2 - dim E(Q)[2] from `ell2cover`, `ellrank` effort 1
bounds and its Sha[2] count), `selsum.py`, `escal.py` (effort 4), `b3feas.py` (saturated lattices), `forced.py` +
`forced_run.py` (the exact forced point), `corr.py` (co-jumps, BACKWARDS' data). Multiplicities: M4a^(+-ab) 2 and 2;
M6^(2ab) 4 (it is the twist with multiplicative reduction at 2: 143/143 against BACKWARDS' splits), M6^(-2ab) 2.

| Sample | fibres | route certified (`ellrank` hi <= mu-1) | by pure 2-Selmer | rank-blocked (only odd twists, proved rank >= mu+1) |
|---|---|---|---|---|
| all primitive tau, r <= 40 | 331 | 229 (69%) | 53 (16%) | 2: 13+12i, 28+11i (M6^(2ab), rank 5) |
| random, r in [107, 1192] | 116 | 87 (75%) | 13 (11%) | 0 (points too large to find) |

- The forced lower bound rank >= mu - 1 held on all 1,788 twists: no `ellrank` upper bound fell below it.
- Odd twists at r <= 40: upper bound exactly mu - 1 on 347; mu + 1 on 341; mu + 3 on 3. The pure 2-Selmer excess
  is often 2, 4 or 6 above that: Sha[2] has dimension 2-8 on 50-70% of twists, and grows with height.
- Escalation: `ellrank` effort 4 on the odd twists of 25 uncertified fibres certified none; 3 showed proved rank
  excess (9+4i, 11+8i, 18+13i). PARI's upper bound comes from Selmer groups and the Cassels pairing; more effort
  only finds points. So the gap is Sha[4]-type or a genuine rank excess, and 2-descent cannot decide it.
- Lattice regularity (survivor 22). Saturated with `ellsaturation(E, L, 100)` where rank = mu - 1:

  | Twist | Cases | Quantity | Range |
  |---|---|---|---|
  | M4a^(+-ab) | 132 (r <= 40) + 27 (r >= 107) | h^(G)/log N | [3.000, 3.140] and [3.000, 3.039]; tends to 3 |
  | M6^(-2ab) | 54 + 14 | h^(G)/log N | [3.80, 4.00] and [3.95, 4.00]; tends to 4 |
  | M6^(2ab), rank 3 | 94 + 15 | Reg^(1/3)/log N | [1.32, 1.464] and [1.455, 1.463] |

  An index-k jump would divide the rank-1 ratio by k^2; none occurs.
- The forced point, exactly (`forced.py`):
  - Construction: on the piece `y^2 = g(X)/g(1)`, `g = L1L2L3L4` over Q(i), take `Q_K = [(1,-1)] - [(1,1)]`
    (Connell's model, the branch y -> -1 taken as a power series). It is non-torsion.
  - Transport: map it to the Q-model `M4a^(ab)` (u in Q(i) found by `nfroots`), then take `P+ = Q_K + conj(Q_K)`
    and `P- = Q_K - conj(Q_K)` (the latter a point of the -1 twist).
  - Result: on 70 fibres (57 rank-1 eigenspaces), `h^(P+-) = 4.000 h^(G)` every time, so `P+- = +-2G` mod torsion.
    The degenerate point projects onto a generator: the forced lattice is saturated (2 errors were string-parsing
    failures in `gauss()`, not mathematics).
- Prior art for 22 (one web search): Kulesz, Matera and Schost give uniform bounds for a genus-2 family with two maps
  to a rank-1 curve over Q(T). Checcoli, Veneziano and Viada, "The explicit Mordell conjecture for families of
  curves" (arXiv:1602.04097, appendix by Stoll), and Veneziano-Viada (arXiv:2006.02538) give explicit Neron-Tate
  bounds for rank-one points on curves in E^2 with E non-CM. These are the natural tools for a uniform box; whether
  their constants beat `h^(G) ~ 3 log N` uniformly in the angle of tau is untested. No novelty claimed.

## Files (all in `<workspace>/next/wildA/`; `python3 -I`; PARI 2.17.4 via cypari2, sympy, numpy)
| File | What |
|---|---|
| `par0.py`, `par1.py`, `nsf2.py`, `rootall.py` -> `roots_all.jsonl` | F2 relations among root numbers (16 columns x 737 fibres; 48 columns x 233 fibres, 20 relations) |
| `k3dense.py` | idea 1: ranks of the tau-fibres of the K3 quotient `y^2 = N(Z1)` |
| `cmp46.py` | idea 10: congruences mod 3, 4, 5 between factor families |
| `chern.py` | idea 12: Chern numbers of V's smooth model |
| `sym46.py`, `sym46b.py` -> `sym46.pkl`, `models46.pkl`; `cf46.py` | closed-form quartic invariants, Q-models, discriminants; validation vs trace-matched models |
| `id46.py` -> `id46_r120.jsonl`; `glob46.py` -> `glob_all150.log`, `glob_rand3000.log` | the identity on 6,082 fibres |
| `odd46.py`; `w2test.py`, `w2exh.py` -> `w2exh9.log`; `m6tate.py` | odd part by resultants; 2-adic checks; M6 split multiplicative at 2 |
| `sel46.py` -> `sel_r40.jsonl`, `sel_rand.jsonl`; `selsum.py`; `escal.py` | deep experiment 2: Selmer/rank level |
| `extra.py`, `corr.py` | ideas 19 and 21 |
| `b3feas.py` -> `b3feas_r40.json`, `b3feas_out.json`; `forced.py`, `forced_run.py` -> `forced_out.txt`, `m4a_rank1.txt` | idea 22: lattice regularity and the exact forced point |

Caveats: `ellrank` bounds rely on PARI's class-group computations, so they are not certified unconditionally; the
Q-models of M4a, M6 are checked against BACKWARDS' trace-matched models by root numbers (80/80) and,
independently, by RANKSTONES (exact Q(i)-isomorphism); the multiplicities and the zero-slack law are BACKWARDS'
(computed); the 2-adic part of R6 is computed here, not proved (see RANKSTONES S1 for a written proof).
