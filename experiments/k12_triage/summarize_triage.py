#!/usr/bin/env python3
# Written by an AI model (k12), not read by a person.
"""Summarise k12/triage.jsonl into k12/triage_k12.tsv and counts (printed)."""
import json
import os  # i21
from collections import Counter
import sys
rows = [json.loads(l) for l in open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'triage2.jsonl'))]  # i21
fix = {tuple(json.loads(l)['ab']): json.loads(l) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'triage_fix.jsonl'))}  # i21
for r in rows:
    for c in r['classes']:
        for x in c['curves']:
            if x['sel'] is None and tuple(x['ab']) in fix:
                x['sel'] = fix[tuple(x['ab'])]['sel']; x['t2'] = fix[tuple(x['ab'])]['t2']; x['fixed'] = True
out = open(os.environ.get('TRIAGE_TSV') or os.path.join(os.path.dirname(os.path.abspath(__file__)), 'triage_k12.tsv'), 'w')  # i21: $TRIAGE_TSV to write elsewhere

out.write('# Written by an AI model (k12), not read by a person.\n')
out.write('# Closing classes: the isogeny classes (PARI ellisomat, closed under 2-isogenies: closure.py) of K7s 16 curves with PARI rank bound 0 somewhere in the class, and of both w*f0*f8 and w*K for the L-value rows; classes where PARI finds a point of infinite order are dropped.\n')
out.write('# m\tn\tin_78\tk7_status\tclasses (names: [exact dim Sel2 - dim E(Q)[2] per curve])\tcurves\tmin excess\tPARI agrees (dim = t2 + R + s)\tverdict\n')
cnt = Counter(); agree_all = 0; ncurves = 0; nerr = 0; tors = Counter()
for r in rows:
    m, n = r['pair']
    exc = []; agree = True; err = False; desc = []
    r['classes'] = [c for c in r['classes'] if all(x['pari'][0] == 0 for x in c['curves'])]  # rank-0 candidates only
    for c in r['classes']:
        ex = []
        for x in c['curves']:
            ncurves += 1
            if x['sel'] is None:
                err = True; nerr += 1; ex.append('err'); continue
            if x.get('err'): x['fixed'] = True  # an exact lower bound (selsmall) only
            e = x['sel'] - x['t2']
            ex.append(str(e)); exc.append(e)
            if x['sel'] != x['t2'] + x['pari'][1] + x['pari'][2] and not x.get('fixed'): agree = False
            tors[x['t2']] += 1
        desc.append(f"{'/'.join(c['names'])}:[{','.join(ex)}]")
    me = min(exc) if exc else None
    if not r['classes']: verdict = 'no closing class (L-value only, every curve rank bound > 0)'
    elif err: verdict = 'incomplete'
    elif me >= 1: verdict = 'not reachable: dim Sel2 > dim E(Q)[2] on every curve of every closing class (exact lower bound)'
    else: verdict = 'candidate: a curve with dim Sel2 = dim E(Q)[2]'
    cnt[(r['in78'], r['k7'].split('(')[0].strip(), verdict.split(':')[0])] += 1
    agree_all += agree
    out.write(f"{m}\t{n}\t{'y' if r['in78'] else 'n'}\t{r['k7'].split('(')[0].strip()}\t{'; '.join(desc)}\t{sum(len(c['curves']) for c in r['classes'])}\t{me}\t{'y' if agree else 'n'}\t{verdict}\n")
out.close()
print(len(rows), 'rows;', ncurves, 'curve computations;', nerr, 'errors; rows with full PARI agreement', agree_all)
print('torsion dims', tors)
for k, v in sorted(cnt.items()): print(v, k)
