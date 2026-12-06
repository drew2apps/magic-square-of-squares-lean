#!/usr/bin/env python3
"""Per ratio and case: sextic quotients with a usable summand of 2-Selmer bound 0 whose step 8 closes; combined with
close_all.jsonl (quartics).  Written by an AI model (X9), not read by a person.
usage: python3 sextic_summary.py sextic_*.jsonl"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, json
from collections import defaultdict
quart = {tuple(json.loads(l)['pair']): json.loads(l) for l in open(str(_I16A_HERE)+'/close_all.jsonl')}
S = defaultdict(lambda: defaultdict(list))
for f in sys.argv[1:]:
    for l in open(f):
        r = json.loads(l)
        if 'members' not in r: continue
        S[tuple(r['pair'])][r['case']].append(r)
for p in sorted(S):
    cases = {}
    for c, rs in S[p].items():
        ok = [r for r in rs if r['min_sel'] == 0 and not r['even'] and r.get('step8', {}).get('status') == 'closed']
        bad = [r for r in rs if r.get('step8', {}).get('status') not in (None, 'closed')]
        cases[c] = ['%s %s tw%+d full2=%s' % (r['sextic'], r['quotient'], r['twist'], any(m['full2'] and m['sel'] == 0 for m in r['members'])) for r in ok]
        if bad: cases[c].append('NOT CLOSED: %s' % [(r['sextic'], r['quotient'], r['step8']['status']) for r in bad])
    sext = all(cases[c] and not any(x.startswith('NOT') for x in cases[c]) for c in cases)
    q = quart.get(p, {}).get('closed')
    print(p, 'sextic route:', 'yes' if sext else 'no', '| quartic route:', q, '|', {c: v for c, v in cases.items() if v})
