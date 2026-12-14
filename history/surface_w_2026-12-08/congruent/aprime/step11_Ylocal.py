# Written with Claude (an AI model). Tier D. Local solubility of Y_tau = {Z1 Z2 in Q(i)^2, Wt square} (genus 5) at the
# good primes p = 1 mod 4 (by Weil only p < 100 can fail), for tau in T' (r <= 300); combined with Theorem 1
# (rank E_m = 0) this says on which fibres Y_tau(Q) = empty is proved.
import sys, json, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
from step5_certs import has_pts, sqtab, pari
from step7_local34 import span
C = json.load(open('step5_certs_300.json'))
nloc = nthm = nboth = 0; neither = []
for k, v in C.items():
    r, s = map(int, k.split(','))
    s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
    bad = 2*s1*s2*a*b*N*(s1**8 + 14*s1**4*s2**4 + s2**8)
    loc = None
    for p in range(5, 200, 4):
        if not pari.isprime(p) or bad % p == 0: continue
        io = int(pari.sqrt(pari.Mod(-1, p)).lift())
        L = {'Z1p': (a, b*io), 'Z1m': (a, -b*io), 'Z2p': (b, a*io), 'Z2m': (b, -a*io), 'wp': (1, io), 'wm': (1, -io)}
        if has_pts(p, L, span([('Z1p', 'Z2p'), ('Z1m', 'Z2m'), ('wp', 'wm')]), sqtab(p)) is False: loc = p; break
    thm = v['certs']['Cm'] is True
    nloc += loc is not None; nthm += thm; nboth += (loc is not None) or thm
    if loc is None and not thm: neither.append(k)
print(f"T' r <= 300: Y_tau locally obstructed at a good prime on {nloc}; Theorem 1 on {nthm}; Y_tau(Q) empty proved on {nboth} of {len(C)}")
print('Y_tau neither (locally soluble at all good p, rank E_m > 0):', len(neither), neither[:20])
