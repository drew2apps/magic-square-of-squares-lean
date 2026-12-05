#!/usr/bin/env python3
"""L3 (round 23): an independent implementation of the per-line certificate of RUN_1977.md sec. 2.
Written by an AI model, not read by a person.  Written from the prose of RUN_1977.md sec. 2 and CONTRACTED_LOCUS.md
(sec. 1-2) only, before reading line_cert.py / g1e_lib.py.

For the line L_c: y = c (x - 2) + 5:
 (1) exact minors M_0, M_1, M_2 over Z (l3_minors.py; my own seeded combinations C_j);
 (2) at each of the 12 affine special points x0 of L and at x = infinity, an exact lower bound for
     ord_{x0} Res_u(M_0, M_j) (j = 1, 2; formal u-degree 71):
       71 (c_0 + c_j)                      c_i = the t-content of M_i at x0 (t = x - x0, or t = 1/x at infinity)
     + sum over the common roots u0 in P^1 of M_0'(t=0, u), M_j'(t=0, u) (primes: content removed) of a lower bound
       for the local intersection multiplicity at (0, u0): the mixed area of the two local Newton polygons
       (Kouchnirenko-Bernstein; i >= mixed area for convenient series), after splitting off a power of the local
       u-coordinate s (i(s^a f1, g) = a ord_t g(t,0) + i(f1, g));
     ord_t Res_u = 71 (c_0 + c_j) + sum_{u0} i_(0,u0) holds exactly (formal-degree resultant, Res not identically 0);
 (3) D_p = degree of the homogeneous gcd of R_01, R_02 modulo p (affine gcd degree + the smaller order at infinity,
     with homogeneous degree 142*233 = 33086);
 (4) CERTIFIED iff sum over the 13 points of min(b01, b02) == D_p.
The comparison with G1E's certificates is made per point on (b01, b02) and on D_p.
"""
import json, sys, time
from fractions import Fraction
import flint
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import l3_minors as LM

DX, DU = 233, 71

def special_points(c):
    """the 12 affine special points of L_c, as exact rationals (x-coordinates), keyed by the special line"""
    F = Fraction
    pts = {'x=0': F(0), 'x=1': F(1), 'x=-1': F(-1)}
    for y0 in (0, 1, -1): pts['y=%d' % y0] = F(2) + F(y0 - 5, c)              # c (x - 2) + 5 = y0
    for s in (0, 2, -2): pts['x+y=%d' % s] = F(s + 2 * c - 5, 1 + c)           # x + c (x - 2) + 5 = s
    pts['alpha=0'] = F(5 - 2 * c, 1 - c)                                        # x = y
    pts['alpha=beta'] = F(2 * c - 5 + 2, c - 1)                                 # y = x + 2
    pts['alpha=-beta'] = F(2 * c - 5 - 2, c - 1)                                # y = x - 2
    return pts

def ucoeffs(M):
    """M in Z[x,u] -> list over e = 0..71 of fmpz_poly in x"""
    cols = [dict() for _ in range(DU + 1)]
    for (i, e), v in M.to_dict().items(): cols[e][i] = int(v)
    return [flint.fmpz_poly([col.get(i, 0) for i in range(max(col) + 1)]) if col else flint.fmpz_poly(0) for col in cols]

def shift(P, x0):
    """P(x) of formal degree DX -> integer polynomial in t with the same t-orders as P(x0 + t); x0 = None: t = 1/x"""
    a = [int(v) for v in P.coeffs()] + [0] * (DX + 1 - P.length()) if not P.is_zero() else [0] * (DX + 1)
    if x0 is None:                                                   # t^DX P(1/t)
        return flint.fmpz_poly(a[::-1])
    n, d = x0.numerator, x0.denominator
    B = flint.fmpz_poly([n, d]); r = flint.fmpz_poly(0); dp = 1
    for i in range(DX, -1, -1):                                      # sum a_i (n + d t)^i d^(DX - i)
        r = r * B + a[i] * dp; dp *= d
    return r

def ord0(P):
    if P.is_zero(): return 10**9
    k = 0
    while P[k] == 0: k += 1
    return k

def hull_lower(pts):
    """lower-left convex boundary (Newton polygon) of the set + R^2_{>=0}: vertices from the t-axis side"""
    pts = sorted(set(pts))
    lo = []
    for p in pts:
        while len(lo) >= 2 and (lo[-1][0] - lo[-2][0]) * (p[1] - lo[-2][1]) - (lo[-1][1] - lo[-2][1]) * (p[0] - lo[-2][0]) <= 0:
            lo.pop()
        lo.append(p)
    # keep the part with decreasing second coordinate (the Newton boundary)
    out = [lo[0]]
    for p in lo[1:]:
        if p[1] < out[-1][1]: out.append(p)
    return out

