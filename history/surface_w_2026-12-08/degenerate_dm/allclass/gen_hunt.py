# Written with Claude (an AI model). push4_allclass step 3(c): generator hunt for rank-1 classes WITHOUT a known
# generator (ellrank at higher effort, time-limited by alarm), then the DM box (box_known.run_class) for every class
# where a point is found. Tier D. Usage: python3 -I gen_hunt.py EFFORT SECONDS [viol|sample N]
import json, sys, time, random
sys.path.insert(0, '.')
import box_known as bk
pari = bk.pari
eff, T = int(sys.argv[1]), int(sys.argv[2]); mode = sys.argv[3] if len(sys.argv) > 3 else 'viol'
ROOT = '../../'
if mode == 'viol':
    rows = json.load(open('viol30.json')); rows = rows['data'] if isinstance(rows, dict) else rows
    todo = []
    for r in rows:
        if not r['gen1'] and r['rk1'].startswith('1,1'): todo.append((tuple(r['tau']), r['g'], r['n1']))
        if not r['gen2'] and r['rk2'].startswith('1,1'): todo.append((tuple(r['sigma']), r['g2'], r['n2']))
    todo = sorted(set(todo))
else:
    N = int(sys.argv[4]); dc = json.load(open(ROOT + 'search/census/dangerous_cong.json'))
    cl = [c for c in dc['classes'] if c['status'] == 'rank 1, generators missing' and c['w'] == -1]
    random.seed(20261208); random.shuffle(cl)
    todo = [(tuple(c['fibre']), c['g'], c['n0']) for c in cl[:N]]
done_ = set()
try:
    for l in open(f'gen_hunt_{mode}.jsonl'):
        o = json.loads(l)
        if 'tau' in o: done_.add((tuple(o['tau']), o['g']))
except FileNotFoundError: pass
todo = [t for t in todo if (t[0], t[1]) not in done_]
print('classes to hunt:', len(todo), 'effort', eff, 'alarm', T, 's', flush=True)
out = open(f'gen_hunt_{mode}.jsonl', 'a')
box = open('gen_hunt_box.jsonl', 'a')
for (tau, g, n0) in todo:
    t0 = time.time()
    try:
        res = pari(f'my(E=ellinit([0,0,0,-({n0})^2,0])); iferr(alarm({T}, my(v=ellrank(E,{eff})); '
                   f'if(#v[4]>=1, [v[1],v[2],ellsaturation(E,v[4],200)], [v[1],v[2],[]])), ER, 0)')
    except BaseException as ex:          # cysignals AlarmInterrupt
        res = 0
    dt = time.time() - t0
    rec = {'tau': list(tau), 'g': g, 'n0': n0, 'effort': eff, 'alarm': T, 'time': dt}
    if res == 0:
        rec['status'] = 'timeout'
    else:
        rec['rank'] = [int(res[0]), int(res[1])]; pts = res[2]
        rec['npoints'] = len(pts)
        if len(pts) >= 1:
            P0 = str(pts[0]).replace(' ', '')
            rec['gen'] = P0
            rec['hhat'] = float(pari(f'ellheight(ellinit([0,0,0,-({n0})^2,0]),{P0})'))
            # (1+i)-halves over Q(i): test all T in E[2]
            hv = int(pari(f'my(E=ellinit([0,0,0,-({n0})^2,0],K), c=0); foreach([[0],[0,0],[{n0},0],[-{n0},0]], T, '
                          f'my(Q=elladd(E,{P0},T), Q1=elladd(E,Q,[-Q[1],-I_*Q[2]])); if(Q1!=[0] && ellisdivisible(E,Q1,2), c++)); c'))
            rec['halves'] = 1 if hv > 0 else 0
            b = bk.run_class(tau[0], tau[1], g, n0, P0, rec['halves'])
            b['source'] = f'gen_hunt effort {eff}'
            box.write(json.dumps(b) + '\n'); box.flush()
            rec['box'] = {'bounds': b.get('bounds'), 'n_candidates': b.get('n_candidates'), 'hits': b.get('circle_hits')}
    out.write(json.dumps(rec) + '\n'); out.flush()
    print(json.dumps(rec)[:400], flush=True)
print('done')
