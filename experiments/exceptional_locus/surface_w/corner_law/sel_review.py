# Written with Claude (an AI model) (the research of 7-8 December 2026).
# COPY of next/push/review/sel.py (read-only original), used unchanged by push4_twist.
# Written with Claude (an AI model). Reviewer's independent fake 2-Selmer computation on the fibre F_tau.
# Forms: C_j = X_j^2 + Y_j^2, X_j, Y_j integer linear forms in (t1,t2). Class of a point: d_j = (w_j + X_j) mod squares,
# w_j = sqrt(C_j) (taken mod +-1 locally, since the sign of w_j is not visible locally).
# Release 0.9.2 (R092): the local images and the Selmer-set bookkeeping used by twist_sel.py (a copy, unchanged, of a
# research reviewer's sel.py). Supports the LEDGER row "The corner law, the twisted surfaces W_k and Lemma P" (section
# "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, math, itertools, json
from sympy import factorint, primerange, sqrt_mod, legendre_symbol

def forms_tau(s1, s2):
    return {'C1': ((s1+s2,0),(0,s1-s2)), 'C2': ((s1-s2,0),(0,s1+s2)),
            'C3': ((s1,s1),(s2,-s2)),    'C4': ((s1,-s1),(s2,s2)), 'W': ((1,0),(0,1))}

INF = 10**9
def v(n, p):
    if n == 0: return INF
    k = 0
    while n % p == 0: n //= p; k += 1
    return k

def is_square_padic(n, p):     # exact integer n != 0
    k = v(n, p)
    if k % 2: return False
    u = n // p**k
    if p == 2: return u % 8 == 1
    return legendre_symbol(u % p, p) == 1

def cls_pm(n, p):              # class of nonzero p-adic n (exact integer, or known mod enough) modulo +-squares
    k = v(n, p); u = n // p**k
    if p == 2: return (k % 2, 1 if u % 8 in (3, 5) else 0)
    if p % 4 == 3: return (k % 2, 0)
    return (k % 2, 0 if legendre_symbol(u % p, p) == 1 else 1)

def padic_sqrt(n, p, prec):    # n exact integer, a square in Q_p; returns r with r^2 = n mod p^(v(n)+prec), v(r)=v(n)/2
    k = v(n, p); u = n // p**k; h = k // 2
    if p == 2:
        assert u % 8 == 1
        r = 1
        for j in range(3, prec + 3):   # make r^2 = u mod 2^(j+1)
            if (r*r - u) % (2**(j+1)): r += 2**(j-1)
        return r * 2**h
    r = int(sqrt_mod(u % p, p)); mod = p
    while mod < p**prec:
        mod = min(mod*mod, p**prec)
        r = (r - (r*r - u) * pow(2*r, -1, mod)) % mod
    return r * p**h

