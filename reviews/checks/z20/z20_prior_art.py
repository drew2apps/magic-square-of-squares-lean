"""Written by an AI model (z20), not read by a person.

Independent recheck of note4/prior_art_curves.py:
 (1) symbolic (sympy): the 2-isogenous curve of y^2 = x(x - A^2)(x - C^2) by (0,0) is
     Y^2 = X(X + (C-A)^2)(X + (C+A)^2); for E_08 and E_LU, both parities, it is X(X + n^4)(X + m^4), resp.
     X(X + (m-n)^4)(X + (m+n)^4) up to X -> 4X (Velu-type formula for y^2 = x(x^2 + a x + b): Y^2 = X(X^2 - 2aX + a^2 - 4b));
     also E_LU = twist of E_08 by -1.
 (2) a_p by my own point count (Legendre sums with numpy, no PARI ellap): for each pair (Gamma, ours), the first good
     prime p >= 5 with a_p(Gamma)^2 != a_p(ours)^2 (proves: not isogenous to any quadratic twist).
     Ratios: the note's 10 + 5 square-type, and 40 more random coprime ratios (both parities).
"""
import sys, random, math
import numpy as np
import sympy as sp

# ---------------------------------------------------------------- (1) symbolic
m, n, X = sp.symbols('m n X')
def quotient_by_00(r, s):
    """y^2 = x(x - r)(x - s) = x(x^2 + a x + b): 2-isogenous by (0,0): Y^2 = X(X^2 - 2aX + a^2 - 4b)"""
    a, b = -(r + s), r * s
    return sp.expand(X * (X**2 - 2 * a * X + a**2 - 4 * b))
ok = True
for parity in ('opposite', 'both odd'):
    for cv in ('08', 'LU'):
        if cv == '08':
            A, C = m**2 - n**2, m**2 + n**2
        else:
            A, C = 2 * m * n, m**2 + n**2
        if parity == 'both odd':
            A, C = A / 2, C / 2
        q = quotient_by_00(A**2, C**2)
        target = sp.expand(X * (X + (C - A)**2) * (X + (C + A)**2))
        ok &= sp.simplify(q - target) == 0
        # compare with the claimed census form, up to X -> lam X (lam = 4 opposite parity on 08 ...)
        if cv == '08':
            r1, r2 = n**4, m**4
        else:
            r1, r2 = (m - n)**4, (m + n)**4
        # roots of target: 0, -(C-A)^2, -(C+A)^2 ; ratio to (0, -r1, -r2)
        lam1 = sp.simplify((C - A)**2 / r1); lam2 = sp.simplify((C + A)**2 / r2)
        print(parity, cv, 'quotient formula holds:', sp.simplify(q - target) == 0, '| scale factors', lam1, lam2)
        ok &= sp.simplify(lam1 - lam2) == 0 and lam1.is_number and sp.sqrt(lam1).is_rational
# E_LU = twist of E_08 by -1: x(x - A^2)(x - C^2) twisted by -1 is x(x + A^2)(x + C^2); shift x -> x - C^2 gives
# x(x - C^2)(x - (C^2 - A^2)) = x(x - C^2)(x - B^2), B = 2mn: the E_LU roots (0, (2mn)^2, C^2).
A, C, B = m**2 - n**2, m**2 + n**2, 2 * m * n
ok &= sp.expand(C**2 - A**2 - B**2) == 0
print('symbolic part ok:', ok)

# ---------------------------------------------------------------- (2) a_p by point counting
def primes(N):
    s = bytearray([1]) * (N + 1); s[0] = s[1] = 0
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(N + 1) if s[i]]
PR = [p for p in primes(6000) if p >= 5]
_sq = {}
def sqtab(p):
    if p not in _sq:
        t = np.full(p, -1, dtype=np.int64); x = np.arange(p, dtype=np.int64)
        t[(x * x) % p] = 1; t[0] = 0
        _sq[p] = t
    return _sq[p]
def ap(c, p):
    """y^2 = x^3 + c2 x^2 + c1 x + c0 : a_p = -sum (f(x)/p)"""
    c2, c1, c0 = (int(v) % p for v in c)
    x = np.arange(p, dtype=np.int64)
    f = (((x + c2) % p * x % p + c1) % p * x % p + c0) % p
    return -int(sqtab(p)[f].sum())
