"""Written by an AI model, not read by a person.

check_frob2.py (hostile review of G2B-0; own code).  check_frob.py showed that with the 10 smallest good primes the
multiplicity bounds are polluted by coincidences (few possible traces at small p).  Here: 25 good primes > 500 at the
ratios (12,5) [square type] and (17,7) [twice-square type]; multiplicity of the Frobenius factor of each explicit
model in the product over the 26 quotients Y_I of positive genus; minimum over the primes = upper bound for mu_Q.
"""
import sys
from itertools import combinations
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800 * 10**6, silent=True)
print('Written by an AI model, not read by a person.')
t = pari('t'); x = pari('x'); X = pari('X')

def forms(m, n):
    S = m*m + n*n
    return {'0': m*m + n*n*t**2, '8': n*n + m*m*t**2, '4': 2*S*(t**2 + 1), 'L': 2*(S*t**2 - 4*m*n*t + S), 'U': 2*(S*t**2 + 4*m*n*t + S)}

def models(m, n):
    S = m*m + n*n
    LU = 4*(S*S*X**2 + (2*S*S - 16*m*m*n*n)*X + S*S)
    out = {}
    out['Jac(F0F4) = X(X+2Sm^2)(X+2Sn^2)   [V at sq, W at tw]'] = X*(X + 2*S*m*m)*(X + 2*S*n*n)
    out['Jac(F4L) (as quartic in t)        [W-pair at sq, V-pair at tw]'] = pari.subst(forms(m, n)['4']*forms(m, n)['L'], t, X)
    out['E_a: y^2 = F0F8F4(x)'] = (m*m + n*n*X)*(n*n + m*m*X)*2*S*(X + 1)
    out['y^2 = F4 LU (x)                   [E_a of the partner]'] = 2*S*(X + 1)*LU
    out['E+ model: y^2 ~ F0 LU(x)'] = (X + m*m*S*S)*(X**2 + (2*S*S - 16*m*m*n*n)*n*n*X + S**4*n**4)
    out['E- model'] = (X + n*n*S*S)*(X**2 + (2*S*S - 16*m*m*n*n)*m*m*X + S**4*m**4)
    out['D: y^2 = F0F4LU(x)'] = (m*m + n*n*X)*2*S*(X + 1)*LU
    out['Jac(F0L) (as quartic in t)        [E_mix]'] = pari.subst(forms(m, n)['0']*forms(m, n)['L'], t, X)
    A, B, C = m*m - n*n, 2*m*n, S
    out['E_mix model x(x-2(C^2-AB))(x-2(C^2+AB))'] = X*(X - 2*(C*C - A*B))*(X - 2*(C*C + A*B))
    out['Jac(F0F8) (quartic in t)          [E_08]'] = pari.subst(forms(m, n)['0']*forms(m, n)['8'], t, X)
    out['Jac(LU) (quartic in t)            [E_LU]'] = pari.subst(forms(m, n)['L']*forms(m, n)['U'], t, X)
    return out

for (m, n, typ) in ((12, 5, 'square type, pair (3,2)'), (17, 7, 'twice-square type, pair (3,2)')):
    F = forms(m, n); S = m*m + n*n
    subsets = [I for k in range(2, 6) for I in combinations('084LU', k)]
    polys = {}
    for I in subsets:
        f = pari(1)
        for i in I: f = f*F[i]
        polys[I] = f
    mods = models(m, n)
    good = []
    p = 500
    while len(good) < 25:
        p = int(pari.nextprime(p + 1))
        if any(pari.poldisc(f, t) % p == 0 for f in polys.values()) or any(pari.poldisc(g, X) % p == 0 for g in mods.values()) or (2*3*m*n*S) % p == 0:
            continue
        good.append(p)
    mult = {k_: [] for k_ in mods}
    nquad = []
    for p in good:
        tot = pari(1); c2 = 0
        for I in subsets:
            cp = pari.hyperellcharpoly(pari.Mod(polys[I], p))
            tot = tot*cp
            fa = pari.factor(cp)
            c2 += sum(int(fa[1][i]) for i in range(len(fa[0])) if pari.poldegree(fa[0][i]) <= 2)
        nquad.append(c2)
        for k_, g_ in mods.items():
            q = pari.hyperellcharpoly(pari.Mod(g_, p))
            e = 0; T_ = tot
            while pari.poldegree(T_) >= 2 and (T_ % q) == 0:
                T_ = T_ / q; e += 1
            mult[k_].append(e)
    print('ratio (%d, %d) [%s]: 25 primes %d..%d' % (m, n, typ, good[0], good[-1]))
    for k_ in mods:
        print('    %-62s per prime: %s => mu <= %d' % (k_, mult[k_], min(mult[k_])))
    print('    factors of degree <= 2 in prod_I P(Y_I), least over the primes: %d (elliptic dimension over Q <= this)' % min(nquad))
    sys.stdout.flush()
print('# matches')
