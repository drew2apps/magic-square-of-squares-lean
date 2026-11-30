"""Written by an AI model, not read by a person.

Controls for elim7.py (both stages, strip types I, II, III) with planted solutions, as in
../seven_cyclotomic/pinch_control.py: for random Gaussian primes pi, sigma and a support for which the degree
identity of the type holds, the third line is weighted by the rational number that makes the relation hold (integer
weights (den, den, num)); the planted constant kappa is read off the plant:
    type I    kappa = F1(pi)^A F2(sigma)^B / (q^(2hA) p^(2jB))
    type II   kappa = F1(pi)^A S_p^B / (q^(2hA) p^(B(4k-2j)))       S_p the weighted oriented sum of statement 7G-W
    type III  kappa = F2(sigma)^A S_q^B / (p^(2jA) q^(B(4l-2h)))
(A) small supports: stage 1 must not exclude kappa (kappa mod r in Phi_r for each of 12 primes r), and stage 2 must
    return the planted point (tau, rho) = (Im pi / Re pi, Im sigma / Re sigma);
(B) supports of the residual list (k, l up to 6): stage 1 only (the exact stage is slow with weighted relations);
    also counts how often p^(4k-2j) | S_p resp. q^(4l-2h) | S_q (the divisibility of 7G-W (b), weighted form);
(C) agreement of the two stages on unweighted systems: every constant excluded by stage 1 has no rational point
    in stage 2 (all finite points, admissible or not); the number of constants not excluded that have a finite
    rational point is reported (stage 2 does not look at tau or rho = infinity, which are inadmissible);
(D) the substitution tau -> (1 + tau)/(1 - tau) (statement 7G-E-3): polynomial identity on 24 relations;
(E) the normalisation of the first-step factors: unit multiplier and content (a power of 2 is needed).
Run from the repository root:  python3 -I experiments/research-pairing/seven_goal_eliminations/elim_control.py
"""
import sys, pathlib, random, time
from fractions import Fraction as Fr
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'hourglass_fixed_prime_power'))
import elim7
from elim7 import case_data, factor_polys, strip_exponents, constants, System, exact_points, PRIMES_3MOD4, a, b
from hgfix import gauss_prime, gpow, gconj, gmul, Pi
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9, 3*10**9, silent=True)
random.seed(13281130)
PR = [5, 13, 17, 29, 37, 41, 53, 61, 73, 89, 97]
EPS = [(1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1)]

def plant(shape, k, l, data, typ, rng):
    """a random plant for which a factor pair with the degree identity exists: (System, kappa, target, divisible)"""
    for _ in range(40):
        eps = rng.choice(EPS)
        (nq, sq, h), (npp, sp_, j), base, lines = case_data(shape, k, l, data, eps)
        pairs = [(F1, F2) for d1, _, F1 in factor_polys(nq, sq) for d2, _, F2 in factor_polys(npp, sp_)
                 if strip_exponents(typ, k, l, j, h, d1, d2) is not None]
        if not pairs: continue
        F1, F2 = rng.choice(pairs)
        p, q = rng.sample(PR, 2)
        pi = gauss_prime(p); sg = gauss_prime(q)
        if rng.random() < 0.5: pi = gconj(pi)
        if rng.random() < 0.5: sg = gconj(sg)
        pw = [gpow(pi, i) for i in range(4*k + 1)]; sw = [gpow(sg, i) for i in range(4*l + 1)]
        G2 = [tuple(p**(2*(k - abs(m)))*q**(2*(l - abs(n)))*c for c in gmul(Pi(pw, m), Pi(sw, n))) for m, n in lines]
        xs = [g[1] for g in G2]
        if xs[2] == 0: continue
        nu = Fr(-(eps[0]*xs[0] + eps[1]*xs[1]), eps[2]*xs[2])
        if nu == 0: continue
        w = (nu.denominator, nu.denominator, nu.numerator)
        S = System(k, l, lines, eps, F1, F2, typ, weights=w)
        assert sum(eps[i]*w[i]*xs[i] for i in range(3)) == 0
        v1 = int(F1.as_expr().subs({a: pi[0], b: pi[1]})); v2 = int(F2.as_expr().subs({a: sg[0], b: sg[1]}))
        Sp = sum(eps[i]*w[i]*S.op[i]*G2[i][0] for i in range(3)); Sq = sum(eps[i]*w[i]*S.oq[i]*G2[i][0] for i in range(3))
        A, B = S.A, S.B; div = None
        if typ == 'I': kap = Fr(v1**A*v2**B, q**(2*h*A)*p**(2*j*B))
        elif typ == 'II': kap = Fr(v1**A*Sp**B, q**(2*h*A)*p**(B*(4*k - 2*j))); div = Sp % p**(4*k - 2*j) == 0
        else: kap = Fr(v2**A*Sq**B, p**(2*j*A)*q**(B*(4*l - 2*h))); div = Sq % q**(4*l - 2*h) == 0
        return S, kap, (Fr(pi[1], pi[0]), Fr(sg[1], sg[0])), div
    return None

