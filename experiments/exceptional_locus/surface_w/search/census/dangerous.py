# Written with Claude (an AI model). Tier D. push3_search: the most "dangerous" configurations for later rounds.
# A passing pair (tau, sigma) (r, p <= 1500, joint test) is listed when BOTH of its fibre-classes (tau, e_tau = g) and
# (sigma, e_sigma = g') have ellrank bounds inside [1, 2] (Theorem 1(d) filter does not kill it: positive rank expected).
# Ranks come from mw_results.jsonl (ellrank effort 1 on E_{core(g s1 s2)}); classes without a computed rank are 'unknown'.
# Output: dangerous.json = {classes: [...], pairs: [...], counts: {...}}.
import json, collections
import numpy as np
D = './'
rows = [json.loads(l) for l in open(D + 'mw_results.jsonl')]
info = {}
for o in rows:
    k = (o['tau'][0], o['tau'][1], o['g'])
    if 'rank' not in o: continue
    prev = info.get(k)
    rec = dict(tau=o['tau'], g=o['g'], n0=o['n0'], rank=o['rank'], ngens=o.get('ngens'), searched='hits' in o,
               K=o.get('K') if 'hits' in o else None, points=o.get('points'), halves=o.get('halves'),
               max_height_box=o.get('max_height_box'), heights=o.get('heights'),
               circle_points=[(h.get('sigma'), h.get('degenerate'), h.get('W')) for h in o.get('hits', []) if h.get('on_circle')])
    if prev is None or (rec['searched'] and (prev['K'] or 0) < (rec['K'] or 0)): info[k] = rec
def rk(tau, g):
    x = info.get((tau[0], tau[1], g)); return None if x is None else tuple(x['rank'])
def inside(b): return b is not None and b[0] >= 1 and b[1] <= 2
C = json.load(open(D + 'surv_1500_classes.json'))
pairs = []; cnt = collections.Counter()
for c in C:
    a, b = rk(c['tau'], c['g']), rk(c['sigma'], c['g2'])
    typ = 'c' if (c['g'] != 1 and c['g2'] != 1) else 'b'
    if a is None or b is None: cnt[(typ, 'rank unknown on a side')] += 1; continue
    if a[1] == 0 or b[1] == 0: cnt[(typ, 'killed by a rank-0 side (filter)')] += 1; continue
    if inside(a) and inside(b):
        cnt[(typ, 'both sides rank in [1,2]')] += 1
        pairs.append(dict(type=typ, tau=c['tau'], sigma=c['sigma'], g=c['g'], g2=c['g2'], rank_tau=a, rank_sigma=b,
                          searched_tau=info[(c['tau'][0], c['tau'][1], c['g'])]['searched'],
                          searched_sigma=info[(c['sigma'][0], c['sigma'][1], c['g2'])]['searched']))
    else: cnt[(typ, 'other rank bounds (>2 or open)')] += 1
# type (a) pairs (g = g' = 1): both classes are (fibre, 1) with fibre in T'
S = np.load(D + 'surv_1500.npy')
A = S[(S[:, 4] == 0) & (S[:, 5] == 0)]
okT = {(k[0], k[1]) for k, v in info.items() if k[2] == 1 and inside(tuple(v['rank']))}
knownT = {(k[0], k[1]) for k, v in info.items() if k[2] == 1}
na = 0; nk = 0; apairs = []
for r, s, p, q, _, _ in A:
    t1, t2 = (int(r), int(s)), (int(p), int(q))
    if t1 in knownT and t2 in knownT:
        nk += 1
        if t1 in okT and t2 in okT:
            na += 1
            if len(apairs) < 20000: apairs.append(dict(type='a', tau=t1, sigma=t2, g=1, g2=1))
cnt[('a', 'both ranks known')] = nk; cnt[('a', 'both sides rank in [1,2]')] = na
out = dict(note='Written with Claude (an AI model). Tier D. See push3_search.md, step 3/5.',
           counts={'%s: %s' % k: v for k, v in cnt.items()},
           classes=sorted(info.values(), key=lambda x: x['n0']), pairs_bc=pairs, pairs_a_first20000=apairs)
json.dump(out, open(D + 'dangerous.json', 'w'), default=str)
for k, v in sorted(cnt.items()): print(k, v)
print('classes with rank info', len(info), 'searched', sum(1 for v in info.values() if v['searched']))
