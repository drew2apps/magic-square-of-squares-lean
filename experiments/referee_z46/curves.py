#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Review z46, items 2 and 3 (models).  For each route quartic: the Weierstrass model of Y^2 = d Q(s) from a rational
root r (own formula: d Q(r + h) = c1 h + c2 h^2 + c3 h^3 + c4 h^4, x = c1/(s - r), y = Y x^2/c1:
y^2 = x^3 + c2 x^2 + c1 c3 x + c1^2 c4), its twist by -1, an exact isomorphism test over Q (c4, c6 and u),
against the certified curve named by X9; the 2-isogeny class (PARI ellisomat, as information) and which member
the certified curve is.  Exact Fractions; PARI only for minimal models and the isogeny class listing.
"""
from fractions import Fraction as Fr
from math import isqrt
import json, sys
import cypari2
pari = cypari2.Pari()

def forms(m, n):
    S = m*m + n*n; D = m*m - n*n
    return {'1': [m, -n], '2': [m, n], '3': [n, m], '4': [n, -m], '5': [1, -1], '6': [1, 1],
            '+': [S, -2*D, S], '-': [S, 2*D, S]}

def pmul(a, b):
    o = [Fr(0)]*(len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): o[i+j] += x*y
    return o

def quartic(m, n, key):
    F = forms(m, n); Q = [Fr(1)]
    for k in key: Q = pmul(Q, [Fr(c) for c in F[k]])
    assert len(Q) == 5
    return Q

def peval(a, x):
    r = Fr(0)
    for c in reversed(a): r = r*x + c
    return r

def shift(a, r):
    """coefficients of a(r + h) in h (Taylor), exact."""
    out = []
    cur = list(a)
    for k in range(len(a)):
        out.append(peval(cur, r))
        # derivative / (k+1)
        cur = [Fr(i)*cur[i]/(k + 1) for i in range(1, len(cur))]
    return out

def rational_roots(Q):
    """rational roots of an integer-coefficient polynomial via the rational root theorem (small coefficients
    here: each linear factor's root is p/q with p | Q[0], q | Q[-1]); we just test the roots of the linear
    factors we know, passed by the caller instead."""
    raise NotImplementedError

def wmodel(Q, d, r):
    Qd = [d*c for c in Q]
    assert peval(Qd, r) == 0
    c = shift(Qd, r)
    assert c[0] == 0 and c[1] != 0
    c1, c2, c3, c4 = c[1], c[2], c[3], c[4]
    return c1, (c2, c1*c3, c1*c1*c4)

def c4c6(ai):
    a1, a2, a3, a4, a6 = [Fr(x) for x in ai]
    b2 = a1*a1 + 4*a2; b4 = 2*a4 + a1*a3; b6 = a3*a3 + 4*a6
    return b2*b2 - 24*b4, -b2**3 + 36*b2*b4 - 216*b6

def is_sq(q):
    q = Fr(q)
    return q >= 0 and isqrt(q.numerator)**2 == q.numerator and isqrt(q.denominator)**2 == q.denominator

def isomorphic(e1, e2):
    c4, c6 = c4c6(e1); d4, d6 = c4c6(e2)
    assert c4 != 0 and c6 != 0
    if d4 == 0 or d6 == 0: return False
    u2 = (d6/c6)/(d4/c4)
    return d4 == u2*u2*c4 and d6 == u2**3*c6 and is_sq(u2)

def legendre_form(e2, e3):
    """y^2 = x (x - e2)(x - e3) as a-invariants."""
    return (0, -(e2 + e3), 0, e2*e3, 0)

ROOTS = {'1': lambda m, n: Fr(m, n), '2': lambda m, n: Fr(-m, n), '3': lambda m, n: Fr(-n, m),
         '4': lambda m, n: Fr(n, m), '5': lambda m, n: Fr(1), '6': lambda m, n: Fr(-1)}

def model_of(m, n, key, d, twist):
    Q = quartic(m, n, key)
    r = [ROOTS[k](m, n) for k in key if k in ROOTS][0]
    A, (a2, a4, a6) = wmodel(Q, Fr(d), r)
    if twist == -1: a2, a6 = -a2, -a6
    return dict(Q=Q, r=r, A=A, ai=(0, a2, 0, a4, a6))

CERT = {
    # (ratio, case, key, d, twist named by X9, certified curve)
    '991_A': ((991, 263), 't=0', '1235', 263, -1, legendre_form(42978642333, -43697445792)),
    '991_B': ((991, 263), 't=inf', '1346', 263, -1, legendre_form(42978642333, -43697445792)),
    '719_A': ((719, 161), 't=0', '+35', 322, -1, (0, -179676, 0, 408405464644, 0)),
    '719_B': ((719, 161), 't=inf', '+25', 322, +1, (0, -179676, 0, 408405464644, 0)),
    '809_A': ((809, 409), 't=0', '1345', 809, -1, (0, -1, 0, -4350899660484700737, 3487581724270396365227526273)),
    '809_B': ((809, 409), 't=inf', '1236', 809, +1, (0, -1, 0, -4350899660484700737, 3487581724270396365227526273)),
}

def pari_e(ai):
    return pari.ellinit([pari(str(Fr(c))) for c in ai])

def main():
    out = {}
    for name, ((m, n), case, key, d, tw, cert) in CERT.items():
        M = model_of(m, n, key, d, tw)
        iso = isomorphic(M['ai'], cert)
        Em = pari.ellminimalmodel(pari_e(M['ai']))
        Cm = pari.ellminimalmodel(pari_e(cert))
        cls = pari.ellisomat(Em, 2, 1)
        members = [pari.ellminimalmodel(pari.ellinit(F)) for F in cls[0]] if len(cls) else [Em]
        jE = Fr(str(Em[12])); jC = Fr(str(Cm[12]))
        idx = [i for i, F in enumerate(members) if [int(x) for x in F[:5]] == [int(x) for x in Cm[:5]]]
        print('%s %s case %s Q=%s d=%d twist %+d: model %s' % (name, (m, n), case, key, d, tw,
              [str(c) for c in M['ai']]))
        print('    r = %s, A = %s; minimal model of the chain summand %s' % (M['r'], M['A'], [int(x) for x in Em[:5]]))
        print('    certified curve minimal %s; isomorphic to the summand over Q: %s; same j: %s; '
              'member index in the 2-power isogeny class of the summand (size %d): %s'
              % ([int(x) for x in Cm[:5]], iso, jE == jC, len(members), idx))
        print('    conductor of the summand %s, torsion E(Q) %s, the certified curve torsion %s'
              % (pari.ellglobalred(Em)[0], pari.elltors(Em)[1], pari.elltors(Cm)[1]))
        out[name] = dict(ai=[str(c) for c in M['ai']], r=str(M['r']), A=str(M['A']), iso=iso, member=idx,
                         minimal=[int(x) for x in Em[:5]], cls=[[int(x) for x in F[:5]] for F in members])
    json.dump(out, open('curves_out.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
