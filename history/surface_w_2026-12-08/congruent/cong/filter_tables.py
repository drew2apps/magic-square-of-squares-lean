# Written with Claude (an AI model). Tier D. push3_cong step 2: Theorem 1(d) filter on the 156 violations and the
# 1,105,475 joint survivors (r, p <= 1000). A pair is KILLED if a side has ellrank upper bound 0 for E_n,
# n1 = core(g m(tau)), n2 = core(g' m(sigma)) (Theorem 1(d) on F_tau with class e = g, on F_sigma with class g').
import json, pickle, collections, cypari2
pari = cypari2.Pari(); pari.allocatemem(10**9)
def core(n): return int(pari.core(abs(n)))
def m_of(r, s): return abs((r*r - s*s)*2*r*s)
def abc(r, s): s1, s2 = r*r - s*s, 2*r*s; return core((s1 + s2)*(s1 - s2))
cache = {}
for line in open('rank_cache.jsonl'):
    d = json.loads(line); cache[d['n']] = d
def status(n):
    d = cache.get(n)
    w = '+' if n % 8 in (1, 2, 3) else '-'
    if d is None:
        return w, ('R' if w == '-' else '?'), None
    if 'err' in d: return w, '?', None
    return w, ('0' if d['hi'] == 0 else 'R'), (d['lo'], d['hi'], d['s'])
def analyse(pairs, label, dump=None):
    pat = collections.Counter(); kill = 0; surv = []; degen = collections.Counter(); g1 = collections.Counter()
    unknown = 0
    for (r, s, p, q, g, g2) in pairs:
        n1 = core(g*m_of(r, s)); n2 = core(g2*m_of(p, q))
        w1, st1, rk1 = status(n1); w2, st2, rk2 = status(n2)
        if st1 == '?' or st2 == '?': unknown += 1
        k = sorted([w1 + st1, w2 + st2]); pat[tuple(k)] += 1
        dg1 = g == abc(r, s); dg2 = g2 == abc(p, q)
        degen[(dg1, dg2)] += 1
        g1[(g == 1, g2 == 1)] += 1
        if dg1 and st1 == '0' or dg2 and st2 == '0': print('INCONSISTENT: degenerate class with rank 0', (r, s, p, q))
        if st1 == '0' or st2 == '0': kill += 1
        else:
            surv.append(dict(tau=[r, s], sigma=[p, q], g=g, g2=g2, n1=n1, n2=n2, w1=w1, w2=w2, rk1=rk1, rk2=rk2,
                             deg1=dg1, deg2=dg2))
    print('==', label, ': pairs', len(pairs), 'killed', kill, 'survivors', len(surv), 'unknown-status pairs', unknown)
    print('   pattern counts (sorted sides; 0 = proved rank 0, R = upper bound > 0):')
    for k, v in sorted(pat.items(), key=lambda kv: -kv[1]): print('     ', k, v)
    print('   degenerate class (tau side, sigma side):', dict(degen))
    print('   class 1 (g == 1, g2 == 1):', dict(g1))
    if dump: json.dump(surv, open(dump, 'w'))
    return surv
V = json.load(open('../../search/joint/viol_1500.json'))
pv = [(v['tau'][0], v['tau'][1], v['sigma'][0], v['sigma'][1], v['g'], v['g2']) for v in V]
sv = analyse(pv, 'violations r,p <= 1500', 'surv_viol156.json')
pv1000 = [x for x in pv if max(x[0], x[2]) <= 1000]
analyse(pv1000, 'violations r,p <= 1000')
rows, key2n = pickle.load(open('rows_key2n.pkl', 'rb'))
s2 = analyse(rows, 'joint survivors r,p <= 1000', 'surv_enum1000.json')
pat = collections.Counter((x['w1'] + ('1' if x['rk1'] and x['rk1'][1] == 1 else 'x'), x['w2'] + ('1' if x['rk2'] and x['rk2'][1] == 1 else 'x')) for x in s2)
print('   survivors at 1000 by (w, rank-upper-bound==1?) per side:', dict(pat))
