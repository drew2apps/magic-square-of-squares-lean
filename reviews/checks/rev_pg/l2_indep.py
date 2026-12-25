Written with Claude (an AI model)
# REV_PG: independent re-implementation of proof_g2 section A (L_2 by exhaustion of P^1(Q_2)^2 into residue cells).
# Different precision method from l2_exhaust.py: every polynomial quantity is expanded EXACTLY as a polynomial in the
# cell variables (z1, z2) (x = t + 2^n z), so Q = c00 mod 2^e on the whole cell, e = min v(coefficient) over the
# non-constant monomials (rigorous, no precision bookkeeping).  Own Q_2 Hilbert symbol, own K_2-square test (unit square
# iff it is a square mod 8 in Z[i]).  Only the root-of-sqrt step uses the same 2-adic fact as l2_exhaust (P3: every root
# of F is +-y0 mod 2^(e - v/2 - 1)), re-proved in rev_pg.md.
# usage: python3 -I -c "$(tail -n +2 l2_indep.py)" c d [maxlevel]
import sys, time

def v2(n):
    n = abs(n)
    if n == 0:
        return 10 ** 9
    v = 0
    while n % 2 == 0:
        n //= 2; v += 1
    return v

# polynomials in (z1, z2): dict {(i, j): coef}
def padd(P, Q, s=1):
    R = dict(P)
    for k, c in Q.items():
        R[k] = R.get(k, 0) + s * c
    return {k: c for k, c in R.items() if c}
def pmul(P, Q):
    R = {}
    for (i, j), c in P.items():
        for (k, l), d in Q.items():
            R[(i + k, j + l)] = R.get((i + k, j + l), 0) + c * d
    return {k: c for k, c in R.items() if c}
def psc(c, P):
    return {k: c * x for k, x in P.items() if c * x}
def bound(P):
    c0 = P.get((0, 0), 0)
    e = min([v2(c) for k, c in P.items() if k != (0, 0)] + [10 ** 9])
    return c0, e

def cls(c, e):
    """Q_2 class (v mod 2, u mod 8) of a quantity = c mod 2^e on the cell; None if undetermined."""
    if c % (1 << min(e, 4000)) == 0:
        return None
    v = v2(c)
    if v + 3 > e:
        return None
    return (v % 2, (c >> v) % 8)

