"""Written by an AI model, not read by a person.

check_frob.py (hostile review of G2B-0; own code).  At two ratios (one square type, one twice-square type) and 10
good primes: Frobenius polynomials of the 31 quotients Y_I: y^2 = prod_{i in I} F_i (PARI hyperellcharpoly; the
trace cross-checked by a naive count of points written here), and the number of times the quadratic factor
x^2 - a_p x + p of each explicit model (V/W model, E_a, E+, E-, D; a_p by naive count on the Weierstrass cubic)
divides the product over all I.  The minimum over the primes is an upper bound for the multiplicity.
Then: for the genus >= 2 quotients with the elliptic factors found over Q removed, primes p < 260 split in Q(i),
Q(sqrt 2), Q(sqrt -2) at which the remaining polynomial has no factor of degree <= 2.
"""
import sys
from itertools import combinations
import cypari2
pari = cypari2.Pari(); pari.allocatemem(800 * 10**6, silent=True)
print('Written by an AI model, not read by a person.')
t = pari('t'); x = pari('x')
ok = True

def chi(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1)//2, p) == 1 else -1

def naive_trace(coeffs, p):
    """a_p of the smooth model of y^2 = f, f given by integer coefficients (low to high), f squarefree mod p."""
    d = len(coeffs) - 1
    N = 0
    for u in range(p):
        v = 0
        for c in reversed(coeffs):
            v = (v*u + c) % p
        N += 1 + chi(v, p)
    N += (1 + chi(coeffs[-1], p)) if d % 2 == 0 else 1
    return p + 1 - N

def forms(m, n):
    S = m*m + n*n
    return {'0': m*m + n*n*t**2, '8': n*n + m*m*t**2, '4': 2*S*(t**2 + 1), 'L': 2*(S*t**2 - 4*m*n*t + S), 'U': 2*(S*t**2 + 4*m*n*t + S)}

def models(m, n):
    S = m*m + n*n
    X = pari('X')
    out = {}
    out['VW-model X(X+2Sm^2)(X+2Sn^2) [= Jac(F0F4)]'] = X*(X + 2*S*m*m)*(X + 2*S*n*n)
    out['Ea: y^2 = F0F8F4(x)'] = (m*m + n*n*X)*(n*n + m*m*X)*2*S*(X + 1)
    out['E+ model'] = (X + m*m*S*S)*(X**2 + (2*S*S - 16*m*m*n*n)*n*n*X + S**4*n**4)
    out['E- model'] = (X + n*n*S*S)*(X**2 + (2*S*S - 16*m*m*n*n)*m*m*X + S**4*m**4)
    out['D: y^2 = F0F4LU(x)'] = (m*m + n*n*X)*2*S*(X + 1)*4*(S*S*X**2 + (2*S*S - 16*m*m*n*n)*X + S*S)
    A, B, C = m*m - n*n, 2*m*n, S
    out['E_mix model'] = X*(X - 2*(C*C - A*B))*(X - 2*(C*C + A*B))
    out['E_08: x(x-A^2)(x-C^2)'] = X*(X - A*A)*(X - C*C)
    out['E_LU: x(x-B^2)(x-C^2)'] = X*(X - B*B)*(X - C*C)
    return out

def coeffs(f, v):
    d = int(pari.poldegree(f, v))
    return [int(pari.polcoef(f, i, v)) for i in range(d + 1)]

PR = [p for p in range(5, 400) if pari.isprime(p)]
for (m, n, typ) in ((4, 3, 'square type, pair (2,1)'), (7, 1, 'twice-square type, pair (2,1)'), (12, 5, 'square type, pair (3,2)'), (17, 7, 'twice-square type, pair (3,2)')):
    F = forms(m, n); S = m*m + n*n
    bad = 2*3*m*n*(m*m - n*n)*S*(S*S - 4*m*m*n*n)
    subsets = [I for k in range(1, 6) for I in combinations('084LU', k)]
    polys = {}
    for I in subsets:
        f = pari(1)
        for i in I: f = f*F[i]
        polys[I] = f
    mods = models(m, n)
    good = []
    for p in PR:
        if bad % p == 0: continue
        if any(pari.poldisc(f, t) % p == 0 for I, f in polys.items() if len(I) > 0) or any(pari.poldisc(g, pari('X')) % p == 0 for g in mods.values()):
            continue
        good.append(p)
    P10 = good[:10]
    mult = {k: [] for k in mods}
    ntr = 0
    cps = {}
    for p in good:
        if p not in P10 and p > 260: break
        tot = pari(1)
        for I in subsets:
            f = polys[I]
            if len(I) == 1:
                continue            # genus 0
            cp = pari.hyperellcharpoly(pari.Mod(f, p))
            cps[(I, p)] = cp
            if p in P10:
                g = len(I) - 1
                tr = -int(pari.polcoef(cp, 2*g - 1))
                ntr += 1
                if tr != naive_trace(coeffs(f, t), p):
                    ok = False; print('TRACE MISMATCH', I, p)
                tot = tot*cp
        if p in P10:
            for k_, g_ in mods.items():
                ap = naive_trace(coeffs(g_, pari('X')), p)
                q = x**2 - ap*x + p
                e = 0; T_ = tot
                while pari.poldegree(T_) >= 2 and (T_ % q) == 0:
                    T_ = T_ / q; e += 1
                mult[k_].append(e)
    print('ratio (%d, %d) [%s]: primes %s; %d traces of hyperellcharpoly agree with the naive count' % (m, n, typ, P10, ntr))
    for k_ in mods:
        print('    %-45s multiplicity of its Frobenius factor in prod_I P(Y_I), per prime: %s  => mu <= %d' % (k_, mult[k_], min(mult[k_])))
    # number of quadratic factors in total per prime (elliptic dimension <= this)
    nq = []
    for p in P10:
        c = 0
        for I in subsets:
            if len(I) == 1: continue
            fa = pari.factor(cps[(I, p)])
            for i in range(len(fa[0])):
                if pari.poldegree(fa[0][i]) == 2: c += int(fa[1][i])
        nq.append(c)
    print('    number of degree-2 factors (with multiplicity) of prod_I P(Y_I), per prime: %s  => elliptic dimension <= %d' % (nq, min(nq)))
    # non-elliptic parts over the quadratic fields
    split = {'Q(i)': lambda p: p % 4 == 1, 'Q(sqrt2)': lambda p: p % 8 in (1, 7), 'Q(sqrt-2)': lambda p: p % 8 in (1, 3)}
    big = [I for I in subsets if len(I) >= 3]
    for K, cond in split.items():
        res = []
        for I in big:
            # remove at each prime the degree <= 2 factors that occur at ALL primes cannot be decided prime by prime; instead:
            # record the least number of degree-2 factors over the split primes (= upper bound for the elliptic dimension over K)
            best = None
            for p in good:
                if p > 260 or not cond(p) or (I, p) not in cps: continue
                fa = pari.factor(cps[(I, p)])
                c = sum(int(fa[1][i]) for i in range(len(fa[0])) if pari.poldegree(fa[0][i]) <= 2)
                if best is None or c < best[0]: best = (c, p)
            res.append((''.join(I), best[0]))
        print('    %-10s least number of factors of degree <= 2 of P(Y_I) over split primes < 260 (bound for the elliptic dimension of Jac Y_I over K): %s' % (K, res))
    sys.stdout.flush()
print('# matches' if ok else '# DIFFERS')
