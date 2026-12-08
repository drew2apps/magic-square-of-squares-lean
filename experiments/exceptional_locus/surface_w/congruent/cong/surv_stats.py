# Written with Claude (an AI model). Tier D. push3_cong: composition of the Theorem-1(d) survivors at r, p <= 1000.
import json, collections
S = json.load(open('surv_enum1000.json'))
c = collections.Counter(); fib = collections.Counter(); pat1 = collections.Counter()
for x in S:
    c[(x['g'] == 1, x['g2'] == 1)] += 1
    fib[tuple(x['tau'])] += 1
    if x['g'] == 1 and x['g2'] == 1:
        pat1[tuple(sorted([x['w1'] + str(x['rk1'][1] if x['rk1'] else '?'), x['w2'] + str(x['rk2'][1] if x['rk2'] else '?')]))] += 1
print('survivors', len(S), 'by (g==1, g2==1):', dict(c))
print('distinct tau among survivors', len(fib))
print('class-1 survivors by (w, ellrank upper bound) per side:', sorted(pat1.items(), key=lambda kv: -kv[1])[:15])
# all pairs (before the filter): fibre counts
import pickle
rows, key2n = pickle.load(open('rows_key2n.pkl', 'rb'))
allfib = set((r, s) for (r, s, p, q, g, g2) in rows)
print('distinct tau among all joint pairs', len(allfib))
cnt1 = collections.Counter((g == 1, g2 == 1) for (r, s, p, q, g, g2) in rows)
print('all joint pairs by (g==1, g2==1):', dict(cnt1))
