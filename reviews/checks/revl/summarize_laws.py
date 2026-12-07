# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
import json, sys
from collections import Counter
for g in sys.argv[1:]:
    R = [json.loads(l) for l in open(g)]
    print('==', g, len(R), 'max m', max(r['m'] for r in R))
    print(' c_els', Counter(r['c_els'] for r in R))
    if R[0]['g'].startswith('OP'):
        print(' (crit, s0p_els, failing place)', Counter((r['crit'], r['s0p_els'], r['s0p_bad']) for r in R))
        print(' with some p=5(8) | N', sum(1 for r in R if r['five']))
        print(' failing place is a p=5(8) prime with (2d/p)=-1:', all((not r['s0p_els']) == (not r['crit']) for r in R))
    else:
        print(' (s0_els, failing place)', Counter((r['s0_els'], r['s0_bad']) for r in R))
    P = [r for r in R if 'pair' in r]
    print(' paired', len(P), 'agree with law', sum(r['pair'] == r['pred'] for r in P), '; law -1:', sum(r['pred'] == -1 for r in P),
          '; local terms point-independent:', sum(r['consistent'] is True for r in P))
    print(' disagreements', [r for r in P if r['pair'] != r['pred']][:5])
