# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/els_D.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Direct local solubility of D = {F0, F8, F4 all squares} at the ratio m:n.
AI-written (Claude), unreviewed. No Selmer code is used.

D: points (X:W) in P^1(Q_p) with W*l_i(X,W) a square in Q_p (0 allowed), i=0,1,2, where
  l0 = n^2 X + m^2 W  (F0),  l1 = m^2 X + n^2 W  (F8),  l2 = 2b (X + W)  (F4),  b = m^2+n^2.
(X = (u/v)^2 affine coordinate, W = w^2.)  Equivalent affine form: z0^2 = n^2 X + m^2,
z1^2 = m^2 X + n^2, z2^2 = 2b(X+1), plus the point at infinity when 2b is a square.
Search: recursive p-adic ball subdivision on the two charts W=1 (X in Z_p, and X = 1/Y) .
"""
import sys, math
from fractions import Fraction as Fr

def vp(x, p):
    if x == 0: return 10**9
    x = abs(x); v = 0
    while x % p == 0: x //= p; v += 1
    return v

def sqclass_known(val, prec, p):
    """val: rational known mod p^prec (absolute). Return square class or None if undetermined.
    class = (v mod 2, unit class) ; unit class: Legendre symbol (p odd) or unit mod 8 (p=2)."""
    num, den = val.numerator, val.denominator
    if num == 0: return None
    v = vp(num, p) - vp(den, p)
    rel = prec - v   # relative precision of the unit part
    need = 1 if p > 2 else 3
    if rel < need: return None
    u = Fr(num, p**vp(num,p)) / Fr(den, p**vp(den,p))
    mod = p if p > 2 else 8
    ui = (u.numerator * pow(u.denominator, -1, mod)) % mod
    if p > 2:
        return (v % 2, pow(ui, (p-1)//2, p))
    return (v % 2, ui)

def is_sq(cls, p):
    return cls[0] == 0 and (cls[1] == 1)

def mul(c1, c2, p):
    mod = p if p > 2 else 8
    if p > 2:
        return ((c1[0]+c2[0]) % 2, (c1[1]*c2[1]) % p)
    return ((c1[0]+c2[0]) % 2, (c1[1]*c2[1]) % 8)

def els_at_p(m, n, p, maxdepth=40):
    b = m*m + n*n
    # chart A: W=1, X in Q_p.  quantities q_i = l_i(X,1) (W=1 square).  linear in X.
    lin = [(n*n, m*m), (m*m, n*n), (2*b, 2*b)]     # alpha*X + beta
    roots = [Fr(-be, al) for al, be in lin]
    def eval_lin(al, be, X): return al*X + be
    # exact check at the rational roots (a coordinate becomes 0)
    for r in roots:
        vals = [eval_lin(al, be, r) for al, be in lin]
        ok = True
        for v in vals:
            if v == 0: continue
            c = sqclass_known(v, 10**6, p)
            if not is_sq(c, p): ok = False
        if ok: return True
    # point at infinity: need n^2, m^2, 2b squares -> 2b square
    c = sqclass_known(Fr(2*b), 10**6, p)
    if is_sq(c, p): return True
    # chart A1: X in p^{-k} Z_p for k up to K : write X = c + p^r * Z_p balls
    # we cover Q_p by: X in Z_p, and X = 1/Y with Y in p Z_p.
    def classes_of_all(p):
        if p > 2: return [(e, u) for e in (0, 1) for u in (1, p-1)]
        return [(e, u) for e in (0, 1) for u in (1, 3, 5, 7)]
    def search(center, r, forms, depth):
        # forms: quantities, each a product of linear factors (alpha, beta) in t, t in ball center + p^r Z_p.
        # A factor is 'determined' if its square class is constant on the ball; otherwise the ball
        # contains its root rho = -beta/alpha. If all undetermined factors share one root, the class of
        # (t - rho) ranges over every square class on the punctured ball, so the question is finite.
        det = []; rootf = []; refine = False
        for qi, q in enumerate(forms):
            cls = (0, 1); rf = []
            for al, be in q:
                val = al*center + be
                prec = vp(al.numerator, p) - vp(al.denominator, p) + r
                if val == 0 or vp(Fr(val).numerator, p) - vp(Fr(val).denominator, p) >= prec:
                    rf.append((al, be))          # the ball contains the root of this factor
                    continue
                cc = sqclass_known(Fr(val), prec, p)
                if cc is None:
                    refine = True                # p = 2: unit not yet known mod 8
                else:
                    cls = mul(cls, cc, p)
            det.append(cls); rootf.append(rf)
        rts = set(Fr(-be, al) for rf in rootf for al, be in rf)
        if refine:
            if depth > maxdepth: return None
            res = False
            for d in range(p):
                rr = search(center + d * p**r, r+1, forms, depth+1)
                if rr is True: return True
                if rr is None: res = None
            return res
        if len(rts) == 0:
            return all(is_sq(c, p) for c in det)
        # prune: a quantity with no root factor that is a nonsquare kills the ball
        if any(not rf and not is_sq(c, p) for c, rf in zip(det, rootf)): return False
        if len(rts) == 1:
            # each root factor al*(t - rho): class = class(al) * s, s free over all classes (t != rho);
            # t = rho itself gives value 0 (a square) for that quantity.
            nroot = sum(1 for rf in rootf if rf)
            # t = rho is a genuine point (one coordinate z_i = 0) only when a single quantity vanishes there;
            # in chart B the factor Y is common to all three and Y = 0 is the point at infinity, checked apart.
            for s in classes_of_all(p) + (['zero'] if nroot == 1 else []):
                ok = True
                for c, rf in zip(det, rootf):
                    if not rf:
                        continue
                    if s == 'zero':
                        continue   # quantity is 0, a square
                    cc = c
                    for al, be in rf:
                        cc = mul(cc, sqclass_known(Fr(al), 10**6, p), p)
                        cc = mul(cc, s, p)
                    if not is_sq(cc, p): ok = False; break
                if s == 'zero':
                    # all quantities without the root factor must be squares (already checked) -> point t = rho
                    # but rho must lie in this ball (it does) and the other root-factor-free quantities squares
                    ok = all(is_sq(c, p) for c, rf in zip(det, rootf) if not rf)
                    # quantities with root factor vanish at rho: squares
                    # also determined parts of root-factor quantities are irrelevant (value 0)
                if ok: return True
            return False
        if depth > maxdepth: return None
        res = False
        for d in range(p):
            rr = search(center + d * p**r, r+1, forms, depth+1)
            if rr is True: return True
            if rr is None: res = None
        return res
    formsA = [[(Fr(al), Fr(be))] for al, be in lin]
    rA = search(Fr(0), 0, formsA, 0)
    if rA is True: return True
    # chart B: X = 1/Y, Y in pZ_p, W=1 -> l_i = (al + be*Y)/Y ; square iff Y*(al+be*Y) square
    formsB = [[(Fr(1), Fr(0)), (Fr(be), Fr(al))] for al, be in lin]
    rB = search(Fr(0), 1, formsB, 0)
    if rB is True: return True
    if rA is None or rB is None: return None
    return False

def factor_small(x):
    f = {}; d = 2
    while d*d <= x:
        while x % d == 0: f[d] = f.get(d,0)+1; x //= d
        d += 1
    if x > 1: f[x] = f.get(x,0)+1
    return f

def bad_primes(m, n):
    b = m*m+n*n; a = m*m-n*n
    ps = {2}
    for x in (m, n, a, b):
        ps |= set(factor_small(abs(x)).keys())
    return sorted(ps)

def els(m, n):
    """returns (True/False/None, failing primes)"""
    fails = []; und = []
    for p in bad_primes(m, n):
        r = els_at_p(m, n, p)
        if r is False: fails.append(p)
        elif r is None: und.append(p)
    if fails: return False, fails
    if und: return None, und
    return True, []

if __name__ == '__main__':
    M = int(sys.argv[1])
    for m in range(2, M+1):
        for n in range(1, m):
            if math.gcd(m, n) != 1: continue
            r, ps = els(m, n)
            print(m, n, r, ' '.join(map(str, ps)))
