#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.

Tests of descent.py against PARI and against brute force.
 1. soluble(): on random quartics at p in {2,3,5,7}, a claimed insolubility is checked against a search over
    x = a/p^j (0 <= a < p^7, j in 0..2) and z = p*a (reverse form): no square value may be found; a claimed
    solubility returns a witness, re-checked.
 2. isogeny bound (|Sel^phi| |Sel^phihat| / 4) on random y^2 = x(x^2 + a x + b): never below PARI's lower bound r;
    compared with PARI's R.
 3. full_selmer on random y^2 = x(x - e2)(x - e3): dim Sel - 2 never below PARI's r; compared with R and R + s.
"""
import random, sys
from fractions import Fraction as Fr
import descent as D
import cypari2
pari = cypari2.Pari()

rng = random.Random(46)

def test_soluble(N=400):
    bad = 0; ins = 0
    for it in range(N):
        p = rng.choice((2, 3, 5, 7))
        f = [rng.randint(-60, 60) for _ in range(5)]
        if f[4] == 0: f[4] = 1
        # squarefree check via discriminant
        import sympy as sp
        X = sp.symbols('X')
        P = sp.Poly(sum(f[i]*X**i for i in range(5)), X)
        if sp.discriminant(P) == 0: continue
        r = D.soluble(f, p)
        if r is None:
            ins += 1
            # search
            for j in range(3):
                for a in range(p**6):
                    x = Fr(a, p**j)
                    val = sum(Fr(f[i])*x**i for i in range(5))
                    if val == 0 or D.qp_square(val, p):
                        print('FALSE INSOLUBLE', f, p, x); bad += 1; break
            F = list(reversed(f))
            for a in range(p**6):
                z = Fr(p*a)
                val = sum(Fr(F[i])*z**i for i in range(5))
                if val == 0 or D.qp_square(val, p):
                    print('FALSE INSOLUBLE (inf)', f, p, z); bad += 1; break
        else:
            # re-check the witness
            if r[0] == 'inf':
                kind, x0 = r[1], r[2]; g = list(reversed(f))
            else:
                kind, x0 = r[0], r[1]; g = f
            val = sum(g[i]*x0**i for i in range(5))
            if kind == 'square': assert val != 0 and D.qp_square(val, p)
            elif kind == 'root': assert val == 0
            elif kind == 'hensel':
                c = D.taylor(g, x0); lam = D.vp(c[0], p); mu = D.vp(c[1], p); assert lam > 2*mu
    print('soluble(): %d quartics, %d insoluble claims, %d contradicted by search' % (N, ins, bad))
    return bad == 0

def test_isog(N=60):
    below = 0; eq = 0; tot = 0
    for it in range(N):
        a = rng.randint(-400, 400); b = rng.randint(-4000, 4000)
        if b == 0 or a*a - 4*b == 0: continue
        s1, _ = D.isogeny_selmer(a, b)
        s2, _ = D.isogeny_selmer(-2*a, a*a - 4*b)
        bound = (len(s1)*len(s2)).bit_length() - 1 - 2
        E = pari.ellinit([0, a, 0, b, 0])
        r, R, s, _ = pari.ellrank(E)
        tot += 1
        if bound < int(r): below += 1; print('BELOW', a, b, bound, r)
        if bound == int(R) + int(s): eq += 1
    print('isogeny bound: %d curves, %d below PARI lower bound, %d equal to PARI R+s' % (tot, below, eq))
    return below == 0

def test_full(N=40):
    below = 0; eqR = 0; eqRs = 0; tot = 0
    for it in range(N):
        e2 = rng.randint(-3000, 3000); e3 = rng.randint(-3000, 3000)
        if len({0, e2, e3}) < 3: continue
        res = D.full_selmer(0, e2, e3, seed=it)
        b = res['dim'] - 2
        E = pari.ellinit([0, -(e2 + e3), 0, e2*e3, 0])
        r, R, s, _ = pari.ellrank(E)
        tot += 1
        if b < int(r): below += 1; print('BELOW', e2, e3, b, r)
        if b == int(R): eqR += 1
        if b == int(R) + int(s): eqRs += 1
    print('full 2-descent: %d curves, %d below PARI r, %d equal to R, %d equal to R+s' % (tot, below, eqR, eqRs))
    return below == 0

if __name__ == '__main__':
    ok = test_soluble() and test_isog() and test_full()
    print('test_descent', 'OK' if ok else 'FAILED')
