# Written with Claude (an AI model). Tier D. Summary of mw_results.jsonl per tag.
# Release 0.9.2 (R092): summary of mw_results.jsonl per tag. Supports the LEDGER row "Searches and censuses of W"
# (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import json, collections, math
rows = [json.loads(l) for l in open('mw_results.jsonl')]
by = collections.defaultdict(list)
for o in rows: by[o['tag']].append(o)
for tag, L in by.items():
    srch = [o for o in L if 'hits' in o]
    sk = collections.Counter(tuple(o['rank']) + (o.get('ngens'),) for o in L if 'hits' not in o and 'rank' in o)
    err = sum(1 for o in L if 'error' in o)
    hits = [h for o in srch for h in o['hits']]
    circ = [h for h in hits if h.get('on_circle')]
    nondeg = [(o['tau'], o['g'], h) for o in srch for h in o['hits'] if h.get('on_circle') and h.get('class_g') and not h.get('degenerate')]
    other = [(o['tau'], o['g'], h) for o in srch for h in o['hits'] if h.get('on_circle') and not h.get('class_g')]
    offc = [h for h in hits if not h.get('on_circle')]
    r1 = [o for o in srch if o['rank'][0] == 1]; r2 = [o for o in srch if o['rank'][0] == 2]
    mh = max((o['max_height_box'] for o in srch), default=0)
    # sigma digits estimate at the box corner: X0 component digits ~ 0.869 h, sigma digits ~ X0 digits / 4
    print(tag, 'classes', len(L), 'searched', len(srch), '(rank1 %d, rank2 %d)' % (len(r1), len(r2)), 'errors', err,
          'n0 range searched', (min((o['n0'] for o in srch), default=None), max((o['n0'] for o in srch), default=None)),
          'points', sum(o['points'] for o in srch), 'circle points', len(circ), 'degenerate', sum(1 for h in circ if h.get('degenerate')),
          'NONDEGENERATE class-g circle points', len(nondeg), 'circle pts of other class', len(other), 'flagged off circle', len(offc),
          'W among nondeg', sum(1 for x in nondeg if x[2].get('W')),
          'max box height %.0f (sigma ~%.0f digits est.)' % (mh, mh*0.869/4),
          'K rank1', sorted(set(o['K'] for o in r1)), 'K rank2', sorted(set(o['K'] for o in r2)), 'halves>0', sum(1 for o in srch if o['halves']),
          'unsearched rank bounds', dict(sk))
    if nondeg: print('   NONDEG', nondeg[:5])
    if other: print('   OTHER', other[:5])
