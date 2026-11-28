"""Written by an AI model, not read by a person.
Summary of the second sample (out_sample2_*.jsonl, made by run5.py from ratios_sample2.txt): how many ratios keep a
four-form / five-form tuple at the bad primes, and how many tuples are left after the pairings.  Deterministic."""
import json
from pathlib import Path
HERE = Path(__file__).resolve().parent
rows = [json.loads(l) for f in ('out_sample2_0.jsonl', 'out_sample2_1.jsonl') for l in open(HERE/f)]
OLD = ('08', 'LU', '0L', '8U', '0U', '8L'); NEW = ('04', '84', 'L4', 'U4')
def dead(flags, cvs): return any(flags.get(c) == 1 for c in cvs)
n4 = sum(r['n4'] for r in rows); n5 = sum(r['n5'] for r in rows)
r4 = [r for r in rows if r['n4']]; r5 = [r for r in rows if r['n5']]
s4 = sum(1 for r in rows for t, k in r['t4'] if not dead(k, OLD))
old5 = new5 = all5 = outside = 0; left = []
for r in rows:
    old = {tuple(t): k for t, k in r['t4']}
    for t, k, kn in r['t5']:
        ko = dead(old[tuple(t[:4])], OLD); kn_ = dead(k, NEW) or dead(kn, NEW)
        outside += sum(1 for d in (k, kn) for v in d.values() if v == 'outside')
        old5 += not ko; new5 += not kn_; all5 += not (ko or kn_)
        if not (ko or kn_): left.append((r['m'], r['n'], t))
print('ratios %d (all pass tier A, none degenerate: %s)' % (len(rows), all(r['tierA'] and not r['deg'] for r in rows)))
print('four-form residual: %d ratios, %d 4-tuples; left after the six old pairings: %d' % (len(r4), n4, s4))
print('five-form residual: %d ratios, %d 5-tuples; left after the old six: %d; after the new four alone: %d; after all ten: %d' % (len(r5), n5, old5, new5, all5))
print('flags "outside Sel^2": %d;  5-tuples left: %s' % (outside, left))
print('# matches' if all5 == 0 and outside == 0 and len(rows) == 2401 else '# DIFFERS')
