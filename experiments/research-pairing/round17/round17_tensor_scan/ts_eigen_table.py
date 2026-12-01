"""Written by an AI model, not read by a person.

Table of the degree-24 computations of the trivial character by Klein eigenspace and prime, from
results_eigen.jsonl (full computations by ts_new20_compute.py: these give the upper bounds for the dimensions
over Q) and results_support.jsonl (support-restricted computations by ts_new24_support.py: residues for the lift
only).  Also the rows of other degrees found in results_eigen.jsonl.  Timings are not printed.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_eigen_table.py
Pure Python.  Last line: # matches / # DIFFERS against ts_eigen_table.txt.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True


def load(name):
    f = HERE / name
    return [json.loads(l) for l in f.read_text().splitlines() if l.startswith('{')] if f.exists() else []


SIGN = {1: '+', -1: '-'}
out = []
ok = True
full = load('results_eigen.jsonl')
by = {}
for r in full:
    key = (r['m'], '(%s,%s)' % (SIGN[r['sym'][1]], SIGN[r['sym'][2]]))
    by.setdefault(key, {})[r['p']] = (r['unknowns'], r['dimH'], r['node_conds'], r['rank'], r['dreg'])
out.append('Full computations (degree, eigenspace: prime -> unknowns, dim H, node conditions, rank, regular dimension):')
tot = {}
for (m, e) in sorted(by):
    vals = by[(m, e)]
    dims = {v[4] for v in vals.values()}
    same = len({v for v in vals.values()}) == 1
    ok &= same
    out.append('  m = %d, %s: %d primes %s; all rows equal: %s; unknowns %d, dim H %d, node conditions %d, rank %d, '
               'regular dimension %s' % ((m, e, len(vals), sorted(vals), same) + tuple(sorted(vals.values())[0][:4])
                                         + (sorted(dims),)))
    tot.setdefault(m, []).append((e, len(vals), sorted(dims)[-1], sorted(vals.values())[0][1]))
for m in sorted(tot):
    if len(tot[m]) == 4:
        out.append('  m = %d: all four eigenspaces: dim H = %d, regular dimension modulo p = %d; least number of '
                   'primes per eigenspace: %d' % (m, sum(t[3] for t in tot[m]), sum(t[2] for t in tot[m]),
                                                 min(t[1] for t in tot[m])))
out.append('Support-restricted computations (eigenspace: primes; dimension found = dimension expected):')
sup = {}
for r in load('results_support.jsonl'):
    key = '(%s,%s)' % (SIGN[r['sym'][1]], SIGN[r['sym'][2]])
    sup.setdefault(key, {})[r['p']] = (r['dreg'], r['expected'])
for e in sorted(sup):
    good = all(a == b for a, b in sup[e].values())
    ok &= good
    out.append('  m = 24, %s: primes %s: %s' % (e, sorted(sup[e]), good))
body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
print(body, end='')
txt = HERE / 'ts_eigen_table.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
