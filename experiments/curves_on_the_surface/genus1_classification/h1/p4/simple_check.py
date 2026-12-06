# Written by an AI model (h1), not read by a person.
"""H1 item 4: a third, deliberately simple checker of the LOWER-BOUND side of G1E's Lemma GL.

Plain Python only (int, fractions.Fraction, lists, dicts; modules json, random, math, os, sys, time).  No flint,
no Sage, no numpy.  Shares no code with G1E (g1e_lib.py, line_cert.py, generic_cert.py) or REFG1E (rk.py); it uses
G1E's conventions as stated in G1E.md sec. 1 and 4.1 (tensor file, rows N, a = N_x + u N_y, b = N_u, the matrices
C_j from random.Random(20261202).randrange(-9, 10) in the order 3 x 9 x 3, the special points and fibre centres).

Parts (each prints its own verdict):
  B  full recomputation on the reference line c* = -2 (y = -2x + 9) from the tensor file: minors, exact local
     supports at the 13 special points and their centres, Newton chains, 2 covol, the bounds
     lambda_j = 71 (c_0 + c_j) + sum_centres 2 covol(conv(S_0 u S_j) + R_+^2), and their sum (expected 27184);
  A  from G1E's stored exact local data (gen_spec/spec_c*.json: contents and Newton chains of the three minors at
     every centre) at a sample of >= 50 of the 544 specialisations (incl. the extreme slopes): recompute every
     2 covol, the containment in the c* = -2 reference region, the bounds and (where all 13 points are present) the
     sum; and the multiplicity e(J) of every distinct monomial ideal by a second method (Hilbert-Samuel second
     differences of l(k[e,t]/J^n), counted monomial by monomial);
  D  the arithmetic of Lemma D (degrees in c, counts of specialisations, non-vanishing denominators, general
     position of every slope used).
Usage:  python3 -I simple_check.py [A|B|D ...]   (default: D A B)
"""
import json
import math
import os
import random
import sys
import time
from fractions import Fraction as F

import os  # I25
TENSORS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))), 'experiments', 'curves_on_the_surface', 'round17', 'round17_tensor_scan', 'new24_exact.json')  # I25: was the absolute path of the conductor's machine
GEN_SPEC = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'gen_spec')  # I25: was the conductor's g1e/gen_spec
DEGX, DEGU = 233, 71
T0 = time.time()


def say(*a):
    print('[%5.0fs]' % (time.time() - T0), *a, flush=True)


# ------------------------------------------------------------------ univariate polynomials as lists of ints
def padd(p, q):
    if len(p) < len(q):
        p, q = q, p
    r = list(p)
    for i, c in enumerate(q):
        r[i] += c
    return r


def pscale(p, c):
    return [c * v for v in p]


def pmul(p, q):
    if not p or not q:
        return []
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def ptrim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def taylor_shift(p, n):
    """coefficients of p(n + e) in e (synthetic division / Horner, O(deg^2) additions)."""
    a = list(p)
    d = len(a) - 1
    for i in range(d):
        for j in range(d - 1, i - 1, -1):
            a[j] += n * a[j + 1]
    return a


