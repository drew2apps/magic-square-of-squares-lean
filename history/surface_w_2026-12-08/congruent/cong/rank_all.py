# Written with Claude (an AI model). Tier D. push3_cong: PARI ellrank for every distinct n (resumable, jsonl cache).
import json, os, pickle, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
rows, key2n = pickle.load(open('rows_key2n.pkl', 'rb'))
ns = set(key2n.values())
# also the 156 violations
V = json.load(open('../../search/joint/viol_1500.json'))
def core(n): return int(pari.core(abs(n)))
def m_of(r, s): return abs((r*r - s*s)*2*r*s)
for v in V:
    (r, s), (p, q) = v['tau'], v['sigma']
    ns.add(core(v['g']*m_of(r, s))); ns.add(core(v['g2']*m_of(p, q)))
cache = {}
fn = 'rank_cache.jsonl'
if os.path.exists(fn):
    for line in open(fn):
        d = json.loads(line); cache[d['n']] = d
todo = sorted(n for n in ns if n not in cache)
# w=+1 first
todo.sort(key=lambda n: (n % 8 not in (1, 2, 3), n))
print('total', len(ns), 'todo', len(todo), flush=True)
t0 = time.time()
with open(fn, 'a') as f:
    for i, n in enumerate(todo):
        E = pari.ellinit([0, 0, 0, -n*n, 0])
        try:
            R = pari.ellrank(E)
            d = {'n': n, 'w': 1 if n % 8 in (1, 2, 3) else -1, 'lo': int(R[0]), 'hi': int(R[1]), 's': int(R[2])}
        except Exception as ex:
            d = {'n': n, 'w': 1 if n % 8 in (1, 2, 3) else -1, 'err': str(ex)[:80]}
        f.write(json.dumps(d) + '\n'); f.flush()
        if i % 200 == 0: print(i, round(time.time()-t0, 1), flush=True)
print('done', round(time.time()-t0, 1))
