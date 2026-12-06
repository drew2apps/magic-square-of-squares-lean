# Written by an AI model (ms), not read by a person.
# Multiplicity of each elliptic quotient E_ij : y^2 = F_i F_j in J(C), C the genus-49 fibre (y_j^2 = F_j(t), five forms).
# Upper bound: at a good prime p, the Frobenius char. poly of J(C) is the product over characters T (|T| >= 2) of the
# char. polys of y^2 = prod_{j in T} F_j; the multiplicity k_p of E_ij's factor X^2 - a_p X + p in it bounds mu(E_ij)
# from above (an isogeny factor E^mu forces the factor at least mu times). Lower bound: the orbit of {i,j} under
# t -> -t (L <-> U) and t -> 1/t (0 <-> 8): maps through distinct deck-group characters are independent.
import sys, itertools, cypari2
pari = cypari2.Pari(); pari.allocatemem(800*10**6)
NAMES = ['0', '8', 'L', 'U', '4']
def forms(m, n):
    t = pari('t')
    return {'0': m*m + n*n*t*t, '8': n*n + m*m*t*t, 'L': (m+n)**2*(t-1)**2 + (m-n)**2*(t+1)**2,
            'U': (m-n)**2*(t-1)**2 + (m+n)**2*(t+1)**2, '4': 2*(m*m+n*n)*(t*t+1)}
SIG = {'0': '0', '8': '8', 'L': 'U', 'U': 'L', '4': '4'}; TAU = {'0': '8', '8': '0', 'L': 'L', 'U': 'U', '4': '4'}
def orbit(T):
    T = frozenset(T); o = {T}
    for g in (SIG, TAU):
        o |= {frozenset(g[x] for x in S) for S in list(o)}
    o |= {frozenset(SIG[TAU[x]] for x in S) for S in list(o)}
    return o
def good(F, p):
    prod = 1
    for f in F.values(): prod *= f
    P = prod * pari.Mod(1, p)
    if pari.poldegree(P) < 10: return False
    return pari.poldisc(P) != 0
def charpolys(F, p):
    out = {}
    for r in range(2, 6):
        for T in itertools.combinations(NAMES, r):
            f = 1
            for j in T: f *= F[j]
            out[frozenset(T)] = pari.hyperellcharpoly(f * pari.Mod(1, p))
    return out
def mult_of(P, Q):
    k = 0
    while True:
        q, rem = pari.divrem(P, Q)
        if rem != 0: return k
        P = q; k += 1
def analyse(m, n, nprimes=12):
    F = forms(m, n)
    res = {}
    ps = []; p = 3
    while len(ps) < nprimes:
        p = int(pari.nextprime(p + 1))
        if (m*n*(m*m-n*n)) % p == 0: continue
        if good(F, p): ps.append(p)
    for p in ps:
        cp = charpolys(F, p)
        total = 1
        for T, c in cp.items(): total *= c
        for T in [frozenset(x) for x in itertools.combinations(NAMES, 2)]:
            k = mult_of(total, cp[T])
            key = ''.join(sorted(T, key=NAMES.index))
            res.setdefault(key, []).append(k)
            # which pieces contain E's factor (for the record): T' with |T'| >= 3 whose charpoly is divisible
    out = {}
    for key, ks in res.items():
        T = frozenset(key)
        out[key] = (len([S for S in orbit(T) if len(S) == 2]), min(ks))
    return ps, out
if __name__ == "__main__":
    for arg in sys.argv[1:]:
        m, n = map(int, arg.split(','))
        ps, out = analyse(m, n)
        print("(%d,%d) primes %s..%s: (lower bound from orbit, upper bound min_p k_p):" % (m, n, ps[0], ps[-1]),
              {k: v for k, v in out.items()}, flush=True)
