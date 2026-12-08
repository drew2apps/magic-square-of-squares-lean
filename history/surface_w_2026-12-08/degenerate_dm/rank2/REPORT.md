> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push4_rank2.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 5c7d53a2824e8eb7…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# push4_rank2: rank-two classes -- the DM bound as Gaussian approximation of the lattice shape

Written with Claude (an AI model). Tier D: nothing here has been read by a person. "Proved" = written argument
(unrefereed); "certified" = ball-arithmetic output; "computed" = PARI/float output. Times UTC, 8 December 2026.
Work folder: `<workspace>/next/push4/rank2/`. HARD_STOP 15:30.

## VERDICT (final, 15:12 UTC)
**Rank two works as the ideation lead sketched (one constant changes: the complete inclusion is
|gamma2||gamma1 - lambda gamma2| <= 4C0*/sqrt(det M), twice the asymptotic 2C0*/sqrt(det M)): on a rank-2 fibre the bounded DM
quantity is |gamma^T M gamma| <= 4 C0* with gamma in Z[i]^2, so real points of the degenerate class lie on an explicit
thin set -- Gaussian approximations of the lattice shape lambda = (-m12 + i sqrt(det M))/m11 -- of size
~16 pi^2 (C0*^2/det M) ln X up to |gamma| <= X. On every rank-2 fibre run, that set contains no real point except the 8
degenerate ones (ball arithmetic). Finiteness is NOT obtained (no archimedean obstruction exists), and everything is
conditional on the C0* estimate, which is not proved.**
1. *Identity (kill test 1 passed; proved modulo standard height theory, L1; checked with exact PARI heights on 3
   fibres, relative error 1e-16).* <P_j, [i]P_k> = 0; conj(Q_j) = [mu]Q_j; S(Q(i))/tors = Lambda.Q with
   [Lambda : Z[i]^2] in {1, 2}; at a real point 4(Psi_1 + i Psi_i) = conj(mu) gamma^T M gamma, gamma = 2alpha - (1+i)g.
   Degenerate points: |B| = 2h(G), as in R3c. Correction to the setup: in the e0-model the partner of R1 is
   conj(R1) + kappa when ab < 0 (with conj kappa = -kappa); the identity is unchanged.
2. *Thin set (kill test 2 passed).* Proved: every solution has |gamma2| min_pm|gamma1 - lambda_pm gamma2| <= 4C0*/sqrt(det M),
   hence lies in explicit dyadic ellipsoids; O(log X) proved only for badly approximable lambda; not true uniformly in
   lambda. Computed: counts = pi^2 K^2 ln X to within 0.92..1.19 on every fibre (also at 10x C0*), linear in log X up
   to X = 2^334. Enumerator identical to exhaustive search for |gamma|_inf <= 200 on 3 fibres.
3. *Census, degenerate class (certified circle test; candidate list computed).* 49 of the 153 rank-2 fibres with
   r <= 40: 20 fibres (r <= 22) to |gamma2| < 2^334 (~3.5e100); 10 more with r <= 22 and 19 with 23 <= r <= 40 to
   2^101 (~2.5e30). 261,140 solutions gamma, 76,032 (candidate, torsion) tests: 75,640 certified non-real by ball
   arithmetic, the other 392 = exactly the 8 degenerate points on each of the 49 fibres; 0 undecided; smallest
   certified margin ||x_D| - 1| = 9.5e-5. NOT done: 14 fibres with r <= 22 and 90 with 23 <= r <= 40 (32 attempted and
   skipped: `ellrank` gave bounds [2, 2] with one point, the isogeny fix then hit PariError(17) or a time cap under load
   average 3-4; the others not reached). Per-fibre det M, lambda, K, counts, margins: `next/push4/rank2/rank2_table.md`.