# ------------------------------------------------------------------ the tensors
def load_tensors():
    txt = open(TENSORS).read()
    head, body = txt.split('\n', 1)
    assert head.startswith('Written by an AI model')
    d = json.loads(body)['tensors']
    names = sorted(n for n in d if n.startswith('pp'))
    assert names == ['pp_%d' % i for i in range(1, 10)]

    def bin_pow_x3mx(e):        # (x^3 - x)^e as dict exponent -> coeff
        out = {}
        for k in range(e + 1):  # (x^3)^(e-k) (-x)^k
            out[3 * (e - k) + k] = math.comb(e, k) * (-1) ** k
        return out
    out = []
    for nm in names:
        A = []
        for k in range(25):
            Q = {}
            for key, c in d[nm].get(str(k), {}).items():
                i, j = (int(v) for v in key.split(','))
                if int(c):
                    Q[(i, j)] = int(c)
            Wx = bin_pow_x3mx(12 - k // 2)
            Wy = bin_pow_x3mx(12 - (24 - k) // 2)
            Ak = {}
            for (i, j), c in Q.items():
                for ex, cx in Wx.items():
                    for ey, cy in Wy.items():
                        key = (i + ex, j + ey)
                        Ak[key] = Ak.get(key, 0) + c * cx * cy
            A.append({kk: v for kk, v in Ak.items() if v})
        out.append(A)
    return names, out


def restrict(Ak, c1, c0):
    """A(x, c1 x + c0), dA/dx(x, c1 x + c0), dA/dy(x, c1 x + c0) as lists (Horner in y)."""
    byj = {}
    for (i, j), c in Ak.items():
        byj.setdefault(j, {})[i] = c
    if not byj:
        return [], [], []
    J = max(byj)

    def poly(dct):
        p = [0] * (max(dct) + 1) if dct else []
        for i, c in dct.items():
            p[i] += c
        return p
    B = [poly(byj.get(j, {})) for j in range(J + 1)]
    Bx = [[i * c for i, c in enumerate(b)][1:] for b in B]
    lin = [c0, c1]

    def horner(coeffs):
        r = []
        for j in range(len(coeffs) - 1, -1, -1):
            r = padd(pmul(r, lin), coeffs[j])
        return ptrim(r)
    A = horner(B)
    Ax = horner(Bx)
    Ay = horner([pscale(B[j], j) for j in range(1, J + 1)]) if J >= 1 else []
    return A, Ax, Ay


def rows_on_line(tens, c1, c0):
    """per tensor: N, a, b as dicts u_power -> list (poly in x)."""
    rows = []
    for A in tens:
        N, a, b = {}, {}, {}
        for k in range(25):
            e = 24 - k
            Ak, Akx, Aky = restrict(A[k], c1, c0)
            N[e] = padd(N.get(e, []), Ak)
            a[e] = padd(a.get(e, []), Akx)
            a[e + 1] = padd(a.get(e + 1, []), Aky)
            if e:
                b[e - 1] = padd(b.get(e - 1, []), pscale(Ak, e))
        rows.append((N, a, b))
    return rows


def make_Cs():
    rnd = random.Random(20261202)
    return [[[rnd.randrange(-9, 10) for _ in range(3)] for _ in range(9)] for _ in range(3)]


# bivariate: dict u_power -> list (poly in x)
def badd(P, Q, s=1):
    R = {k: list(v) for k, v in P.items()}
    for k, v in Q.items():
        R[k] = padd(R.get(k, []), pscale(v, s))
    return R


def bmul(P, Q):
    R = {}
    for e1, p in P.items():
        if not any(p):
            continue
        for e2, q in Q.items():
            if not any(q):
                continue
            R[e1 + e2] = padd(R.get(e1 + e2, []), pmul(p, q))
    return R


def minors(rows, Cs):
    out = []
    for C in Cs:
        G = [[None] * 3 for _ in range(3)]
        for r in range(3):
            for col in range(3):
                S = {}
                for i in range(9):
                    if C[i][col]:
                        S = badd(S, rows[i][r], C[i][col])
                G[r][col] = S
        m1 = badd(bmul(G[1][1], G[2][2]), bmul(G[1][2], G[2][1]), -1)
        m2 = badd(bmul(G[1][0], G[2][2]), bmul(G[1][2], G[2][0]), -1)
        m3 = badd(bmul(G[1][0], G[2][1]), bmul(G[1][1], G[2][0]), -1)
        D = badd(badd(bmul(G[0][0], m1), bmul(G[0][1], m2), -1), bmul(G[0][2], m3), 1)
        D = {k: ptrim(v) for k, v in D.items()}
        out.append({k: v for k, v in D.items() if v})
    return out


# ------------------------------------------------------------------ special points and centres (G1E sec. 4.1)
def special_points(c1, c0):
    sp = {}
    for c in (0, 1, -1):
        sp['x=%d' % c] = F(c)
        sp['y=%d' % c] = F(c - c0, c1)
    for c in (0, 2, -2):
        sp['x+y=%d' % c] = F(c - c0, 1 + c1)
    sp['alpha=0'] = F(c0, 1 - c1)
    sp['alpha=beta'] = F(2 - c0, c1 - 1)
    sp['alpha=-beta'] = F(-2 - c0, c1 - 1)
    return sp


def centres(nm, s, c1, c0):
    if nm.startswith('x='):
        return [('uinf',)]
    if nm.startswith('y='):
        return [('u', F(0))]
    if nm == 'x+y=0':
        return [('u', F(-1)), ('u', F(1))]
    if nm.startswith('x+y='):
        return [('u', F(-1))]
    if nm == 'alpha=0':
        return [('u', F(1)), ('u', F(-1))]
    ys = c1 * s + c0
    cx, cy = (F(1), F(-1)) if nm == 'alpha=beta' else (F(-1), F(1))
    if cx == s:
        return [('u', F(1)), ('uinf',)]
    return [('u', F(1)), ('u', (cy - ys) / (cx - s))]


# ------------------------------------------------------------------ local supports
def shifted_affine(M, s):
    """{i: list over a} of dd^DEGX * M((n + e)/dd, u): coefficient of e^a u^i."""
    n, dd = s.numerator, s.denominator
    out = {}
    for i, p in M.items():
        sc = [c * dd ** (DEGX - a) for a, c in enumerate(p)]
        out[i] = taylor_shift(sc + [0] * (DEGX + 1 - len(sc)), n)
    return out


def shifted_inf(M):
    """{i: list over a} of xi^DEGX M(1/xi, u)."""
    out = {}
    for i, p in M.items():
        q = p + [0] * (DEGX + 1 - len(p))
        out[i] = q[::-1]
    return out


def support_centre(Sh, centre):
    """exact support {(a, b)} of the shifted minor in (e, t) at a fibre centre: t = u - q/r (scaled), t = 1/u."""
    sup = set()
    amax = max(len(v) for v in Sh.values())
    for a in range(amax):
        col = [0] * (DEGU + 1)
        for i, v in Sh.items():
            if a < len(v):
                col[i] = v[a]
        if not any(col):
            continue
        if centre[0] == 'uinf':
            for i, c in enumerate(col):
                if c:
                    sup.add((a, DEGU - i))
            continue
        q, r = centre[1].numerator, centre[1].denominator
        sc = [c * r ** (DEGU - i) for i, c in enumerate(col)]      # r^DEGU M(., (q + t)/r)
        for b, c in enumerate(taylor_shift(sc, q)):
            if c:
                sup.add((a, b))
    return sup


def support_curve(Sh, l0, l1):
    """support in (xi, t) of M(xi, u) with u = l0 + l1 xi + t (directly by the binomial expansion)."""
    lp = [[1]]
    for _ in range(DEGU):
        lp.append(pmul(lp[-1], [l0, l1]))
    coef = {}                  # (k = t-power) -> poly in xi
    for i, col in Sh.items():
        if not any(col):
            continue
        for k in range(i + 1):
            term = pscale(pmul(col, lp[i - k]), math.comb(i, k))
            coef[k] = padd(coef.get(k, []), term)
    sup = set()
    for k, p in coef.items():
        for a, c in enumerate(p):
            if c:
                sup.add((a, k))
    return sup


def lower_chain(sup):
    """vertices of the lower boundary of conv(sup) + R_+^2 from the t-axis to the e-axis, as (e-exp, t-exp);
    None if the polyhedron does not meet both axes."""
    if not any(a == 0 for a, b in sup) or not any(b == 0 for a, b in sup):
        return None
    minb = {}
    for a, b in sup:
        if a not in minb or b < minb[a]:
            minb[a] = b
    pts = sorted(minb.items())
    hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][0] - hull[-2][0]) * (p[1] - hull[-2][1]) - \
                (hull[-1][1] - hull[-2][1]) * (p[0] - hull[-2][0]) <= 0:
            hull.pop()
        hull.append(p)
    chain = []
    for p in hull:
        chain.append(p)
        if p[1] == 0:
            break
    # drop leading points that are not on the lower boundary (a point with larger b to the left is fine: the
    # hull from (0, b0) starts at the t-axis)
    return chain


