# Written with Claude (an AI model). Tier D. 2-isogeny Selmer groups for E: y^2 = x(x^2 + a x + b) (connecting map
# x mod squares, i.e. Silverman-Tate's alpha) and for E': y^2 = x(x^2 - 2a x + a^2 - 4b) (alpha'), from local images
# computed by local solubility of d w^2 = d^2 + a d z^2 + b z^4 at 2, the odd bad primes and infinity.
# Fast odd-p test: Weil bound (p >= 23: y^2 = h(t) mod p with h not c*square has a smooth point with h(t) a nonzero
# square), recursion only at the roots mod p.  rank <= dim Sel + dim Sel' - 2 (Silverman-Tate III.6).
import sys
sys.path.insert(0, '.'); sys.dont_write_bytecode = True
from ctplib import pari, primes_of, vp, is_sq_Qp, taylor, locally_soluble

def leg(u, p): return pow(u % p, (p - 1)//2, p) == 1

def _hb_info(hb, p):
    """hb: list of ints mod p (low->high), not all zero. returns (is_c_square, c, roots list)"""
    while hb and hb[-1] % p == 0: hb = hb[:-1]
    deg = len(hb) - 1
    pol = pari('Pol(' + str(list(reversed(hb))) + ')') * pari.Mod(1, p)
    if deg == 0: return True, hb[0] % p, []
    roots = [int(pari.lift(x)) for x in pari.polrootsmod(pari('Pol(' + str(list(reversed(hb))) + ')'), p)]
    F = pari.factormod(pari('Pol(' + str(list(reversed(hb))) + ')'), p)
    csq = all(int(e) % 2 == 0 for e in F[1])
    c = hb[-1] % p
    return csq, c, roots

def disc_fast(f, p, x0, k, depth=0):
    g = taylor(f, x0, p**k)
    if g[0] == 0: return True
    m = min(vp(c, p) for c in g if c != 0)
    hb = [(c // p**m) % p for c in g]
    if depth > 25: return None
    if p < 23:
        unknown = False
        for t in range(p):
            hv = 0
            for c in reversed(hb): hv = (hv * t + c) % p
            if hv:
                if m % 2 == 0 and leg(hv, p): return True
            else:
                rr = disc_fast(f, p, x0 + t * p**k, k + 1, depth + 1)
                if rr: return True
                if rr is None: unknown = True
        return None if unknown else False
    csq, c, roots = _hb_info(hb, p)
    if m % 2 == 0:
        if not csq: return True
        if leg(c, p) and len(roots) < p: return True
    unknown = False
    for t in roots:
        rr = disc_fast(f, p, x0 + t * p**k, k + 1, depth + 1)
        if rr: return True
        if rr is None: unknown = True
    return None if unknown else False

def loc_sol(f, p):
    if p == 2: return locally_soluble(f, 2)
    r1 = disc_fast(f, p, 0, 0)
    if r1: return True
    r2 = disc_fast(list(reversed(f)), p, 0, 1)
    if r2: return True
    return None if (r1 is None or r2 is None) else False

def real_sol(f):
    if f[-1] > 0 or f[0] > 0: return True
    pol = pari('Pol(' + str(list(reversed(f))) + ')')
    return int(pari.polsturm(pol)) > 0

def locvec(n, p):
    if p == 0: return (1 if n < 0 else 0,)
    v = vp(n, p); u = n // p**v
    if p == 2:
        u %= 8; return (v % 2, 1 if u % 4 == 3 else 0, 1 if u in (3, 5) else 0)
    return (v % 2, 0 if leg(u, p) else 1)

def reps(p):
    if p == 0: return [1, -1]
    if p == 2: return [1, 3, 5, 7, 2, 6, 10, 14]
    u = next(x for x in range(2, p) if not leg(x, p))
    return [1, u, p, u * p]

def poly_cov(a, b, d): return [d**3, 0, a * d * d, 0, b * d]

def local_image(a, b, p):
    img = []
    for d in reps(p):
        f = poly_cov(a, b, d)
        ok = real_sol(f) if p == 0 else loc_sol(f, p)
        if ok is None: raise RuntimeError('undecided local solubility at %d' % p)
        if ok: img.append(locvec(d, p))
    S = {tuple(v) for v in img}
    if not all(tuple((x + y) % 2 for x, y in zip(u, v)) in S for u in S for v in S):
        raise RuntimeError('local image at %d not a group: %s' % (p, sorted(S)))
    return img

def selmer(a, b):
    """returns (dim, basis as lists of generators (ints), generators list) of Sel for alpha on y^2 = x(x^2+ax+b)"""
    gens = [-1] + sorted(set([2] + primes_of(b) + primes_of(a * a - 4 * b)))
    places = [0] + [q for q in gens if q > 0]
    rows = []
    for p in places:
        img = local_image(a, b, p)
        k = len(locvec(1, p))
        # annihilator of span(img) in F2^k
        span = {tuple([0]*k)}
        for v in img:
            span |= {tuple((x + y) % 2 for x, y in zip(v, w)) for w in span}
        for lam in range(1, 2**k):
            lv = [(lam >> i) & 1 for i in range(k)]
            if all(sum(x*y for x, y in zip(lv, w)) % 2 == 0 for w in span):
                rows.append([sum(x*y for x, y in zip(lv, locvec(g, p))) % 2 for g in gens])
    # kernel of rows over F2
    n = len(gens); piv = {}
    for row in rows:
        r = sum(b << i for i, b in enumerate(row))
        for c in range(n):
            if not (r >> c) & 1: continue
            if c in piv: r ^= piv[c]
            else: piv[c] = r; break
    cols = sorted(piv)
    for c in cols:
        for c2 in cols:
            if c2 != c and (piv[c2] >> c) & 1: piv[c2] ^= piv[c]
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = 1 << fc
        for c in cols:
            if (piv[c] >> fc) & 1: v |= 1 << c
        basis.append([gens[j] for j in range(n) if (v >> j) & 1])
    return len(free), basis, gens

def two_isog(a, b):
    s, B, _ = selmer(a, b); s2, B2, _ = selmer(-2 * a, a * a - 4 * b)
    return s, B, s2, B2

if __name__ == '__main__':
    from ctplib import params
    import time
    for (r, s) in [(9,4),(12,1),(10,3),(19,16),(22,19),(13,10)]:
        P = params(r, s); A, B, C = P['A'], P['B'], P['C']
        for which, (a, b) in (('A', (A*A + C*C, A*A*C*C)), ('B', (A*A - B*B, -A*A*B*B))):
            t = time.time(); d1, b1, d2, b2 = two_isog(a, b)
            print((r, s), which, 'dim Sel', d1, 'dim Sel\'', d2, 'bound', d1 + d2 - 2, b1, b2, '%.1fs' % (time.time() - t), flush=True)
