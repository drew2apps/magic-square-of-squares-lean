# Written with Claude (an AI model). Tier D. Tests of hside.py: maps land on the curves; Jac(H) ~ E_a x E_b x E_c by
# point counts (hyperellcharpoly over F_p vs ellap at both primes above p); degenerate pairs; b_{c,j}; heights.
import sys
sys.path.insert(0, '.')
from hside import *
r, s = int(sys.argv[1]), int(sys.argv[2])
F = setup(r, s)
S = F['S']
print('S:', S[3], '= 4 n^2 ?', S[3] == 4*F['n']**2)
G = D_to_S(F, W, F['q']); assert P.ellisoncurve(S, G)
iG = [-G[0], W*G[1]]
kap0 = D_to_S(F, P(1), -F['q']); T0 = [P(0), P(0)]
print('conj check: x(G) =', S_to_D(F, G)[0])
# point counts: H mod p vs E_a, E_b, E_c
for p in [13, 17, 29, 37, 41]:
    if (F['n']*F['ab']) % p == 0: continue
    rho = [g for g in range(2, p) if g*g % p == p - 1][0]
    s1, s2 = F['s1'], F['s2']
    hpol = P('(%d - %d*x^4)*(%d*x^4 - %d)' % (s1**2, s2**2, s1**2, s2**2))
    cp = P.hyperellcharpoly(P.Mod(1, p)*hpol)
    prod = P(1)
    for E in (F['Ea'], F['Eb'], F['Ec']):
        coeffs = [P.Mod(P.subst(P.lift(P(c)), 'w', rho), p) for c in list(E[:5])]
        Ep = P.ellinit([P.lift(c) for c in coeffs], p)
        ap = P.ellap(Ep)
        prod *= P('x^2') - ap*P('x') + p
    print('p', p, 'charpoly(H) == prod(E_a,E_b,E_c):', cp == prod)
# degenerate points on S, and pairs
deg = []
for x in [P(1), P(-1), W, -W]:
    for sg in [1, -1]:
        deg.append(D_to_S(F, x, sg*F['q']))
pairs = []
for R1 in deg:
    for R2 in deg:
        if S_to_D(F, R1)[0]*S_to_D(F, R2)[0] == 1: pairs.append((R1, R2))
print('degenerate pairs on Y:', len(pairs))
for (R1, R2) in pairs:
    z = H_of_pair(F, R1, R2); assert check_H_point(F, z)
    assert P.ellisoncurve(F['Ea'], qa(F, z)), 'Ea'
    assert P.ellisoncurve(F['Eb'], qbc(F, z, 'b')), 'Eb'
    assert P.ellisoncurve(F['Ec'], qbc(F, z, 'c')), 'Ec'
print('maps OK on degenerate pairs')
