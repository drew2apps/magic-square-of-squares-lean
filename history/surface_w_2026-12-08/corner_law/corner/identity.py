# Written with Claude (an AI model). Checks of the algebraic identities behind the "joint" corner law.
# (1) symbolic: with z2^2+z8^2 = z4^2+z6^2 = 2E,
#     [(z2+z4)^2+(z8+z6)^2] * [(z2+z4)^2+(z8-z6)^2] = 8 E (z2+z4)^2
# (2) numeric (exact rationals): on random rational points of the edge surface with E = e^2,
#     (z2+z4)^2+(z8+z6)^2  ==  2 * c(eta_a) * c(eta_b)  mod Q*^2,  c(eta) = 2(1+Re eta),
#     eta_a = (z2+i z8)/((1+i)e), eta_b = (z4+i z6)/((1+i)e);
#     and N(rho) == N(h_prim) mod squares for random alpha', beta' in Z[i] of equal square norm.
import sympy as sp, random
from fractions import Fraction as Fr
from math import isqrt, gcd

z2, z4, z6, z8, E = sp.symbols('z2 z4 z6 z8 E')
lhs = ((z2+z4)**2+(z8+z6)**2)*((z2+z4)**2+(z8-z6)**2) - 8*E*(z2+z4)**2
# substitute z8^2 = 2E - z2^2, z6^2 = 2E - z4^2 by reducing modulo the ideal
G = sp.groebner([z2**2+z8**2-2*E, z4**2+z6**2-2*E], z8, z6, z2, z4, E, order='lex')
print('identity (1) reduces to', G.reduce(sp.expand(lhs))[1])

def sqfree_class(q):
    q = Fr(q)
    if q == 0: return 0
    n, d = q.numerator*q.denominator, 1
    s = 1 if n > 0 else -1; n = abs(n)
    out = 1; p = 2
    m = n
    while p*p <= m:
        while m % (p*p) == 0: m //= p*p
        if m % p == 0: out *= p; m //= p
        p += 1
    return s*out*m

def circ(r, s):  # rational point on the unit circle from Gaussian r+is: (r+is)^2/N
    N = r*r+s*s
    return (Fr(r*r-s*s, N), Fr(2*r*s, N))

random.seed(1)
bad = 0
for _ in range(2000):
    e = Fr(random.randint(1, 50))
    ca, sa = circ(random.randint(-30, 30), random.randint(1, 30))
    cb, sb = circ(random.randint(-30, 30), random.randint(1, 30))
    # (1+i) e eta = z2 + i z8  -> z2 = e(ca - sa), z8 = e(ca + sa)
    Z2, Z8 = e*(ca-sa), e*(ca+sa)
    Z4, Z6 = e*(cb-sb), e*(cb+sb)
    assert Z2**2+Z8**2 == 2*e*e and Z4**2+Z6**2 == 2*e*e
    for s6 in (1, -1):
        L = (Z2+Z4)**2 + (Z8+s6*Z6)**2
        if L == 0: continue
        eb_re = cb if s6 == 1 else None
        # eta_b for (z4, s6*z6)
        w4, w6 = Z4, s6*Z6
        rb = (w4+w6)/(2*e)
        ra = (Z2+Z8)/(2*e)
        R = 2*(2*(1+ra))*(2*(1+rb))
        if R == 0: continue
        if sqfree_class(L*R) != 1: bad += 1
print('identity (2): failures', bad, 'of 4000')

# N(rho) vs N(h_prim)
def ggcd(a, b):
    while b != 0:
        q = a / b
        qr = complex(round(q.real), round(q.imag))
        a, b = b, a - b*qr
    return a
def gmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def ggcd_int(a, b):
    # exact Gaussian gcd on integer pairs
    while b != (0, 0):
        N = b[0]**2+b[1]**2
        num = gmul(a, (b[0], -b[1]))
        q = (round(Fr(num[0], N)), round(Fr(num[1], N)))
        qb = gmul(q, b)
        a, b = b, (a[0]-qb[0], a[1]-qb[1])
    return a
def gdiv(a, b):
    N = b[0]**2+b[1]**2
    num = gmul(a, (b[0], -b[1]))
    assert num[0] % N == 0 and num[1] % N == 0
    return (num[0]//N, num[1]//N)
bad2 = 0; tested = 0
for _ in range(3000):
    g = (random.randint(-20, 20), random.randint(-20, 20))
    g2 = (random.randint(-20, 20), random.randint(-20, 20))
    if g == (0, 0) or g2 == (0, 0): continue
    # alpha' = g^2 * x, beta' = g2^2 * y with N(x) = N(y)*N(g2)^2/N(g)^2 ... simpler: alpha' = g*conj(g2)*t, beta' = g2*conj(g)*t'
    t = (random.randint(-9, 9), random.randint(-9, 9)); t2 = random.choice([t, (t[0], -t[1]), (-t[1], t[0])])
    if t == (0, 0): continue
    A = gmul(gmul(g, (g2[0], -g2[1])), gmul(t, t))
    B = gmul(gmul(g2, (g[0], -g[1])), gmul(t2, t2))
    NA = A[0]**2+A[1]**2; NB = B[0]**2+B[1]**2
    if NA != NB or isqrt(NA)**2 != NA: continue
    h = ggcd_int(A, B); rho = gdiv(A, h)
    hb = (h[0], -h[1]); gh = ggcd_int(h, hb); hp = gdiv(h, gh)
    Nr = rho[0]**2+rho[1]**2; Nh = hp[0]**2+hp[1]**2
    tested += 1
    c1 = sqfree_class(Nr); c2 = sqfree_class(Nh)
    if c1 not in (c2, 2*c2) and c2 not in (2*c1,): bad2 += 1
print('N(rho) vs N(h_prim) mod squares (up to 2): tested', tested, 'failures', bad2)