def two_covol(chain):
    """2 * area of the region of the quadrant below the chain (trapezoids; exact integer)."""
    s = 0
    for (a1, b1), (a2, b2) in zip(chain, chain[1:]):
        s += (a2 - a1) * (b1 + b2)
    return s


def local_data_line(Ms, c1, c0, only=None):
    sp = special_points(c1, c0)
    res = {}
    layout = [(nm, ('aff', s), centres(nm, s, c1, c0)) for nm, s in sp.items()]
    layout.append(('inf', ('inf',), [('curve', c1, c0)]))
    for nm, pt, cs in layout:
        if only and nm not in only:
            continue
        Shs = [shifted_affine(M, pt[1]) if pt[0] == 'aff' else shifted_inf(M) for M in Ms]
        conts = [min(a for v in Sh.values() for a, c in enumerate(v) if c) for Sh in Shs]
        sups = []
        for j in range(3):
            row = []
            for ce in cs:
                S = support_curve(Shs[j], ce[1], ce[2]) if ce[0] == 'curve' else support_centre(Shs[j], ce)
                row.append({(a - conts[j], b) for a, b in S})
            sups.append(row)
        chains = [[lower_chain(sups[j][ci]) for ci in range(len(cs))] for j in range(3)]
        lam = []
        for j in (1, 2):
            tot = DEGU * (conts[0] + conts[j])
            for ci in range(len(cs)):
                ch = lower_chain(sups[0][ci] | sups[j][ci])
                tot += two_covol(ch)
            lam.append(tot)
        res[nm] = {'content': conts, 'chains': chains, 'lambda': lam,
                   'centres': [str(c) for c in cs]}
    return res


