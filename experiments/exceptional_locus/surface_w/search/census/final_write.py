# Written with Claude (an AI model). Tier D. Final totals for push3_search.md (verdict + step 5 + closing sections).
# Release 0.9.2 (R092): the final totals of the censuses (final_totals.json, summary_final.txt). Supports the LEDGER
# row "Searches and censuses of W" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import json, collections, subprocess
D = './'
rows = [json.loads(l) for l in open(D + 'mw_results.jsonl')]
srch = {}; pts = 0; circ = 0; nondeg = 0; maxh = 0; rk = collections.Counter(); runs = 0
for o in rows:
    if 'hits' in o:
        runs += 1
        k = (o['tau'][0], o['tau'][1], o['g'])
        srch.setdefault(k, []).append((o['rank'][0], o['K'])); pts += o['points']; maxh = max(maxh, o['max_height_box'])
        for h in o['hits']:
            if h.get('on_circle'): circ += 1; nondeg += (not h.get('degenerate'))
for k, v in srch.items(): rk[v[0][0]] += 1
order = json.load(open(D + 'jobs_cong_order.json'))
both = {(r, s, g) for r, s, g, n0, t in order if t == 'cong_bothodd'}
allc = {(r, s, g) for r, s, g, n0, t in order}
deepK = collections.Counter(max(K for _, K in v) for k, v in srch.items() if k in both)
tot = dict(classes=len(srch), runs=runs, rank1=rk[1], rank2=rk[2], both=len(set(srch) & both), cong=len(set(srch) & allc),
           points=pts, circle=circ, nondeg=nondeg, maxh=maxh, deepK=dict(deepK))
print(json.dumps(tot))
json.dump(tot, open(D + 'final_totals.json', 'w'))
