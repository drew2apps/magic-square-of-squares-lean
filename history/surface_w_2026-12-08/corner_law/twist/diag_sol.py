# Written with Claude (an AI model). push4_twist: on fibres that are locally soluble at every prime used, which
# step empties the fake Selmer set? Candidates after the primes < 200, then after each bad / resultant prime.
import sys, json, glob
sys.path.insert(0, '.')
from twist_sel import pi_of_k, fibre_T, forms_twist, build_cands
from sel_review import local_image, sqfree, resultant_primes
from sympy import factorint, primerange, legendre_symbol
k = int(sys.argv[1]); nmax = int(sys.argv[2])
R = [json.loads(x) for x in open(f'census_k{k}_r40.jsonl')]
sol = [d for d in R if not d['insol']][:nmax]
pi = pi_of_k(k)
for d in sol:
    r, s = d['tau']; s1, s2 = fibre_T(pi, r, s); fl = forms_twist(s1, s2, pi)
    imgs = [(p, local_image(fl, p)[0]) for p in primerange(2, 200)]
    c, n0 = build_cands(fl, imgs)
    bad = {2}
    for n in (s1, s2, s1+s2, s1-s2, k): bad |= set(factorint(abs(n)).keys())
    trail = [('<200', len(c), sorted({(sqfree(t[0]*t[1]), sqfree(t[2]*t[3]), t[4]) for t in c})[:6])]
    for p in sorted(bad - set(primerange(2, 200))):
        imgs.append((p, local_image(fl, p)[0])); c, _ = build_cands(fl, imgs)
        which = [n for n in ('s1', 's2', 'a', 'b', 'k') if {'s1': s1, 's2': s2, 'a': s1+s2, 'b': s1-s2, 'k': k}[n] % p == 0]
        trail.append((p, which, p % 8, legendre_symbol(k % p, p) if p > 2 else None, len(c)))
        if not c: break
    if c:
        for p in sorted(resultant_primes(fl, 5000) - bad - set(primerange(2, 200))):
            imgs.append((p, local_image(fl, p)[0])); c, _ = build_cands(fl, imgs)
            trail.append((p, 'res', p % 8, legendre_symbol(k % p, p), len(c)))
            if not c: break
    print(d['tau'], (s1, s2), 'ab', factorint(abs((s1+s2)*(s1-s2))), 'm', factorint(abs(s1*s2)), trail, flush=True)
