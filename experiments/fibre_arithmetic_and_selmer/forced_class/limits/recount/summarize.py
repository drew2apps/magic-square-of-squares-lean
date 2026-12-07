# Written with Claude (an AI model), 6 December 2026 (UTC), research round r30 (source `r30/recount/summarize.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""r30 (AI-written, unreviewed): shares per partner class from recount.py outputs, with Wilson 95% intervals.
Usage: python3 -I summarize.py out1.jsonl [out2.jsonl ...]"""
import sys, json, math
from collections import Counter
def wilson(k, n, z=1.96):
    if n == 0: return (0, 0)
    p = k/n; d = 1 + z*z/n; c = (p + z*z/(2*n))/d; h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))/d
    return (c - h, c + h)
for fn in sys.argv[1:]:
    rows = [json.loads(l) for l in open(fn)]; hdr = rows[0]['header']; rows = rows[1:]; n = len(rows)
    C = Counter(r['class'] for r in rows)
    print('==', fn, 'm in [%d,%d)' % (hdr['LO'], hdr['HI']), 'classes', n, 'partner not survivor', len(hdr['partner_not_survivor']))
    for k in ('closed', 'ceiling', 'undecided'):
        lo, hi = wilson(C[k], n); print('  %-9s %3d  %.3f  [%.3f, %.3f]' % (k, C[k], C[k]/n, lo, hi))
    # by tool and side
    T = Counter()
    for r in rows:
        A, B = r['odd'], r['op']
        pa = -1 in A.get('pair', []); pb = -1 in B.get('pair', [])
        ra = bool(A['rank0']); rb = bool(B['rank0'])
        thB = A['pred'][0] in ('B', 'Bprime') and A['pred'][1] == -1 and A.get('c_in_sel')
        opan = B['pred'][0] == 'OPan' and B['pred'][1] == -1 and B.get('c_in_sel')
        T['B or Bprime predicts -1'] += thB; T['OP analogue predicts -1'] += opan
        T['B/B\'/OPan (either)'] += (thB or opan)
        T['pairing, odd side'] += pa; T['pairing, OP side'] += pb; T['pairing, either'] += (pa or pb)
        T['rank0, odd side'] += ra; T['rank0, OP side'] += rb; T['rank0, either'] += (ra or rb)
        T['pairing only (no rank0 anywhere)'] += ((pa or pb) and not (ra or rb))
        T['rank0 only (no pairing -1)'] += ((ra or rb) and not (pa or pb))
        T['c not in Sel (either)'] += (A.get('c_in_sel') is False or B.get('c_in_sel') is False)
        # consistency: Theorem-type prediction vs computed pairing on the s0 class is not isolated here; check -1 present
        if thB and not pa: T['WARN B predicts -1 but no -1 pairing on odd side'] += 1
        if opan and not pb: T['WARN OPan predicts -1 but no -1 pairing on OP side'] += 1
        T['per-ratio ceiling odd'] += A['status'] == 'ceiling'; T['per-ratio ceiling OP'] += B['status'] == 'ceiling'
        T['per-ratio closed odd'] += A['status'] == 'closed'; T['per-ratio closed OP'] += B['status'] == 'closed'
    for k, v in T.items(): print('  %-48s %3d  %.3f' % (k, v, v/n))