def disc(c):
    c2, c1, c0 = c
    return -4 * c2**3 * c0 + c2**2 * c1**2 + 18 * c2 * c1 * c0 - 4 * c1**3 - 27 * c0**2
def roots3(r1, r2, r3):
    return (-(r1 + r2 + r3), r1 * r2 + r1 * r3 + r2 * r3, -r1 * r2 * r3)
def Eplus(mm, nn):
    S = mm * mm + nn * nn
    q1, q0 = 16 * mm * mm * nn * nn * (mm + nn)**2, 16 * mm * mm * nn * nn * (mm + nn)**4 * S * S
    e = 2 * S**3
    return (q1 + e, q0 + e * q1, e * q0)
def separate(c1, c2):
    d1, d2 = disc(c1), disc(c2)
    for p in PR:
        if d1 % p and d2 % p:
            if ap(c1, p)**2 != ap(c2, p)**2:
                return p
    return None

def curves(mm, nn):
    A, B, C = mm * mm - nn * nn, 2 * mm * nn, mm * mm + nn * nn
    G = {'G1': roots3(0, -A * A, -B * B), 'G2': roots3(0, -A**4, -B**4), 'G3': roots3(0, -A**6, -B**6)}
    O = {'E08': roots3(0, A * A, C * C), 'ELU': roots3(0, B * B, C * C), 'E+': Eplus(mm, nn), 'E-': Eplus(mm, -nn)}
    return G, O

rng = random.Random(28112026)
note_ratios = [(2, 1), (3, 2), (4, 1), (4, 3), (5, 2), (7, 4), (8, 1), (12, 5), (15, 8), (465, 416)]
extra = []
while len(extra) < 40:
    a = rng.randint(3, 3000); b = rng.randint(1, a - 1)
    if math.gcd(a, b) == 1 and (a, b) not in note_ratios:
        extra.append((a, b))
cnt = {'separated': 0, 'not separated': 0}
worst = 0
for tag, R in (('note', note_ratios), ('extra', extra)):
    for (mm, nn) in R:
        G, O = curves(mm, nn)
        for g in G:
            for o in O:
                p = separate(G[g], O[o])
                if p is None:
                    cnt['not separated'] += 1; print('NOT SEPARATED', tag, mm, nn, g, o)
                else:
                    cnt['separated'] += 1; worst = max(worst, p)
print('Gamma_{A^h,B^h} (h=1,2,3) vs E_08, E_LU, E+, E-: separated by a good prime with a_p^2 different:', cnt,
      'largest p needed', worst)
# square type: Gamma_{m^h, n^h} (h = 1, 3) vs ours; Gamma_{m^2,n^2} = census curve must be isogenous to E_08:
sqr = [(4, 3), (12, 5), (15, 8), (24, 7), (21, 20), (40, 9), (35, 12), (60, 11)]
c2 = {'separated': 0, 'not separated': 0}; same = 0
for (mm, nn) in sqr:
    G, O = curves(mm, nn)
    for h in (1, 3):
        g = roots3(0, -mm**(2 * h), -nn**(2 * h))
        for o in O:
            p = separate(g, O[o])
            c2['separated' if p else 'not separated'] += 1
    # census curve vs E_08: a_p must be EQUAL at all good primes (isogenous): check the first 200 good primes
    cen = roots3(0, -mm**4, -nn**4); e08 = O['E08']
    d1, d2 = disc(cen), disc(e08); k = 0; eq = True
    for p in PR:
        if d1 % p and d2 % p:
            eq &= ap(cen, p) == ap(e08, p); k += 1
            if k == 200: break
    same += eq
print('square type: Gamma_{m,n}, Gamma_{m^3,n^3} vs ours:', c2, '| census curve a_p = E_08 a_p on 200 good primes at',
      same, 'of', len(sqr), 'square-type ratios')
print('# matches' if (ok and cnt['not separated'] == 0 and c2['not separated'] == 0 and same == len(sqr)) else '# DIFFERS')
