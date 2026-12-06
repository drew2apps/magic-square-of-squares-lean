"""Written by an AI model (X7), not read by a person.

Torsion and points on C: y^2 = F(x) = (x + 2) Dt(x) (the route-2 quotient 2(1+c)D(c), c = x/2) for (K, m) = (5, 4)
and (6, 5): the bound N = gcd #J(F_l) (odd good l < 200), the orders of the known classes T = [(-2, 0) - oo] and
P = [(2, 6) - oo] (Cantor's algorithm over Q, exact), and, when <T, P> has order N, the list of its elements whose
Mumford representative has degree <= 1.  If rank J(Q) = 0 (x7_descent_run.txt), J(Q) is finite, J(Q)_tors injects
into J(F_l), so J(Q) = <T, P> when |<T, P>| = N, and C(Q) = {P : [P - oo] in J(Q), deg <= 1}.
Usage: python3 -I x7_torsion.py > x7_torsion.txt
"""
import sys, os
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import x7_cantor as C
pari = C.pari
print('# Written by an AI model (X7), not read by a person.')
for (K, m) in [(5, 4), (6, 5)]:
    V = lambda n: pari('2*polchebyshev(%d,1,x/2)' % n)
    Dt = V(K) ** 2 + V(K) * V(m) + 1
    F = (pari('x') + 2) * Dt
    g = (int(pari.poldegree(F)) - 1) // 2
    N, used = C.torsion_bound(F)
    print('K=%d m=%d: y^2 = (x+2) Dt(x), genus %d; gcd #J(F_l) over %d odd good primes among the first 60 primes = %d' % (K, m, g, len(used), N))
    print('   first values #J(F_l):', used[:6])
    T = C.point_div(-2, 0)
    P = C.point_div(2, 6)
    assert C.is_zero(C.add(T, T, F, g))
    NP = C.mul(N, P, F, g) if N else None
    if N == 0 or not C.is_zero(NP):
        print('   N*P != 0: P has infinite order, rank J(Q) >= 1')
        continue
    oT = C.order(T, F, g, N)
    oP = C.order(P, F, g, N)
    els = C.group_elements([T, P], F, g)
    print('   order(T) = %d, order(P) = %d, |<T, P>| = %d' % (oT, oP, len(els)))
    deg1 = [(str(a), str(b)) for (a, b) in els if int(pari.poldegree(a)) <= 1]
    print('   elements of <T, P> with Mumford degree <= 1:', deg1)
    print('   <T, P> = bound N:', len(els) == N)
print('# end')
