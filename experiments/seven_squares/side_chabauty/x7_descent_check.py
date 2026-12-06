"""Written by an AI model (X7), not read by a person.

Repeat the descent for y^2 = (x+2)Dt(x) ((5,4)) with other random seeds and on the isomorphic shifted models
y^2 = F(x + h) (h = 1, 3, -4): the Selmer dimension must not change.  Usage: python3 -I x7_descent_check.py
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import x7_descent as X
pari = X.pari
print('# Written by an AI model (X7), not read by a person.')
V = lambda n: pari('2*polchebyshev(%d,1,x/2)' % n)
for (K, m) in [(5, 4), (6, 5)]:
    Dt = V(K) ** 2 + V(K) * V(m) + 1
    F = (pari('x') + 2) * Dt
    for h, seed in ((0, 2), (0, 3), (1, 1), (3, 1), (-4, 5)):
        Fh = pari.subst(F, 'x', pari('x') + h)
        ds, d2, comps = X.descent(Fh, 'K=%d m=%d shift %d seed %d' % (K, m, h, seed), verbose=False, seed=seed)
        print('K=%d m=%d  F(x%+d), seed %d: dim Sel = %d, dim J(Q)[2] = %d, rank <= %d' % (K, m, h, seed, ds, d2, ds - d2))
        sys.stdout.flush()
print('# end')