# ------------------------------------------------------------------ Part B
EXPECTED = {'x=0': 2809, 'y=0': 2809, 'x+y=2': 2809, 'x+y=-2': 2809, 'x=1': 2539, 'x=-1': 2539, 'y=1': 2539,
            'y=-1': 2539, 'x+y=0': 2565, 'alpha=0': 295, 'alpha=beta': 5, 'alpha=-beta': 5, 'inf': 2922}


def part_B(c=-2, store='B_ref_c-2.json'):
    say('Part B: full recomputation on the line y = %d (x - 2) + 5 from the tensor file' % c)
    names, tens = load_tensors()
    maxdeg = max(i + j for A in tens for Ak in A for (i, j) in Ak)
    maxy = max(j for A in tens for Ak in A for (i, j) in Ak)
    say('  tensors loaded (A_k = W_k Q_k): max total degree %d, max y-degree %d' % (maxdeg, maxy))
    c1, c0 = c, 5 - 2 * c
    rows = rows_on_line(tens, c1, c0)
    say('  rows on the line done')
    Ms = minors(rows, make_Cs())
    say('  minors done: x-degrees %s, u-degrees %s' % ([max(len(v) - 1 for v in M.values()) for M in Ms],
                                                       [max(M) for M in Ms]))
    # sanity value for comparison with G1E's p6 log is only possible on y = 7x + 3; here print a hash-like value
    res = local_data_line(Ms, c1, c0)
    total = 0
    ok = True
    for nm, d in res.items():
        m = min(d['lambda'])
        total += m
        good = (m == EXPECTED[nm])
        ok &= good
        say('  %-12s content %s centres %s chains(M_0) %s  lambda %s  expected %d: %s' % (
            nm, d['content'], d['centres'], d['chains'][0], d['lambda'], EXPECTED[nm], 'ok' if good else 'DIFFER'))
    say('Part B: sum of the lower bounds = %d (expected 27184): %s' % (total, ok and total == 27184))
    json.dump({'note': 'Written by an AI model (h1), not read by a person.', 'slope': c, 'data': res,
               'total': total}, open(store, 'w'))
    return ok and total == 27184


