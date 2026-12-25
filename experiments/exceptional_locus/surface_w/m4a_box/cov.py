# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# cov: coverage of the 64 fibres (r <= 40) where both CM curves have w = +1 (rankstones S5): which close via M4a
# (a twist of proved rank mu - 1 = 1, generator index 1 from job1, and the per-fibre box), via M6 (M6+ rank 3 or
# M6- rank 1), and which remain. Data: BACKWARDS roots_r60.jsonl (w of E_n, E_e0), wildA sel_r40.jsonl (ellrank bounds),
# this agent's box_r40.jsonl (index of G+-, box). Written with Claude (an AI model), agent B3BOX. Tier D.
import json, collections
roots = {}
for l in open('../parity/inputs/roots_r60.jsonl'):
    d = json.loads(l)
    if d['status'] == 'ok': roots[(d['r'], d['s'])] = d['res']
sel = {(d['r'], d['s']): d['o'] for d in map(json.loads, open('../parity/inputs/sel_r40.jsonl')) if d['st'] == 'ok'}
box = {(d['r'], d['s']): d for d in map(json.loads, open('box_r40.jsonl')) if 'err' not in d}
rk1 = lambda v: v['lo'] == v['hi'] == v['mu'] - 1
cnt = collections.Counter(); rest = []; rows = []
for k, o in sorted(sel.items()):
    if k not in roots: continue
    wn = list(roots[k]['En'].values())[0][0]; wf = list(roots[k]['Ef'].values())[0][0]
    if not (wn == 1 and wf == 1): continue
    b = box.get(k, {})
    p, m = rk1(o['M4a+']), rk1(o['M4a-'])
    idx_ok_p = b.get('idx+') == 1.0; idx_ok_m = b.get('idx-') == 1.0
    m4a_both = p and m and idx_ok_p and idx_ok_m and not b.get('nondeg')
    m4a_one = (p and idx_ok_p) or (m and idx_ok_m)
    m6 = rk1(o['M6+']) or rk1(o['M6-'])
    cls = 'M4a both twists rank 1 (2-dim box, exact box clean)' if m4a_both else (
          'M4a one twist rank 1 (needs the Lambda- ellipsoid)' if m4a_one else ('M6 only' if m6 else 'neither'))
    cnt[cls] += 1
    cnt['any M4a twist rank 1'] += m4a_one
    cnt['M6 rank mu-1'] += m6
    cnt['M4a or M6'] += (m4a_one or m6)
    if not (m4a_one or m6): rest.append(k)
    rows.append((k, p, m, rk1(o['M6+']), rk1(o['M6-']), [o[t]['w'] for t in ('M4a+', 'M4a-', 'M6+', 'M6-')]))
print('fibres with w(E_n) = w(E_e0) = +1, r <= 40:', len(rows))
for c, v in cnt.items(): print(' ', c, v)
print('remaining (no M4a/M6 twist of proved rank mu - 1):', rest)
for k, *x in rows:
    if k in rest: print(k, x, {t: (sel[k][t]['lo'], sel[k][t]['hi']) for t in ('M4a+', 'M4a-', 'M6+', 'M6-')})
# split M6 by twist; M4a-or-M6- (the twists the quadruple method reaches; M6+ needs all 4 maps, rank 3)
c2 = collections.Counter()
for k, p, m, m6p, m6m, w in rows:
    b = box.get(k, {})
    m4 = (p and b.get('idx+') == 1.0) or (m and b.get('idx-') == 1.0)
    c2['M6- rank 1'] += m6m; c2['M6+ rank 3'] += m6p; c2['M4a(one twist, idx 1) or M6- rank 1'] += (m4 or m6m)
    c2['M4a both or M6- rank 1'] += ((p and m) or m6m)
print(dict(c2))