print("Written by an AI model, not read by a person.")
ok = True
# ---- (A)
SMALL = {'I': [('2a', 2, 4, (1, 3)), ('2a', 4, 2, (3, 1)), ('2a', 3, 4, (2, 3)), ('2b', 3, 3, (-2, -2)), ('2b', 2, 2, (1, -1)), ('2a', 2, 2, (1, 1))],
         'II': [('2a', 2, 2, (1, 1)), ('2a', 3, 2, (2, 1)), ('2b', 2, 2, (-1, -1))],
         'III': [('2a', 2, 2, (1, 1)), ('2a', 2, 3, (1, 2)), ('2b', 2, 2, (-1, -1))]}
for typ in ('I', 'II', 'III'):
    n = s1 = s2 = 0
    for case in SMALL[typ]:
        for trial in range(5):
            pl = plant(*case, typ, random)
            if pl is None: continue
            S, kap, target, div = pl
            n += 1
            alive, cert, used = S.sieve([kap], primes=PRIMES_3MOD4[:12])
            s1 += (len(alive) == 1)
            Rp, U, V = S.pari_polys(pari)
            pts = exact_points(pari, Rp, U, V, kap)
            hit = pts is not None and target in pts
            s2 += hit
            if not hit or len(alive) != 1: print("MISSED", typ, case, kap, target, alive, pts)
    print(f"(A) type {typ}: planted {n}; not excluded by stage 1 (12 primes each): {s1}; planted point returned by stage 2: {s2}")
    ok &= n >= 12 and s1 == n and s2 == n
# ---- (B)
BIG = {'I': [('2a', 3, 5, (2, 4)), ('2a', 5, 3, (4, 2)), ('2b', 3, 6, (-4, -2)), ('2b', 5, 5, (-3, -3)), ('2a', 6, 6, (5, 4)), ('2a', 5, 5, (3, 4))],
       'II': [('2b', 6, 2, (-1, -5)), ('2a', 4, 6, (3, 5)), ('2a', 5, 4, (4, 3)), ('2b', 6, 4, (-2, -5)), ('2a', 6, 5, (5, 4)), ('2a', 6, 4, (4, 3))],
       'III': [('2b', 2, 6, (-5, -1)), ('2a', 4, 5, (3, 4)), ('2b', 4, 6, (-5, -2)), ('2b', 6, 6, (-5, -3)), ('2a', 5, 6, (4, 5)), ('2a', 6, 4, (5, 3))]}
for typ in ('I', 'II', 'III'):
    n = s1 = nd = 0
    for case in BIG[typ]:
        for trial in range(8):
            pl = plant(*case, typ, random)
            if pl is None: continue
            S, kap, target, div = pl
            n += 1; nd += bool(div)
            alive, cert, used = S.sieve([kap], primes=PRIMES_3MOD4[:12])
            s1 += (len(alive) == 1)
            if len(alive) != 1: print("EXCLUDED A PLANT", typ, case, kap, cert)
    print(f"(B) type {typ}: planted {n}; not excluded by stage 1: {s1}" + (f"; divisibility of 7G-W (b) holds in {nd}" if typ != 'I' else ''))
    ok &= n >= 40 and s1 == n and (typ == 'I' or nd == n)