# ------------------------------------------------------------------ Part A
def lower_fn(chain):
    """f(b) = least e-exponent on the lower boundary at t-height b (Fraction), for 0 <= b <= chain[0][1]."""
    def f(b):
        if b >= chain[0][1]:
            return F(0)
        for (a1, b1), (a2, b2) in zip(chain, chain[1:]):
            if b2 <= b <= b1:
                return a1 + F(a2 - a1) * (b1 - b) / (b1 - b2)
        return F(chain[-1][0])
    return f


def inside(chain_s, cont_s, chain_r, cont_r):
    """every vertex of the specialisation's region lies in the reference region (content-shifted)."""
    f = lower_fn(chain_r)
    for a, b in chain_s:
        A = a + cont_s - cont_r
        if A < 0 or A < f(b):
            return False
    return cont_s >= cont_r


def hs_multiplicity(chain, nmax=40):
    """e(J), J = (monomials of the chain vertices), by the Hilbert-Samuel function l(n) = #{monomials not in J^n}
    computed by counting; returns the list of second differences l(n+1) - 2 l(n) + l(n-1) for the last n."""
    gens = [tuple(v) for v in chain]

    def colength(n):
        # J^n generated by sums of n generators (multisets); for each a, the least b of a monomial in J^n with
        # e-exponent <= a; count lattice points below
        best = {}
        from itertools import combinations_with_replacement
        for combo in combinations_with_replacement(range(len(gens)), n):
            a = sum(gens[k][0] for k in combo)
            b = sum(gens[k][1] for k in combo)
            if a not in best or b < best[a]:
                best[a] = b
        amax = max(best)
        cnt = 0
        cur = None
        for a in range(amax + 1):
            if a in best:
                cur = best[a] if cur is None else min(cur, best[a])
            cnt += cur if cur is not None else 0
        # for a < smallest a with a generator: no monomial of J^n has e-exponent <= a -> infinite colength;
        # here the chain starts at a = 0, so cur is defined from a = 0
        return cnt
    ls = [colength(n) for n in range(nmax - 3, nmax + 1)]
    return [ls[i + 1] - 2 * ls[i] + ls[i - 1] for i in range(1, len(ls) - 1)]