def hilb2(a, b):
    (al, u), (be, w) = a, b
    eps = lambda x: ((x - 1) // 2) % 2
    om = lambda x: ((x * x - 1) // 8) % 2
    return (eps(u) * eps(w) + al * om(w) + be * om(u)) % 2

SQ8 = set()
for x in range(8):
    for y in range(8):
        if (x + y) % 2:
            SQ8.add(((x * x - y * y) % 8, (2 * x * y) % 8))

def k2_square(X, eX, Y, eY):
    """True/False/None: is X + iY (X = X mod 2^eX, Y mod 2^eY) a square in Q_2(i)*?"""
    P = min(eX, eY, 4000)
    X %= 1 << P; Y %= 1 << P
    if X == 0 and Y == 0:
        return None
    v = 0
    while (X - Y) % 2 == 0:
        if P < 2:
            return None
        X, Y = (X + Y) // 2, (Y - X) // 2
        P -= 1
        X %= 1 << P; Y %= 1 << P
        v += 1
        if X == 0 and Y == 0:
            return None
    if P < 3:
        return None
    if v % 2:
        return False
    return (X % 8, Y % 8) in SQ8

def sqrt_unit2(u, m):
    """w with w^2 = u mod 2^m (u = 1 mod 8)."""
    w = 1
    for j in range(3, m):
        if (w * w - u) % (1 << (j + 1)):
            w += 1 << (j - 1)
    return w

def run(c, d, maxlevel=14, mut=False):
    # T = (c + d i)(r + i s)^2
    def tforms(cell, which):
        ch, t, n = cell
        var = (1, 0) if which == 0 else (0, 1)
        X = {(0, 0): t, var: 1 << n}
        one = {(0, 0): 1}
        r, s = (X, one) if ch == 0 else (one, X)
        rr, ss, rs = pmul(r, r), pmul(s, s), pmul(r, s)
        q, w = padd(rr, ss, -1), psc(2, rs)
        f1 = padd(psc(c, q), psc(d, w), -1)
        f2 = padd(psc(d, q), psc(c, w))
        return f1, f2
    stats = {'leaves': 0, 'empty': 0, 'root': 0, 'undec': 0, 'maxn': 0, 'vals': {}, 'W': 0}
    stack = []
    def cells0():
        return [(0, t, 2) for t in range(4)] + [(1, t, 2) for t in (0, 2)]
    for a in cells0():
        for b in cells0():
            stack.append((a, b))
    while stack:
        tc, sc = stack.pop()
        res = decide(tc, sc, tforms, mut)
        if res is None:
            if max(tc[2], sc[2]) >= maxlevel:
                stats['undec'] += 1
                continue
            kt = [tc] if tc[2] > sc[2] else [(tc[0], tc[1], tc[2] + 1), (tc[0], tc[1] + (1 << tc[2]), tc[2] + 1)]
            ks = [sc] if sc[2] > tc[2] else [(sc[0], sc[1], sc[2] + 1), (sc[0], sc[1] + (1 << sc[2]), sc[2] + 1)]
            for x in kt:
                for y in ks:
                    stack.append((x, y))
            continue
        stats['leaves'] += 1
        stats['maxn'] = max(stats['maxn'], tc[2], sc[2])
        kind, vals, inW, root = res
        if kind == 'empty':
            stats['empty'] += 1
            continue
        stats['root'] += root
        stats['W'] += inW
        for x in vals:
            stats['vals'][x] = stats['vals'].get(x, 0) + 1
    return stats

def decide(tc, sc, tforms, mut):
    s1, s2 = tforms(tc, 0)
    t1, t2 = tforms(sc, 1)
    A, B = padd(t1, t2), padd(t1, t2, -1)
    a, b = padd(s1, s2), padd(s1, s2, -1)
    X3, Y3, X4, Y4 = pmul(A, s1), pmul(B, s2), pmul(B, s1), pmul(A, s2)
    F3 = padd(pmul(X3, X3), pmul(Y3, Y3)); F4 = padd(pmul(X4, X4), pmul(Y4, Y4))
    X34 = padd(pmul(X3, X4), pmul(Y3, Y4), -1); Y34 = padd(pmul(X3, Y4), pmul(X4, Y3))
    Z1x, Z1y, Z2x, Z2y = pmul(a, t1), pmul(b, t2), pmul(b, t1), pmul(a, t2)
    F1 = padd(pmul(Z1x, Z1x), pmul(Z1y, Z1y)); F2 = padd(pmul(Z2x, Z2x), pmul(Z2y, Z2y))
    f3, e3 = bound(F3)
    c3 = cls(f3, e3)
    if c3 is None:
        return None
    if c3 != (0, 1):
        return ('empty', None, 0, 0)
    c4 = cls(*bound(F4))
    if c4 is None:
        return None
    if c4 != (0, 1):
        return ('empty', None, 0, 0)
    xz, ex = bound(X34); yz, ey = bound(Y34)
    kz = k2_square(xz, ex, yz, ey)
    if kz is None:
        return None
    if not kz:
        return ('empty', None, 0, 0)
    c1, c2 = cls(*bound(F1)), cls(*bound(F2))
    if c1 is None or c2 is None:
        return None
    inW = 1 if (c1 == (0, 1) and c2 == (0, 1)) else 0
    v = v2(f3)
    m = e3 - v
    w = sqrt_unit2((f3 >> v) % (1 << m), m)
    y0 = w << (v // 2)
    ey3 = v // 2 + m - 1                   # every root of F3 on the cell is +-y0 mod 2^ey3
    x3, ex3 = bound(X3); yy3, eyy3 = bound(Y3)
    cs1, cs2 = cls(*bound(s1)), cls(*bound(s2))
    vals = set(); root = 0
    for sg in (1, -1):
        y = sg * y0
        cy = cls(y, ey3)
        if cy is None:
            return None
        cx = cls(y + x3, min(ey3, ex3)) or cls(y - x3, min(ey3, ex3))
        cyy = cls(y + yy3, min(ey3, eyy3)) or cls(y - yy3, min(ey3, eyy3))
        if cx is None or cyy is None:
            return None
        al = ((cy[0] + cx[0]) % 2, (cy[1] * cx[1]) % 8)
        be = ((cy[0] + cyy[0]) % 2, (cy[1] * cyy[1]) % 8)
        I = 0 if mut else hilb2((1, 1), cy)
        for (cs, cc) in ((cs1, al), (cs2, be)):
            if cs is None:
                if cc == (0, 1):
                    root = 1
                    continue
                return None
            I ^= hilb2(cs, cc)
        vals.add(I)
    return ('ok', vals, inW, root)

if __name__ == '__main__':
    c, d = int(sys.argv[1]), int(sys.argv[2])
    ml = int(sys.argv[3]) if len(sys.argv) > 3 else 14
    mut = len(sys.argv) > 4 and sys.argv[4] == 'mut'
    t0 = time.time()
    st = run(c, d, ml, mut)
    flag = ((c % 8 in (3, 5)) + (d % 8 == 4)) % 2
    st.update(pi=(c, d), flag=flag, mut=mut, secs=round(time.time() - t0))
    print(st, flush=True)
