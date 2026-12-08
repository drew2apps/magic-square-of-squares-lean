# Written with Claude (an AI model). Tier D. The "dangerous" configurations for later rounds, built on push3_cong's
# survivors (next/push3/shared/survivors_after_cong.txt: joint test + Theorem 1(d) + Tunnell + Theorem T survivors,
# r, p <= 1000 plus the surviving viol_1500 pairs), annotated with this folder's Mordell-Weil lattice status of BOTH
# fibre-classes (tau, g) and (sigma, g'): searched (box K, points, circle points found) / generator missing / other.
# Output dangerous_cong.json: per-class table + the both_odd pairs (sorted: both sides unsearched first) + counts.
import json, collections
D = './'
L = [l.split() for l in open('../../degenerate_dm/heights/survivors_after_cong.txt') if not l.startswith('#') and l.strip()]
st = {}
for l in open(D + 'mw_results.jsonl'):
    o = json.loads(l)
    if 'rank' not in o: continue
    k = (o['tau'][0], o['tau'][1], o['g'])
    cur = st.get(k)
    s = dict(rank=o['rank'], ngens=o.get('ngens'), searched='hits' in o, K=o.get('K') if 'hits' in o else None,
             points=o.get('points'), max_height_box=o.get('max_height_box'),
             circle=[[h.get('sigma'), h.get('degenerate'), h.get('W')] for h in o.get('hits', []) if h.get('on_circle')],
             tags=[o['tag']])
    if cur is None: st[k] = s
    else:
        cur['tags'].append(o['tag'])
        if s['searched'] and (not cur['searched'] or (cur['K'] or 0) < (s['K'] or 0)):
            s['tags'] = cur['tags']; st[k] = s
def status(k):
    s = st.get(k)
    if s is None: return 'not run'
    if s['searched']: return 'searched'
    rk = s['rank']
    if rk[0] == rk[1] and rk[0] in (1, 2): return 'rank %d, generators missing' % rk[0]
    return 'rank bounds %s' % (rk,)
cnt = collections.Counter(); pairs = []; classes = {}
for x in L:
    sset, tr, ts, sp, sq, g, g2, n1, w1, rk1, n2, w2, rk2, bo, d1 = x
    a, b = (int(tr), int(ts), int(g)), (int(sp), int(sq), int(g2))
    sa, sb = status(a), status(b)
    for k, n, w, rk in ((a, n1, w1, rk1), (b, n2, w2, rk2)):
        classes[k] = dict(fibre=[k[0], k[1]], g=k[2], n0=int(n), w=int(w), rank_cong=rk, status=status(k), lattice=st.get(k))
    key = ('both_odd' if bo == '1' else 'not both_odd', 'searched sides: %d' % ((sa == 'searched') + (sb == 'searched')))
    cnt[key] += 1
    if bo == '1':
        pairs.append(dict(set=sset, tau=[a[0], a[1]], sigma=[b[0], b[1]], g=a[2], g2=b[2], n1=int(n1), n2=int(n2),
                          status_tau=sa, status_sigma=sb, D1=int(d1)))
pairs.sort(key=lambda p: ((p['status_tau'] == 'searched') + (p['status_sigma'] == 'searched'), max(p['n1'], p['n2'])))
ccnt = collections.Counter((('both_odd-class' if any(True for _ in [0]) else ''), v['status']) for v in classes.values())
out = dict(note='Written with Claude (an AI model). Tier D. See reports/push3_search.md.',
           pair_counts={'%s | %s' % k: v for k, v in sorted(cnt.items())},
           class_status=dict(collections.Counter(v['status'] for v in classes.values())),
           classes=sorted(classes.values(), key=lambda v: v['n0']), both_odd_pairs=pairs)
json.dump(out, open(D + 'dangerous_cong.json', 'w'), default=str)
for k, v in sorted(cnt.items()): print(k, v)
print(out['class_status'])
