# Written with Claude (an AI model). Tier D. push3_cong: n with w = +1 and ellrank upper bound > 0 that Tunnell
# (unconditional direction, via Coates-Wiles + Tunnell) proves NON-congruent: extra kills beyond 2-descent + Cassels-Tate.
import json, sys
sys.path.insert(0, '.')
from tunnell_check import tunnell_noncongruent, cache
LIM = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**8
cand = sorted(d['n'] for d in cache if 'hi' in d and d['hi'] > 0 and d['w'] == 1 and d['n'] <= LIM)
extra = [n for n in cand if tunnell_noncongruent(n)]
print('w=+1, hi>0, n <=', LIM, ':', len(cand), ' Tunnell-noncongruent:', extra)
json.dump(extra, open('tunnell_extra.json', 'w'))
S = json.load(open('surv_enum1000.json'))
ex = set(extra)
k = [x for x in S if x['n1'] in ex or x['n2'] in ex]
print('survivors at 1000 killed additionally by Tunnell:', len(k))
V = json.load(open('surv_viol156.json'))
print('violation survivors killed additionally by Tunnell:', sum(1 for x in V if x['n1'] in ex or x['n2'] in ex))
for n in extra:
    d = [c for c in cache if c['n'] == n][0]; print('  n', n, 'ellrank', d)
