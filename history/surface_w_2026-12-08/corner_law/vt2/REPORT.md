> Integrator's note (INT010, release 0.10.0; written with Claude, an AI model): the report `push2_vt2.md` of the research of 7–8 December 2026, copied from the conductor's reports folder (sha256 dd9c8e45e2ccbcb6…) with only the machine paths of the workspace written `<workspace>/`; the work folder it names is this folder. It is the authors' account, tier D, not read by a person; where it and `LEDGER.md` (section "The surface W") differ, `LEDGER.md` is right.

# Push 2, prompt 4 (push2_vt2): level-2 (quartic) descent and Brauer elements on the twist V_T, T = (p,1,1,1)

Written with Claude (an AI model). Tier D: no person has read any of this. No claim of novelty. Nothing sent, pushed or
committed. Work folder: `<workspace>/next/push2/vt2/`. Times UTC. Verdict at the top (updated as work proceeds).

## Verdict (written 03:31 UTC, revised 03:37)
**No obstruction at level 2.** For T = (5233, 1, 1, 1) the level-2 (quartic, [4]-Kummer) descent on the twist V_T is
NOT obstructed: the global level-2 tuple
    u = (u_a, u_b, u_d, u_e) = (16481 * 21569, 1, 16481, 16481)
lies in the level-2 local image at every place -- explicitly (an l-adic magic square of squares with all eight line
sums checked, or a smooth F_l-point lifted by Hensel) at 2, infinity, 5233, 16481, 21569 and every prime l <= 10^4;
for l = +-1 (mod 8) up to 4*10^5 by points on the genus-5 curve C5; for l = +-3 (mod 8) by the trivial square; and
beyond 4*10^5 by a Weil bound on a genus-25 cover of C5 (a hand argument by an AI model). The same holds for the
other family primes tried: 3761, 12377 (= 9 mod 16), and 27409 (the first family prime with ord_p(2) odd).
So the route "level-2 descent / quaternion algebras (p, u_k), (q, u_k) on V_T" is dead for these p (kill test met),
and it is dead as a uniform route: 5233 is in the family and is not obstructed, so no level-2 argument can give the
corner law for the whole family. In all four primes computed the one new local condition (at p itself) is balanced by
one helper prime; that this always happens is a heuristic (statement (H) below), not proved.
- **What level 2 adds (Finding 1, "level-2 L2", proof sketch + 65 primes):** at p = 1 (mod 16) every point of
  V_T(Q_p) has u_d u_b = u_e u_b = (2/p)_8 (square class at p); at p = 9 (mod 16) nothing (the two sign variants of a
  circle differ by the class of 2 + sqrt2 = c(zeta_8), a non-square there). For 5233 ((2/5233)_8 = -1) this forces
  (p, u_d u_b)_p = (p, u_e u_b)_p = -1, and Hilbert reciprocity then needs a helper prime q with (p/q) = -1 dividing
  u_d u_b to an odd power: q = 16481 (= 1 mod 16, (2/q)_4 = -1) does it.
- The level-2 classes are not determined by the level-1 data (new condition at p; new Legendre conditions at small
  l = +-1 mod 16), but every local level-2 law found has the same shape as a level-1 law (the 2-adic image and the
  valuation patterns at l = 5 mod 8 are literally the level-1 sets), and helpers absorb them.
- Exact definitions, ambiguity group G2 = <2> (and <2, p> for u_a if pi is not fixed), tables, the global step and
  candidate statements are below. Tier D throughout: nobody has read this; L2' and the Weil step are hand arguments
  by an AI model; found local images are lower bounds (each tuple has an explicit point).

## Log
- 02:49 read the brief; 02:50-02:56 read `reports/push_corner.md`, `next/push2/IDEAS.md`, `odd_point.py`, `sel_check.py`,
  `circimg.py`, `verify_all.py`, `c5.py`, `tcheck.py`.
- 02:57-03:00 level-2 map and image at p (Finding 1); 03:00-03:14 images at other places, first global searches
  (none with small pools); 03:15-03:20 constructive search, first verified tuple; 03:20-03:35 large-l step (C5 to
  4*10^5, Weil), primes 27409, 3761, 12377, independent check, level 3 at p, extension of the check to 5*10^4.
- Note: times in section headers are when the section was written (UTC, from `date -u`).

## Definitions used (02:59)
- Points of V with centre e = 1; circle pairs (x, y): a = (z2, z8), b = (z4, z6), d = (z9, z1), e = (z7, z3);
  eta = ((x+y) + i(y-x))/2, c(eta) = 2 + x + y.
- **Twist V^(T), T = (p,1,1,1) taken EXACTLY in Q*/Q*^2**: c_a in p Q*^2, c_b, c_d, c_e in Q*^2. Every point whose classes
  are T modulo <squares, 2> is carried into V^(T) by sign changes x -> -x of single roots (they multiply c_k by 2 modulo
  squares), so nothing is lost. The normalisation matters at level 2: at a place where 2 is a square the local
  points of V^(T) include both sign variants, and their level-2 classes differ by the class of c(zeta_8) = 2 + sqrt 2.
