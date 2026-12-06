#!/usr/bin/env python3
"""Written by an AI model (z46), not read by a person.  descent_sqrt2.selmer against PARI's ellrank on random
curves y^2 = (x - e)((x - u)^2 - 2 c^2): dim Sel^2 - 1 (E(Q)[2] = Z/2) must never be below PARI's lower bound r,
and is compared with R + s."""
import random, sys
import descent_sqrt2 as Q2
import cypari2
pari = cypari2.Pari()
rng = random.Random(2)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 30
below = eq = tot = 0
for it in range(N):
    e = rng.randint(-200, 200); u = rng.randint(-200, 200); c = rng.randint(1, 120)
    g1, g0 = -2*u, u*u - 2*c*c
    if e*e + g1*e + g0 == 0: continue
    res = Q2.selmer(e, g1, g0, seed=it)
    b = res['dim'] - 1
    # y^2 = (x - e)(x^2 + g1 x + g0) = x^3 + (g1 - e) x^2 + (g0 - e g1) x - e g0
    E = pari.ellinit([0, g1 - e, 0, g0 - e*g1, -e*g0])
    r, R, s, _ = pari.ellrank(E)
    tot += 1
    if b < int(r): below += 1; print('BELOW', e, u, c, b, r)
    if b == int(R) + int(s): eq += 1
    else: print('differs', (e, u, c), 'own', b, 'PARI', (int(r), int(R), int(s)))
print('sqrt2 descent: %d curves, %d below PARI r, %d equal to PARI R+s' % (tot, below, eq))