4. *Any class (conditional on prompt_1's H-a, not proved).* L2: |delta^T M_d delta| <= 2 C0* on E_{dm} with the circle
   |X| = |d| s1^2, implemented directly on E_N (independent of the S-model). 147 of the 265 rank-2 classes among
   push3_cong's survivors run to |(1+i) delta_2| < 2^61 (37 skipped, 81 not reached): 533,168 tests, 533,140 certified
   non-real, 28 undecided = 7 classes that are the degenerate class of their tau, each with exactly the 4 points
   X = +-e0 s1^2 (images of the degenerate points). **No rank-2 survivor class run has a non-degenerate real point in
   its thin set to 2^61** -- if H-a holds and the C0* estimate holds.
5. *Finiteness: negative.* The phase of Psi_1 + i Psi_i at real points ranges over curves (g_oo on Y(R)), the candidate
   values B(gamma) are equidistributed in the disc, and the circle is one real condition on an equidistributed torus
   point: no incompatibility. Heuristically the expected number of non-degenerate real points is ~0 (probability
   ~exp(-2 hhat(R1)) per candidate). Rank 3: the near-isotropic set has ~C^2 X^2 points, not thin.
6. *Prior art:* nothing found for "DM with rank = number of maps as Diophantine approximation of the Mordell-Weil
   lattice shape"; nearest: Prakash 2025 (height bounds from MW-lattice symmetries), Chevallier (complex continued
   fractions via lattice minima), Dani-Nogueira (values of complex binary forms). No novelty claimed.

## L1. The rank-two reduction (lemma-style statement)
**Setting.** tau primitive, n = n(tau), S: y^2 = x^3 + A x over Q(i) the model of push3_cm1 R1 (e0-model, base point
(U:V) = (1:1)), iota: D -> S the Washington map, x = V/U as a function on S, G = iota(x = i, +), kappa = iota(x = 1, -)
(= sum of any fibre of x; kappa = (1+i)G + T, checked). phi: E_n -> S, (x, y) -> (lam^2 x, lam^3 y), lam^4 = A/(-n^2).
**Lemma R2.** Assume rank E_n(Q) = 2 and let P1, P2 be a Z-basis of E_n(Q)/tors, Q_j = phi(P_j),
M = (<P_j, P_k>)_{j,k} (Neron-Tate over Q, PARI normalisation lim h(x(nP))/n^2). Then:
(a) <Q_j, [i]Q_k> = 0 and <Q_j, Q_k> = M_jk (absolute heights over Q(i)).
(b) conj(Q_j) = [mu] Q_j for a unit mu independent of j (mu = i in all cases computed).
(c) H(A, B) := <A, B> + i <A, [i]B> is Z[i]-sesquilinear on S(Q(i)) (x) Q, and H(gamma.Q, delta.Q) = gamma^T M conj(delta)
    for gamma, delta in Q(i)^2.
(d) S(Q(i))/tors = Lambda.Q with Z[i]^2 <= Lambda and [Lambda : Z[i]^2] a power of 2 (2 S(Q(i)) <= E(Q) + [i]E(Q) via
    P + conj P, P - conj P, transported by phi).
