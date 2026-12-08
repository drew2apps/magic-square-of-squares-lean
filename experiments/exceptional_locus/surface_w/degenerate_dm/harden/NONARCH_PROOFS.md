# Non-archimedean local sups of g_p: written proofs (push4_harden, steps A and B)

Written with Claude (an AI model). Tier D: unrefereed, not read by a person. "Proved" = the argument below, which
uses the standard facts S1-S4 (stated at the end, with references). Exact algebra is checked in `alg_checks.py`
(sympy; output in `alg_checks.log`). Times UTC, 8 Dec 2026.

## Result
Let tau = r + is be primitive (r > s > 0, gcd 1, r - s odd), s1 = r^2 - s^2, s2 = 2rs, ab = s1^2 - s2^2,
c_h = s1^2 + s2^2. For every prime p and c in {1, i}, with g_p^(c) the function of heights.md D3/E0 on Y^an over C_p:

| prime p | c = 1 | c = i |
|---|---|---|
| v_p(s1) != v_p(s2): **p = 2** and every odd p dividing s1 s2 | g_p = 0 identically (Thm 1) | g_p = 0 identically (Thm 1) |
| p not dividing 2 s1 s2 ab c_h | g_p = 0 (Thm 2) | g_p = 0 (Thm 2) |
| p divides c_h, v = v_p(c_h) | sup abs(g_p) = 2 v log p (Thm 3) | g_p = 0 (Thm 3) |
| p divides ab, v = v_p(ab) | g_p = 0 (Thm 3) | sup abs(g_p) = 2 v log p (Thm 3) |

These rows cover every prime (gcd(s1, s2) = 1; s1 odd, s2 even; 3 always divides s1 s2; ab and c_h are odd and coprime;
an odd prime divides at most one of s1 s2, ab, c_h). Hence, exactly as push3_certify used them,
    8 C0(1) <= X_1 + 2 log c_h,     8 C0(i) <= X_i + 2 log|ab|,     X_c := sup over Y(C) of |g_oo^(c)|.
In particular **B2 := sup |g_2^(c)| = 0** (step A: the bound at p = 2 is exact, not crude).

