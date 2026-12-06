#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.  More insolubility claims of descent.soluble checked
against a search (quartics d x^4 + a p^i x^2 + c p^j, p in 2..13), integer arithmetic: x = a/p^j is tested
through p^(4j) f(a/p^j), and x = 1/(p a) through the reversed form."""
import random
import descent as D
import sympy as sp
rng = random.Random(4646)
X = sp.symbols('X')
ins = bad = tot = 0
for it in range(800):
    p = rng.choice((2, 3, 5, 7, 11, 13))
    d = rng.choice((1, -1)) * rng.choice((1, p, 3, 5, 7, 3*p, 2, 2*p))
    a = rng.randint(-30, 30) * p**rng.randint(0, 3)
    c = rng.choice((1, -1)) * rng.randint(1, 30) * p**rng.randint(0, 4)
    f = [c, 0, a, 0, d]
    if sp.discriminant(sp.Poly(sum(f[i]*X**i for i in range(5)), X)) == 0: continue
    tot += 1
    r = D.soluble(f, p)
    if r is None:
        ins += 1
        lim = min(p**8, 40000)
        found = False
        for j in range(3):
            for aa in range(lim):
                val = sum(f[i]*aa**i*p**((4 - i)*j) for i in range(5))
                if val == 0 or D.qp_square(val, p): found = True; break
            if found: break
        F = list(reversed(f))
        for aa in range(lim):
            z = p*aa; val = sum(F[i]*z**i for i in range(5))
            if val == 0 or D.qp_square(val, p): found = True; break
        if found: bad += 1; print('FALSE INSOLUBLE', f, p)
print('soluble2: %d quartics, %d insoluble claims, %d contradicted by a search' % (tot, ins, bad))
