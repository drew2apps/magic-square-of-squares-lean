#!/usr/bin/env python3
"""Summarize routes.py output: per ratio and case, the smallest 2-Selmer bound (R + s of PARI's ellrank) over
both twists and all curves of the 2-power isogeny class; list every summand with bound 0.
Written by an AI model (X9), not read by a person."""
import sys, json
from collections import defaultdict

recs = [json.loads(l) for f in sys.argv[1:] for l in open(f)]
by = defaultdict(list)
for r in recs:
    by[(tuple(r['pair']), r['case'])].append(r)
for (pair, case), rs in sorted(by.items()):
    usable = [r for r in rs if 'members' in r and not r['even']]
    evenz = [r for r in rs if 'members' in r and r['even'] and r['min_sel'] == 0]
    zero = [r for r in usable if r['min_sel'] == 0]
    best = min((r['min_sel'] for r in usable), default=None)
    print('%s %s: usable (non-even, rational class) quartic-twists %d, least 2-Selmer bound %s; bound 0: %s; even with 0: %s' % (
        pair, case, len(usable), best,
        ', '.join('%s d=%s tw=%+d [%s]' % (r['quartic'], r['d'], r['twist'],
                  ';'.join('%s%s' % ('F' if c['full2'] else 'p', c['tors']) for c in r['members'] if c['sel'] == 0)) for r in zero) or '-',
        ', '.join('%s tw=%+d' % (r['quartic'], r['twist']) for r in evenz) or '-'))
    hist = defaultdict(int)
    for r in usable:
        hist[r['min_sel']] += 1
    print('    histogram of least bound over usable quartic-twists:', dict(sorted(hist.items())))
