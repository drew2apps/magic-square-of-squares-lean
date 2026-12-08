# Written with Claude (an AI model). Tier D. push3_cong: summary of the Corollary-F census (fibre_close_*.jsonl).
import json, glob, collections
R = {}
for g in glob.glob('fibre_close_*.jsonl'):
    for l in open(g):
        d = json.loads(l); R[tuple(d['tau'])] = d
import sys
bins = [(2, 50), (51, 100), (101, 150), (151, 200), (201, 250), (251, 300)]
for lo, hi in bins:
    S = [d for t, d in R.items() if lo <= t[0] <= hi]
    if not S: continue
    c = sum(d['closed'] for d in S); k0 = [d for d in S if d['kB'] == 0]
    print('r in [%d,%d]: fibres %d closed %d (%.1f%%); K_B trivial %d, of which closed %d; K_B nontrivial %d, closed %d'
          % (lo, hi, len(S), c, 100*c/len(S), len(k0), sum(d['closed'] for d in k0), len(S) - len(k0), c - sum(d['closed'] for d in k0)))
S = list(R.values()); c = sum(d['closed'] for d in S)
print('TOTAL fibres', len(S), 'closed', c, '(%.1f%%)' % (100*c/len(S)))
print('first closed fibres:', sorted(t for t, d in R.items() if d['closed'])[:30])
json.dump(sorted([list(t) for t, d in R.items() if d['closed']]), open('fibres_closed_corF.json', 'w'))
