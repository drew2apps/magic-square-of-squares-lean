# Written with Claude (an AI model). Per-fibre summary of the closures (reads the JSON outputs of this folder).
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
B = [(4,1),(5,2),(8,7),(9,4),(10,1),(10,3),(11,2),(11,8),(11,10),(12,7),(12,11),(13,6),(13,8),(13,10)]
L = lambda f: json.load(open(os.path.join(HERE, f))) if os.path.exists(os.path.join(HERE, f)) else {}
res = L('dm_fibre.json') + L('wdm2.json') + L('wdm3.json')
rx, re1, ri = L('rank_exact_routes.json'), L('rank_exact_e1.json'), L('rank_isog.json') or L('rank_isog_part.json')
def rank_src(key):
    if key in rx and rx[key].get('up') == 1 and rx[key].get('lo') == 1: return 'exact 2-descent+CT'
    if key in re1 and re1[key] and re1[key].get('up') == 1: return 'exact 2-descent+CT (isogenous curve)'
    if key in ri and ri[key].get('rank_bound') == 1: return 'exact 2-isogeny descent'
    return 'PARI ellrank only'
print('| fibre | closing routes (curve: amax, rank source) | verdict |')
print('|---|---|---|')
for r, s in B:
    rows = [x for x in res if tuple(x['tau']) == (r, s)]
    parts = ['%s: amax %d, %s' % (x['route'], x['amax'], rank_src('%s %d,%d' % (x['route'], r, s))) for x in rows]
    bad = [x for x in rows if x['verdict'] != 'closed']
    v = 'open' if not rows else ('ALERT' if bad else 'only degenerate points (x = 0, inf)')
    print('| (%d,%d) | %s | %s |' % (r, s, '; '.join(parts) or '-', v))
