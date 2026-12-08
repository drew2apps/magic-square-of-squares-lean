# Written with Claude (an AI model). push4_allclass step 3(c): generator search through 2-coverings for rank-1
# classes without a known generator. ell2cover(E) (everywhere locally soluble 2-covers y^2 = q(x) with maps to E),
# hyperellratpoints(q, H) (ratpoints: exhaustive to naive height H on the given model), points mapped to E, a
# non-torsion one saturated (ellsaturation 200) and fed to the DM box (box_known.run_class). Tier D.
# Usage: python3 -I cover_hunt.py H ALARM viol|sample N
import json, sys, time, random
sys.path.insert(0, '.')
import box_known as bk
pari = bk.pari
H, T, mode = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
D = './'; ROOT = '../../'
if mode == 'viol':
    rows = json.load(open(D + 'viol30.json')); rows = rows['data'] if isinstance(rows, dict) else rows
    todo = set()
    for r in rows:
        if not r['gen1'] and r['rk1'].startswith('1,1'): todo.add((tuple(r['tau']), r['g'], r['n1']))
        if not r['gen2'] and r['rk2'].startswith('1,1'): todo.add((tuple(r['sigma']), r['g2'], r['n2']))
    todo = sorted(todo)
else:
    N = int(sys.argv[4]); dc = json.load(open(ROOT + 'search/census/dangerous_cong.json'))
    cl = [c for c in dc['classes'] if c['status'] == 'rank 1, generators missing' and c['w'] == -1]
    random.seed(1208); random.shuffle(cl)
    todo = [(tuple(c['fibre']), c['g'], c['n0']) for c in cl[:N]]
done = set()
for fn in ['gen_hunt_box.jsonl']:
    try:
        for l in open(D + fn):
            o = json.loads(l)
            if 'tau' in o: done.add((tuple(o['tau']), o['d']))
    except FileNotFoundError: pass
todo = [t for t in todo if (t[0], t[1]) not in done]
print('classes', len(todo), 'H', H, flush=True)
out = open(D + f'cover_hunt_{mode}.jsonl', 'a'); box = open(D + 'gen_hunt_box.jsonl', 'a')
nfound = 0
for (tau, g, n0) in todo:
    t0 = time.time(); rec = {'tau': list(tau), 'g': g, 'n0': n0, 'H': H}
    try:
        res = pari(f'my(E=ellinit([0,0,0,-({n0})^2,0]), C=ell2cover(E), best=0); '
                   f'alarm({T}, for(k=1,#C, my(m=C[k][2], pts=hyperellratpoints(C[k][1],{H})); '
                   f'foreach(pts, P, my(Q=[subst(subst(m[1],x,P[1]),y,P[2]), subst(subst(m[2],x,P[1]),y,P[2])]); '
                   f'if(ellorder(E,Q)==0, best=Q; break(2))))); best')
    except BaseException as ex:
        res = 'timeout'
    rec['time'] = time.time() - t0
    if str(res) == 'timeout': rec['status'] = 'timeout'
    elif res == 0: rec['status'] = f'no non-torsion point on any 2-cover up to height {H}'
    else:
        P = pari(f'my(E=ellinit([0,0,0,-({n0})^2,0])); ellsaturation(E,[{res}],200)[1]')
        P0 = str(P).replace(' ', ''); rec['gen'] = P0
        rec['hhat'] = float(pari(f'ellheight(ellinit([0,0,0,-({n0})^2,0]),{P0})'))
        hv = int(pari(f'my(E=ellinit([0,0,0,-({n0})^2,0],K), c=0); foreach([[0],[0,0],[{n0},0],[-{n0},0]], T, '
                      f'my(Q=elladd(E,{P0},T), Q1=elladd(E,Q,[-Q[1],-I_*Q[2]])); if(Q1!=[0] && ellisdivisible(E,Q1,2), c++)); c'))
        b = bk.run_class(tau[0], tau[1], g, n0, P0, 1 if hv else 0); b['source'] = f'cover_hunt H={H}'
        box.write(json.dumps(b) + '\n'); box.flush(); nfound += 1
        rec['box'] = {'n_candidates': b.get('n_candidates'), 'hits': b.get('circle_hits'), 'bounds': b.get('bounds')}
    out.write(json.dumps(rec) + '\n'); out.flush()
    print(json.dumps(rec)[:300], flush=True)
print('done; generators found', nfound, 'of', len(todo))
