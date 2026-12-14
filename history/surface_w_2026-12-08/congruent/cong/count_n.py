# Written with Claude (an AI model). Tier D. push3_cong: count distinct congruent-number candidates n in the joint data.
import json, time, cypari2, collections, pickle
pari = cypari2.Pari(); pari.allocatemem(10**9)
def core(n): return int(pari.core(abs(n)))
def m_of(r, s): return abs((r*r - s*s)*2*r*s)
t0 = time.time()
V = json.load(open('../../search/joint/enum_1000.json'))
print('loaded', len(V), round(time.time()-t0,1), flush=True)
keyset = set()
rows = []
for v in V:
    (r, s), (p, q) = v['tau'], v['sigma']
    rows.append((r, s, p, q, v['g'], v['g2']))
    keyset.add((r, s, v['g'])); keyset.add((p, q, v['g2']))
print('distinct (fibre, class) keys', len(keyset), flush=True)
key2n = {}
for (r, s, g) in keyset:
    key2n[(r, s, g)] = core(g * m_of(r, s))
ns = set(key2n.values())
print('distinct n', len(ns), 'w=+1:', sum(1 for n in ns if n % 8 in (1, 2, 3)), round(time.time()-t0,1))
# degenerate-class count: g == core|ab| on a side
def ab_core(r, s):
    s1, s2 = r*r - s*s, 2*r*s; return core((s1+s2)*(s1-s2))
deg_tau = sum(1 for (r,s,p,q,g,g2) in rows if g == ab_core(r,s))
deg_sig = sum(1 for (r,s,p,q,g,g2) in rows if g2 == ab_core(p,q))
print('degenerate class tau side', deg_tau, 'sigma side', deg_sig)
pickle.dump((rows, key2n), open('rows_key2n.pkl', 'wb'))
print('time', round(time.time()-t0,1))