def covol(V):
    """area of the region of R^2_{>=0} under the Newton boundary with vertices V (convenient: first on the s-axis
    (a=0), last on the t-axis (b=0)); points are (a, b) = (s-degree... ) see caller"""
    A = Fraction(0)
    for (a0, b0), (a1, b1) in zip(V, V[1:]): A += Fraction((a1 - a0) * (b0 + b1), 2)
    return A

def mixed_area(S, T):
    V, W = hull_lower(S), hull_lower(T)
    assert V[0][0] == 0 and V[-1][1] == 0 and W[0][0] == 0 and W[-1][1] == 0, 'not convenient'
    MS = hull_lower([(a + c, b + d) for (a, b) in V for (c, d) in W])
    return covol(MS) - covol(V) - covol(W)

RTS = flint.fmpq_mpoly_ctx.get(('t', 's'), 'lex')

def to_mp(h):
    return RTS.from_dict({k: flint.fmpq(v.numerator, v.denominator) if isinstance(v, Fraction) else v for k, v in h.items()})

def edge_polys(h, V):
    """for each edge of the Newton boundary V of h with integer slope k (s ~ a t^k): (k, polynomial in z = s/t^k)"""
    out = {}
    for (a0, b0), (a1, b1) in zip(V, V[1:]):            # a = t-exponent, b = s-exponent; b decreases
        if (a1 - a0) % (b0 - b1): continue
        k = (a1 - a0) // (b0 - b1)
        cf = [0] * (b0 - b1 + 1)
        for (i, j), v in h.items():
            if (i - a0) * (b0 - b1) == (b0 - j) * (a1 - a0) and b1 <= j <= b0: cf[j - b1] = v
        out[k] = flint.fmpq_poly([flint.fmpq(v.numerator, v.denominator) if isinstance(v, Fraction) else v for v in cf])
    return out

def newton_bound(f1, g1):
    return int(mixed_area(list(f1), list(g1)))

def local_bound(f, g, depth=0, maxdepth=6):
    """f, g: dict {(i_t, i_s): coeff} of two series at the origin (neither divisible by t).  Lower bound for i(f,g):
    the Newton mixed area after splitting off s^a; then, where two edges of the same integer slope k have a common
    rational root a of their edge polynomials (a degenerate pair), the same bound after the analytic coordinate change
    s -> s + a t^k (which does not change i), recursively; the maximum of the valid bounds is returned."""
    def split_s(h):
        a = min(k[1] for k in h); return a, {(i, j - a): v for (i, j), v in h.items()}
    a, f1 = split_s(f); b, g1 = split_s(g)
    assert not (a and b), 'common component s = 0'
    extra = 0
    if a: extra += a * min(i for (i, j) in g1 if j == 0)
    if b: extra += b * min(i for (i, j) in f1 if j == 0)
    best = newton_bound(f1, g1); how = ['newton']
    if depth < maxdepth:
        Ef, Eg = edge_polys(f1, hull_lower(list(f1))), edge_polys(g1, hull_lower(list(g1)))
        for k in sorted(set(Ef) & set(Eg)):
            gg = Ef[k].gcd(Eg[k])
            if gg.degree() < 1: continue
            for r in sorted({Fraction(int(rr.p), int(rr.q)) for rr, m in gg.roots()} if hasattr(gg, 'roots') else []):
                if r == 0: continue
                t, s = RTS.gens()
                sub = s + flint.fmpq(r.numerator, r.denominator) * t**k
                F2 = {tuple(int(e) for e in k2): Fraction(int(v.p), int(v.q)) for k2, v in to_mp(f1).compose(t, sub).to_dict().items()}
                G2 = {tuple(int(e) for e in k2): Fraction(int(v.p), int(v.q)) for k2, v in to_mp(g1).compose(t, sub).to_dict().items()}
                lb2, how2 = local_bound(F2, G2, depth + 1, maxdepth)
                if lb2 > best: best, how = lb2, ['s->s+(%s)t^%d' % (r, k)] + how2
    return extra + best, ([a, b] if (a or b) else []) + how

def local_series(Pc, u0):
    """Pc: list over e of fmpz_poly in t (content removed).  Series in (t, s) at u = u0 (Fraction or None = infinity)."""
    out = {}
    if u0 is None:                                                   # w = 1/u: sum_e P_e(t) w^(71 - e)
        for e, P in enumerate(Pc):
            for i, v in enumerate(P.coeffs()):
                if v: out[(i, DU - e)] = out.get((i, DU - e), 0) + int(v)
        return out
    r, q = u0.numerator, u0.denominator                             # u = (r + q s)/q, times q^71
    B = flint.fmpz_poly([r, q]); powB = [flint.fmpz_poly(1)]
    for e in range(DU): powB.append(powB[-1] * B)
    for e, P in enumerate(Pc):
        if P.is_zero(): continue
        sc = q ** (DU - e)
        Bc = powB[e].coeffs()
        for i, v in enumerate(P.coeffs()):
            if not v: continue
            for j, w in enumerate(Bc):
                if w: out[(i, j)] = out.get((i, j), 0) + int(v) * int(w) * sc
    return {k: v for k, v in out.items() if v}