def part_A(nsample=60):
    say('Part A: G1E stored local data (gen_spec), sample of specialisations')
    files = {}
    for fn in os.listdir(GEN_SPEC):
        if fn.startswith('spec_c') and fn.endswith('.json'):
            files[int(fn[6:-5])] = os.path.join(GEN_SPEC, fn)
    say('  %d files' % len(files))
    allslopes = sorted(files)
    # order of the slopes in G1E's pencil list = order of computation; the counts per point need it
    datas = {c: json.load(open(files[c])) for c in allslopes}
    ref = datas[-2]['data']
    rnd = random.Random(31337)
    extremes = sorted(allslopes, key=abs)[-6:] + [max(allslopes), min(allslopes)]
    cover = {}
    for c in allslopes:
        for nm in datas[c]['data']:
            cover.setdefault(nm, []).append(c)
    largest = [max(cover[nm], key=abs) for nm in cover]
    if nsample == 'all':
        sample = sorted(allslopes, key=abs)
    else:
        sample = sorted(set([-2] + extremes + largest + rnd.sample(allslopes, nsample)), key=abs)
    say('  sample: %d slopes, |c| up to %d; extremes %s' % (len(sample), max(abs(c) for c in sample),
                                                           sorted(set(extremes + largest))))
    ok = True
    chains_seen = {}
    full_sums = []
    for c in sample:
        d = datas[c]
        assert d['slope'] == c and d['line'] == [c, 5 - 2 * c], c
        tot = 0
        for nm, dd in d['data'].items():
            rr = ref[nm]
            lam = []
            for j in (1, 2):
                t = DEGU * (dd['content'][0] + dd['content'][j])
                for ci, cen in enumerate(dd['centres']):
                    ch0 = [tuple(v) for v in cen['minors'][0]['chain']]
                    chj = [tuple(v) for v in cen['minors'][j]['chain']]
                    t += two_covol(lower_chain(set(ch0) | set(chj)))
                lam.append(t)
            for j in range(3):
                for ci, cen in enumerate(dd['centres']):
                    ch = [tuple(v) for v in cen['minors'][j]['chain']]
                    chains_seen[tuple(ch)] = two_covol(ch)
                    # stored e equals my 2 covol of the stored chain
                    ok &= (cen['minors'][j]['e'] == two_covol(ch))
                    # the stored chain is its own lower hull (convex, decreasing)
                    ok &= (lower_chain(set(ch)) == ch)
                    # containment in the reference region
                    rch = [tuple(v) for v in rr['centres'][ci]['minors'][j]['chain']]
                    ok &= inside(ch, dd['content'][j], rch, rr['content'][j])
            ok &= (min(lam) == EXPECTED[nm])
            tot += min(lam)
        if len(d['data']) == 13:
            full_sums.append((c, tot))
    say('  per point: stored e = my 2 covol, chains convex, inside the c* = -2 region, bounds = table: %s' % ok)
    say('  slopes of the sample with all 13 points: %d, sums: %s' % (
        len(full_sums), sorted(set(t for c, t in full_sums))))
    ok &= all(t == 27184 for c, t in full_sums)
    # multiplicities by the Hilbert-Samuel function
    mult_ok = True
    for ch, cv in sorted(chains_seen.items(), key=lambda kv: kv[1]):
        sd = hs_multiplicity(list(ch), nmax=30 if len(ch) > 3 else 40)
        good = all(v == cv for v in sd)
        mult_ok &= good
        nm_ = 30 if len(ch) > 3 else 40
        say('  chain %s: 2 covol %d; second differences of l(k[e,t]/J^n) at n = %d, %d: %s: %s' % (
            list(ch), cv, nm_ - 2, nm_ - 1, sd, 'equal' if good else 'DIFFER'))
    # kill tests of the containment test and of the 2 covol code
    rch = [tuple(v) for v in ref['x=0']['centres'][0]['minors'][0]['chain']]          # (0,47) (23,1) (24,0)
    moved = [rch[0], (rch[1][0] - 1, rch[1][1]), rch[2]]
    kt1 = not inside(moved, 12, rch, 12)
    kt2 = not inside(rch, 11, rch, 12)
    kt3 = two_covol([(0, 2), (2, 0)]) == 4 and two_covol(lower_chain({(0, 2), (1, 1), (2, 0)})) == 4 and \
        two_covol(lower_chain({(0, 3), (1, 2), (3, 0), (2, 2)})) == 9
    kt4 = hs_multiplicity([(0, 2), (2, 0)], nmax=12) == [4, 4]
    say('  kill tests: vertex moved below the reference chain detected: %s; smaller content detected: %s; '
        '2 covol of (x^2, y^2), (e^2, et, t^2), (t^3, e t^2, e^3): 4, 4, 9: %s; e((e^2, t^2)) = 4 by the '
        'Hilbert-Samuel count: %s' % (kt1, kt2, kt3, kt4))
    ok &= kt1 and kt2 and kt3 and kt4
    say('Part A verdict: %s; multiplicities: %s' % (ok, mult_ok))
    # counts per point (Lemma D needs > deg_bound specialisations)
    return ok and mult_ok, {nm: len(v) for nm, v in cover.items()}, allslopes


# ------------------------------------------------------------------ Part D
def deg_bounds():
    """Lemma D, recomputed: c-degree of the minors' coefficients <= 3 * (c-degree of the row entries)."""
    names, tens = load_tensors()
    tot = max(i + j for A in tens for Ak in A for (i, j) in Ak)
    ydeg = max(j for A in tens for Ak in A for (i, j) in Ak)
    entry = tot                      # G1E's bound uses the total degree 78 (y-degree 64 gives the sharper one)
    base = 3 * entry                 # 234 (a 3 x 3 minor; the C_j are constants)
    sharp = 3 * ydeg                 # 192
    b = {'const point, const centre': base, 'moving point (+ DEGX)': base + DEGX,
         'moving point and moving centre (+ DEGU)': base + DEGX + DEGU, 'infinity (+ DEGU)': base + DEGU}
    return tot, ydeg, base, sharp, b