- **Level-2 classes.** For k = b, d, e: eta_k = mu_k^2 with mu_k = (1 + eta_k)/w_k, w_k = sqrt(c_k) (rational on V^(T)), and
  u_k := c(mu_k) = 2 + w_k. For k = a: fix pi = X + iY, X^2 + Y^2 = p (X odd); eta' = eta_a conj(pi)^2/p has
  c(eta') = c_a p mod squares, and u_a := 2 + sqrt(c(eta')), c(eta') = 2 + 2(Re_a (X^2-Y^2) + 2 Im_a X Y)/p.
- **Ambiguity group G2.** mu -> -mu leaves u; mu -> i mu (the sign change eta -> -eta, i.e. (x,y) -> (-x,-y), which
  preserves T) multiplies u by c(i) = 2; changing pi to conj(pi) multiplies u_a by p; pi -> unit * pi is eta' -> -eta'
  (u_a times 2). So u_b, u_d, u_e are well defined in Q*/<Q*^2, 2>, and u_a in Q*/<Q*^2, 2> once pi is fixed (in
  Q*/<Q*^2, 2, p> if not). G2 = <2> for u_b, u_d, u_e and <2, p> for u_a. The u_k are positive norms from Q(i), so
  globally they are squarefree products of primes = 1 mod 4 (modulo <2>). The quaternion algebras (p, u_k) are
  insensitive to G2 since (p, 2)_v = (p, p)_v = 1 for p = 1 mod 8.
- Local classes in Q_v*/<squares, 2>: odd l = 1, 7 mod 8: 'p' (odd valuation) and 'e' (non-residue unit part);
  l = 3, 5 mod 8: valuation parity only; l = 2: odd part mod 8 (a norm: 1 or 5). At p itself 2 is a square.
- Code: `vt2/lev2.py` (classes, normalisation, level-2 map, eight line sums), `vt2/img_p.py` (image at p).

## Finding 1 (02:59): the level-2 image at p ("level-2 L2") -- a condition exactly when p = 1 (mod 16)
`img_p.py`, `scan_p.py` -> `scan_p_6000.txt`: split-model points at p (a1 in p * square * p^2k, b1 a square,
|v(b1)| > |v(a1)|, which is all of V^(T)(Q_p) by L1/L2), each rebuilt as a p-adic magic square of squares (eight line
sums to O(p^48)), level-2 classes computed; ~160-250 points per prime, 0 failures; all 65 primes p = 1 mod 8 with
(2/p)_4 = 1 below 6000.
- p = 9 (mod 16): 64 tuples: u_a, u_b free, u_d, u_e free subject to v_p(u_b) = v_p(u_d) = v_p(u_e) mod 2. No condition
  beyond valuations (the two sign variants of each pair differ by the class of zeta_8, a non-square when p = 9 mod 16).
- p = 1 (mod 16): exactly 16 tuples: u_a, u_b free and **u_d = u_e = u_b * (2/p)_8** (in Q_p*/squares). So
  (p, u_d u_b)_p = (p, u_e u_b)_p = (2/p)_8 and (p, u_d u_e)_p = 1.
  Checked on every such p < 6000 (33 primes): (2/p)_8 = -1 <-> u_d u_b = e, (2/p)_8 = +1 <-> u_d u_b = 1, no exception.
  For p = 5233 (= 1 mod 16, (2/5233)_8 = -1): u_d u_b and u_e u_b are forced to be non-residues at 5233.
  (Heuristic reason: on the odd pattern u_b ~ sqrt(b1) and u_d ~ 2^{1/4} zeta sqrt(b1)/... with the leading terms of L2;
  the factor is a fourth root of 2 times an 8th root of unity, whose square class is (2/p)_8 when zeta_8 is a square.)

## Finding 2 (03:14): level-2 local images at the other places (p = 5233), and their shape
`img_l.py` (three l-adic samplers: split model, the six circle charts, Lucas coordinates s_d, s_e with valuations
down to -12; every point rebuilt, eight line sums checked), `fl_img.py` (all smooth F_l-points, Hensel), `build_images.py`
-> `images_5233_260.json/.txt` (2 and all primes <= 260). Found images are lower bounds (each tuple has an explicit point).
- **2-adic**: {(1,1,1,1), (1,1,5,5), (5,5,1,5), (5,5,5,1)} (odd parts mod 8) -- the same set as the LEVEL-1 2-adic image of
  push_corner. For global u (norms, odd parts = 1 mod 4): n5(u_a) = n5(u_b) and n5(u_b)+n5(u_d)+n5(u_e) = 0 (mod 2),
  n5 = number of primes = 5 mod 8.
- **l = 5 (mod 8)** (5, 13, 29, 37, 101, 157 sampled hard): valuation patterns {0000, 0001, 0010, 1101, 1110, 1111} -- the same
  set as the level-1 patterns at p = 5 mod 8 (push_corner). In particular v_l(u_a) = v_l(u_b) mod 2 ("level-2 L1").
- **l = 3 (mod 8)**: units only (no poles at l = 3 mod 4), classes trivial.
- **l = 7 (mod 8)**: units only. Full (16 tuples) at l = 7 mod 16 (the two sign variants of a pair differ by the class of
  2 + sqrt 2, a non-square there). At l = 15 mod 16 restricted for small l: 31, 47, 127: {1e1e, 1ee1, e111}; 79: {1111,
  ee1e, eee1} (the level-1 image of the inert primes 7, 31, 47, shifted in u_a); 191, 223, 271, 367, 463: 4-7 tuples;
  383, 479, 607 and most l in [1000, 3000]: 15-16 tuples (`rel_scan_5233_7mod8.txt`, `dist_5233_15.txt`), but with very
  uneven counts: when (p/l) = 1 the three tuples of the "level-1 pattern" carry most points.
- **l = 1 (mod 8)**: rich at l = 9 mod 16 (48-80 tuples incl. valuations), restricted at l = 1 mod 16 (16-32).
- **At p**: Finding 1.
So the level-2 local conditions repeat the level-1 ones (2-adic set, patterns at 5 mod 8, inert images), with one new
condition at p (Finding 1) when p = 1 mod 16.

## Hilbert-symbol (Brauer) reading (03:14)
For any global u_k, prod_v (p, u_k)_v = 1 is automatic (quadratic reciprocity). (p, u)_v = 1 wherever p is a local
square (2, infinity, (p/l) = 1); at l with (p/l) = -1, (p, u)_l = (-1)^{v_l(u)}; at p, (p, u)_p = chi_p(unit part).
Finding 1 forces (p, u_d u_b)_p = (p, u_e u_b)_p = (2/p)_8 = -1 for p = 5233. This is NOT an obstruction by itself:
the local images contain points with v_l(u_d u_b) odd at helper primes with (p/l) = -1: patterns 0010, 1101 at
l = 5 mod 8 (e.g. l = 5, 13) and (p,1,p,p) at l = 1 mod 8 (e.g. l = 17, 97, 193). So the algebras A = (p, u_d u_b),
(p, u_e u_b) can be compensated by a helper prime; whether a full global tuple exists is the global step (Finding 3).

## Finding 3 (03:20): the global step for p = 5233 -- an explicit global level-2 tuple in every local image checked
Search (`cand_search2.py` on `images_5233_700.json`, shape u = (q r, 1, q, q), q, r primes = 1 mod 8, (q/p) = -1):
the first candidates passing 2, p and every l <= 700 and having explicit points at q and r:
(16481*21569, 1, 16481, 16481), (16481*28433, ...), (16481*41969, ...). (Smaller pools fail: a simulated-annealing
search over all supports in the primes = 1 mod 4 below 260 (`sa_search.py`) found none; the local images at the small
primes l = 15 mod 16 (31, 47, 79, 127, ...) and l = 1 mod 16 impose many Legendre conditions, which need large q, r.)
**Verification** (`check_u.py 5233 355478689,1,16481,16481 10000` -> `check_u1_10000.txt`, json with every witness):
target = the local class tuple of u at each place; witnesses: 2-adic point (circle chart), the split-model image at
p (target (1,1,e,e)), split-model l-adic points at q = 16481 (target (p,1,p,p)) and r = 21569 (target (p,1,1,1)), and a
smooth F_l-point (Hensel) or an l-adic sampled point at every other prime l <= 10,000. **1,231 places, 467 non-trivial
targets, 0 without a witness.** At infinity the trivial square has all u_k > 0. (The second candidate,
(16481*28433, 1, 16481, 16481), fails at l = 769 -- found image only, so not necessarily impossible; not pursued.)
Why the shape (x, 1, y, y): u_b = 1 and u_d = u_e make the targets at the large primes lie on the genus-5 curve C5 of
push_corner (pair b = (1,1), pairs d = e), which is what Finding 4 uses for l > 10^4.

## Finding 4 (03:22): every l > 10^4 -- the genus-5 curve C5 at level 2, computation to 4*10^5 and a Weil bound
For the global tuple u = (q r, 1, q, q) (q = 16481, r = 21569) the target at a prime l not dividing 2 p q r is
((qr/l), 1, (q/l), (q/l)) (l = +-1 mod 8) or (1,1,1,1) mod <squares, 2> (l = +-3 mod 8).
- l = +-3 (mod 8): the trivial square (or its sign variant z2 -> -z2 when (p/l) = -1) lies in V^(T)(Q_l) (c_a = 4 or 2
  lies in p Q_l*^2, c_b = c_d = c_e = 4), u_b = u_d = u_e = 4 and u_a = 2 + 2X/sqrt(p) or 2 + (X+Y) sqrt(2/p), a unit
  unless l | Y (X - Y); so the target is met for every such l > 79 (and l <= 10^4 is checked anyway).
- l = +-1 (mod 8): the curve C5 of push_corner (entries 1+x, 1-2x, 1+x / 1, 1, 1 / 1-x, 1+2x, 1-x) has pair b = (1,1)
  (u_b = 4) and pairs d = e, so it carries level-2 tuples (chi(u_a), 1, chi(u_d), chi(u_d)) -- exactly the shape of the
  targets. `c5_lev2.py` -> `c5_lev2_5233_3000_400000.txt`: **for every prime l = +-1 (mod 8) with 3000 <= l <= 400,000
  (16,683 primes) all four (chi(u_a), chi(u_d)) occur at smooth F_l-points of C5 lying in V^(T)** (Hensel lifts:
  all roots simple units, c's and u's units). Below 3000 the last prime missing a combination is 1327 (covered by
  Finding 3's direct check to 10^4).
- **Weil bound for l > 4*10^5** (hand argument by an AI model; tier D). D1 := the cover of C5 adjoining w_a = sqrt(c(eta'))
  and w_d = sqrt(c_d) (the points of C5 in V^(T)). On C5 (genus 5; 8 points over x = infinity, each with e = 2 over the
  x-line) the functions c_a, c(eta'), c_d have valuation -1 at each of the 8 points over infinity (leading coefficients
  sqrt2(+-1 +- i)-type; for c(eta') the leading coefficient vanishes mod l only if l | 2p^2, computed) and even
  valuation elsewhere (c = N(1+eta) has divisor 2[eta=-1] - [inf+] - [inf-] on the conic). So D1 -> C5 is a
  (Z/2)^2-cover branched exactly at those 8 points (the sub-cover sqrt(c_a c_d p) is etale): 2g(D1) - 2 = 4*8 + 16,
  g(D1) = 25. On D1, u_a = 2 + w_a and u_d = 2 + w_d have valuation -1 at the 16 points over infinity and even
  valuation elsewhere (u = c(mu) = N(1 + mu), double zeros at mu = -1), so y^2 = u_a and y^2 = u_d have genus 57 and
  y^2 = u_a u_d is an etale double cover (genus 49). With Bad = points over x in {+-1, +-1/2, 0, infinity, x0}
  (x0 = 2XY(X^2-Y^2)/p^2, where eta' = +-1), |Bad| <= 336, the number of good points of D1(F_l) with prescribed
  (chi(u_a), chi(u_d)) is >= (l + 1 - 50 sqrt l - 7|Bad| - 3*164 sqrt l)/4 > 0 for l > 298,500, provided D1 and the
  three double covers are geometrically irreducible over F_l. Irreducibility: u_a, u_d, c_a/p, c_d have odd valuation at
  the points over infinity (so are never constant x square); for u_a u_d and c_a c_d / p (even divisors) a non-trivial
  2-torsion divisor class survives reduction at every good l (prime-to-l torsion injects), and it is non-trivial over
  Q-bar because both values of chi(u_a u_d) (resp. chi(c_a c_d p)) occur at the good primes of the scan.
  Special primes where x0 meets 0, +-1, +-1/2 mod l: 2, 3, 5, 7, 13, 61, 79, 4127, 6143, 364069 (= 5 mod 8, covered by
  the l = +-3 mod 8 argument), 32560369 (= 1 mod 8; checked directly: all four combinations found,
  `c5_lev2_5233_special.txt`).
**Conclusion for p = 5233 (tier D).** The global level-2 tuple u = (16481*21569, 1, 16481, 16481) lies in the level-2
local image of V^(T), T = (5233,1,1,1), at every place of Q: explicitly at 2, infinity, 5233, 16481, 21569 and all
l <= 10^4 (Finding 3), by C5 points for l = +-1 mod 8 up to 4*10^5, by the trivial square for l = +-3 mod 8, and by the
Weil bound above beyond 4*10^5. So the level-2 descent (the [4]-covers of the four circles) does not obstruct T, and the
quaternion algebras (p, u_k), (q, u_k) give no Brauer-Manin obstruction on this twist either (every algebra of the form
(c, u_k), c in Q*, is evaluated by the global class u_k at an adelic point of the level-2 cover with these classes,
and reciprocity then holds automatically).

## Finding 5 (03:24): the prime with ord_p(2) odd -- p = 27409
Family members (p = 1 mod 8, (2/p)_4 = 1, (p/7) = (p/23) = (p/31) = (p/47) = 1) below 4*10^5: 246; the first with
ord_p(2) odd is **p = 27409** (= 1 mod 16, ord = 571; then 36457, 40009, ...). Level-2 image at p (`img_p.py 27409`):
16 tuples, u_a, u_b free, **u_d = u_e = u_b** (Finding 1 with (2/p)_8 = +1). So at such p even the condition at p is
"trivial-looking"; still u = (x, 1, 1, 1) is excluded by the small primes (no q = 1 candidate passes the found images
at l <= 700). Global step (`cand_search3.py`, shape (q r, 1, q, q), now (q/p) = +1): **u = (12553*25673, 1, 25673, 25673)**;
`check_u.py` -> `check_u_27409_10000.txt`: explicit witnesses at 2, 27409, 12553, 25673 and all l <= 10^4 (1,232
places, 456 non-trivial targets, 0 missing). C5 (`c5_lev2_27409_7_400000.txt`): all four (chi(u_a), chi(u_d)) at every
l = +-1 mod 8 in (1489, 4*10^5]; special primes for p = 27409 (where x0 = 2XY(X^2-Y^2)/p^2, pi = 105 + 128i, meets the
branch values): 2, 3, 5, 7, 13, 23, 103, 233, 313, 21521, 68869477 (= 5 mod 8: trivial-square argument), 607203361
(= 1 mod 8; checked directly, `c5_lev2_27409_special.txt`). With the same Weil bound as Finding 4: **no level-2
obstruction for T = (27409, 1, 1, 1)** (tier D).

## Lemma (level-2 L2), proof sketch (03:24)
Split model at p (p = 1 mod 8, (2/p)_4 = 1, T = (p,1,1,1)): alpha'/e -> (a1, 1/a1), beta'/e -> (b1, 1/b1), b1 = beta^2,
a1 in p Q_p*^2, |v(b1)| > |v(a1)| (L1, L2). Then s_k = Im eta_k^2 -> (x_k^2 - x_k^-2)/(2 iota), and for v(b1) > 0:
s_d ~ -b1^-2/(4 iota), s_e ~ +b1^-2/(4 iota), so z1 ~ zeta_8/(2 beta^2) with zeta_8^2 = iota, z9 ~ +-iota z1, and
c_d = 2 + z9 + z1 ~ z1 (1 +- iota) = sqrt2 * {1 or iota}/(2 beta^2) (up to sign). Hence w_d = sqrt(c_d) has
valuation -v(beta) and u_d = 2 + w_d ~ w_d is in the class of 2^{1/4} * sqrt(eps) * beta (eps in {+-1, +-iota},
sqrt2 a square); u_b = 2 + (1 + b1)/beta = (1 + beta)^2/beta is in the class of beta. So
    u_d u_b = u_e u_b = 2^{1/4} * xi  in Q_p*/Q_p*^2,  xi in {1, zeta_8} (which one depends on the sign variant),
the class of 2^{1/4} is (2/p)_8 (all fourth roots of 2 have one class since iota is a square), and the class of zeta_8
is trivial iff p = 1 mod 16. The other sign cases (v(b1) < 0, and X -> 1/X, Y -> 1/Y) are the same computation.
Checked on all 65 primes p = 1 mod 8 with (2/p)_4 = 1 below 6000 (Finding 1), 0 exceptions.

## Candidate statements (LaTeX; tier D)
\begin{itemize}
\item[\textbf{(L2$'$)}] Let $p\equiv 1 \pmod 8$ with $2$ a quartic residue mod $p$, $T=(p,1,1,1)$, and let
$V^{(T)}$ be the twist $c(\eta_a)\in pQ^{\times 2}$, $c(\eta_b),c(\eta_d),c(\eta_e)\in Q^{\times 2}$. For
$k\in\{b,d,e\}$ put $u_k=2+\sqrt{c(\eta_k)}$ and $u_a=2+\sqrt{c(\eta_a\bar\pi^2/p)}$ ($\pi\bar\pi=p$). If
$p\equiv 1\pmod{16}$ then every $P\in V^{(T)}(\mathbb{Q}_p)$ satisfies
$u_d u_b\equiv u_e u_b \equiv \left(\tfrac{2}{p}\right)_8 \pmod{\mathbb{Q}_p^{\times 2}}$ (as a Legendre class); if
$p\equiv 9\pmod{16}$ the level-2 image at $p$ is everything allowed by $v_p(u_b)\equiv v_p(u_d)\equiv v_p(u_e)\pmod 2$.
(Proof sketch above; computed for all such $p<6000$.)
\item[\textbf{(N)}] For $p\in\{3761, 5233, 12377, 27409\}$ the level-2 Selmer set of $V^{(T)}$ (global
$u\in(\mathbb{Q}^\times/\langle\mathbb{Q}^{\times2},2\rangle)^4$ lying in the level-2 local image at every place) is
non-empty; it contains $(1289\cdot 89513,1,89513,89513)$, $(16481\cdot 21569,\,1,\,16481,\,16481)$,
$(769\cdot 4937,1,769,769)$, resp. $(12553\cdot 25673,\,1,\,25673,\,25673)$.
Hypotheses used: explicit local points at $2$, $p$, the primes of $u$ and all $\ell\le 10^4$; points on $C_5$ for
$\ell\equiv\pm1\ (8)$, $\ell\le 4\cdot 10^5$; the trivial square for $\ell\equiv\pm3\ (8)$; a Weil bound (genus 25
curve $D_1$, double covers of genus $\le 57$) for $\ell>4\cdot10^5$, with the irreducibility argument of Finding 4.
\item[\textbf{(H)}] (Heuristic, not proved.) For every $p$ in the family the level-2 Selmer set of $V^{(T)}$ is
non-empty: the only new local condition is (L2$'$) at $p$, and it is always balanced by a helper prime
$q\equiv1\pmod 8$ in $u_d=u_e$ with $(q/p)=(2/q)_4=(2/p)_8$ (for $p\equiv 9\pmod{16}$ any sign works), plus a second
prime $r$ in $u_a$ to meet the Legendre conditions at the small primes $\ell\equiv\pm1\pmod{16}$. Observed helpers:
$p=5233$: $q=16481$ ($(q/p)=(2/q)_4=-1$); $3761$: $q=89513$ ($-1,-1$); $12377$: $q=769$ ($-1,-1$); $27409$: $q=25673$
($+1,+1$). The condition $(2/q)_4=(p/q)$ is L2 at $q$ (the split-model points at $q$ with $v_q(u_d u_b)$ odd need
$\lambda_q a_1$ to be a square with $a_1$ in the class of $p$ at $q$). Such $q$ exist in positive density
(Chebotarev in $\mathbb{Q}(\zeta_8,2^{1/4})$ and $\mathbb{Q}(\sqrt p)$, linearly disjoint).
\end{itemize}

## Check of the level-2 map by an independent implementation (03:25)
`indep_check.py`: Gaussian arithmetic over Q_l, eta_k from the roots, mu = (1 + eta)/sqrt(N(1 + eta)) with mu^2 = eta
checked to precision, u = N(1 + mu); for pair a, eta' = eta_a conj(pi)^2/p with c(eta') = c_a p (mod squares) checked.
On 912 random l-adic points at l = 2, 5, 7, 13, 17, 31, 41, 73, 97 and 72 points at l = p = 5233 (all with their
eight line sums checked), the level-2 tuples agree with `lev2.level2` in every case (0 disagreements).

## Finding 6 (03:27): the smallest family prime p = 3761 -- same outcome
(2/3761)_8 = -1, 3761 = 1 mod 16 (so the condition at p is as for 5233). Images to 700 (`images_3761_700.json`),
search with q also required to have (2/q)_4 = -1 (`cand_search3.py ... lam` -> `cand3_3761_lam.txt`):
**u = (1289*89513, 1, 89513, 89513)**; `check_u_3761_10000.txt`: witnesses at 2, 3761, 1289, 89513 and all l <= 10^4
(1,230 places, 460 non-trivial targets, 0 missing). C5 (`c5_lev2_3761_7_400000.txt`): all four combinations at every
l = +-1 mod 8 in (1423, 4*10^5]. Special primes (pi = 25 + 56i): 2, 3, 5, 7, 13, 17, 31, 47, 109, 113, 65269 and
1628917 (both = 5 mod 8). So no level-2 obstruction for T = (3761,1,1,1) either (tier D, same Weil step).

## Numerical sanity check of the Weil step (03:27)
`weil_check.py`: exact counts over F_l of the affine good points of D1 (all signs of the roots and of w_a, w_d) and of
the character sums of u_a, u_d, u_a u_d. l = 10007, 10009, 49999: #D1 = 8576, 8832, 49072 (|#D1 - l| well inside
50 sqrt l); character sums 0, 0, 0 at 10007 and 10009 (l = 7, 9 mod 16: the two sign variants of a pair differ by the
non-square class of 2 + sqrt2, so the sums cancel exactly) and 1104, -3160, 1112 at 49999 (l = 15 mod 16), far
inside 164 sqrt l = 36,671. Consistent with the genus bounds (this does not prove them).

## Finding 7 (03:31): p = 12377 (= 9 mod 16) and the helper primes up to 2000
- p = 12377 (= 9 mod 16; no level-2 condition at p, 64 tuples there): with q required to satisfy (q/p) = -1 and
  (2/q)_4 = -1 (`cand_search4.py` -> `cand4_12377_lam.txt`): **u = (769*4937, 1, 769, 769)**; `check_u_12377_10000.txt`:
  witnesses at 2, 12377, 769, 4937 and all l <= 10^4 (1,230 places, 453 non-trivial targets, 0 missing). C5: all four
  combinations at every l = +-1 mod 8 in (1489, 4*10^5]; special primes 2, 3, 5, 7, 13, 17, 31, 37, 71, 223, 229, 439,
  23833 (all <= 4*10^5 or = 5 mod 8) and 104443249 (= 1 mod 8; checked directly, `c5_lev2_12377_special.txt`).
  (With (q/p) = +1 and (2/q)_4 = -1 no candidate was found in the range: at a helper q with (p/q) = +1 the split-model
  points with v(u_d u_b) odd need (2/q)_4 = +1 instead -- consistent with L2 at q.)
- Step 2 of the brief, helper primes l <= 2000 (l = +-1 mod 8, (p/l) = -1, the places that needed explicit points in
  push_corner), p = 5233: images <= 700 in `images_5233_700.txt` (unit and valuation parts); for 700 < l <= 2000
  (`dist_5233_700_2000.txt`, 150,000 random (s_d, s_e) each) **all 43 such l show all 16 unit tuples**. The incomplete
  found images in that range are at l = +-1 mod 16 with (p/l) = +1 (12-15 of 16 found; lower bounds).

## Prior art searched (03:31)
Searched (web): "magic square of squares Brauer-Manin obstruction descent"; "second descent Kummer map circle group
x^2+y^2=1 quartic residue symbol"; "octic residue symbol (2/p)_8 p = 1 mod 16 second 2-descent Barrucand Cohn";
"Brauer-Manin obstruction twists of torsors surface of general type ramified covers descent". Found: Auel-Singer,
"The algebraic geometry of 3x3 magic squares of squares", arXiv:2609.09351 (Sept 2026) -- they note that the
resolution is simply connected, so any etale input for an etale Brauer-Manin obstruction on the open part must come
from covers ramified along the complement, and they suggest computing the Brauer group as a possible route; they do
not compute twists, Kummer/circle classes or local images (as read by a fetch of the first 100,000 characters).
Ramified-cover Brauer-Manin: Schlank arXiv:0911.5728; Demeio, ANT 20:3 (2026) "Ramified descent and transcendental
Brauer-Manin obstruction"; arXiv:2006.11699 (ramified etale-Brauer obstruction). Second descents with octic symbols
for p = 1 mod 8 (congruent-number-type curves): arXiv:1110.5959, math/0202311; octic reciprocity (Hudson-Williams;
Z.-H. Sun arXiv:1108.3027). Nothing found that computes level-2 classes on twists of the magic-square surface. No
claim of novelty is made: the level-2 classes are the standard [4]-Kummer (second) descent of the circle group.

## Finding 8 (03:32, exploratory): level 3 at p follows the same pattern
`lev3_p.py` -> `lev3_p.txt`: on the level-2 twist U = (1,1,1,1) (all u_k squares; allowed at p by L2' when
(2/p)_8 = +1), level-3 classes v_k = c(nu_k) = 2 + sqrt(u_k), nu_k^2 = mu_k, over split-model points at p (eight line
sums checked, all sign variants). 13 primes p = 1 mod 16 with (2/p)_8 = 1 below 4600:
- p = 1 (mod 32): exactly 16 tuples and **v_d v_b = v_e v_b = (2/p)_16** (257, 2113, 2593, 4513: +1; 1217, 1249, 4481: -1);
- p = 17 (mod 32): 64 tuples, no condition (337, 881, 1553, 1777, 2833, 4049).
So the tower of descents by the circle classes has, at level n, exactly one new condition at p: the class of
2^{1/2^n} (i.e. (2/p)_{2^{n+1}}) on u_d u_b and u_e u_b, present only when p = 1 (mod 2^{n+2}) (level 1 is push_corner's
L2 with (2/p)_4; level 2 is L2' with (2/p)_8; level 3 is this with (2/p)_16). Each such condition is a single Hilbert
symbol at p; at level 2 it is balanced by one helper prime, and the same is expected (not computed) at level 3. Heuristic consequence (not proved): no finite level of
this descent tower gives a uniform obstruction for the family.

## What remains open
- Whether V_T(Q) is empty for T = (5233,1,1,1) (equivalently, the corner law at 5233) -- untouched: level 2 gives no
  obstruction, and Finding 8 suggests no finite level will.
- Proofs: L2' (level-2 L2) is a proof sketch by an AI model (leading terms; sign cases by symmetry); the Weil step of
  Finding 4 (genus of D1 = 25, double covers of genus <= 57 and 49, the irreducibility / 2-torsion reduction argument,
  the list of special primes) is a hand argument by an AI model; the 2-adic and l = 5 mod 8 images are found sets
  (lower bounds), only the inclusions actually used are witnessed by explicit points.
- Other Brauer classes on V_T (transcendental, or algebraic classes not of the form (c, u_k)) were not examined;
  only the descent by the [4]-covers of the four circles (which subsumes the algebras (c, u_k)).
- A different global input: ratio-dependent good primes, the fibre laws, or a non-abelian cover not built from the four
  circle points.

## Scripts and outputs (all in `<workspace>/next/push2/vt2/`, each labelled "Written with Claude (an AI model)")
- `lev2.py` (classes, sign normalisation, level-2 map, eight line sums); `indep_check.py` (independent Gaussian-arithmetic
  re-computation; 984 points agree).
- At p: `img_p.py` (split-model image at p) -> `img_p_73.json`, `img_p_5233.json`, `img_p_27409.json`; `scan_p.py` ->
  `scan_p_6000.txt` (Finding 1); `step1_points.py` -> `step1_points.txt` (explicit odd-pattern points at 73, 233, 5233).
- Other places: `img_l.py` (three l-adic samplers) -> `img_l_*.json`; `fl_img.py` (all smooth F_l-points) ->
  `fl_5233_200.txt`; `build_images.py` -> `images_{p}_{B}.json/.txt` for p = 5233 (B = 260, 700; `_v1` = first sampler),
  3761, 12377, 27409 (B = 700); `rel_scan.py` -> `rel_scan_5233_7mod8.txt`; `dist_scan.py` -> `dist_5233_15.txt`,
  `dist_5233_700_2000.txt`.
- Global step: `global_search.py`, `sa_search.py` (small pools: no solution), `cand_search.py` (first candidates, e.g.
  (2609*1049, 1, 2609, 2609), which then fails at 271, 367, 401, 463), `cand_search2.py` (5233), `cand_search3.py`
  (any kappa; `lam` = require (2/q)_4 = -1) -> `cand3_*.txt`, `cand_search4.py` (p = 9 mod 16) -> `cand4_12377_lam.txt`.
- Verification: `check_u.py` -> `check_u1_10000.txt` + `check_u_5233_355478689_1_16481_16481_10000.json` (5233),
  `check_u1_10001_50000.txt` (5233, 10^4 < l <= 5*10^4), `check_u_3761_10000.txt`, `check_u_12377_10000.txt`,
  `check_u_27409_10000.txt` (+ json with every witness); `check_u2_10000.txt` (a failing candidate, kept).
- Large l: `c5_lev2.py` -> `c5_lev2_5233_3000_400000.txt`, `c5_lev2_{3761,12377,27409}_7_400000.txt`,
  `c5_lev2_*_special.txt`; `weil_check.py` (sanity check of the Weil step).
- Level 3 (exploratory): `lev3_p.py` -> `lev3_p.txt`.
Imports (read-only) from `<workspace>/next/push/corner/`: `odd_point.build`, `verify_all.points`, `circimg`.

## Table: found level-2 local images for p = 5233 (from `images_5233_700.json`; lower bounds; classes in Q_l*/<squares,2>; at l = 2 odd parts mod 8)
| l | l mod 16 | (p/l) | # found | tuples (u_a,u_b,u_d,u_e) |
|---|---|---|---|---|
| 2 | 2 | - | 4 | 1,1,1,1 1,1,5,5 5,5,1,5 5,5,5,1 |
| 3 | 3 | 1 | 1 | 1,1,1,1 |
| 5 | 5 | -1 | 6 | 1,1,1,1 1,1,1,p 1,1,p,1 p,p,1,p p,p,p,1 p,p,p,p |
| 7 | 7 | 1 | 16 | 16 tuples (incl. units only) |
| 13 | 13 | -1 | 6 | 1,1,1,1 1,1,1,p 1,1,p,1 p,p,1,p p,p,p,1 p,p,p,p |
| 17 | 1 | -1 | 18 | 18 tuples (incl. 1,pe,1,1, 1,pe,e,e, e,pe,1,1, e,pe,e,e, p,1,p,p, p,1,pe,pe) |
| 23 | 7 | 1 | 16 | 16 tuples (incl. units only) |
| 29 | 13 | 1 | 5 | 1,1,1,1 1,1,p,1 p,p,1,p p,p,p,1 p,p,p,p |
| 31 | 15 | 1 | 3 | 1,e,1,e 1,e,e,1 e,1,1,1 |
| 41 | 9 | -1 | 48 | 48 tuples (incl. 1,p,1,1, 1,p,1,e, 1,p,e,1, 1,p,e,e, 1,pe,1,1, 1,pe,1,e) |
| 47 | 15 | 1 | 5 | 1,1,e,e 1,e,1,e 1,e,e,1 e,1,1,1 e,e,e,e |
| 71 | 7 | 1 | 16 | 16 tuples (incl. units only) |
| 73 | 9 | 1 | 160 | 160 tuples (incl. 1,1,1,p, 1,1,1,pe, 1,1,e,p, 1,1,e,pe, 1,1,p,1, 1,1,p,e) |
| 79 | 15 | 1 | 3 | 1,1,1,1 e,e,1,e e,e,e,1 |
| 97 | 1 | -1 | 18 | 18 tuples (incl. 1,p,1,1, 1,pe,1,1, e,p,1,1, e,pe,1,1, p,1,p,p, p,1,pe,pe) |
| 113 | 1 | -1 | 14 | 14 tuples (incl. 1,pe,p,p, e,pe,p,p, p,1,e,e, p,e,1,1, pe,1,e,e, pe,e,1,1) |
| 127 | 15 | 1 | 3 | 1,e,1,e 1,e,e,1 e,1,1,1 |
| 191 | 15 | -1 | 6 | 1,1,1,1 1,1,e,e 1,e,e,e e,1,1,1 e,1,e,e e,e,e,e |
| 193 | 1 | -1 | 22 | 22 tuples (incl. 1,p,1,1, 1,pe,1,1, e,p,1,1, e,pe,1,1, p,1,p,p, p,1,pe,pe) |
| 223 | 15 | -1 | 4 | 1,1,1,1 1,1,e,e e,1,1,1 e,1,e,e |
| 239 | 15 | -1 | 14 | 14 tuples (incl. units only) |
| 241 | 1 | -1 | 32 | 32 tuples (incl. 1,p,1,1, 1,p,e,e, 1,pe,1,1, 1,pe,e,e, e,p,1,1, e,p,e,e) |
| 257 | 1 | -1 | 20 | 20 tuples (incl. 1,p,p,p, 1,pe,pe,pe, e,p,p,p, e,pe,pe,pe, p,1,1,1, p,e,e,e) |
| 271 | 15 | -1 | 6 | 1,1,1,e 1,1,e,1 1,1,e,e e,1,1,e e,1,e,1 e,1,e,e |
| 367 | 15 | 1 | 6 | 1,1,1,1 1,e,1,e 1,e,e,1 e,1,1,1 e,1,e,e e,e,1,1 |
| 401 | 1 | 1 | 18 | 18 tuples (incl. p,pe,1,pe, p,pe,pe,1, p,pe,pe,p, pe,p,1,p, pe,p,e,p, pe,p,p,1) |
| 463 | 15 | 1 | 7 | 1,1,1,1 1,1,1,e 1,1,e,1 1,1,e,e e,e,1,e e,e,e,1 e,e,e,e |
At p = 5233 (Finding 1): the 16 tuples (x, y, y*e, y*e), x, y in {1, e, p, pe}. At infinity: u_k > 0 (trivial square).

## Finding 3, extended (03:35)
`check_u1_10001_50000.txt` (+ json): the same tuple u = (16481*21569, 1, 16481, 16481) for p = 5233 has an explicit
witness at every prime 10^4 < l <= 5*10^4 as well (3,904 places, 1,457 non-trivial targets, 0 missing). Together with
`check_u1_10000.txt`: every place l <= 50,000.

## Remark on the Brauer elements A_k = (p, u_k)
u_k = 2 + w_k needs w_k = sqrt(c_k), so it is a function on the level-1 torsor Y_T -> V_T (not on V_T); changing the
sign of w_k changes u_k by a square ((2+w)(2-w) = (x-y)^2/c), so the class of u_k is invariant under the deck group,
but (p, u_k) is a priori an element of Br of the function field of Y_T. Its Brauer-Manin pairing with an adelic point
of Y_T whose level-2 classes are the localisations of one global tuple u is sum_v inv_v (p, u_k) = 0 by reciprocity;
Finding 3/4 produce exactly such adelic points. So neither (p, u_k) nor (q, u_k) nor any (c, prod u_k^{e_k}) obstructs,
and the level-2 descent (which is at least as strong as all of them) is unobstructed for T.

## Checked / not checked
Checked: the level-2 map against an independent implementation (984 points); every local witness used is an
explicit l-adic magic square of squares with its eight line sums checked or a smooth F_l-point (Hensel); L2' on all 65
primes p = 1 mod 8, (2/p)_4 = 1, p < 6000; the global tuples for 3761, 5233, 12377, 27409 at every place up to 10^4
(5233: up to 5*10^4) and on C5 to 4*10^5; the special primes directly; the level-3 pattern at 13 primes.
Not proved: L2' (sketch), the Weil step (hand argument, constants not re-derived by anyone), completeness of the
local images (only lower bounds were needed for the verdict, but the "conditions" quoted in Finding 2 are found
images); level 3 only at p, not globally.