def local_image(fl, p, maxdepth=60):
    """fl: list of ((a,b),(c,d)). Returns (set of tuples of classes mod +-1, n_undetermined)."""
    e = 1 if p > 2 else 3
    v2 = 1 if p == 2 else 0
    img = set(); undet = 0
    stack = [(0, 1, 1, 0, 0), (1, 0, 0, p, 0)]   # (A1,B1,A2,B2,depth): t=(A1+B1 z, A2+B2 z), z in Z_p
    while stack:
        A1, B1, A2, B2, dep = stack.pop()
        tup = []; status = 'ok'; nearzero = 0
        for (a, b), (c, d) in fl:
            x0 = a*A1 + b*A2; x1 = a*B1 + b*B2
            y0 = c*A1 + d*A2; y1 = c*B1 + d*B2
            c0 = x0*x0 + y0*y0; c1 = 2*(x0*x1 + y0*y1); c2 = x1*x1 + y1*y1
            vc0, vc1, vc2 = v(c0, p), v(c1, p), v(c2, p)
            if vc0 < INF and vc1 >= vc0 + e and vc2 >= vc0 + e:
                if not is_square_padic(c0, p): status = 'dead'; break
                prec = 12 + vc0
                w0 = padic_sqrt(c0, p, prec)
                M = p**(vc0 + prec)
                up = (w0 + x0) % M; um = (-w0 + x0) % M
                u0 = up if v(up, p) <= v(um, p) else um
                vu = v(u0, p)
                err = min(vc0 // 2 + min(vc1, vc2) - vc0 - v2, v(x1, p))
                if vu >= vc0 // 2 + prec - 2 or err < vu + e:
                    status = 'split'; continue
                # class of u0 needs u0 mod p^(vu+e); u0 known mod M, fine
                tup.append(cls_pm(u0 if u0 else M, p))
                continue
            # near a simple zero of C in the disc?
            if vc0 >= vc1 and vc2 > vc1 and vc1 < INF:
                vx0 = v(x0, p)
                if vx0 < INF and v(x1, p) >= vx0 + e and vc1 >= 2*(vx0 + e):
                    tup.append(cls_pm(x0, p)); nearzero += 1; continue
            status = 'split'
        if status == 'dead': continue
        if status == 'ok' and nearzero <= 1:
            img.add(tuple(tup)); continue
        if dep >= maxdepth: undet += 1; continue
        for z0 in range(p):
            stack.append((A1 + B1*z0, p*B1, A2 + B2*z0, p*B2, dep + 1))
    # close under common unit scaling
    if p % 4 == 1 or p == 2:
        img |= {tuple((k, 1 - ub) for (k, ub) in t) for t in img}
    return img, undet

def sqfree(n):
    n = abs(n); r = 1
    for q, k in factorint(n).items():
        if k % 2: r *= q
    return r

def rad_divisors(n):
    ps = sorted(factorint(abs(n)).keys())
    out = []
    for m in range(1 << len(ps)):
        d = 1
        for i, q in enumerate(ps):
            if m >> i & 1: d *= q
        out.append(d)
    return out

def det(f):
    (a, b), (c, d) = f; return a*d - b*c

def point_classes(fl, t1, t2):
    """global classes of a rational point (primitive integers), or None if some form is not a square"""
    out = []
    for (a, b), (c, d) in fl:
        X = a*t1 + b*t2; Y = c*t1 + d*t2; C = X*X + Y*Y
        w = math.isqrt(C)
        if w*w != C or C == 0: return None
        u = w + X if w + X != 0 else 2*w
        out.append(sqfree(u))
    return tuple(out)

def resultant_primes(fl, bound):
    import sympy as sp
    x = sp.symbols('x'); ps = set()
    qs = []
    for (a, b), (c, d) in fl:
        qs.append(sp.expand((a*x + b)**2 + (c*x + d)**2))
    for i in range(len(qs)):
        for j in range(i+1, len(qs)):
            R = sp.resultant(qs[i], qs[j], x)
            R = int(R)
            if R == 0: continue
            R = abs(R)
            for q in primerange(2, bound + 1):
                if R % q == 0: ps.add(q)
    return ps

def isprime_(q):
    from sympy import isprime; return isprime(q)

def selmer(fl, primes, maxdepth=60, verbose=False):
    cand_lists = [rad_divisors(2*det(f)) for f in fl]
    cands = list(itertools.product(*cand_lists))
    n0 = len(cands); used = []; dropped = []
    for p in primes:
        img, und = local_image(fl, p, maxdepth)
        if und: dropped.append(p); continue
        used.append(p)
        loc = [{d: cls_pm(d, p) for d in L} for L in cand_lists]
        cands = [t for t in cands if tuple(loc[j][t[j]] for j in range(len(t))) in img]
        if verbose: print('  p', p, '|img|', len(img), '->', len(cands), flush=True)
    return cands, n0, used, dropped

def prime_list(s1, s2, fl, G, resbound=5000):
    ps = {2}
    for n in (s1, s2, s1+s2, s1-s2):
        ps |= set(factorint(abs(n)).keys())
    cls = sorted(ps)
    ps |= resultant_primes(fl, resbound)
    ps |= set(primerange(3, G))
    rest = sorted(ps - set(cls))
    return cls + rest

if __name__ == '__main__':
    r, s, G = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    s1, s2 = r*r - s*s, 2*r*s
    F = forms_tau(s1, s2); names = ['C1','C2','C3','C4','W']; fl = [F[k] for k in names]
    ps = prime_list(s1, s2, fl, G)
    sel, n0, used, dropped = selmer(fl, ps, verbose='-v' in sys.argv)
    deg = [point_classes(fl, 1, 0), point_classes(fl, 0, 1)]
    M = abs(s1*s1 - s2*s2)
    lawA = all(sqfree(t[0]*t[1]*M) == 1 for t in sel); lawB = all(sqfree(t[2]*t[3]) == 1 for t in sel)
    print(json.dumps(dict(tau=[r,s], s=[s1,s2], ncand=n0, sel=sel, deg=deg, sel_eq_deg=sorted(sel)==sorted(deg),
                          lawA=lawA, lawB=lawB, nprimes=len(used), dropped=dropped)))
