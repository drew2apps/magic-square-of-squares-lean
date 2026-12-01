#!/usr/bin/env python3
# Written by an AI model (k12, run 18), not read by a person.
"""Generator of `QCert` certificates (lean_rank/LeanRank/QuadCert.lean) for rank 0 of
E : y^2 = x(x^2 + a x + b) by a full 2-descent over Q x Q(sqrt D), a^2 - 4b = f^2 D, D square-free, D != 1.

Untrusted: it only proposes the certificate; the Lean kernel re-checks everything (`QCert.check`) except the
primality of the numbers in `primes` (proved by `norm_num` in the generated file).  Exact integer arithmetic only;
PARI (cypari2) is used, if present, only to find an element eta_d of norm d*c^2 (`qfsolve`), which the checker
re-verifies.  The functions below named like the Lean ones are their twins (same order of lists, same `%` and `/`
on integers, which for the exact divisions used here agree with Lean's `Int.emod`/`Int.ediv`).

usage: python3 -I gen_quad_cert.py NAME a b [--theorem THM] > Module.lean
       (NAME: the Lean module suffix, e.g. 861 -> LeanRank.QuadCert861)"""
import sys, math, argparse
from fractions import Fraction

try:
    import sympy
    def factor(n): return sympy.factorint(n)
    def isprime(n): return sympy.isprime(n)
except ImportError:  # pragma: no cover
    sys.exit('sympy needed')

# ---------- twins of the Lean definitions ----------

def prods(S):
    if not S: return [1]
    p, rest = S[0], S[1:]
    P = prods(rest)
    return P + [p * v for v in P]

def classesOf(S):
    P = prods(S)
    return [v for v in P] + [-v for v in P]

def cands(S, q0):
    if q0 == 0: return [v for v in prods(S)]
    return [k for k in classesOf(S) if k % q0 != 0]

