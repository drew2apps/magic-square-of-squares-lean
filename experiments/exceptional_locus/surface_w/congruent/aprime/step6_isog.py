# Written with Claude (an AI model). Tier D. Isogeny relations among the elliptic factors of S2 (a_p comparison over
# good primes < 400, up to quadratic twist reported separately), to get the multiplicities needed for
# Demjanenko-Manin: the curve S2 has finitely many points (effectively) if some factor E occurs with multiplicity k in
# Jac(S2) and rank E(Q) < k.
import sys, json
sys.dont_write_bytecode = True
import cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
x, y = pari('x'), pari('y')
def facs(r, s):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; m = s1*s2
    g = (a*a*x + b*b)*(b*b*x + a*a)*(x + 1)
    return {'E_ab': [0, a*a + b*b, 0, a*a*b*b, 0], 'E12': [0, a**4 + b**4, 0, a**4*b**4, 0],
            'E_A': pari.ellfromeqn(y**2 - g), 'E_B': pari.ellfromeqn(y**2 - x*g), 'E_m': [0, 0, 0, -m*m, 0],
            'E_P': [0, s2*s2 - s1*s1, 0, -s1*s1*s2*s2, 0], 'E_Pm': [0, s1*s1 - s2*s2, 0, -s1*s1*s2*s2, 0]}, 2*s1*s2*a*b*(r*r+s*s)
for arg in sys.argv[1:]:
    r, s = map(int, arg.split(','))
    F, D = facs(r, s)
    E = {k: pari.ellinit(v) for k, v in F.items()}
    ps = [p for p in range(3, 400) if pari.isprime(p) and all(int(pari.denominator(e[11])) % p and int(pari.numerator(e[11])) % p for e in E.values())]
    ap = {k: [int(pari.ellap(e, p)) for p in ps] for k, e in E.items()}
    ks = list(E)
    rel = []
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            A, B = ap[ks[i]], ap[ks[j]]
            if A == B: rel.append((ks[i], ks[j], 'isogenous'))
            elif all(abs(u) == abs(v) for u, v in zip(A, B)): rel.append((ks[i], ks[j], 'twist (|a_p| equal)'))
    print((r, s), 'relations:', rel or 'none', ' j:', {k: str(e[12])[:14] for k, e in E.items()})