def point_bounds(Ms, x0):
    """exact lower bounds (b01, b02) at x0 and details"""
    Ps = [[shift(P, x0) for P in ucoeffs(M)] for M in Ms]
    cont = [min(ord0(P) for P in Pl) for Pl in Ps]
    Pc = [[(P.right_shift(cc) if not P.is_zero() else P) for P in Pl] for Pl, cc in zip(Ps, cont)]
    at0 = [flint.fmpz_poly([int(P[0]) if not P.is_zero() else 0 for P in Pl]) for Pl in Pc]   # M_j'(0, u)
    res, det = [], {'content': cont, 'centres': {}}
    for j in (1, 2):
        b = DU * (cont[0] + cont[j])
        g = at0[0].gcd(at0[j])
        cents = []
        if at0[0].degree() < DU and at0[j].degree() < DU: cents.append(None)
        nonrat = 0
        if g.degree() > 0:
            for h, m in g.factor()[1]:
                if h.degree() == 1: cents.append(Fraction(-int(h[0]), int(h[1])))
                else: nonrat += h.degree()
        for u0 in cents:
            f0 = local_series(Pc[0], u0); fj = local_series(Pc[j], u0)
            lb, how = local_bound(f0, fj)
            b += lb
            cd = det['centres'].setdefault('inf' if u0 is None else str(u0), {})
            cd['e0%d' % j] = lb
            if how != ['newton']: cd['how0%d' % j] = how
        if nonrat:
            b += nonrat; det.setdefault('nonrational_common_roots_deg', {})['0%d' % j] = nonrat
        res.append(b)
    return res, det

def modp_part(Ms, pts, p):
    R = flint.nmod_mpoly_ctx.get(('x', 'u'), p)
    Mp = [R.from_dict({k: int(v) % p for k, v in m.to_dict().items()}) for m in Ms]
    out = {}
    polys = []
    for j in (1, 2):
        r = Mp[0].resultant(Mp[j], 'u')
        d = r.to_dict(); deg = max(k[0] for k in d)
        polys.append(flint.nmod_poly([int(d.get((i, 0), 0)) for i in range(deg + 1)], p))
    g = polys[0].gcd(polys[1])
    H = 2 * DU * DX
    out['deg_R01'], out['deg_R02'] = polys[0].degree(), polys[1].degree()
    out['deg_gcd_affine'] = g.degree()
    out['ord_inf'] = min(H - polys[0].degree(), H - polys[1].degree())
    out['D_p'] = out['deg_gcd_affine'] + out['ord_inf']
    ords = {}
    rem = g
    for k, x0 in pts.items():
        xp = flint.nmod(x0.numerator, p) / flint.nmod(x0.denominator, p)
        lin = flint.nmod_poly([-int(xp), 1], p); o = 0
        while True:
            qq, rr = divmod(rem, lin)
            if not rr.is_zero(): break
            rem, o = qq, o + 1
        ords[k] = o
    ords['inf'] = out['ord_inf']
    out['ord_gcd_modp'] = ords
    out['deg_gcd_rest'] = rem.degree()                               # part of the gcd off the special points
    return out

def certify(T, c, p=67108763, seed=2312031):
    t0 = time.time()
    Ms = LM.minors(T, c, LM.cmats(seed)); t1 = time.time()
    pts = special_points(c)
    assert len(set(pts.values())) == 12, 'line not in general position'
    lb, det = {}, {}
    for k, x0 in list(pts.items()) + [('inf', None)]:
        lb[k], det[k] = point_bounds(Ms, x0)
    t2 = time.time()
    mp = modp_part(Ms, pts, p); t3 = time.time()
    s = sum(min(v) for v in lb.values())
    return {'written_by': 'an AI model (L3, round 23), not read by a person', 'slope': c, 'p': p, 'seed_C': seed,
            'minor_degrees': [[int(v) for v in M.degrees()] for M in Ms], 'lower_bounds': lb, 'details': det,
            'sum_lower_bounds': s, 'modp': mp,
            'verdict': 'CERTIFIED' if s == mp['D_p'] else 'NOT CERTIFIED',
            'seconds': {'minors': round(t1 - t0, 1), 'local': round(t2 - t1, 1), 'modp': round(t3 - t2, 1)}}

if __name__ == '__main__':
    T = LM.load(sys.argv[1])
    import os
    for c in sys.argv[3:]:
        fn = '%s/l3_c%s.json' % (sys.argv[2], c)
        if os.path.exists(fn): continue                              # resume = run again
        r = certify(T, int(c))
        json.dump(r, open(fn + '.tmp', 'w'), indent=1, sort_keys=True); os.replace(fn + '.tmp', fn)
        print(c, r['verdict'], r['sum_lower_bounds'], r['modp']['D_p'], r['seconds'], flush=True)
