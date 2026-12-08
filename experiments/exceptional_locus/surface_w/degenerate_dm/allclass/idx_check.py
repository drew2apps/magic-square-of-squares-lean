# Written with Claude (an AI model). push4_allclass: on the classes with E(Q(i))/tors of index 2 over Z[i]P0, check
# that the (1+i)-half B is not (1+i)-divisible again (so the index is exactly 2, not 4). Tier D.
import json, sys
sys.path.insert(0, '.')
import box_known as bk
pari = bk.pari
mw = {}
for line in open('../../search/census/mw_results.jsonl'):
    j = json.loads(line)
    if j.get('rank') == [1, 1] and j.get('ngens', 0) >= 1 and j.get('gens'): mw.setdefault((tuple(j['tau']), j['g']), j)
rows = [json.loads(l) for l in open('box_known.jsonl')][1:]
bad = 0; n = 0
for r in rows:
    if r.get('index_QI') != 2: continue
    n += 1; j = mw[(tuple(r['tau']), r['d'])]; n0 = r['n0']
    g0 = str(pari(j['gens'])[0]).replace(' ', '')
    pari(f'E=ellinit([0,0,0,-({n0})^2,0],K); P0={g0}')
    v = int(pari(f'my(c=0, HH, H2); foreach([[0],[0,0],[{n0},0],[-{n0},0]], T, my(Q=elladd(E,P0,T), Q1=elladd(E,Q,[-Q[1],-I_*Q[2]])); '
                 f'if(Q1!=[0] && ellisdivisible(E,Q1,2,&HH), foreach([[0],[0,0],[{n0},0],[-{n0},0]], T2, '
                 f'my(B=elladd(E,HH,T2), B1=elladd(E,B,[-B[1],-I_*B[2]])); if(B1!=[0] && ellisdivisible(E,B1,2), c++)))); c'))
    if v: bad += 1; print('index > 2?', r['tau'], r['d'], v)
print('index-2 classes checked:', n, ' with a further (1+i)-division:', bad)
