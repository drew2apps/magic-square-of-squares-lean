"""Written by an AI model (X7), not read by a person.

Apply x7_descent.descent to the monic odd-degree models of the route-2 quotients of the remaining side families
(mu = +3, e1 = e3 = +1):  y^2 = (x + 2) Dt(x),  Dt(x) = V_K(x)^2 + V_K(x) V_m(x) + 1,  V_n(x) = 2 T_n(x/2)
(this is y^2 = 2(1 + c) D(c) with c = x/2, the curve of route 2), and, as a cross-check of the machinery on the
same fields, y^2 = (x + 2) Dt(-x), i.e. 2(1 - c) D(c) with c = -x/2 (points at c = +-1, +-1/2 give rank >= 2 there).
Usage: python3 -I x7_descent_run.py > x7_descent_run.txt
"""
import sys, os, time
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import x7_descent as X
pari = X.pari
print('# Written by an AI model (X7), not read by a person.')
for (K, m) in [(5, 4), (6, 5)]:
    V = lambda n: pari('2*polchebyshev(%d,1,x/2)' % n)
    Dt = V(K) ** 2 + V(K) * V(m) + 1
    print('K=%d m=%d: Dt(x) = %s ; polredbest(Dt) = %s' % (K, m, Dt, pari.polredbest(Dt)))
    for label, F in (('y^2 = (x+2) Dt(x)   [= 2(1+c)D(c), c = x/2]', (pari('x') + 2) * Dt),
                     ('y^2 = (x+2) Dt(-x)  [= 2(1-c)D(c), c = -x/2]', (pari('x') + 2) * pari.subst(Dt, 'x', -pari('x')))):
        t0 = time.time()
        pts = pari.hyperellratpoints(F, 10 ** 4)
        ds, d2, comps = X.descent(F, '  ' + label, verbose=True)
        cert = X.certify(comps)
        print('    rational points (height <= 1e4):', pts)
        print('    bnfcertify on the components of degree > 1:', cert, '(1 = class group and units proved, no GRH)')
        sys.stdout.flush()
print('# end')
