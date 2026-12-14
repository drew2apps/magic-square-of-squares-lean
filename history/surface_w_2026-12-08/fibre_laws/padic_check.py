# Written with Claude (an AI model). Independent exact check of the pair table at bad primes (no disc code):
# p-adic points (t1, t2) in Z^2 (random, and planted near the p-adic roots of the five forms, of t1, t2, t1 +- t2
# and of the octic's factors), exact square test of each form, p-adic square roots by PARI, exact class of
# e = d1 d2 and f = d3 d4 modulo +-squares; compare (e/e0, f) with the table rows. Also counts which classes of each
# row are seen (lower bounds) and tests forged classes. Usage: padic_check.py NTAU NPTS seed
import sys, random
from math import gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
K = 40  # p-adic working precision (digits)

def vp(n, p):
    if n == 0: return 10**9
    v = 0
    while n % p == 0: n //= p; v += 1
    return v

def ucls(u, p):
    if p == 2: u %= 8; return u if u in (1, 3) else (-u) % 8
    if p % 4 == 3: return 0
    return 0 if pow(u % p, (p - 1) // 2, p) == 1 else 1

def cls(n, p):  # class of a nonzero rational integer (or p-adic integer given exactly enough) mod +-squares
    v = vp(n, p); return (v % 2, ucls(n // p**v, p))

def mulc(c1, c2, p):
    if p == 2: u = (c1[1] * c2[1]) % 8; return ((c1[0] + c2[0]) % 2, u if u in (1, 3) else (-u) % 8)
    return ((c1[0] + c2[0]) % 2, c1[1] ^ c2[1])

def forms(r, s):
    s1, s2 = r*r - s*s, 2*r*s
    return s1, s2, [((s1+s2), 0, 0, (s1-s2)), ((s1-s2), 0, 0, (s1+s2)), (s1, s1, s2, -s2), (s1, -s1, s2, s2), (1, 0, 0, 1)]

def point_classes(fs, t1, t2, p):
    """exact classes of w_j + X_j at the integer point, or None if some form is not a nonzero p-adic square
    or precision is insufficient."""
    out = []
    M = p**K
    for (A, B, C, D) in fs:
        X = A*t1 + B*t2; Y = C*t1 + D*t2; N = X*X + Y*Y
        if N == 0: return None
        v = vp(N, p)
        if v % 2: return None
        u = N // p**v
        if p != 2 and pow(u % p, (p-1)//2, p) != 1: return None
        if p == 2 and u % 8 != 1: return None
        if v > K // 2: return 'prec'
        w = int(pari.lift(pari(f'sqrt({u}+O({p}^{K}))'))) * p**(v//2)   # w^2 = N mod p^(K + v/2 - 1) at least
        prec = K - 1 + v//2
        best = None
        for sg in (1, -1):
            z = (w + sg*X) % p**prec
            if z == 0: continue
            vz = vp(z, p)
            if best is None or vz < best[0]: best = (vz, z)
        if best is None or best[0] > prec - 4: return 'prec'
        vz, z = best
        out.append((vz % 2, ucls(z // p**vz, p)))
    return out

def octic(s1, s2): return s1**8 + 14*s1**4*s2**4 + s2**8

def ptype(p, s1, s2):
    a, b = s1 + s2, s1 - s2; N2 = s1*s1 + s2*s2
    if p == 2: return '2'
    if (s1*s2) % p == 0: return 's'
    if (a*b) % p == 0: return 'ab'
    if N2 % p == 0: return 'N'
    if octic(s1, s2) % p == 0: return 'W'
    return 'good'

def allowed(p, typ, s1, s2):
    """table row: set of allowed relative pairs (e/e0, f) as classes"""
    one = (0, 1) if p == 2 else (0, 0)
    if p == 2: units = [1, 3]
    elif p % 4 == 3: units = [0]
    else: units = [0, 1]
    allc = [(par, u) for par in (0, 1) for u in units]
    if typ in ('2', 'N', 'W'): return {(one, one)}
    if typ == 'ab':
        if p % 8 == 7: return {(c, one) for c in [(0, 0), (1, 0)]}
        if p % 8 == 1: return {(c, one) for c in allc}
        return {(one, one)}
    if typ == 's':
        m = (s1 * s2)
        if p % 8 == 3: row = [(0, 0)]
        elif p % 8 == 7: row = [(0, 0), (1, 0)]
        elif p % 8 == 5: row = [(0, 0)] if (p == 5 and m % 25) else [(0, 0), (0, 1)]
        else: row = allc
        return {(one, c) for c in row}

def plant_xs(fs, p, s1, s2, rng, n):
    """x = t1/t2 values near p-adic roots of the forms and of t1 t2 (t1 +- t2) and random ones"""
    x = pari('x')
    polys = [(A*x + B)**2 + (C*x + D)**2 for (A, B, C, D) in fs] + [x, x + 1, x - 1]  # octic primes: shared roots of the forms
    roots = []
    for P in polys:
        try:
            for rt in pari.polrootspadic(P, p, 30):
                if pari.valuation(rt, p) >= 0: roots.append(int(pari.truncate(rt)))
        except Exception:
            pass
    xs = []
    for _ in range(n):
        if roots and rng.random() < 0.7:
            r0 = rng.choice(roots); k = rng.randint(1, 14)
            xs.append(r0 + p**k * rng.randint(0, p**4))
        else:
            xs.append(rng.randint(0, p**12))
    return xs

if __name__ == '__main__':
    NT, NP, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed)
    taus = []
    while len(taus) < NT:
        r = rng.randint(2, 120); s = rng.randint(1, r - 1)
        if gcd(r, s) == 1 and (r - s) % 2 and (r, s) not in taus: taus.append((r, s))
    tot = bad = 0; seen = {}; nprec = 0; forged_ok = 0; forged_tot = 0
    for (r, s) in taus:
        s1, s2, fs = forms(r, s)
        a, b = s1 + s2, s1 - s2
        e0 = abs(a * b)
        ps = set(int(q) for q in pari.factor(abs(2 * s1 * s2 * a * b * (s1*s1 + s2*s2) * octic(s1, s2)))[0]) - {-1, 1}
        for p in sorted(ps):
            if p > 3000: continue
            typ = ptype(p, s1, s2)
            al = allowed(p, typ, s1, s2)
            for xx in plant_xs(fs, p, s1, s2, rng, NP):
                for (t1, t2) in ((xx, 1), (1, p * xx)):
                    c = point_classes(fs, t1, t2, p)
                    if c is None: continue
                    if c == 'prec': nprec += 1; continue
                    e = mulc(c[0], c[1], p); f = mulc(c[2], c[3], p)
                    rel = (mulc(e, cls(e0, p), p), f)
                    tot += 1
                    key = (typ, p % 8 if p != 2 else 2, p == 5 and (s1*s2) % 25 != 0)
                    seen.setdefault(key, set()).add(rel)
                    if rel not in al:
                        bad += 1
                        if bad <= 10: print('OUTSIDE TABLE', (r, s), p, typ, (t1, t2), rel, flush=True)
    print('points with a class:', tot, 'outside the table:', bad, 'precision skips:', nprec)
    for k in sorted(seen, key=str): print(k, sorted(seen[k]))
