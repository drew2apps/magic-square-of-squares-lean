# Written with Claude (an AI model), 5 December 2026 (UTC), research round r27 (source `r27/item2/summarize.py`); copied into the repository by
# INT31 for release 0.9.1. Not checked by a person.
"""Item 2 (AI-written, unreviewed): summarise the comparison outputs.  Usage: python3 -I summarize.py ratio_sets.txt files..."""
import sys, collections
sets = {}
for l in open(sys.argv[1]):
    t = l.split()
    if len(t) >= 3: sets[(int(t[1]), int(t[2]))] = t[0]
per = {}; times = {}; failed = set()
for f in sys.argv[2:]:
    for l in open(f):
        t = l.split()
        if l.startswith('# time'): times[(int(t[2]), int(t[3]))] = float(t[4]); continue
        if len(t) > 2 and t[2] == 'REPO-FAILED': failed.add((int(t[0]), int(t[1]))); continue
        if 'AGREE' in t or 'DIFF' in t:
            key = (int(t[0]), int(t[1])); per.setdefault(key, []).append(l.rstrip())
st = collections.defaultdict(lambda: collections.Counter())
for key, rows in per.items():
    g = sets.get(key, 'other'); c = st[g]
    c['ratios'] += 1; c['pairings'] += len(rows)
    c['AGREE'] += sum('AGREE' in r for r in rows); c['DIFF'] += sum('DIFF' in r for r in rows)
    c['pairing -1'] += sum(' repo -1 -1 own -1 -1 ' in r + ' ' for r in rows)
    c['closed ratios'] += any(' repo -1 -1 own -1 -1 ' in r + ' ' for r in rows)
tot = collections.Counter()
for g in sorted(st):
    print(g, dict(st[g])); tot.update(st[g])
print('TOTAL', dict(tot))
print('repo failed (DFull found no 2-adic local point):', sorted(failed))
missing = [k for k in sets if k not in per]
print('ratios of ratio_sets.txt with no comparison:', len(missing), sorted(missing))
if times: print('time per ratio (s): median %.1f, max %.1f, total %.0f' % (sorted(times.values())[len(times)//2], max(times.values()), sum(times.values())))