# ---- (C)
tot = exc = exc_pts = surv = surv_pts = 0
for shape, k, l, data, eps, typ in [('2a', 2, 4, (1, 3), (1, 1, -1), 'I'), ('2b', 3, 3, (-2, -2), (1, -1, 1), 'I'), ('2a', 2, 2, (1, 1), (1, 1, 1), 'II'),
                                    ('2b', 2, 2, (-1, -1), (1, 1, -1), 'II'), ('2a', 2, 2, (1, 1), (1, -1, 1), 'III'), ('2b', 2, 2, (-1, -1), (1, -1, -1), 'III')]:
    (nq, sq, h), (npp, sp_, j), base, lines = case_data(shape, k, l, data, eps)
    for d1, L1, F1 in factor_polys(nq, sq):
        for d2, L2, F2 in factor_polys(npp, sp_):
            if strip_exponents(typ, k, l, j, h, d1, d2) is None: continue
            S = System(k, l, lines, eps, F1, F2, typ)
            allk = [s*c for c in constants(typ, S.A, S.B, L1, L2) for s in (1, -1)]
            alive, cert, used = S.sieve(allk, max_primes=40)
            Rp, U, V = S.pari_polys(pari)
            for c in allk:
                pts = exact_points(pari, Rp, U, V, c, all_points=True)
                tot += 1
                if c in cert: exc += 1; exc_pts += bool(pts) or pts is None
                else: surv += 1; surv_pts += bool(pts)
print(f"(C) constants: {tot}; excluded by stage 1: {exc}, of which with a rational point in stage 2: {exc_pts}; "
      f"not excluded: {surv}, of which with a finite rational point (admissible or not; points with tau or rho infinite are not searched): {surv_pts}")
ok &= exc_pts == 0 and tot > 200
# ---- (D)
nid = good = 0
for shape, k, l, data in [('2a', 2, 4, (1, 3)), ('2a', 4, 4, (2, 3)), ('2a', 3, 5, (2, 4)), ('2b', 3, 3, (-2, -2)), ('2b', 4, 4, (-3, -2)), ('2b', 2, 6, (-5, -1))]:
    for eps in EPS:
        lines = case_data(shape, k, l, data, eps)[3]
        S = System.__new__(System); S.k, S.l, S.lines, S.signs, S.w = k, l, lines, eps, (1, 1, 1)
        def rel(signs):
            R = pari(0)
            for e, (m, n) in zip(signs, lines):
                P = lambda mm, v: f"(1+I*{v})^{4*mm}" if mm >= 0 else f"(1-I*{v})^{-4*mm}"
                R = R + e*pari.imag(pari(f"(1+t^2)^{2*(k-abs(m))}*(1+r^2)^{2*(l-abs(n))}*{P(m, 't')}*{P(n, 'r')}"))
            return R
        tw = tuple(e*(-1)**(k - abs(m)) for e, (m, n) in zip(eps, lines))
        lhs = pari.subst(rel(eps), 't', pari("(1+t)/(1-t)"))*pari(f"(1-t)^{4*k}")
        nid += 1; good += (lhs == pari(f"(-4)^{k}")*rel(tw))
print(f"(D) (1 - tau)^(4k) R_signs((1 + tau)/(1 - tau), rho) = (-4)^k R_signs'(tau, rho), signs'_a = signs_a (-1)^(k - |m_a|): {good} of {nid} identities hold")
ok &= good == nid
# ---- (E)
import re
pairs = set(); used = set()
for ln in (HERE.parent / 'seven_goal_residual' / 'residual_k6_l6_round13.txt').read_text().splitlines():
    if '|' not in ln or not re.match(r'\s*\d', ln) or 'side' in ln: continue
    f = [x.strip() for x in ln.split('|')]
    k, l = map(int, f[0].split()); vecs = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([^)]*)\)', f[1])]
    for eps in EPS:
        shape, data, e = elim7.normal_form(k, l, vecs, eps, f[2])
        Q, P = case_data(shape, k, l, data, e)[:2]
        used |= {(Q[0], Q[1]), (P[0], P[1])}
for n, s in sorted(used):
    factor_polys(n, s); pairs |= set(elim7.META[(n, s)])
print(f"(E) binomials X^n - s Y^n used by the non-side supports of the residual list: {len(used)}; (unit multiplier, content) of their factors: {sorted(pairs)}")
ok &= all(abs(c) in (1, 2) and (abs(c) == 2 or u in ('1', 'I')) for u, c in pairs)      # |u| / |content| <= 1, content a power of 2
print("# matches" if ok else "# DIFFERS")
