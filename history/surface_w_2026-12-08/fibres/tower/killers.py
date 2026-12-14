# Written with Claude (an AI model). Which primes are needed to cut the candidates down to the degenerate classes?
import sys, itertools
from math import gcd
sys.path.insert(0, '.')
import fibre_selmer as F
def run(r, s):
    s1, s2, fs = F.forms(r, s)
    bad = [q for q in F.bad_primes(fs) if q <= F.PMAX]
    detp = set(F.primes_of(2*s1*s2*(s1*s1 - s2*s2)))
    lists = F.candidates(fs, s1, s2)
    imgs = {}
    def img(p):
        if p not in imgs: imgs[p] = F.local_image(fs, p)[0]
        return imgs[p]
    def sel(primes):
        c = [tuple(x) for x in itertools.product(*lists)]
        for p in primes: c = [t for t in c if tuple(F.cls_of(d, p) for d in t) in img(p)]
        return len(c)
    good = [q for q in range(5, 200, 4) if all(q % k for k in range(2, int(q**.5)+1)) and q not in bad]
    a = sel([2]); b = sel(sorted(detp)); c = sel(bad); d = sel(bad + good)
    # greedy: smallest prime set (from bad + good, in increasing order) that reaches 2
    return a, b, c, d, sorted(detp), sorted(set(bad) - detp)
for r in range(2, 14):
    for s in range(1, r):
        if gcd(r, s) == 1 and (r - s) % 2:
            a, b, c, d, dp, ob = run(r, s)
            print((r, s), '|Sel| with p=2 only:', a, '| 2+det primes', dp, ':', b, '| all bad<=5000 (+', ob, '):', c, '| +good p=1(4)<200:', d, flush=True)