def part_D(counts, slopes):
    say('Part D: arithmetic of Lemma D')
    tot, ydeg, base, sharp, b = deg_bounds()
    say('  total degree of the A_k: %d, y-degree: %d; minor coefficients have c-degree <= 3*%d = %d (sharper: 3*%d '
        '= %d)' % (tot, ydeg, tot, base, ydeg, sharp))
    for k, v in b.items():
        say('  %-42s %d' % (k, v))
    need = {}
    for nm in counts:
        if nm in ('x=0', 'x=1', 'x=-1'):
            need[nm] = b['const point, const centre']
        elif nm in ('alpha=beta', 'alpha=-beta'):
            need[nm] = b['moving point and moving centre (+ DEGU)']
        elif nm == 'inf':
            need[nm] = b['infinity (+ DEGU)']
        else:
            need[nm] = b['moving point (+ DEGX)']
    ok = True
    for nm in sorted(counts):
        good = counts[nm] > need[nm]
        ok &= good
        say('  %-12s specialisations %d > %d: %s' % (nm, counts[nm], need[nm], good))
    # which points move with c: s(c) on L_c: y = c (x - 2) + 5
    import itertools
    # denominators Q(c) S(c) at every slope used, distinctness, general position
    bad = []
    for c in slopes:
        c1, c0 = c, 5 - 2 * c
        if c in (0, 1, -1):
            bad.append((c, 'slope of special lines'))
            continue
        sp = special_points(c1, c0)
        if len(set(sp.values())) != 12:
            bad.append((c, 'special points coincide'))
        for nm, s in sp.items():
            cs = centres(nm, s, c1, c0)
            keys = [str(x) for x in cs]
            if len(set(keys)) != len(keys):
                bad.append((c, 'centres coincide at ' + nm))
        # denominators: Q(c) = c, 1 + c, 1 - c, c - 1; S(c) = c - 2 (alpha = beta), 8 - 3c (alpha = -beta)
        for q in (c, 1 + c, 1 - c, c - 1, c - 2, 8 - 3 * c):
            if q == 0:
                bad.append((c, 'denominator vanishes'))
        # the centres of alpha = +-beta are the stated rational functions of c
        s_ab, s_amb = sp['alpha=beta'], sp['alpha=-beta']
        u_ab = centres('alpha=beta', s_ab, c1, c0)[1][1]
        u_amb = centres('alpha=-beta', s_amb, c1, c0)[1][1]
        if u_ab != F(5 * c - 6, c - 2) or u_amb != F(c + 4, 8 - 3 * c):
            bad.append((c, 'centre formula'))
        if s_ab != F(2 * c - 3, c - 1) or s_amb != F(2 * c - 7, c - 1):
            bad.append((c, 'point formula'))
    ok &= not bad and len(set(slopes)) == len(slopes)
    say('  %d slopes: distinct, in general position, denominators Q(c*)S(c*) != 0, centre/point formulas of '
        'Lemma D: %s %s' % (len(slopes), not bad, bad[:5]))
    say('Part D verdict: %s' % ok)
    return ok


if __name__ == '__main__':
    parts = sys.argv[1:] or ['D', 'A', 'B']
    NS = 'all' if 'all' in parts else 60
    print('Written by an AI model (h1), not read by a person.')
    res = {}
    counts = slopes = None
    if 'A' in parts or 'D' in parts:
        okA, counts, slopes = part_A(NS)
        res['A'] = okA
    if 'D' in parts:
        res['D'] = part_D(counts, slopes)
    if 'B' in parts:
        res['B'] = part_B()
    for a in parts:
        if a.startswith('B='):
            c = int(a[2:])
            res[a] = part_B(c, 'B_c%d.json' % c)
    say('verdicts: %s' % res)