def qrI(p, z):
    # pmA with fuel 64 = modular exponentiation when (p-1)/2 < 2^64
    return pow(z % p, (p - 1) // 2, p) % p == 1

def p64(p): return p != 2 and (p - 1) // 2 < 2 ** 64

def ok1(p, v): return v % p == 0 or qrI(p, v)

def zmul(D, x, y): return (x[0] * y[0] + D * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
def star(x): return (x[0], -x[1])
def alpha(a, f, n, e): return (2 * n + a * e * e, -(f * e * e))
def iq(s, z): return z[0] + z[1] * s

def okk(p, k, X): return X % p == 0 if k % p == 0 else ok1(p, k * X)
def eqKE(p, d, k, h): return d % p != 0 and okk(p, k, 2 * d * h)
def eqKU(p, k, h, w): return okk(p, k, w * h)
def eqKG(p, d, k, h, w):
    if d % p == 0: return okk(p, k, w * h)
    if w % p == 0: return okk(p, k, 2 * d * h)
    return True
def eqK(p, ss, a, f, d, k, eta):
    hs = [(iq(s, star(eta)), a - f * s) for s in ss]
    return (all(eqKE(p, d, k, h) for h, w in hs) or all(eqKU(p, k, h, w) for h, w in hs)
            or all(eqKG(p, d, k, h, w) for h, w in hs))
def eqE(p, d, k, h): return d % p != 0 and ok1(p, 2 * k * d * h)
def eqU(p, k, h, w): return ok1(p, k * w * h)
def eqG(p, d, k, h, w):
    if d % p == 0: return ok1(p, k * w * h)
    if w % p == 0: return ok1(p, 2 * k * d * h)
    return True
def eqT(p, ss, a, f, d, k, eta):
    hs = [(iq(s, star(eta)), a - f * s) for s in ss]
    return (all(eqE(p, d, k, h) for h, w in hs) or all(eqU(p, k, h, w) for h, w in hs)
            or all(eqG(p, d, k, h, w) for h, w in hs))
def clT(p, a, d, k): return (k % p != 0 and qrI(p, d)) or (k % p == 0 and qrI(p, -2 * a * d))
def t4T(p, a1, f1, s, d, k, h): return okk(p, k, 2 * d * h) or (k % p == 0 and ok1(p, (k // p) * (a1 - f1 * s) * h))
def reT(D, a, f, d, k, h1, h2): return 0 < 2 * k * d * h1 or 0 < k * (a * h1 + D * f * h2)
def keyM(M, x, y): return M * (x % M) + y % M
def sqmask(D, H):
    m = 0
    for x in range(H):
        for y in range(H):
            m |= 1 << keyM(2 * H, x * x + D * y * y, 2 * x * y)
    return m
def sqM(M, mask, z): return (mask >> keyM(M, z[0], z[1])) & 1 == 1
def tMT(D, H, mask, a, f, d, k, eta):
    M = 2 * H
    for u in range(M):
        if sqM(M, mask, zmul(D, (k, 0), zmul(D, alpha(a, f, d * u * u, 1), star(eta)))): return True
    for j in range(H):
        if sqM(M, mask, zmul(D, (k, 0), zmul(D, alpha(a, f, d, 2 * j), star(eta)))): return True
    return False

def sqmaskF(D, M):
    m = 0
    for x in range(M):
        for y in range(M):
            m |= 1 << keyM(M, x * x + D * y * y, 2 * x * y)
    return m
def tPT(D, p, M, mask, a, f, d, k, eta):
    for u in range(M):
        if sqM(M, mask, zmul(D, (k, 0), zmul(D, alpha(a, f, d * u * u, 1), star(eta)))): return True
    for j in range(M // p):
        if sqM(M, mask, zmul(D, (k, 0), zmul(D, alpha(a, f, d, p * j), star(eta)))): return True
    return False

def iexcl(a, B, d, p, M, L):
    for s in L:
        for q in L:
            if s % p == 0 and q % p == 0: continue
            for r in L:
                if (d * (s * s) + a * (s * q) + B * (q * q) - r) % M == 0: return False
    return True

def t1excl(t, a, b, P, d, D=None, f=None):
    kind = t[0]
    if kind == 'nInert':
        p = t[1]
        return (p in P and p64(p) and d % p == 0 and D % p != 0 and f % p != 0 and not qrI(p, D))
    if kind == 'nRam':
        p = t[1]
        return (p in P and p64(p) and D % p == 0 and (D // p) % p != 0 and d % p != 0 and f % p != 0
                and not qrI(p, d))
    if kind == 'eulC':
        p = t[1]
        return (p in P and p64(p) and (a * a - 4 * b) % p == 0 and (2 * a * d) % p != 0 and not qrI(p, d)
                and not qrI(p, -2 * a * d))
    if kind == 'eulZ':
        p, a1 = t[1], t[2]
        if not (p in P and p64(p) and a == p * a1 and d % p == 0 and (b // d) % p == 0): return False
        dp, Bp = d // p, (b // d) // p
        return ((2 * a1 * dp) % p != 0 and (a1 * a1 - 4 * dp * Bp) % p == 0 and not qrI(p, -2 * a1 * dp))
    if kind == 'tab':
        p, M, L = t[1], t[2], t[3]
        return (p in P and M > 0 and M % p == 0 and all((k * k) % M in L for k in range(M))
                and iexcl(a, b // d, d, p, M, L))
    if kind == 'neg':
        return a * a - 4 * b < 0 and d < 0
    raise ValueError(kind)

def t2excl(t, C, d, k):
    a, f, D, P = C['a'], C['f'], C['D'], C['primes']
    eta = C['eta'][d]['eta']; c = C['eta'][d]['c']
    kind = t[0]
    if kind == 'eq':
        p, ss = t[1], t[2]
        return (p in P and p64(p) and D % p != 0 and all((s * s - D) % p == 0 for s in ss)
                and not eqK(p, ss, a, f, d, k, eta))
    if kind == 'eq0':
        p, ss = t[1], t[2]
        return p in P and p64(p) and all((s * s - D) % p == 0 for s in ss) and not eqT(p, ss, a, f, d, k, eta)
    if kind == 'cl':
        p, f1 = t[1], t[2]
        return (p in P and p64(p) and f == p * f1 and f1 % p != 0 and D % p != 0 and a % p != 0 and d % p != 0
                and c % p != 0 and not clT(p, a, d, k))
    if kind == 't4':
        p, s, a1, f1 = t[1], t[2], t[3], t[4]
        return (p in P and p64(p) and a == p * a1 and f == p * f1 and (a1 - f1 * s) % p != 0 and d % p != 0
                and c % p != 0 and D % p != 0 and (s * s - D) % p == 0
                and not t4T(p, a1, f1, s, d, k, iq(s, star(eta))))
    if kind == 're':
        return 0 < D and not reT(D, a, f, d, k, eta[0], eta[1])
    if kind == 'tM':
        return not tMT(D, C['H2'], C['mask'], a, f, d, k, eta)
    if kind == 'tP':
        i = t[1]
        if i >= len(C['tabs']): return False
        pp, M, R, mk = C['tabs'][i]
        return not tPT(D, pp, M, mk, a, f, d, k, eta)
    raise ValueError(kind)

# ---------- the search ----------

def fac_list(n):
    out = []
    for p, e in sorted(factor(abs(n)).items()):
        out += [p] * e
    return out

def sqrt_mod(D, p):
    D %= p
    for s in range(p) if p < 10**6 else []:
        if (s * s - D) % p == 0: return s
    s = int(sympy.sqrt_mod(D, p)) if hasattr(sympy, 'sqrt_mod') else None
    if s is None: from sympy.ntheory import sqrt_mod as sm; s = int(sm(D, p))
    assert (s * s - D) % p == 0
    return s

def find_eta(D, d):
    """eta = h1 + h2 sqrt(D) with h1^2 - D h2^2 = d c^2, c != 0 (small search, then PARI's qfsolve)."""
    if d == 1: return (1, 0), 1
    for c in range(1, 50):
        for h2 in range(0, 20000):
            t = d * c * c + D * h2 * h2
            if t >= 0:
                r = math.isqrt(t)
                if r * r == t: return (r, h2), c
    import cypari2
    pari = cypari2.Pari()
    sol = pari.qfsolve(pari.matdiagonal([1, -D, -d]))
    if str(pari.type(sol)) != 't_COL':
        raise ValueError(f'd = {d} is not a norm from Q(sqrt {D}) (obstruction at {sol}); no stage-1 test excludes it')
    X, Y, Z = [int(v) for v in sol]
    g = math.gcd(math.gcd(X, Y), Z)
    X, Y, Z = X // g, Y // g, Z // g
    assert X * X - D * Y * Y == d * Z * Z and Z != 0
    return (X, Y), abs(Z)

def prime_elt(D, p):
    """x + y sqrt(D) of norm +-p, or None (small search)."""
    for y in range(0, 200000):
        for sg in (1, -1):
            t = sg * p + D * y * y
            if t >= 0:
                r = math.isqrt(t)
                if r * r == t: return (r, y)
    return None

def eta_choices(D, d):
    """candidate eta_d (with c), as products of prime elements and their conjugates, norm exactly d*c^2."""
    if d == 1: return [((1, 0), 1)]
    ps = sorted(factor(abs(d)))
    elts = []
    for p in ps:
        e = prime_elt(D, p)
        if e is None: break
        elts.append(e)
    out = []
    if len(elts) == len(ps):
        unit = prime_elt(D, 1) if False else None
        for mask in range(1 << len(elts)):
            z = (1, 0)
            for i, e in enumerate(elts):
                z = zmul(D, z, (e[0], -e[1]) if mask >> i & 1 else e)
            N = z[0] * z[0] - D * z[1] * z[1]
            if N == d: out.append((z, 1))
            elif N == -d:
                # multiply by a unit of norm -1 if one is small
                for y in range(1, 1000):
                    t = -1 + D * y * y
                    if t >= 0 and math.isqrt(t) ** 2 == t:
                        u = (math.isqrt(t), y); z2 = zmul(D, z, u)
                        out.append((z2, 1)); break
    if not out:
        out.append(find_eta(D, d))
    return out

def squarefree_part(n):
    F = factor(abs(n)); D = 1 if n > 0 else -1; f = 1
    for p, e in F.items():
        f *= p ** (e // 2)
        if e % 2: D *= p
    return D, f

def build(a, b, H2=64, log=sys.stderr):
    disc = a * a - 4 * b
    D, f = squarefree_part(disc)
    assert D != 1, 'D = 1: full 2-torsion, use the rows generator'
    q0 = 0 if D == -1 else min(fac_list(D))
    facb, facD, facf = fac_list(b), fac_list(D), fac_list(f)
    S1 = sorted(set(facb))
    primes = set(facb) | set(facD) | set(facf) | {2}
    # stage 1 tests
    T1s = []
    if disc < 0: T1s.append(('neg',))
    for p in sorted(set(fac_list(disc))):
        if p != 2 and (2 * a) % p != 0: T1s.append(('eulC', p)); primes.add(p)
    for p in S1:
        if p != 2 and a % p == 0: T1s.append(('eulZ', p, a // p))
    for p, M in [(2, 8), (2, 16), (2, 32), (2, 64)]:
        L = sorted(set((k * k) % M for k in range(M)))
        T1s.append(('tab', p, M, L))
    for p in S1:
        if 2 < p <= 61:
            M = p
            while M * p <= 200: M *= p
            L = sorted(set((k * k) % M for k in range(M)))
            T1s.append(('tab', p, M, L))
    # norm tests (appended last, so that they are first excluders only where nothing else excludes)
    for p in S1:
        if p != 2 and D % p != 0 and f % p != 0 and pow(D % p, (p - 1) // 2, p) != 1:
            T1s.append(('nInert', p))
    for p in sorted(set(facD)):
        if p != 2 and f % p != 0:
            T1s.append(('nRam', p))
    P = sorted(primes)
    D1 = []
    used1 = []
    for d in classesOf(S1):
        assert b % d == 0
        ex = [t for t in T1s if t1excl(t, a, b, P, d, D, f)]
        if not ex: D1.append(d)
        else:
            if ex[0] not in used1: used1.append(ex[0])
    T1s = [t for t in T1s if t in used1]
    print(f'D={D} f={f} q0={q0} S1={S1} D1={D1} stage-1 tests {T1s}', file=log)
    # eta: first choice for the prime set; refined below
    choices = {d: eta_choices(D, d) for d in D1}
    eta = {}
    for d in D1:
        (h1, h2), c = choices[d][0]
        eta[d] = dict(eta=(h1, h2), c=c, fac=fac_list(d * c))
        primes |= set(eta[d]['fac'])
    S2 = sorted(set([2]) | set(facD) | set(facf) | set(q for d in D1 for q in eta[d]['fac']))
    primes |= set(S2)
    C = dict(a=a, b=b, f=f, D=D, primes=None, eta=eta, H2=H2, R2=H2 // 4, mask=sqmask(D, H2))
    # stage 2 tests (at the primes of 2Ddcf and of b)
    T2s = []
    for p in sorted(set(S2) | set(S1)):
        if p == 2: continue
        if f % p == 0 and (f // p) % p != 0 and D % p != 0 and a % p != 0:
            T2s.append(('cl', p, f // p))
        if D % p == 0:
            T2s.append(('eq0', p, [0]))
        elif pow(D % p, (p - 1) // 2, p) == 1:
            s = sqrt_mod(D, p)
            T2s.append(('eq', p, [s, (-s) % p]))
            if a % p == 0 and f % p == 0:
                for s1 in (s, (-s) % p):
                    if ((a // p) - (f // p) * s1) % p != 0:
                        T2s.append(('t4', p, s1, a // p, f // p))
    if D > 0: T2s.append(('re',))
    T2s.append(('tM',))
    # prime-power tables at small odd primes (appended last: used only where nothing else excludes)
    tabs = []
    for p in sorted(set(S2) | set(S1)):
        if p == 2 or p > 13: continue
        M = p
        while M <= 81:
            tabs.append((p, M, (M // p) * (p - 1) // 2, sqmaskF(D, M)))
            T2s.append(('tP', len(tabs) - 1))
            M *= p
    C['tabs'] = tabs
    primes |= set(t[1] for t in T2s if t[0] in ('eq', 'cl', 't4'))
    P = sorted(primes)
    C['primes'] = P
    cand = cands(S2, q0)
    # choose eta_d among the conjugates (same primes) to leave the fewest survivors
    for d in D1:
        best = None
        for (z, c) in choices[d]:
            if set(fac_list(d * c)) - set(S2): continue
            C['eta'][d] = dict(eta=z, c=c, fac=fac_list(d * c))
            ns = sum(1 for k in cand if not any(t2excl(t, C, d, k) for t in T2s))
            if best is None or ns < best[0]: best = (ns, z, c)
        C['eta'][d] = dict(eta=best[1], c=best[2], fac=fac_list(d * best[2]))
        eta[d] = C['eta'][d]
    surv = []; kills = {}
    for d in D1:
        for k in cand:
            ex = [i for i, t in enumerate(T2s) if t2excl(t, C, d, k)]
            if not ex: surv.append((d, k))
            for i in ex[:1]: kills[i] = kills.get(i, 0) + 1
    # order the tests by the number of first kills (then drop unused)
    order = sorted(kills, key=lambda i: -kills[i])
    T2s = [T2s[i] for i in order]
    # keep only the tables still used, re-indexed
    used = [t[1] for t in T2s if t[0] == 'tP']
    newtabs = [C['tabs'][i] for i in used]
    remap = {i: j for j, i in enumerate(used)}
    T2s = [('tP', remap[t[1]]) if t[0] == 'tP' else t for t in T2s]
    C['tabs'] = newtabs
    # recompute survivors with the final order (same set)
    surv2 = [(d, k) for d in D1 for k in cand if not any(t2excl(t, C, d, k) for t in T2s)]
    assert surv2 == surv
    triv = []; nontriv = []
    for (d, k) in surv:
        if d == 1 and eta[1]['eta'] == (1, 0):
            t = 2 * k
            if t > 0 and math.isqrt(t) ** 2 == t: triv.append((k, math.isqrt(t), False)); continue
            if t % D == 0 and t // D > 0 and math.isqrt(t // D) ** 2 == t // D:
                triv.append((k, math.isqrt(t // D), True)); continue
        nontriv.append((d, k))
    print(f'S2={S2} candidates {len(D1)}x{len(cand)} survivors {surv}: trivial {triv}, others {nontriv}', file=log)
    print(f'stage-2 tests (first kills): {[(T2s[i], kills[order[i]]) for i in range(len(T2s))]}', file=log)
    return dict(a=a, b=b, f=f, D=D, q0=q0, primes=P, facb=facb, facD=facD, facf=facf, S1=S1, T1s=T1s, D1=D1,
                eta=eta, S2=S2, H2=C['H2'], R2=C['R2'], mask=C['mask'], T2s=T2s, surv=nontriv, triv=triv,
                tabs=C['tabs'])


# ---------- twin of `QCert.check` (Lean semantics, on the certificate alone) ----------

def etaE(C, d):
    for x in C['etaL']:
        if x[0] == d: return x
    return (d, 1, 0, 1, [])

def lprod(xs):
    r = 1
    for x in xs: r *= x
    return r

def check_cert(C):
    a, b, f, D, q0, P = C['a'], C['b'], C['f'], C['D'], C['q0'], C['primes']
    basic = (b != 0 and f != 0 and D != 0 and D != 1 and a * a - 4 * b == f * f * D
             and all(p in P and p in C['S1'] for p in C['facb']) and lprod(C['facb']) == abs(b)
             and all(p in P and p in C['S2'] and (D // p) % p != 0 for p in C['facD']) and lprod(C['facD']) == abs(D)
             and all(p in P and p in C['S2'] for p in C['facf']) and lprod(C['facf']) == abs(f)
             and all(p in P for p in C['S1']) and all(p in P for p in C['S2']) and 2 in C['S2']
             and ((q0 == 0 and D == -1) or q0 in C['facD']))
    c1 = all(b % d == 0 and (d in C['D1'] or any(t1excl(t, a, b, P, d, D, f) for t in C['T1s'])) for d in classesOf(C['S1']))
    ce = all(etaE(C, d)[3] != 0 and etaE(C, d)[1] ** 2 - D * etaE(C, d)[2] ** 2 == d * etaE(C, d)[3] ** 2
             and all(p in P and p in C['S2'] for p in etaE(C, d)[4]) and lprod(etaE(C, d)[4]) == abs(d * etaE(C, d)[3])
             for d in C['D1'])
    H, R, M = C['H2'], C['R2'], C['mask']
    cm = (0 < H and H % 2 == 0 and 0 < R
          and all((M >> keyM(2 * H, x * x + D * y * y, 2 * x * y)) & 1 for x in range(H) for y in range(H))
          and all(t % 2 == 0 or (t ** R * t ** R) % (2 * H) == 1 for t in range(2 * H)))
    Cq = dict(C); Cq['eta'] = {x[0]: dict(eta=(x[1], x[2]), c=x[3], fac=x[4]) for x in C['etaL']}
    for d in C['D1']:
        if d not in Cq['eta']: Cq['eta'][d] = dict(eta=(1, 0), c=1, fac=[])
    def listed(d, k):
        return any(x[0] == d and x[1] == k for x in C['surv']) or (d == 1 and any(x[0] == k for x in C['triv']))
    c2 = all(listed(d, k) or any(t2excl(t, Cq, d, k) for t in C['T2s'])
             for d in C['D1'] for k in cands(C['S2'], q0))
    cs = (len(C['surv']) <= 1 and etaE(C, 1)[1] == 1 and etaE(C, 1)[2] == 0
          and all(x[1] != 0 and ((2 * x[0] == D * x[1] * x[1]) if x[2] else (2 * x[0] == x[1] * x[1])) for x in C['triv']))
    ct = all(t[0] in P and t[1] > 0 and t[1] % t[0] == 0 and t[2] > 0
             and all((t[3] >> keyM(t[1], x * x + D * y * y, 2 * x * y)) & 1 for x in range(t[1]) for y in range(t[1]))
             and all(u % t[0] == 0 or (u ** t[2] * u ** t[2]) % t[1] == 1 for u in range(t[1]))
             for t in C['tabs'])
    return dict(basic=basic, check1=c1, eta=ce, mask=bool(cm), check2=c2, surv=cs, tabs=ct)

# ---------- Lean output ----------

def lint(z): return f'({z})' if z < 0 else str(z)
def llist(xs, f=lint): return '[' + ', '.join(f(x) for x in xs) + ']'

def t1lean(t):
    if t[0] == 'eulC': return f'.eulC {t[1]}'
    if t[0] == 'eulZ': return f'.eulZ {t[1]} {lint(t[2])}'
    if t[0] == 'tab': return f'.tab {t[1]} {t[2]} {llist(t[3])}'
    if t[0] in ('nInert', 'nRam'): return f'.{t[0]} {t[1]}'
    return '.neg'

def t2lean(t):
    if t[0] == 'eq': return f'.eq {t[1]} {llist(t[2])}'
    if t[0] == 'eq0': return f'.eq0 {t[1]} {llist(t[2])}'
    if t[0] == 'tP': return f'.tP {t[1]}'
    if t[0] == 'cl': return f'.cl {t[1]} {lint(t[2])}'
    if t[0] == 't4': return f'.t4 {t[1]} {lint(t[2])} {lint(t[3])} {lint(t[4])}'
    return '.' + t[0]

def lean_cert(C, name):
    eta = ',\n    '.join(f'⟨{lint(d)}, {lint(C["eta"][d]["eta"][0])}, {lint(C["eta"][d]["eta"][1])}, '
                       f'{lint(C["eta"][d]["c"])}, {llist(C["eta"][d]["fac"])}⟩' for d in C['D1'])
    surv = llist(C['surv'], lambda x: f'({lint(x[0])}, {lint(x[1])})')
    triv = llist(C['triv'], lambda x: f'({lint(x[0])}, {lint(x[1])}, {"true" if x[2] else "false"})')
    tabs = llist(C['tabs'], lambda x: f'({x[0]}, {x[1]}, {x[2]}, 0x{x[3]:x})')
    return f'''/-- The certificate (generated by `scripts/gen_quad_cert.py {name} {C["a"]} {C["b"]}`). -/
def cert : QCert where
  a := {lint(C["a"])}
  b := {lint(C["b"])}
  f := {lint(C["f"])}
  D := {lint(C["D"])}
  q0 := {C["q0"]}
  primes := {llist(C["primes"])}
  facb := {llist(C["facb"])}
  facD := {llist(C["facD"])}
  facf := {llist(C["facf"])}
  S1 := {llist(C["S1"])}
  T1s := [{", ".join(t1lean(t) for t in C["T1s"])}]
  D1 := {llist(C["D1"])}
  eta := [
    {eta}]
  S2 := {llist(C["S2"])}
  H2 := {C["H2"]}
  R2 := {C["R2"]}
  mask := 0x{C["mask"]:x}
  T2s := [{", ".join(t2lean(t) for t in C["T2s"])}]
  surv := {surv}
  triv := {triv}
  tabs := {tabs}
'''

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('name'); ap.add_argument('a', type=int); ap.add_argument('b', type=int)
    ap.add_argument('--theorem', default=None)
    ap.add_argument('--H2', type=int, default=64)
    args = ap.parse_args()
    C = build(args.a, args.b, args.H2)
    assert len(C['surv']) <= 1, 'more than one non-trivial survivor: no rank-0 certificate'
    C['etaL'] = [(d, C['eta'][d]['eta'][0], C['eta'][d]['eta'][1], C['eta'][d]['c'], C['eta'][d]['fac']) for d in C['D1']]
    tw = check_cert(C)
    print('twin of QCert.check:', tw, file=sys.stderr)
    assert all(tw.values())
    thm = args.theorem or f'finrank_{args.name}'
    # the options actually given, so that the command in the header reproduces the file (k12, after REFK12)
    opts = (f' --theorem {args.theorem}' if args.theorem else '') + (f' --H2 {args.H2}' if args.H2 != 64 else '')
    head = f'''import LeanRank.QuadCert

/-!
# Rank `0` of `y² = x(x² + {args.a}x + {args.b})` through the general checker `QuadCert`

Written by an AI model (k12, run 18); not read by a person.  Generated by
`lean_rank/scripts/gen_quad_cert.py {args.name} {args.a} {args.b}{opts}` (untrusted); the kernel re-checks the certificate
(`cert_check`, `decide +kernel`) and `QuadCert.finrank_eq_zero_of_cert` turns it into rank `0`.
`a² − 4b = f²·D` with `f = {C["f"]}`, `D = {C["D"]}`; stage 1 leaves the classes `{[int(d) for d in C["D1"]]}` of `x`; stage 2
leaves {len(C["triv"])} trivial class(es) and the class(es) {[(int(d), int(k)) for d, k in C["surv"]]} (`d`, `k`), so the image of `μ` has at most
`2 + {len(C["surv"])}` elements.
-/

open LeanRank.QuadCert MagicSquareOfSquares.E1Rank

namespace LeanRank.QuadCert{args.name}

'''
    body = lean_cert(C, args.name)
    pr = C['primes']
    tail = f'''
theorem cert_check : cert.check = true := by decide +kernel

theorem cert_primes : ∀ p ∈ cert.primes, p.Prime := by
  intro p hp
  simp only [cert, List.mem_cons, List.not_mem_nil, or_false] at hp
  rcases hp with {" | ".join(["rfl"] * len(pr))} <;> norm_num

/-- **`rank E(ℚ) = 0`** for `E : y² = x(x² + {args.a}x + {args.b})`. -/
theorem {thm} : Module.finrank ℤ (Wc ({args.a} : ℚ) {lint(args.b) if args.b >= 0 else "(" + str(args.b) + ")"}).Point = 0 := by
  have h := finrank_eq_zero_of_cert cert cert_check cert_primes
  have ha : ((cert.a : ℤ) : ℚ) = {args.a} := by norm_num [cert]
  have hb : ((cert.b : ℤ) : ℚ) = {args.b} := by norm_num [cert]
  rw [ha, hb] at h
  exact h

/-- **`E(ℚ)` is finite.** -/
theorem finite_{args.name} : Finite (Wc ({args.a} : ℚ) {lint(args.b) if args.b >= 0 else "(" + str(args.b) + ")"}).Point := by
  have h := finite_of_cert cert cert_check cert_primes
  have ha : ((cert.a : ℤ) : ℚ) = {args.a} := by norm_num [cert]
  have hb : ((cert.b : ℤ) : ℚ) = {args.b} := by norm_num [cert]
  rw [ha, hb] at h
  exact h

end LeanRank.QuadCert{args.name}

#print axioms LeanRank.QuadCert{args.name}.cert_check
#print axioms LeanRank.QuadCert{args.name}.cert_primes
#print axioms LeanRank.QuadCert{args.name}.{thm}
#print axioms LeanRank.QuadCert{args.name}.finite_{args.name}
'''
    sys.stdout.write(head + body + tail)

if __name__ == '__main__':
    main()
