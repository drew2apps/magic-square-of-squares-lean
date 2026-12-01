"""Written by an AI model, not read by a person.

check_common.py: the reviewer's own routines (sub-agent g2check, round 17).  Independent of G2_lib (not imported).
Needs cypari2.  Imported by the check_*.py scripts of this folder.
"""
from math import gcd, log
from fractions import Fraction as Fr
import cypari2

pari = cypari2.Pari()
pari.allocatemem(600 * 10 ** 6, silent=True)
pari.default('realprecision', 38)     # NB: Python-level cypari2 calls (pari.ellheight(E, P)) still work at 64 bits


def is_pair(r, s):
    return r > s > 0 and gcd(r, s) == 1 and (r - s) % 2 == 1


def mn(r, s, typ):
    if typ == 'sq':
        return r * r - s * s, 2 * r * s
    return r * r + 2 * r * s - s * s, r * r - 2 * r * s - s * s


def setup(r, s, typ):
    """E_a (integral model, a-invariants), the section sigma' (G or G_d), the section sigma (G or R), data."""
    m, n = mn(r, s, typ)
    k = r * r + s * s
    S = m * m + n * n
    assert S == (k * k if typ == 'sq' else 2 * k * k)
    c = 2 * S * m * m * n * n
    e1, e2, e3 = -c, -2 * S * m ** 4, -2 * S * n ** 4
    a2 = -(e1 + e2 + e3)
    a4 = e1 * e2 + e1 * e3 + e2 * e3
    a6 = -e1 * e2 * e3
    if typ == 'sq':
        Gp = (c, 2 * c * k ** 3)
        sig = Gp
    else:
        Gp = (0, 2 * c * m * n * k)
        s1, s2, s3 = 2 * k * m * n, 2 * k * m * m, 2 * k * n * n
        sig = (s1 * s2 + s1 * s3 + s2 * s3, (s1 + s2) * (s1 + s3) * (s2 + s3))
    for P in (Gp, sig):
        x, y = P
        assert y * y == x ** 3 + a2 * x * x + a4 * x + a6, ('not on curve', r, s, typ)
    return dict(r=r, s=s, typ=typ, m=m, n=n, k=k, S=S, c=c, e=(e1, e2, e3), ainv=[0, a2, 0, a4, a6], Gp=Gp, sig=sig)


def invariants(ainv):
    a1, a2, a3, a4, a6 = ainv
    b2 = a1 * a1 + 4 * a2
    b4 = 2 * a4 + a1 * a3
    b6 = a3 * a3 + 4 * a6
    b8 = a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4
    c4 = b2 * b2 - 24 * b4
    D = -b2 * b2 * b8 - 8 * b4 ** 3 - 27 * b6 * b6 + 9 * b2 * b4 * b6
    return b2, c4, D


def biglog(n):
    """log of a positive integer or Fraction (double precision; exact integers in, so the error is ~1e-15 relative)."""
    if isinstance(n, Fr):
        return log(n.numerator) - log(n.denominator)
    return log(n)


def silverman_BU(ainv):
    """B, U as the repository's exact_last_pair.height_bounds defines them (re-implemented from its formula):
    common = log|D|/6 + log+|j|/6 + log+|b2/12| + log 2*,  B = common + log(jsize)/12 + 1.946,  U = common + 2.14."""
    b2, c4, D = invariants(ainv)
    j = Fr(c4 ** 3, D)
    jsize = max(abs(j.numerator), j.denominator)
    lpj = max(0.0, biglog(abs(j))) if j != 0 else 0.0
    lpb = max(0.0, biglog(Fr(abs(b2), 12))) if b2 else 0.0
    common = biglog(abs(D)) / 6 + lpj / 6 + lpb + (log(2) if b2 else 0.0)
    return common + biglog(jsize) / 12 + 1.946, common + 2.14, j


def naive_h(x):
    x = Fr(x)
    return log(max(abs(x.numerator), x.denominator)) if x != 0 else 0.0


def to_fr(g):
    return Fr(int(pari.numerator(g)), int(pari.denominator(g)))


def minimal(ainv, pts):
    """PARI's reduced minimal model, the images of the points, the change of variables [u, r, s, t]."""
    E = pari.ellinit(ainv)
    v = pari('(E)->my(v,M);M=ellminimalmodel(E,&v);[M,v]')(E)
    Em = pari.ellinit(v[0])
    ch = v[1]
    return E, Em, [pari.ellchangepoint(pari(list(P)), ch) for P in pts], ch


def Binf(Em):
    """(CS2) as the note states it: log+|j|/4 + log+|b2/12| + log 2* + 1.946 on the reduced minimal model."""
    j = to_fr(Em[12])
    b2 = int(Em[5])
    lj = max(0.0, biglog(abs(j))) if j != 0 else 0.0
    lb = max(0.0, log(abs(b2) / 12)) if b2 else 0.0
    return lj / 4 + lb + (log(2) if b2 else 0.0) + 1.946


def in_E0(Em, P, p):
    """P (on the minimal model Em, PARI point) reduces to a non-singular point modulo p (exact)."""
    if len(P) == 1:
        return True
    x, y = to_fr(P[0]), to_fr(P[1])
    if x.denominator % p == 0:
        return True
    a1, a2, a3, a4, a6 = [int(Em[i]) for i in range(5)]
    xr = x.numerator * pow(x.denominator, -1, p) % p
    yr = y.numerator * pow(y.denominator, -1, p) % p
    Fx = (a1 * yr - 3 * xr * xr - 2 * a2 * xr - a4) % p
    Fy = (2 * yr + a1 * xr + a3) % p
    return not (Fx == 0 and Fy == 0)


def bad_primes(Em):
    fa = pari.factor(pari.abs(Em.disc()))
    return [int(fa[0][i]) for i in range(len(fa[0]))]


def comp_exp(Em, p):
    """Exponent bound for E(Q_p)/E0(Q_p) from Kodaira symbol and Tamagawa number (own table)."""
    lr = pari.elllocalred(Em, p)
    kod, cp = int(lr[1]), int(lr[3])
    if kod in (1, 2, -2):
        ex = 1
    elif kod >= 5:
        ex = cp                      # I_n: cyclic of order c_p
    elif kod == -1:
        ex = 1 if cp == 1 else 2     # I_0^*: subgroup of (Z/2)^2
    elif kod <= -5:
        nu = -kod - 4
        ex = (1 if cp == 1 else 2) if nu % 2 == 0 else cp
    else:
        ex = cp                      # III, III^* (1 or 2), IV, IV^* (1 or 3)
    return kod, cp, ex


def e3_of(Em):
    rts = pari('(E)->polrootsreal(4*x^3+E.b2*x^2+2*E.b4*x+E.b6)')(Em)
    return float(rts[len(rts) - 1]), len(rts)


def lam_of(Em):
    e = 2
    loc = []
    for p in bad_primes(Em):
        kod, cp, ex = comp_exp(Em, p)
        loc.append((p, kod, cp, ex))
        e = e * ex // gcd(e, ex)
    e3, nr = e3_of(Em)
    B = Binf(Em)
    num = log(e3) - B if e3 > 0 else float('-inf')
    return dict(e=e, e3=e3, Binf=B, num=num, lam=(num / (e * e) if num > 0 else None), loc=loc)
print('Written by an AI model, not read by a person.')
