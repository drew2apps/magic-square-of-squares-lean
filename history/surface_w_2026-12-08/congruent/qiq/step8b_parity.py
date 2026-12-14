# Written with Claude (an AI model). Tier D. Parity validation of sel2.py: (dim Sel^2 - 2) must be = (1 - w)/2 mod 2
# (Cassels-Tate alternating + 2-parity for curves with a 2-isogeny, Cesnavicius). Run on w = -1 curves.
import sys, json, time
sys.path.insert(0, '.')
from qiq_lib import *
import sel2
def isog_ainvs(base, j, k, c):
    (al, be, ga), _ = curve_jk(base, j, k, c)
    A = be; B = al*ga
    d = int(pari.lcm(pari.denominator(pari.content(pari.lift(A))), pari.denominator(pari.content(pari.lift(B)))))
    return [0, A*d*d, 0, B*d**4, 0]
table = json.load(open('rootno_remaining.json'))
seen = set(); jobs = []
for d in table:
    key = (tuple(d['base']), d['kind'], tuple(d['S']), d['c'])
    if d['w'] == -1 and key not in seen: seen.add(key); jobs.append((key, d['w']))
from collections import Counter
cnt = Counter(); res = []
for (base, kind, S, c), w in jobs[:60]:
    ai = isog_ainvs(base, S[0], S[1], c) if kind == 'E' else curve_S(base, S, c, kind == "E''")
    dim, bd = sel2.selmer2(sel2.roots_G(ai))
    cnt[(w, bd % 2)] += 1; res.append(dict(base=base, kind=kind, S=S, c=c, w=w, bound=bd))
json.dump(res, open('sel2_wminus.json', 'w'))
print('w=-1 curves:', len(res), 'bound parity counts (w, bound mod 2):', dict(cnt), 'bounds:', sorted(Counter(r['bound'] for r in res).items()))
