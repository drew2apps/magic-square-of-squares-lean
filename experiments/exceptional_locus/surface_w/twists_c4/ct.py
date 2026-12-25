# Written with Claude (an AI model), agent C4K, 23 Dec 2026. Tier D.
# Cassels' formula for the Cassels-Tate pairing on Sel^2 of y^2 = (x-e1)(x-e2)(x-e3) (full 2-torsion):
#   <a,b> = prod_v prod_i (H_i(P_v), b_i)_v,
# C_a: x - e_i = a_i z_i^2 (z0 = 1); Q_i = the conic of C_a not involving z_{sigma(i)}; H_i = tangent form at a
# rational point of Q_i; P_v in C_a(Q_v).  The convention sigma is tested against PARI (ellrank's CT step).
import sys, math, itertools
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
from sympy import factorint, sqrt_mod

def core(n):
    c = 1
    for q, e in factorint(abs(n)).items():
        if e % 2: c *= q
    return c if n > 0 else -c

def gmul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def ggcd(x, y):
    def rdiv(a, b): return (2*a+b)//(2*b)
    while y != (0, 0):
        n = y[0]**2+y[1]**2; num = gmul(x, (y[0], -y[1])); q = (rdiv(num[0], n), rdiv(num[1], n))
        qy = gmul(q, y); x, y = y, (x[0]-qy[0], x[1]-qy[1])
    return x
def gauss_prime(p):
    x = int(sqrt_mod(-1, p)); g = ggcd((p, 0), (x, 1)); a, b = abs(g[0]), abs(g[1])
    return (max(a, b) if max(a, b) % 2 else min(a, b), min(a, b) if max(a, b) % 2 else max(a, b))
def pi_of_k(k):
    pi = (1, 0)
    for p in sorted(factorint(k)): pi = gmul(pi, gauss_prime(p))
    return pi
def fibre_T(pi, r, s):
    T = gmul(pi, gmul((r, s), (r, s))); g = math.gcd(T[0], T[1])
    return (T[0]//g, T[1]//g)
def fibres(k, R0, R, step=1):
    pi = pi_of_k(k)
    for r in range(R0, R+1):
        for s in range(-r+1, r, step):
            if math.gcd(r, s) != 1 or (r-s) % 2 == 0: continue
            yield (r, s) + fibre_T(pi, r, s)

def sqclass_padic_is_square(x, p):
    """x nonzero rational: is x a square in Q_p?"""
    x = pari(x); v = int(pari.valuation(x, p))
    if v % 2: return False
    u = x / pari(p)**v; uu = int(pari.numerator(u) * pari.denominator(u))
    if p == 2: return uu % 8 == 1
    return int(pari.kronecker(uu, p)) == 1

def conic_point(A, B, C):
    """rational point (z0, zj, zl) on C z0^2 + A zj^2 + B zl^2 = 0 (diagonal), primitive integer vector."""
    M = pari.matdiagonal([C, A, B]); v = pari.qfsolve(M)
    if str(pari.type(v)) != 't_COL': return None
    v = [int(t) for t in v]; g = math.gcd(math.gcd(v[0], v[1]), v[2])
    return [t//g for t in v]

def CT_pair(e, a, b, local_primes, sigma=(0, 1, 2), extra_check=False, prec=40):
    """Cassels' formula. e, a, b: triples (a, b with product a square). local_primes: odd primes to evaluate
    (caller guarantees the others contribute 1). sigma[i] = index of the z excluded from the conic paired with b_i.
    Returns (+1/-1, details)."""
    H = {}
    for i in range(3):
        if pari.issquare(b[i]): continue
        ex = sigma[i]; j, l = [t for t in range(3) if t != ex]
        # conic: a_j z_j^2 - a_l z_l^2 - (e_l - e_j) z0^2 = 0
        R = conic_point(a[j], -a[l], -(e[l]-e[j]))
        if R is None: return None, 'no conic point'
        # tangent form coefficients on (z0, z_j, z_l)
        H[i] = (j, l, (-(e[l]-e[j])*R[0], a[j]*R[1], -a[l]*R[2]), R)
    tot = 1; det = {}
    for p in local_primes:
        term = None
        for z in local_points(e, a, p, prec):
            t = 1; good = True
            for i, (j, l, c, R) in H.items():
                h = c[0] + c[1]*z[j] + c[2]*z[l]
                if h == 0 or pari.valuation(h, p) > prec//2: good = False; break
                t *= int(pari.hilbert(h, b[i], p))
            if not good: continue
            term = t; break
        if term is None: return None, f'no local point at {p}'
        det[p] = term; tot *= term
    return tot, det

def local_points(e, a, p, prec=40, maxn=4000):
    """yield p-adic points (z1, z2, z3) of C_a: x - e_i = a_i z_i^2 (z0 = 1), x = e_i + a_i z_i^2 parametrised."""
    cnt = 0
    cands = list(range(0, 60)) + [pari(t)/p for t in range(1, 40)] + [pari(t)*p for t in range(1, 40)]
    for i in range(3):
        # roots of (e_i + a_i z^2 - e_j)/a_j = 0 mod p lifted with p*t perturbations
        extra = []
        for j in range(3):
            if j == i: continue
            num = pari(e[j] - e[i]) / a[i]
            if pari.valuation(num, p) % 2 == 0 and sqclass_padic_is_square(num, p) if num != 0 else False:
                r0 = pari.sqrt(num + pari(f'O({p}^{prec})'))
                for t in range(1, 30):
                    extra += [r0 + pari(p)**int(pari.valuation(num, p)//2 + 1) * t, r0 + pari(p)**int(pari.valuation(num, p)//2) * t]
        for z in cands + extra:
            x = e[i] + a[i]*pari(z)**2
            zz = []; ok = True
            for j in range(3):
                v = (x - e[j]) / a[j]
                if j == i: zz.append(pari(z) + pari(f'O({p}^{prec})')); continue
                if v == 0 or (pari.type(v) == 't_PADIC' and pari.valuation(v, p) >= prec): ok = False; break
                if not padic_is_square(v, p): ok = False; break
                zz.append(pari.sqrt(v + pari(f'O({p}^{prec})')))
            if ok:
                yield zz; cnt += 1
                if cnt > maxn: return

def padic_is_square(v, p):
    v = pari(v)
    if str(pari.type(v)) == 't_PADIC':
        val = int(pari.valuation(v, p))
        if val % 2: return False
        u = v / pari(p)**val
        u0 = int(pari.lift(pari.Mod(pari.truncate(u), p if p > 2 else 8)))
        return int(pari.kronecker(u0, p)) == 1 if p > 2 else u0 % 8 == 1
    return sqclass_padic_is_square(v, p)
