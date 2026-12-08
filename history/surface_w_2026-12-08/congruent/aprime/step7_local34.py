# Written with Claude (an AI model). Tier D. push2_aprime: local solubility at good primes p = 1 mod 4 (p < PMAX) of
#   S2 = {C1, C2, Wt squares, Z1 Z2 in Q(i)^2}, S3 = S2 + C3, S4 = S2 + C4, S34 = S2 + C3 + C4 (= F_tau with e = 1)
# for the fibres of T' without an explicit certificate. Smooth model; at a zero of one linear factor only the
# characters not containing it are tested (see step5_certs.has_pts). Prints the first good prime with no F_p-point.
import sys, json, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step5_certs import has_pts, sqtab, pari
def prod(cs):
    cnt = {}
    for c in cs:
        for k in c: cnt[k] = cnt.get(k, 0) ^ 1
    return tuple(sorted(k for k, v in cnt.items() if v))
def span(gens):
    return [c for c in {prod(c) for n in range(1, len(gens) + 1) for c in itertools.combinations(gens, n)} if c]
def run(r, s, PMAX):
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    bad = 2*s1*s2*a*b*N*(s1**8 + 14*s1**4*s2**4 + s2**8)
    res = {'S2': None, 'S3': None, 'S4': None, 'S34': None}
    for p in range(5, PMAX, 4):
        if not pari.isprime(p) or bad % p == 0: continue
        io = int(pari.sqrt(pari.Mod(-1, p)).lift())
        tp, tm = (r + io*s) % p, (r - io*s) % p
        tp2, tm2 = tp*tp % p, tm*tm % p
        L = {'Z1p': (a, b*io), 'Z1m': (a, -b*io), 'Z2p': (b, a*io), 'Z2m': (b, -a*io), 'wp': (1, io), 'wm': (1, -io),
             'Z3p': (tp2, tm2), 'Z3m': (tm2, tp2), 'Z4p': (tp2, -tm2), 'Z4m': (tm2, -tp2)}
        tab = sqtab(p)
        g2 = [('Z1p', 'Z1m'), ('Z2p', 'Z2m'), ('Z1p', 'Z2p'), ('wp', 'wm')]
        sets = {'S2': g2, 'S3': g2 + [('Z3p', 'Z3m')], 'S4': g2 + [('Z4p', 'Z4m')], 'S34': g2 + [('Z3p', 'Z3m'), ('Z4p', 'Z4m')]}
        for k, g in sets.items():
            if res[k] is not None: continue
            h = has_pts(p, L, span(g), tab)
            if h is None: raise RuntimeError(('bad', r, s, p))
            if h is False: res[k] = p
        if all(v is not None for v in res.values()): break
    return res
if __name__ == '__main__':
    PMAX = int(sys.argv[1]); taus = sys.argv[2:]
    for t in taus:
        r, s = map(int, t.split(','))
        print((r, s), run(r, s, PMAX), flush=True)
