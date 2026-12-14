# Written with Claude (an AI model). Tier D. push3_search step 3 driver: runs mwsearch.search on a list of fibre-classes
# (tau, g), appends one json line per class to mw_results.jsonl (resumable: classes already present are skipped).
# Release 0.9.2 (R092): Censuses B and C: runs the Mordell-Weil lattice search on a list of fibre classes
# (mw_results.jsonl). Supports the LEDGER row "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys, json, os, time, math
sys.path.insert(0, '.')
from mwsearch import search, core
OUT = 'mw_results.jsonl'
done = set()
if os.path.exists(OUT):
    for line in open(OUT):
        o = json.loads(line); done.add((o['tau'][0], o['tau'][1], o['g'], o.get('tag', '')))
jobs = json.load(open(sys.argv[1]))
for jb in jobs:
    r, s, g, K, tag = jb['r'], jb['s'], jb['g'], jb['K'], jb.get('tag', '')
    if (r, s, g, tag) in done: continue
    t0 = time.time()
    try:
        o = search(r, s, g, K, effort=jb.get('effort', 1), maxpts=jb.get('maxpts', 2e7), ranks=tuple(jb.get('ranks', (1, 2))))
    except Exception as ex:
        o = dict(tau=[r, s], g=g, K=K, error=repr(ex)[:300])
    o['tag'] = tag; o.update({k: v for k, v in jb.items() if k not in ('r', 's', 'g', 'K', 'tag')})
    with open(OUT, 'a') as f: f.write(json.dumps(o, default=str) + '\n')
    nh = len(o.get('hits', [])); W = [h for h in o.get('hits', []) if h.get('W') and not h.get('degenerate')]
    print(tag, (r, s), 'g', g, 'n0', o.get('n0'), 'rank', o.get('rank'), 'K', o.get('K'), 'halves', o.get('halves'),
          'pts', o.get('points'), 'hits', nh, 'NONDEGENERATE W' if W else '', o.get('skipped', ''), o.get('error', ''),
          '%.1fs' % (time.time() - t0), flush=True)
