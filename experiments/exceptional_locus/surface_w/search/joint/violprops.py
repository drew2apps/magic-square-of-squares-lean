# Written with Claude (an AI model). Tier D. Properties of the J-violating pairs (case (c)) for r, p <= 1000, and a
# side check (NOT used in any statement): would Theorem C's "law at 5" (B-side condition (x/5) = 1 when 5 || s1 s2)
# remove them?
import sys, json
sys.path.insert(0, '.')
from fibdata import compute, fac
from jtest import prod
E = json.load(open('enum_1000.json'))
V = [o for o in E if o['g'] != 1 and o['g2'] != 1]
seen = set(); law5_alive = 0
def leg(x, p): return 1 if pow(x % p, (p - 1) // 2, p) == 1 else -1
for o in V:
    (r, s), (p, q) = o['tau'], o['sigma']
    T = compute(r, s); S = compute(p, q)
    l5 = True
    if T.s12 % 5 == 0 and T.s12 % 25: l5 &= leg(o['g2'], 5) == 1
    if S.s12 % 5 == 0 and S.s12 % 25: l5 &= leg(o['g'], 5) == 1
    law5_alive += l5
    key = tuple(sorted([(r, s), (p, q)]))
    if key in seen: continue
    seen.add(key)
    def d(F):
        return 'N=%s%s, 5|%s, |K_A|=%d |K_B|=%d, T\'=%s' % (fac(F.N), ' (all 1 mod 8)' if all(x % 8 == 1 for x in fac(F.N)) else '',
               's1s2' if F.s12 % 5 == 0 else 'N', len(F.KA), len(F.KB), F.Tp)
    print((r, s), (p, q), 'g=%d (%s mod 16) g\'=%d (%s mod 16) h=%d h\'=%d' % (o['g'], [x % 16 for x in o['g_pr']], o['g2'], [x % 16 for x in o['g2_pr']], o['h'], o['h2']))
    print('     tau:', d(T)); print('     sigma:', d(S))
print('unordered violating pairs', len(seen), '; ordered', len(V), '; ordered pairs surviving the law at 5 as well:', law5_alive)
fibs = set(x for k in seen for x in k)
print('distinct fibres involved', len(fibs), sorted(fibs))
