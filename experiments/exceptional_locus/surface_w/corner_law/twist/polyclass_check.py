# Written with Claude (an AI model). push4_twist "what next" 1, first test: are the e-classes and f-classes that survive
# the bad-prime-only descent (badprime_k*_r8.jsonl) "polynomial" classes, i.e. in the group generated mod squares by
# 2, the primes of k and the values a = s1 + s2, b = s1 - s2 (for e) or s1, s2 (for f)? (On W, law A says e = core|ab|.)
import json, glob, itertools
from sympy import factorint
def core(n):
    n = abs(n); r = 1
    for p, e in factorint(n).items():
        if e % 2: r *= p
    return r
tot_e = pol_e = tot_f = pol_f = 0
for f in sorted(glob.glob('badprime_k*_r8.jsonl')):
    for x in open(f):
        d = json.loads(x); k = d['k']; s1, s2 = d['s']; a, b = s1 + s2, s1 - s2
        gens_e = [2, a, b] + list(factorint(k)); gens_f = [2, s1, s2] + list(factorint(k))
        def group(gens):
            out = set()
            for m in range(1 << len(gens)):
                v = 1
                for i, g in enumerate(gens):
                    if m >> i & 1: v *= g
                out.add(core(v))
            return out
        Ge, Gf = group(gens_e), group(gens_f)
        for e in d['e']: tot_e += 1; pol_e += (int(e) in Ge)
        for fc in d['f']: tot_f += 1; pol_f += (int(fc) in Gf)
print('surviving e-classes in the polynomial group <2, a, b, primes of k>:', pol_e, 'of', tot_e)
print('surviving f-classes in the polynomial group <2, s1, s2, primes of k>:', pol_f, 'of', tot_f)