(e) If sigma gives a real point of class e0 and R1 = iota(P) = alpha.Q + T (alpha in Lambda), then with
    gamma := 2 alpha - (1+i) g (G = g.Q + T'):  4 (Psi_1 + i Psi_i)(R1, R2) = conj(mu) gamma^T M gamma, hence
        |gamma^T M gamma| <= 4 C0*(tau)     (C0* of Theorem R3c, any rank).
(f) Consequently |gamma2| min_pm |gamma1 - lambda_pm gamma2| <= 4 C0*/sqrt(det M), or gamma2 = 0 and m11 |gamma1|^2 <= 4 C0*.
*Proof.* (a) For rational P, P': conj fixes P, P' and sends [i]P' to -[i]P' (on E_n); heights are Galois invariant,
so <P, [i]P'> = -<P, [i]P'> = 0; phi is an isomorphism over Q(i) and commutes with [i] up to a unit. (b) conj(phi)
= [i^k] o phi with lam^4 in Q(i) fixed. (c) bilinearity plus <[i]A, [i]B> = <A, B>; then <aP, bP'> = Re(a conj b)<P, P'>.
(e) In the e0-model used here, the partner of R1 = iota(P) on Y is R2 = iota(conj P), and (computed exactly,
`check_partner.py`, 4 fibres, 2 points each) R2 = conj(R1) + T if ab > 0, R2 = conj(R1) + kappa + T if ab < 0, where
conj(kappa) = kappa + T (ab > 0) resp. conj(kappa) = -kappa + T (ab < 0) (`check_kappa.py`). In both cases
R2 - kappa/2 = conj(R1 - kappa/2) mod torsion, so 4 Psi_c = <Rt, c conj(Rt)> with Rt = 2R1 - kappa = gamma.Q + T''
and conj Rt = (mu conj gamma).Q + T'''. (review_r3c finding 7's "kappa - conj R1" refers to the ab-model; only |Psi|
matters.) Then
H(gamma.Q, mu conj(gamma).Q) = gamma^T M conj(mu conj gamma) = conj(mu) gamma^T M gamma. (f) The factorisation
B = m11 (gamma1 - lambda+ gamma2)(gamma1 - lambda- gamma2) and (lambda+ - lambda-) gamma2 = difference of the two
factors: the larger factor is >= sqrt(det M)|gamma2|/m11. QED (modulo standard height theory; tier D).
*Checks (computed, `step1_struct.py`, `step1_identity.jsonl`):* on 3+2i, 5+2i, 7+4i: pair errors <= 2e-18; the identity in
(e) at 6 random (alpha, T) per fibre, |H| up to 1624, error <= 2.3e-13 (relative 1e-16); g = unit.(1, 0) (G is the
first LLL-reduced generator, h(G) = m11); kappa - (1+i)G of order 2. At the degenerate points gamma = unit (1+i) g, so
|B| = 2 h(G) = 2 m11, i.e. |Psi_1 + i Psi_i| = h(G)/2, the same as R3c in rank one.
In rank one the lemma reduces to R3c(b) (gamma = 2beta, M = h(G)).




## L2. The same reduction for any class d, directly on E_N (N = d m) -- conditional on prompt_1 (H-a)
For a real point P = (sigma : conj sigma : y) of class d, Z := phi_d(P) = (d s1^2 U^2/V^2, d^2 s1^2 y U/V^3) lies in
E_N(Q(i)), N = d m, with |X(Z)| = |d| s1^2 (the circle), and Z has infinite order (push3_cong Theorem 1(d)). phi_d is
defined over Q, so conj(delta.P) = conj(delta).P for a Z-basis P1, P2 of E_N(Q) (mu = 1) and H(Z, conj Z) =
delta^T M_d delta. Since phi_d(P') = -phi_d(P), 2Z = psi(Rtilde) with psi: Jac(D_d) -> E_N an isogeny of degree 2 defined
over Q, hence |delta^T M_d delta| = |H(Rtilde, conj Rtilde)|/2 = 2|Psi_1 + i Psi_i| <= 2 C0^(d)*. With
C0^(d)* = C0*(tau) this needs prompt_1's (H-a) (twist invariance of C0; NOT proved here). Calibration (computed): for
d = e0 on 3+2i the 8 degenerate points give exactly the 4 points Z = (+-e0 s1^2, .) with |delta^T M delta| = h(G), the
predicted half of |gamma^T M gamma| = 2h(G). `run_class.py` enumerates gamma' = (1+i) delta in Z[i]^2 with
|B(gamma')| <= 4 C0* (the same thin set), keeps gamma'/(1+i) in Lambda_d, and runs the certified circle test |X| = |d| s1^2
on E_N(C). Positive control (3+2i, d = 119 = e0, X = 2^31): 2,112 tests, 2,108 certified excluded, the 4 undecided are
exactly X = +-2975 = +-e0 s1^2 (the degenerate images). This is an independent second implementation of the degenerate
class (different model, different real-point test), and it agrees.

## R3. Census statement (step 3; numbers filled from `rank2_table.md` at the end)
**Statement C (tier D; computed + certified parts as marked).** Let tau be one of the rank-2 fibres in
`rank2_table.md` (all primitive tau with r <= 40 and ellrank bounds [2, 2], except those listed as skipped). Assume
  (H1) C0*(tau) <= C0*_est(tau) := sqrt((h(G)/2 + max(0, -delta)/4)^2 + ((1/2) log(s1 + s2))^2), delta = 4h(G) - 2 log c_h
       (heights.md / review_r3c estimates; the archimedean part certified on the 108 rank-1 fibres only; prompt_2 of
       this round hardens it; it is NOT proved for these fibres);
  (H2) Theorem R3c(a) (boundedness of Psi_c, proved modulo standard height theory, any rank) and Lemma R2 (L1).
Then **F_tau has no real point of the degenerate class e0 other than the 8 degenerate points with
Rtilde = 2R1 - kappa = gamma.Q, |gamma_2| < X**, where X = 2^334 (~3.5e100) for the 20 fibres in
`batch_L333_r22_cert.jsonl` and X = 2^101 (~2.5e30) for every other fibre in the table. Since |gamma|^2 <= hhat(Rtilde)/lambda_min(M) and near the isotropic lines |gamma1| ~ |lambda||gamma2|,
this covers in particular every real point with hhat(Rtilde) <= lambda_min(M) X^2 (absolute heights, PARI normalisation).
What each part rests on:
- the Z-basis of E_n(Q): `ellrank` (rank exactly 2) + `ellsaturation` to 100; an index k > 1 would need
  k^2 <= det M / ((3/4) mu^2) with mu = (1/4) log D - (1/2) log 2 (BST via Chan (2.9), Hermite in dim 2): k_max is
  small on every fibre run (column k_max; max reported in the verdict), so saturation to 100 suffices (computed + quoted bound);
- S(Q(i))/tors = Lambda.Q: odd part from Q-saturation (L1(d)), 2-part by exact (1+i)-division in PARI (iterated until
  no further division; index 1 or 2 found);
- completeness of the candidate list: L1(f) (proved) + Fincke-Pohst in floating point (computed; validated against
  exhaustive search for |gamma|_inf <= 200 on 3 fibres);
- the circle test: certified (python-flint ball arithmetic, Krawczyk-certified elliptic logs; exact PARI coordinates
  of the basis points over Q(i)); the 8 degenerate points are real identically (cm1 R1).
**Without (H1)** the computation still says: a non-degenerate real point of class e0 with |gamma2| < X must have
|Psi_1 + i Psi_i| > C0*_est, i.e. it would itself disprove the C0 estimate.

## R2. The thin set (step 2)
**(a) Count.** By L1(f) every solution lies in the union over the two signs of {|gamma2| |gamma1 - lambda gamma2| <= K},
K = 4C0*/sqrt(det M) (a proved, complete inclusion); asymptotically |B| ~ 2 sqrt(det M) |gamma2||gamma1 - lambda+- gamma2|,
so the true region is {|gamma2||gamma1 - lambda gamma2| <~ K/2}. Volume count: for fixed gamma2 the admissible gamma1
fill a disc of area pi (K/2)^2/|gamma2|^2; summing over 0 < |gamma2| <= X in Z[i] gives (pi^2/2) K^2 ln X per sign, so
    **N(X) ~ pi^2 K^2 ln X = 16 pi^2 (C0*^2 / det M) ln X**     (gamma in Z[i]^2; the coset of real-point candidates
is 1/8 or 1/16 of it). Status: this is the expected (metric) count; for almost every lambda it should follow from
W. M. Schmidt's metrical theorem for systems of linear forms (Canad. J. Math. 1960; I did not check its hypotheses for
the 2x2 real system z -> lambda z). It is NOT true for every lambda: if lambda has an exceptionally good Gaussian
approximation p/q, all multiples (kp, kq) with |k|^2 <= K/(|q||q lambda - p|) are solutions, so no uniform-in-lambda
O(log X) bound holds. What is proved for every lambda: per dyadic shell 2^j <= |gamma2| < 2^(j+1) the solutions lie in
the ellipsoid F_j(gamma) = K'|gamma2|^2/4^j + 4^j|gamma1 - lambda gamma2|^2/K' <= 5K' (K' = max(K, 1)) of volume
(pi^2/2)(5K')^2 in the unimodular lattice Z^4. *Proved conditional bound:* if lambda is badly approximable,
|q||q lambda - p| >= c0 > 0 for all Gaussian p, q with q != 0, then by AM-GM F_j(v) >= 2|v2||v1 - lambda v2| >= 2c0 for
v2 != 0 and F_j(v) = 4^j |v1|^2/K' >= 1/K' for v2 = 0, so the first minimum of F_j on Z^4 is >= rho := min(sqrt(2c0),
1/sqrt(K')), and a determinant-1 lattice has at most (2 sqrt(5K')/rho + 1)^4 points in the ellipsoid; hence
N(X) <= 2 (log2 X + 1)(2 sqrt(5K')/rho + 1)^4 = O(log X). Whether lambda+- (built from canonical heights) is badly
approximable is unknown (badly approximable numbers have measure 0). **Computed:** on every fibre run, #solutions / (pi^2 K^2 ln 2 (j_max+1))
lies in [0.98, 1.01] (column #sol/pred in `rank2_table.md`), and the cumulative counts grow linearly in log2|gamma2|
over the whole range (3+2i: 1,048 / 2,880 / 4,880 / 6,808 / 8,664 / 10,552 / 11,632 solutions at log2|gamma2| = 27,
82, 139, 194, 250, 304, 334). **Kill test 2 passed: the growth is linear in log X (no super-polylog growth).**
**(b) Enumerator (`enum2.py`).** For each sign and each shell j = 0..j_max, PARI `qfminim` (Fincke-Pohst, flag 2) on the
4x4 Gram matrix of F_j at 4 log10(X) + 60 digits (the shell form has condition number 16^j), then an exact-precision
filter |B| <= 4C0*, plus the gamma2 = 0 solutions. Validation (`test_enum.py`, `validate_box200.jsonl`): identical
solution sets to an independent exhaustive search (for each gamma2 in the box, every gamma1 within sqrt(4C0*/m11) of
lambda+- gamma2, which |B| <= 4C0* forces) for all |gamma|_inf <= 200 on 3+2i, 5+2i, 7+4i (280, 380, 88 solutions).
Cost: 3+2i to |gamma2| < 2^334 (~3.5e100): 11,632 solutions, 29 s. 10^1000 was not attempted: this enumerator needs
4000-digit arithmetic and 6,600 qfminim calls per fibre; a continued-fraction recursion (Hurwitz / Chevallier's
minimal vectors) would avoid the precision blow-up but was not written.
**(c) Values.** The values B(gamma)/(4C0*) over the candidates (3+2i, |gamma2| > 10, 2,688 values) are uniformly
distributed in the unit disc: phase histogram (8 bins) 322..350 each, modulus histogram 120/312/528/760/968 vs the
area prediction 108/323/538/753/968 (`phase_dist.py`). This matches Dani-Nogueira (values of (z1 - phi z2)(z1 - psi z2)
over Z[i]^2 are dense in C for generic phi).

## R4. Finiteness (step 4): no archimedean obstruction; heuristic count
*Negative result (argument, tier D).* At a real point, Psi_1 + i Psi_i = (1/8) sum_v (g_v^(1) + i g_v^(i)) (heights.md
P2): the non-archimedean part takes finitely many values (finitely many bad p, values in Q log p at the vertices of
the reduction graph), and the archimedean part g_oo restricted to the real locus Y(R) (a compact real curve) is a
continuous function. So the phase of Psi_1 + i Psi_i at real points is NOT pinned to a discrete set; it ranges over
a finite union of compact curves Gamma in the disc. On the other side, the candidate values B(gamma) are equidistributed
in the disc (R2(c)), and the torus points z(R1) = alpha.z (mod Lattice) of candidates are, as gamma runs along the
near-isotropic line gamma1 ~ lambda gamma2, essentially gamma2 (lambda z1 + z2)/2 + const, equidistributed. For a
candidate to be real, ONE real equation (|x_D(R1)| = 1) on the torus must hold; the height identity is then automatic.
So "circle condition vs near-isotropy" gives no incompatibility for large |gamma|: no finiteness proof this way.
Finiteness itself is Faltings (Y has genus 5), ineffective. Effective routes: (i) an independent second bound, e.g.
Chabauty-Coleman on Y over Q: rank J_Y(Q) = rank E(Q(i)) + rank Jac(H)(Q) = 4 + r_H < 5 = g(Y) iff r_H = 0;
(ii) the Mordell-Weil sieve on alpha (cm1 step 4) combined with the thin set (the sieve gives congruence conditions,
the thin set gives O(log X) candidates; together a census to any X, still not finiteness).
*Heuristic (expected number of non-degenerate real points).* If x_D(R1) = conj(sigma)/sigma has naive height H, then
|x_D|^2 - 1 is either 0 or a non-zero rational of denominator <= H^2, and among Gaussian rationals of height <= H a
proportion ~H^(-2) lies on the unit circle. With log H = hhat(R1) + O(log n) (x_D has degree 2 on S) the "probability"
that a candidate is real is ~ exp(-2 hhat(R1)) n^O(1), and hhat(R1) ~ gamma^* M gamma/4 >= lambda_min(M)|gamma|^2/4.
The candidates number ~ 34 per dyadic shell, so the expected count beyond |gamma2| = X is
~ sum_{j >= log2 X} 34 exp(-lambda_min 4^j/2) n^O(1): already negligible at X = 2^5, and the range below is excluded by
computation. So the expected number of non-degenerate real points of class e0 on a rank-2 fibre is 0 (heuristically),
exactly as in rank one.
*Rank 3 (paragraph).* With gamma in Z[i]^3 and M a 3x3 real positive definite Gram matrix, the isotropic set
{gamma^T M gamma = 0} in C^3 = R^6 is a real 4-dimensional cone (a smooth complex quadric cone), and |B| <= C at
|gamma| ~ r means distance ~ C/r from it in two real directions. The number of lattice points is
~ integral over r <= X of (cone area r^3 dr) (C/r)^2 ~ C^2 X^2: **quadratic in X, not thin.** (Equivalently: for each
gamma3 the binary form in (gamma1, gamma2) has a whole thin set, and gamma3 is free.) A census to |gamma| <= 1e6 is
still feasible (~1e12 cells, too many for brute force but fine with the shell method per gamma3-slice), but not to
1e100. Extra input needed: a second bounded form (another DM pair, e.g. from a different map Y -> E or from the other
fibration of W), p-adic input (Chabauty / the MW sieve to cut the X^2 candidates by congruences), or a lower bound
for |B(gamma)| on non-degenerate real points (an archimedean statement nobody has).

## R5. Prior art (step 5; searches 13:43-13:52)
- Classical Demjanenko-Manin needs more independent maps than the Mordell-Weil rank (Stoll, arXiv 1008.1905, 5.4; the
  Silverman-style paraphrase in the appendix of arXiv 1602.04097 uses positive definiteness of deg(a1 phi1 + a2 phi2)).
  Here rank_Z[i] E(Q(i)) = 2 = number of maps, so DM gives nothing; Veneziano-Viada (arXiv 2006.02538) need rank
  < N. I found no treatment of the equality case as a Diophantine-approximation problem for the Gram-matrix shape.
- M. Prakash, "Effective height bounds from Mordell-Weil lattice symmetries" (arXiv 2509.22672): uses the height Gram
  matrix in rank 2 (Bravais type, automorphism spread) to get explicit height bounds; a different mechanism (spectral gap,
  no Diophantine approximation, no isotropic directions). Closest in spirit; also arXiv 2503.10443 (effective height
  bounds from automorphisms, rank-2 example; abstract only seen).
- Complex continued fractions: Hurwitz (1887), A. L. Schmidt (1975), Lakein; N. Chevallier, "Gauss lattices and complex
  continued fractions" (arXiv 2101.05480): finds ALL best approximations via minimal vectors of lattices, the same idea
  as the shell enumeration here. Dani-Nogueira (arXiv 1102.3754): values of binary forms (z1 - phi z2)(z1 - psi z2) over
  Z[i]^2 are dense in C for generic phi -- consistent with R2(c), and the reason the phase gives no obstruction.
- Balakrishnan-Dogra, Quadratic Chabauty II (arXiv 1705.00401): named for comparison only (not re-read here); QC handles
  rank up to g + rho - 1 by p-adic heights, i.e. a p-adic bounded-quantity method, complementary to this archimedean one.
- No hit for the specific reduction (DM in the equality case -> Gaussian approximation of lambda = shape of the
  Mordell-Weil lattice). Novelty is NOT claimed: the search was short (four queries).


## Not done (and why)
- Step 1's "Y-points over number fields as review_r3c did": not repeated. Those tests probe C0 (R3c's boundedness), which
  is rank-independent; the rank-2-specific content is the identity L1(e), checked at random points with exact heights.
- 10^1000: not attempted (cost estimate in R2(b)).
- Rank-2 classes beyond the survivor list, and the "root number +1 with ellrank [2,2]" classes in general.
- Pull-back of survivors: no candidate survived the circle test, so nothing to pull back.

## Files (all in `<workspace>/next/push4/rank2/`, each labelled "Written with Claude (an AI model)")
`ranks.py`, `ranks_r40.jsonl` (ranks r <= 40) | `r2core.py` (model maps copied from cm1/step1.py; basis incl. the
2-isogeny fix) | `step1_struct.py`, `step1_identity.jsonl` (L1 checks) | `check_kappa.py`, `check_partner.py` (partner
relation, conj kappa) | `r2ctx.py` ((1+i)-saturation, C0* estimate) | `enum2.py` (shell enumerator), `test_enum.py`,
`validate_box200.jsonl` (brute-force validation) | `run_fibre.py`, `cert.py` (circle test, PARI + ball arithmetic),
`cert_posctl.py` (positive control) | `batch.sh`, `chain*.sh`, `batch_L333_r22_cert.jsonl`, `batch_L100_*_cert.jsonl`
(certified runs), `batch_L100_nocert_partial.jsonl` (early uncertified run) | `robust_scale10_L30.jsonl` (10x C0*) |
`phase_dist.py` (B-values) | `run_class.py`, `batch_class.sh`, `rank2_classes_survivors.json`, `batch_class_L60.jsonl`
(any class, L2) | `make_table.py` -> `rank2_table.md`.

## Log
- 13:27 start; read prompt_3, push3_cm1 (verdict, R1, R3c), review_r3c, heights.md top summary, prompt_1.
- 13:3x ranks of E_n(tau) for all 331 primitive tau with r <= 40 (`ranks.py`, `ranks_r40.jsonl`, ellrank effort 2):
  (2,2): 153, (1,1): 108, (3,3): 38, (1,3): 26, (2,4): 2, (0,2): 2, (4,4): 1, (0,4): 1. Rank-2 list
  `rank2_fibres_r40.txt` (44 with r <= 22).
- 13:40 kill test 1 passed (identity, L1). Enumerator validated vs brute force (box 200, 3 fibres, identical).
  3+2i to |gamma2| < 2^334: 11,632 solutions in Z[i]^2, 1,468 in the coset, 5,872 (candidate, T) tests, exactly 8 real
  (the degenerate points), all others ||x_D| - 1| >= 2.4e-3 (460 digits), 34 s.
- 13:42 batch over all 153 rank-2 fibres r <= 40 at |gamma2| < 2^101 (~2.5e30), uncertified: 13 fibres done
  (`batch_L100_nocert_partial.jsonl`), each exactly the 8 degenerate points, 0 undecided; 12+7i: ellrank's points
  dependent and effort >= 3 did not finish in 240 s (skipped). Stopped at 13:48 in favour of certified runs.
- 13:46 kappa/partner check: for ab < 0, conj(kappa) = -kappa (non-torsion difference) and R2 = conj R1 + kappa;
  the identity is unaffected (L1 (e) corrected).
- 13:48 ball-arithmetic circle test working (`cert.py`). Certified chain started (`chain.sh`): r <= 22 (44 fibres) to
  |gamma2| < 2^334 (~3.5e100), then r = 23..40 (109 fibres) to 2^101 (~2.5e30); outputs `batch_L333_r22_cert.jsonl`,
  `batch_L100_r23_40_cert.jsonl`.
- 13:50 R2 (thin set), R4 (finiteness, heuristic, rank 3), R5 (prior art), R3 (census statement) written.
  `phase_dist.py`: B(gamma) values of candidates uniform in the disc. Positive control for the ball test
  (`cert_posctl.py`, 3+2i): of the 16 pairs (alpha in {0,1,i,1+i}g, T), the 8 real ones come out undecided (balls
  contain x_D = +-1, +-i; O gives NaN) and the other 8 are certified excluded (margin >= 0.58).
- 13:53 certified chain: 7 of 44 fibres (r <= 22, X = 2^334) done; 30,344 tests certified excluded, 0 undecided,
  0 non-degenerate real points; count ratio to pi^2 K^2 ln X in [0.94, 1.01].
- 13:56 L2 (any class, directly on E_N) implemented and calibrated (`run_class.py`). 265 distinct rank-2 classes
  (tau, d) occur among push3_cong's survivors (`rank2_classes_survivors.json`; rk = [2,2] on that side). Plan after the
  r <= 22 run: r = 23..40 at X = 2^65 (instead of 2^101, for time), then the 265 classes at X = 2^65 (`chain2.sh`).
- 14:00-14:12 robustness run, C0* inflated x10 (`robust_scale10_L30.jsonl`, 3+2i, |gamma2| < 2^31, K = 22.5):
  105,268 solutions (ratio to pi^2 K^2 ln X: 0.982, so the count law holds at large K too), 51,824 tests, real = the 8
  degenerate, PARI excludes all others (min ||x_D| - 1| = 1.1e-4), ball arithmetic certifies 51,815 and leaves 1
  undecided (an evaluation failure, not a near-hit: PARI's value for it is >= 1.1e-4 from the circle). This run took
  10 min and overlapped the main chain (my error: two heavy jobs at once for 10 min); it caused timeouts on 13+10i and
  14+11i in the r <= 22 run, to be re-run at the end. 13+8i and 14+5i fail in the basis step ("too many values to unpack",
  ellrank's point list; not debugged), 12+7i: ellrank points dependent, effort >= 3 too slow. All listed as skipped.
- 14:12 r <= 22 run: 17 fibres certified (53,400 tests excluded, 0 undecided), 5 skipped; count ratio in [0.92, 1.19],
  k_max <= 4.0 (saturation to 100 suffices).
- 14:17 load average 4 on 2 cores (four agents): my fibres run at half speed. Plan cut: r = 23..40 at X = 2^41 and the
  265 survivor classes at X = 2^41 (`chain3.sh`), as many as fit before 15:15. The "too many values to unpack" skips
  (13+8i, 14+5i, 18+1i) were fibres where `rational_basis` found no independent pair (ellrank randomised, effort loop);
  return path fixed for later runs.
- 14:23 Remaining r <= 22 fibres at X = 2^101 run in 2-6 s each (much faster than feared); 10 more certified. 12 were
  skipped because `ellrank` returned bounds [2, 2] but only ONE point (the second generator lives on the 2-isogenous
  curve). Fix: add the images of the points of E': Y^2 = X^3 + 4N^2 X under the dual isogeny
  (X, Y) -> (Y^2/(4X^2), Y(4N^2 - X^2)/(8X^2)) (checked on 21+2i: matrank 2). Final chain (`chain5.sh`): r = 23..40 at
  2^101, the 14 skipped r <= 22 fibres at 2^101, then the 265 survivor classes at 2^61.
- 14:31 status: 43 rank-2 fibres certified (72,256 tests; 71,912 certified non-real; the other 344 = 8 degenerate per
  fibre; 0 undecided). r = 23..40 at 2^101 running with a 45-s per-fibre cap (about 30% hit the cap under load 4 and
  are listed as skipped); then the 14 skipped r <= 22 fibres; then classes. k_max <= 5.9 so far (saturation to 100 is
  enough on every fibre run).
- 14:48 survivor classes (L2, directly on E_N, |delta^T M_d delta| <= 2C0*, X = 2^61 on |(1+i)delta_2|, certified circle
  test): first 20 classes done, 103,760 tests, 103,748 certified non-real, 12 undecided = 3 classes that are the
  degenerate class of their tau (3+2i d = 119, 25+8i d = 161, 26+11i d = 391), each with exactly the 4 points
  X = +-e0 s1^2 (images of the degenerate points: positive controls). No other class has an undecided candidate.
  The skipped-fibre re-runs failed again (PariError(17) in the basis step after the isogeny fix, or time caps).
- 14:54 the r = 23..40 run reached 1 fibre/min under load (49 fibres certified in all); remaining time given to the
  survivor classes (241 left), as the brief allows ("as many as time allows"). 79 fibres with 23 <= r <= 40 and 14 with
  r <= 22 remain unrun.
- 15:10 stopped all runs (hard stop 15:30). Final: 49 fibres certified (degenerate class), 147 survivor classes run
  (L2), 0 non-degenerate real points anywhere, 0 undecided outside the known degenerate points. Verdict final.