## Setting and three elementary facts
E := S over Q(i), identified with D: e0 y^2 = s1^2 - s2^2 t^4 (t = V/U). Y = {(R1, R2) in E x E : t(R1) t(R2) = 1},
pr_j = projections, t := t(R1) on Y. Deck group {1, tau1, tau2, tau3}: tau1: R2 -> kappa - R2, tau2: R1 -> kappa - R1,
tau3 = both; chi = (+1, -1, -1, +1). Q_tau = R1^tau + [c] R2^tau = Q_1 o tau.
g_p(y) = sum_tau chi(tau) lambda_p(Q_tau(y)) + log|F_c(y)|_p, lambda_p the Neron function (PARI normalisation:
lambda_p = log max(1, |x'|_p) in a model with good reduction, x' its x-coordinate), div F_c = 2 sum chi Q_tau^*(O).
(F1) g_p o tau1 = -g_p (tau1 permutes the Q_tau with chi-sign -1 and F_c o tau1 = 1/F_c since w -> -w).
(F2) For every C_p, E^an has a unique type-II point zeta whose residue curve has genus 1 (E has potentially good
     reduction, j = 1728), and Delta lambda_p = 2 delta_O - 2 delta_zeta (S1 + S2(c): x'^{-1}(Gauss) = {zeta} with
     multiplicity 2, x'^{-1}(oo) = 2 O). With Poincare-Lelong for F_c (S2(b)) and pull-back (S2(d)):
         Delta g_p = -2 sum_tau chi(tau) Q_tau^* delta_zeta = -2 sum_tau chi(tau) tau^* mu,  mu := Q_1^* delta_zeta.   (*)
     (the Dirac masses at Q_tau^*(O) cancel against Delta log|F_c|; this is the analytic content of div F_c = 2 Z_c.)
(F3) If Delta g_p = 0 on Y^an then g_p = 0: Y^an is compact and connected, a harmonic function on it is constant
     (S2(e)), and the constant is 0 by (F1).
Notation: zeta_D = image of zeta in D^an (intrinsic: the unique genus-1 type-II point), xi := t(zeta_D) in P^{1,an}_t
(a type-II point, S3(a)), iota(t) = 1/t.

## Theorem 1 = Proposition NA-1 (surface W) (the case v_p(s1) != v_p(s2); in particular p = 2). g_p^(c) = 0 on Y^an(C_p) for c = 1, i.
Proof.
(i) *xi != iota(xi).* Put mu0 = s1/s2. The map alpha(t, y) = (mu0/t, i mu0 y/t^2) is an automorphism of D (exact
identity, `alg_checks.py` (1)). Automorphisms of the genus-1 curve D^an fix its unique genus-1 point zeta_D, so
alpha(xi) = xi, i.e. xi is fixed by t -> mu0/t. If also iota(xi) = xi, then xi is fixed by the composite
t -> mu0 t. But |mu0|_p = p^{v_p(s2) - v_p(s1)} != 1, and t -> mu0 t sends a type-II point zeta_{a,r} to
zeta_{mu0 a, |mu0| r}, changing the radius; so it fixes no type-II point. Hence xi != iota(xi).
(ii) *No point of Y^an has pr1 = pr2 = zeta_D.* If pr1(x) = zeta_D then t(x) = xi; if pr2(x) = zeta_D then
1/t(x) = xi, i.e. t(x) = iota(xi). Both would give xi = iota(xi), contradicting (i).
(iii) *Q_tau^* delta_zeta = pr1^* delta_zeta + pr2^* delta_zeta for every tau.* Take a finite extension L of Q_p over
which E has good reduction with smooth proper model cal-E, kappa is defined, and a normal proper model cal-Y of Y with
reduced special fibre on which pr1, pr2 extend to morphisms cal-Y -> cal-E (closure of Y in cal-E x cal-E,
normalised, after a finite base change: S3(b)). Then Q_tau = m_tau o (pr1, pr2) with m_tau(A, B) = e1 A + c e2 B + K_tau
(e1, e2 = +-1, K_tau in E(L) a section), which extends to cal-E x cal-E -> cal-E (S3(c)). For a component Gamma of
the special fibre with Shilov point x_Gamma: pr_j(x_Gamma) = zeta iff pr~_j|Gamma is dominant, and Q_tau(x_Gamma) = zeta
iff Q~_tau|Gamma is dominant; points of Y^an that are not Shilov points reduce to closed points and are mapped to
residue discs, not to zeta (S3(a)). By (ii) no Gamma has both pr~_j dominant. If pr~_1|Gamma is dominant and
pr~_2|Gamma = P2 is constant, then Q~_tau|Gamma = e1 pr~_1 + (c e2 P2 + K~_tau) = beta o pr~_1 with beta an
automorphism of the curve E~; so Q~_tau|Gamma is dominant, and its degree [k(Gamma) : Q~_tau^* k(E~)] equals
[k(Gamma) : pr~_1^* k(E~)], independent of tau. Symmetrically if only pr~_2 is dominant (then Q~_tau = [c]e2 pr~_2
+ const, [c] an automorphism since N(c) = 1). If both are constant, Q~_tau|Gamma is constant. By S3(d) (local degree
at a type-II point = degree of the residue-curve map), Q_tau^* delta_zeta = sum over Gamma with exactly one pr~_j
dominant of deg(pr~_j|Gamma) delta_{x_Gamma} = pr1^* delta_zeta + pr2^* delta_zeta, the same measure for all four tau.
(iv) By (*), Delta g_p = -2 (sum_tau chi(tau)) (pr1^* + pr2^*) delta_zeta = 0, since sum chi = 0. By (F3), g_p = 0. QED.

Remarks. (a) For p = 2 this needs no explicit model of Y or E at 2 (only the existence statements S3(b)), no cluster
picture and no analysis of the wild double covers: only that zeta_D exists (potentially good reduction) and is intrinsic. (b) It is the "unified criterion"
heights.md F8(d) with its p = 2 sketch replaced by (i); F8(d) wrote "xi = 1/xi forces |s1| = |s2| and s1^4 = s2^4
mod p": the first half is what (i) proves; the second half is not needed (when |s1|_p = |s2|_p, Theorems 2-3 apply).
(c) Numerical consistency: the review's 7 informative global points (review_r3c 3a; fibres 2+i, 4+i, 7+4i, where
v_2(s2) = 2, 3, 3) all have zero coefficient on log 2 and log p for p | s1 s2; so do the cubic points on the 3 new
fibres 8+3i, 16+i, 4+3i (v_2(s2) = 4, 5, 3; `global2/cubic_*.log`).

## Theorem 2 = Proposition NA-2 (surface W) (good primes: p not dividing 2 s1 s2 ab c_h). g_p = 0.
Proof. E_n has good reduction at p (p does not divide 2n), D: e0 y^2 = s1^2 - s2^2 t^4 has good reduction (p does not
divide e0 s1 s2, the 4 roots of t^4 = mu0^2 are distinct units), and so does the (Z/2)^2-cover Y -> P^1_t: its 8
branch points t^4 = mu0^{+-2} are units with mu0^2 - mu0^{-2} = ab c_h/(s1 s2)^2 a unit (`alg_checks.py` (4)), so
they stay distinct mod p (p odd). Hence Y^an has exactly one point x0 with positive genus (S4(a)). Q_tau^{-1}(zeta)
consists of points whose residue curve maps onto the genus-1 curve E~, so it is {x0} (genus 0 curves admit no
non-constant map to E~); so Q_tau^* delta_zeta = deg(Q_tau) delta_{x0} = deg(Q_1) delta_{x0} (Q_tau = Q_1 o tau).
Then Delta g_p = -2 (sum chi) deg(Q_1) delta_{x0} = 0 and g_p = 0 by (F3). QED.

## Theorem 3 = Proposition NA-3 (surface W) (p | c_h or p | ab). Let v = v_p(c_h) resp. v_p(ab). Then sup|g_p^(c)| = |m_c| v log p / 4 with
[rev010_A SHOULD-5, added by INT010: the linear interpolation inside the annuli below is tested only at depth 0 (and at two
cancelling depth-1 points); the proof does not need it, because the vertex values decide the sup.]
m_c = 8 Re(c alpha), alpha = -1 (p | c_h) resp. alpha = +-i (p | ab). So: p | c_h: sup|g^(1)| = 2v log p, g^(i) = 0;
p | ab: g^(1) = 0, sup|g^(i)| = 2v log p.
Proof. Here p >= 5 (3 divides s1 s2 for every primitive Pythagorean triple), p does not divide s1 s2, and p is odd, so
everything below is tame.
(i) *Good models of D and D''.* D'' := {e0 v''^2 = s1^2 t^4 - s2^2} with v'' = y2 t^2 is the curve of R2 written in
t (R2 = (1/t, y2)). Over C_p rescale y, v'' by sqrt(e0) (needed when p | e0, i.e. p | ab with v odd): both become
Y^2 = s1^2 - s2^2 t^4, V''^2 = s1^2 t^4 - s2^2 with good reduction (4 distinct unit roots). So zeta_D lies over the
Gauss point zeta_G of P^{1,an}_t, and so does zeta_{D''}; iota(zeta_G) = zeta_G.
(ii) *Reduction over zeta_G.* p | c_h: s1^2 = -s2^2 mod p and both quartics reduce to -s2^2 (1 + t^4); p | ab:
s1^2 = s2^2 mod p and they reduce to s1^2 (1 - t^4) and -s1^2 (1 - t^4) (`alg_checks.py` (2), (3)). So the fibre
product D~ x_{P^1} D~'' is reducible: two components C+-: v'' = +-y1 (p | c_h), V'' = +-i Y1 (p | ab), each
isomorphic to D~ by pr1 (genus 1), meeting over the 4 roots t_k of t^4 = -1 resp. t^4 = 1. The points x+, x- of Y^an
over zeta_G with residue curves C+, C- are the only points of Y^an of positive genus (genus count in (iv)).
tau1 (v'' -> -v'') swaps C+ and C-.
(iii) *The correspondence on C+ (review finding 3: identification of eps and sigma).* On C+, R2 = sigma(R1) with
sigma(t, y) = (1/t, y/t^2) (p | c_h) resp. (1/t, i y/t^2) (rescaled coordinates, p | ab); sigma is an automorphism of
D~ (`alg_checks.py`). Every automorphism of the genus-1 curve D~ is R -> alpha R + b with alpha in Aut(E~, O) = mu_4
(p >= 5, j = 1728 != 0 mod p). p | c_h: sigma is an involution with the 4 fixed points (+-1, +-y0); translations by
non-zero b have no fixed point, so alpha = -1 (eps = -1). p | ab: sigma^2 = (t, y) -> (t, -y), the hyperelliptic
involution R -> Q0 - R of D~ over P^1_t, so alpha^2 = -1 and alpha = +-i (sigma = [+-i] + b). Here alpha and [c]
both lie in the image of Z[i] = End(E) in End(E~), and deg of an element of Z[i] is its norm.
On C+: Q~_1 = (1 + c alpha) R1 + const, Q~_tau1 = (1 - c alpha) R1 + const, Q~_tau2 = (-1 + c alpha) R1 + const,
Q~_tau3 = (-1 - c alpha) R1 + const (tau1: R2 -> kappa - R2; tau2: R1 -> kappa - R1). So the mass of
Q_tau^* delta_zeta at x+ is d_tau^+ = N(1 + c alpha), N(1 - c alpha), N(1 - c alpha), N(1 + c alpha) (0 = constant,
which is then not a preimage of zeta at x+), and m_c := sum chi d_tau^+ = 2(N(1 + c alpha) - N(1 - c alpha))
= 8 Re(c alpha): c = 1, alpha = -1: m = -8; c = i, alpha = -1: 0; c = 1, alpha = +-i: 0; c = i, alpha = +-i: -+8
(`alg_checks.py` (5)). Since d_tau^+ + d_tau^- = deg Q_tau = deg Q_1 for every tau and Q_tau^{-1}(zeta) is contained in
{x+, x-}, (*) gives  Delta g_p = -2 m_c (delta_{x+} - delta_{x-}).
(iv) *The skeleton and its edge lengths (review finding 3: v vs v/2).* The 8 branch points of Y -> P^1 form 4 pairs
{b_k in D-branch locus, b'_k in D''-branch locus} around the t_k, |b_k - b'_k| = p^{-v}: t^4 = mu0^2 vs mu0^{-2} with
mu0^2 - mu0^{-2} = ab c_h/(s1 s2)^2 of valuation v, and |4 t^3| = 1. Over the open annulus
A_k = {p^{-v} < |t - t_k| < 1} (length v log p in P^{1,an}_t): s1^2 - s2^2 t^4 = (t - b_k) u(t) with u a unit with a
square root on the disc |t - t_k| < 1 (p odd), so D|A_k is ONE annulus mapping 2:1 by z -> z^2 (length (v/2) log p);
(t - b'_k)/(t - b_k) = 1 + (b_k - b'_k)/(t - b_k) has a square root on A_k, so D''|A_k = D|A_k over A_k and
Y|A_k = two annuli of length (v/2) log p, one ending at x+ and one at x-. Over the closed disc |t - t_k| <= p^{-v}
(rescaled: two branch points in distinct residue classes, one for each factor) the residue curve of Y is the
(Z/2)^2-cover of P^1 branched over {b~_k, b~'_k, oo} with inertia generated by the two factors and their product: genus 0
by Riemann-Hurwitz (2g - 2 = -8 + 6), connected, with 2 points over oo; smaller discs contain <= 1 branch point and add
nothing; discs around zeta_G with no branch point split completely. So the skeleton Sigma of Y^an is: x+, x-, joined by
4 paths, each = two annuli of length (v/2) log p through a genus-0 point of valence 2. Total edge length x+ to x-:
L = v log p. Check: genus = 1 + 1 + b_1(Sigma) = 2 + (4 - 2 + 1) = 5 = g(Y). So heights.md F8(a) "4 edges of length v
(each two annuli of modulus v/2)" is correct.
(v) *Vertex values.* On Sigma, g_p is linear on edges with Delta g = -sum of outgoing slopes; by (iii) the only masses
are -2m at x+ and +2m at x- (m = m_c). The 4 edges join the same two vertices and have equal length L, so they carry
equal outgoing slopes s at x+, and Delta g(x+) = -4s = -2m gives s = m/2, so g(x-) - g(x+) = mL/2;
by (F1) g(x-) = -g(x+), so g(x+) = -mL/4. Off Sigma, Y^an - Sigma is a disjoint union of open discs on which g is
harmonic and bounded, hence constant (S4(b)); so sup|g_p| = |g(x+)| = |m| v log p / 4. QED.
Sign bookkeeping cross-check: with |m| = 8 this is 2 v log p, the value sampled in heights.md E2-E4 (100 (fibre, prime)
pairs) and every lindep value in review_r3c 3a lies in [-2v log p, 2v log p] (e.g. 2+i cubic point, c = 1:
-(8/3) log 5 with v_5(c_h) = 2, bound 4 log 5; 2+i quadratic, c = i: -2 log 7, v_7(ab) = 1, attained extreme; 4+i:
2 log 7 - 2 log 23, both extremes; 7+4i: 2 log 23 - 2 log 89 and -(8/3)(log 5 + log 13)).


## Quantitative check of Theorem 3's skeleton (computed, `global2/predict_skeleton.py`, `.log`)
Prediction from Theorem 3 for a point y over t in a number field: g_p(y) = sgn * max(0, 2v - 2a) log p, where
a = depth of t into the annulus A_k (a = v_P(t^4 - mu0^{+-2}), capped at v) and sgn = +1 on C+ (w = +(s1^2 - s2^2 t^4)
mod P for p | c_h; w = +i (s1^2 - s2^2 t^4) mod P for p | ab), -1 on C-. Averaged over the 12 embeddings of the
degree-12 field of the informative cubic point and compared with the exact lindep values of global2.py:
| fibre | p (v) | predicted avg g_p | lindep (global heights) |
|---|---|---|---|
| 8+3i | 73 \| c_h (2), c = 1 | -(8/3) log 73 | -(8/3) log 73 |
| 8+3i | 7, 103 \| ab (1, 1), c = i | -2 log 7 + 2 log 103 | 2 log 103 - 2 log 7 |
| 16+i | 257 \| c_h (2), c = 1 | -(8/3) log 257 | -(8/3) log 257 |
| 16+i | 7, 41, 223 \| ab, c = i | 2 log 7 + 2 log 41 - 2 log 223 | same |
| 4+3i | 5 \| c_h (**4**), c = 1 | -(16/3) log 5 | -(16/3) log 5 |
| 4+3i | 17, 31 \| ab (1, 1), c = i | -2 log 17 + 2 log 31 | same |
| 2+i | 5 \| c_h (2), c = 1; 7 \| ab, c = i | -(8/3) log 5; +2 log 7 | review_r3c 3a: same |
| 4+i | 17 \| c_h (2); 7, 23 \| ab | -(8/3) log 17; -2 log 7 + 2 log 23 | review_r3c 3a: same |
| 7+4i | 5, 13 \| c_h (2, 2); 23, 89 \| ab | -(8/3)(log 5 + log 13); -2 log 23 + 2 log 89 | review_r3c 3a: same |
(last three rows: `global2/predict_review.py`, `.log`, on the reviewer's own cubic points regenerated by the same
recipe). All 12 agree exactly, signs included. The v = 4 case separates the edge lengths: with edges of length (v/2) log p the
vertex value would be v log p and the prediction -(8/3) log 5, not the observed -(16/3) log 5. (All points here have
depth a = 0 except two points of depth 1 on 4+i, whose contributions +-2 log 17 cancel, so the interior of the
annuli is not really tested; the c = i sign convention, C+ <-> +, is the same at all 5
primes, i.e. alpha = +i on C+ in Theorem 3(iii).)

## Standard facts used (S1-S4) and references
[rev010_A MUST-1, applied by INT010; it replaces the CITATIONS note of 14:00 UTC and its "Not checked: ..." sentence]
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

S1. Neron local heights: existence, continuity on E(C_v) - O, log singularity -2 log|z| at O (PARI normalisation),
    invariance under extension of the base field (normalised absolute values), decomposition hhat = sum_v n_v lambda_v
    /[K:Q], and for good reduction lambda_v = log max(1, |x'|_v) + const in a good model. [Silverman, Advanced
    Topics in the Arithmetic of Elliptic Curves (GTM 151), Ch. VI: Thm 1.1 (existence), Thm 2.1 (decomposition),
    Thm 4.1 (good reduction formula); Silverman normalises lambda as half of ours.]
S2. Potential theory on Berkovich curves over C_p [Thuillier, These Rennes 2005; Baker-Rumely, Potential theory and
    dynamics on the Berkovich projective line, AMS SURV 159 (2010) for P^1]: (a) a Laplacian Delta on continuous
    functions that are piecewise linear on a skeleton up to retraction, Delta f = -(sum of outgoing slopes) at
    vertices; (b) Poincare-Lelong: Delta log|f| = sum_{poles} delta - sum_{zeros} delta; (c) on P^1, Delta log max(1,|x|)
    = delta_oo - delta_Gauss; (d) pull-back: Delta (u o phi) = phi^* Delta u for a finite morphism phi of curves,
    phi^* delta_y = sum_{phi(x) = y} deg_x(phi) delta_x; (e) maximum principle: a harmonic function on a compact
    connected curve is constant, and a bounded harmonic function on an open disc that extends continuously to its
    boundary point is constant.
S3. Models and reduction [Bosch-Lutkebohmert; Bosch-Lutkebohmert-Raynaud reduced fibre theorem; Baker-Payne-Rabinoff,
    "On the structure of non-archimedean analytic curves" (2013); Amini-Baker-Brugalle-Rabinoff, "Lifting harmonic
    morphisms I" (2015), Sec. 2]: (a) for a normal model with reduced special fibre, the points reducing to generic
    points of components are the Shilov points, others reduce to closed points; images of type-II points under finite
    morphisms are type II; (b) existence of such a model after finite base change dominating cal-E x cal-E via the
    closure; (c) morphisms of the generic fibre between abelian schemes/sections extend (Neron mapping property);
    (d) the local degree of a finite morphism at a type-II point equals the degree of the induced map of residue curves
    (residue fields of type-II points over C_p are stable, value groups equal).
S4. Skeleta [Baker-Payne-Rabinoff]: (a) a curve with good reduction has exactly one point of positive genus;
    (b) for a skeleton Sigma (containing all points of positive genus, with b_1(Sigma) + sum of genera = g), Y^an - Sigma
    is a disjoint union of open discs. Tame Kummer covers of annuli and discs (p odd): elementary.
