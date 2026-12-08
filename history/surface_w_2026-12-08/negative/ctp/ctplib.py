# Written with Claude (an AI model). Tier D. Library: Weierstrass models of the pair classes and their 2-isogeny
# (Kummer at (0,0)) descent.  With A = s1^2 - s2^2 = ab, B = 2 s1 s2, C = N^2 (A^2 + B^2 = C^2):
#   E12: Y^2 = X(X + A^2)(X + C^2),  g_A = e / core|ab| = class of X (mod +-squares)
#   E34: Y^2 = X(X - B^2)(X + A^2),  g_B = f           = class of X (mod +-squares)
# (checked in weier_check.py). The phi-covering of class d (phi the isogeny whose connecting map is P -> X(P)):
#   E12: d w^2 = (d + A^2 z^2)(d + C^2 z^2),   E34: d w^2 = (d - B^2 z^2)(d + A^2 z^2).
import cypari2
from math import gcd
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def params(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    return dict(s1=s1, s2=s2, a=a, b=b, N=N, A=a*b, B=2*s1*s2, C=N*N, W=s1**8 + 14*s1**4*s2**4 + s2**8)

def curve(P, which):
    A, B, C = P['A'], P['B'], P['C']
    if which == 'A': return pari.ellinit([0, A*A + C*C, 0, A*A*C*C, 0])
    return pari.ellinit([0, A*A - B*B, 0, -A*A*B*B, 0])

def cover_poly(P, which, d):
    """f(z) with the covering y^2 = f(z) (y = d w)"""
    A, B, C = P['A'], P['B'], P['C']
    if which == 'A': return [d**3, d*d*(A*A + C*C), 0, d*A*A*C*C]  # coefficients of z^0, z^2, (unused), z^4 -> see poly()
    return [d**3, d*d*(A*A - B*B), 0, -d*A*A*B*B]

def poly(P, which, d):
    c = cover_poly(P, which, d)
    return [c[0], 0, c[1], 0, c[3]]   # f = sum f[i] z^i

def primes_of(n):
    n = abs(int(n))
    if n <= 1: return []
    return [int(q) for q in pari.factor(n)[0]]

def oddset(n):
    """set of primes with odd exponent in the nonzero rational n (given as int or pari rational)"""
    n = pari(n)
    num, den = abs(int(pari.numerator(n))), abs(int(pari.denominator(n)))
    out = set()
    for m in (num, den):
        if m > 1:
            f = pari.factor(m)
            for p, e in zip(f[0], f[1]):
                if int(e) % 2: out ^= {int(p)}
    return frozenset(out)

def kummer(E, which, P, Pt):
    """class (frozenset of primes, sign dropped) of X(Pt) for Pt in E(Q); Pt = [0] is the identity."""
    if len(Pt) == 1: return frozenset()
    x = pari(Pt[0])
    if x == 0:
        A, B, C = P['A'], P['B'], P['C']
        v = (A*A*C*C) if which == 'A' else (-A*A*B*B)
        return oddset(v)
    return oddset(x)

def span(gens):
    out = {frozenset()}
    for g in gens:
        out |= {h ^ g for h in out}
    return out

# ---- local solubility of y^2 = f(z) (f integer coefficients, list low->high) over Q_p ----
def vp(n, p):
    if n == 0: return 10**9
    v = 0
    while n % p == 0: n //= p; v += 1
    return v

def is_sq_Qp(c, p):
    v = vp(c, p)
    if v % 2: return False
    u = c // p**v
    if p == 2: return u % 8 == 1
    return pow(u % p, (p - 1)//2, p) == 1

def taylor(f, x0, h):
    """coefficients g_j of f(x0 + h t) in t"""
    n = len(f); g = [0]*n
    # Horner-style shift: compute f(x0 + y) coefficients then scale y = h t
    c = list(f)
    for i in range(n):
        for j in range(n - 2, i - 1, -1):
            c[j] += x0 * c[j + 1]
    return [c[j] * h**j for j in range(n)]

def disc_sol(f, p, x0, k, depth, maxdepth):
    g = taylor(f, x0, p**k)
    c0 = g[0]
    if c0 == 0: return True
    v0 = vp(c0, p)
    mu = min(vp(x, p) for x in g[1:])
    need = 3 if p == 2 else 1
    if mu >= v0 + need: return is_sq_Qp(c0, p)
    if mu > v0 and v0 % 2 == 1: return False
    if depth >= maxdepth: return None
    unknown = False
    for t in range(p):
        r = disc_sol(f, p, x0 + t * p**k, k + 1, depth + 1, maxdepth)
        if r: return True
        if r is None: unknown = True
    return None if unknown else False

def locally_soluble(f, p, maxdepth=None):
    if maxdepth is None: maxdepth = 60 if p == 2 else (30 if p < 50 else 8)
    r1 = disc_sol(f, p, 0, 0, 0, maxdepth)
    if r1: return True
    frev = list(reversed(f))   # z -> 1/z chart, z in pZ_p
    r2 = disc_sol(frev, p, 0, 1, 0, maxdepth)
    if r2: return True
    if r1 is None or r2 is None: return None
    return False

def els(P, which, d):
    """everywhere local solubility of the phi-covering of class d (positive squarefree int); bad primes + infinity"""
    f = poly(P, which, d)
    ps = sorted(set([2] + primes_of(d) + primes_of(P['A']) + primes_of(P['B']) + primes_of(P['C'])))
    res = {}
    for p in ps:
        res[p] = locally_soluble(f, p)
    ok = all(v is True for v in res.values())
    return ok, {p: v for p, v in res.items() if v is not True}
