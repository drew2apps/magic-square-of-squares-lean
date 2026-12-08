# Written with Claude (an AI model). push4_allclass step 3(a,b) driver. Tier D.
# Classes: every fibre-class (x, g) occurring in a both-odd pair of push3_cong's survivors
# (next/push3/search/dangerous_cong.json, field both_odd_pairs, both orientations), with ellrank [1,1] and a
# generator in next/push3/search/mw_results.jsonl. Output: box_known.jsonl (one line per class).
import json, sys, time
sys.path.insert(0, '.')
import box_known as bk
ROOT = '../../'
dc = json.load(open(ROOT + 'search/census/dangerous_cong.json'))
both = set()
for p in dc['both_odd_pairs']:
    both.add((tuple(p['tau']), p['g'])); both.add((tuple(p['sigma']), p['g2']))
gen = {}
for line in open(ROOT + 'search/census/mw_results.jsonl'):
    j = json.loads(line)
    if j.get('rank') == [1, 1] and j.get('ngens', 0) >= 1 and j.get('gens'):
        key = (tuple(j['tau']), j['g'])
        gen.setdefault(key, j)
todo = sorted(k for k in both if k in gen)
print('both-odd classes', len(both), ' with rank [1,1] and generator', len(todo), flush=True)
out = open('box_known.jsonl', 'w')
out.write(json.dumps({'note': 'Written with Claude (an AI model). push4_allclass box_known output (step 3b).'}) + '\n')
t0 = time.time(); nclosed = 0; nhit = 0
for i, (tau, g) in enumerate(todo):
    j = gen[(tau, g)]
    try:
        g0 = str(bk.pari(j['gens'])[0]).replace(' ', '')
        res = bk.run_class(tau[0], tau[1], g, j['n0'], g0, j.get('halves', 0))
    except Exception as e:
        res = {'tau': list(tau), 'd': g, 'n0': j['n0'], 'error': repr(e)[:300]}
    res['mw_tag'] = j.get('tag'); res['mw_K'] = j.get('K'); res['mw_hits'] = len(j['hits']) if isinstance(j.get('hits'), list) else j.get('hits')
    out.write(json.dumps(res) + '\n'); out.flush()
    if 'circle_hits' in res:
        if res['circle_hits']: nhit += 1
        else: nclosed += 1
    if i % 25 == 0:
        print(i, tau, g, res.get('n_candidates'), res.get('circle_hits'), res.get('error'), f'{time.time()-t0:.0f}s', flush=True)
print('done', len(todo), 'classes; no circle point in the box:', nclosed, '; with circle points:', nhit, f'{time.time()-t0:.0f}s')
