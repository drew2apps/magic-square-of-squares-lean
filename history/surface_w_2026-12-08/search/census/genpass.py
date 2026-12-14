# Written with Claude (an AI model). Tier D. Second pass for the push3_cong survivor classes (both_odd first): every
# class whose first run had ellrank bounds r1 = r2 in {1, 2} but fewer than r1 generators is re-run with ellrank effort
# EFF (randomised point search on 2-covers); results appended to mw_results.jsonl with tag 'cong_gen2'.
import sys, json, time
sys.path.insert(0, '.')
from mwsearch import search
D = './'
EFF = int(sys.argv[1]); TAGS = ('cong_bothodd', 'cong_other', 'bulk', 'case_c')
order = json.load(open(D + 'jobs_cong_order.json'))     # [r, s, g, n0, tag] in priority order
if len(sys.argv) > 2 and sys.argv[2] == 'mid': order = [x for x in order if x[4] == 'cong_bothodd'][450:]
tried = set()
while True:
    st = {}
    for l in open(D + 'mw_results.jsonl'):
        o = json.loads(l); k = (o['tau'][0], o['tau'][1], o['g'])
        if 'rank' not in o: continue
        st.setdefault(k, []).append(o)
    nxt = None
    for r, s, g, n0, tag in order:
        k = (r, s, g)
        if k in tried or k not in st: continue
        L = st[k]
        if any('hits' in o for o in L) or any(o['tag'] == 'cong_gen2' for o in L): continue
        rk = L[0]['rank']
        if rk[0] == rk[1] and rk[0] in (1, 2): nxt = (r, s, g, tag); break
    if nxt is None:
        if all((r, s, g) in st for r, s, g, n0, tag in order): break
        time.sleep(20); continue
    r, s, g, tag = nxt; tried.add((r, s, g)); t0 = time.time()
    try: o = search(r, s, g, 300, effort=EFF, maxpts=4e6)
    except Exception as ex: o = dict(tau=[r, s], g=g, K=300, error=repr(ex)[:300])
    o['tag'] = 'cong_gen2'; o['prio'] = tag
    with open(D + 'mw_results.jsonl', 'a') as f: f.write(json.dumps(o, default=str) + '\n')
    print(tag, (r, s), 'g', g, 'n0', o.get('n0'), 'rank', o.get('rank'), 'ngens', o.get('ngens'), 'pts', o.get('points'),
          'hits', len(o.get('hits', [])), o.get('error', ''), '%.1fs' % (time.time() - t0), flush=True)
