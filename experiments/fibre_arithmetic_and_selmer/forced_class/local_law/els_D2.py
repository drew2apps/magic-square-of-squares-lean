# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/els_D2.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Direct local solubility of D = {F0, F8, F4 all squares} at the ratio m:n, fast version.
AI-written (Claude), unreviewed. Uses no Selmer or descent code.

D(Q_p) != {} iff some (X:W) in P^1(Q_p), W != 0, makes W*l_i(X,W) squares (0 allowed) for
  l0 = n^2 X + m^2 W, l1 = m^2 X + n^2 W, l2 = 2b (X + W), b = m^2 + n^2,
or W = 0 and 2b is a square in Q_p (the point at infinity of the affine model
  z0^2 = n^2 X + m^2, z1^2 = m^2 X + n^2, z2^2 = 2b (X + 1)).
Charts: (A) W = 1, X in Q_p, written as X in Z_p or X = 1/Y with Y in pZ_p (chart B: the quantities
become Y*(alpha + beta*Y), up to the square Y^2).
p-adic balls c + p^r Z_p are searched. A linear factor A*(beta' + d + p t) on the ball (X = c + p^r(d + p t))
whose root lies in the ball has square class class(A)*chi(beta' + d) when d != -beta' (mod p) (p odd), so all
residues d outside the root residues are handled together ("generic block"): we look for one d there with
every quantity a square (Hensel: units that are squares mod p are squares in Z_p, p odd). Root residues are
searched recursively. A ball with a single root inside is decided exactly (t - rho runs over every class).
p = 2 uses plain subdivision with classes mod 8.
"""
import sys, math
from fractions import Fraction as Fr

def vp(x, p):
    if x == 0: return 10**9
    if isinstance(x, Fr):
        return vp(x.numerator, p) - vp(x.denominator, p)
    x = abs(x); v = 0
    while x % p == 0: x //= p; v += 1
    return v

def unit_part(x, p):
    x = Fr(x)
    num, den = x.numerator, x.denominator
    while num % p == 0: num //= p
    while den % p == 0: den //= p
    return num, den

def sqclass(x, p):
    """exact square class of a nonzero rational in Q_p: (v mod 2, chi) with chi = +-1 (p odd) or unit mod 8 (p=2)."""
    v = vp(x, p); num, den = unit_part(x, p)
    if p > 2:
        u = (num * pow(den, -1, p)) % p
        return (v % 2, 1 if pow(u, (p-1)//2, p) == 1 else -1)
    return (v % 2, (num * pow(den, -1, 8)) % 8)

def sqclass_prec(x, prec, p):
    """class of every element of x + p^prec Z_p, or None if not constant there."""
    if x == 0: return None
    v = vp(x, p)
    if prec - v < (1 if p > 2 else 3): return None
    return sqclass(x, p)

ONE = lambda p: (0, 1)
def mul(c1, c2, p):
    if p > 2: return ((c1[0]+c2[0]) % 2, c1[1]*c2[1])
    return ((c1[0]+c2[0]) % 2, (c1[1]*c2[1]) % 8)
def is_sq(c): return c[0] == 0 and c[1] == 1
def all_classes(p):
    return [(e, u) for e in (0, 1) for u in ((1, -1) if p > 2 else (1, 3, 5, 7))]

def chi(x, p):
    x %= p
    return 1 if pow(x, (p-1)//2, p) == 1 else -1

def search(p, forms, c, r, depth, maxdepth=60):
    """forms: list of quantities, each a list of linear factors (al, be) meaning al*X + be.
    Ball: X in c + p^r Z_p. Returns True / False / None (depth exceeded)."""
    det = []; rootf = []; refine = False
    for q in forms:
        cls = (0, 1); rf = []
        for al, be in q:
            val = al*c + be
            prec = vp(al, p) + r
            if val == 0 or vp(val, p) >= prec:
                rf.append((al, be)); continue
            cc = sqclass_prec(val, prec, p)
            if cc is None: refine = True
            else: cls = mul(cls, cc, p)
        det.append(cls); rootf.append(rf)
    if not refine:
        if any(not rf and not is_sq(cl) for cl, rf in zip(det, rootf)): return False
        rts = set(Fr(-be) / al for rf in rootf for al, be in rf)
        if not rts:
            return all(is_sq(cl) for cl in det)
        if len(rts) == 1:
            nroot = sum(1 for rf in rootf if rf)
            if nroot == 1:   # the root itself: one coordinate is 0, others are the determined classes
                if all(is_sq(cl) for cl, rf in zip(det, rootf) if not rf): return True
            for s in all_classes(p):
                ok = True
                for cl, rf in zip(det, rootf):
                    if not rf: continue
                    cc = cl
                    for al, be in rf:
                        cc = mul(mul(cc, sqclass(al, p), p), s, p)
                    if not is_sq(cc): ok = False; break
                if ok: return True
            return False
    if depth > maxdepth: return None
    if p == 2 or refine:
        res = False
        for d in range(p):
            rr = search(p, forms, c + d * p**r, r+1, depth+1, maxdepth)
            if rr is True: return True
            if rr is None: res = None
        return res
    # p odd, several roots in the ball: root residues recursively, the rest as one generic block.
    pr = Fr(p)**r
    shifts = {}   # residue -> list
    info = []     # per quantity: list of (classA, beta' mod p) for root factors
    for cl, rf in zip(det, rootf):
        lst = []
        for al, be in rf:
            A = al * pr
            betap = (al*c + be) / A          # p-integral
            num, den = betap.numerator, betap.denominator
            bmod = (num * pow(den, -1, p)) % p
            lst.append((sqclass(A, p), bmod))
            shifts[(-bmod) % p] = True
        info.append(lst)
    # generic block: valuation parity must already work out
    def gen_ok(d):
        for cl, lst in zip(det, info):
            cc = cl
            for cA, bm in lst:
                cc = mul(mul(cc, cA, p), (0, chi(bm + d, p)), p)
            if not is_sq(cc): return False
        return True
    parity_ok = True
    for cl, lst in zip(det, info):
        e = cl[0]
        for cA, bm in lst: e += cA[0]
        if e % 2: parity_ok = False
    if parity_ok:
        for d in range(p):
            if d in shifts: continue
            if gen_ok(d): return True
    res = False
    for d in shifts:
        rr = search(p, forms, c + d * p**r, r+1, depth+1, maxdepth)
        if rr is True: return True
        if rr is None: res = None
    return res

def els_at_p(m, n, p):
    b = m*m + n*n
    lin = [(n*n, m*m), (m*m, n*n), (2*b, 2*b)]
    if is_sq(sqclass(2*b, p)): return True            # point at infinity
    formsA = [[(Fr(al), Fr(be))] for al, be in lin]
    rA = search(p, formsA, Fr(0), 0, 0)
    if rA is True: return True
    formsB = [[(Fr(1), Fr(0)), (Fr(be), Fr(al))] for al, be in lin]
    rB = search(p, formsB, Fr(0), 1, 0)
    if rB is True: return True
    if rA is None or rB is None: return None
    return False

def factor(x):
    f = {}; d = 2
    while d*d <= x:
        while x % d == 0: f[d] = f.get(d, 0)+1; x //= d
        d += 1 if d == 2 else 2
    if x > 1: f[x] = f.get(x, 0)+1
    return f

def bad_primes(m, n):
    ps = {2}
    for x in (m, n, m-n, m+n, m*m+n*n):
        ps |= set(factor(abs(x)))
    return sorted(ps)

def els(m, n):
    fails = []; und = []
    for p in bad_primes(m, n):
        r = els_at_p(m, n, p)
        if r is False: fails.append(p)
        elif r is None: und.append(p)
    if fails: return False, fails
    if und: return None, und
    return True, []

if __name__ == '__main__':
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for m in range(lo, hi+1):
        for n in range(1, m):
            if math.gcd(m, n) != 1: continue
            r, ps = els(m, n)
            print(m, n, r, ' '.join(map(str, ps)))
