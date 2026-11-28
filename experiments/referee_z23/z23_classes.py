"""Written by an AI model (z23), not read by a person.
Per distinct problem: the tier-A passers m <= 5000 (passers_5000.txt of z23_g.py) grouped into partner classes
{ratio, partner}; E / E-or-G coverage per class; consistency (the two members of a class have exchanged verdicts)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z23lib as Z
P = {}
for l in open(Z.HERE + '/passers_5000.txt'):
    m, n, a, b = l.split(); P[(int(m), int(n))] = (a, b)
cls = {}
for r in P:
    cls.setdefault(frozenset([r, Z.partner(*r)]), []).append(r)
both = [v for v in cls.values() if len(v) == 2]
E = sum('E' in P[v[0]] for v in cls.values()); EG = sum(P[v[0]] != ('None', 'None') for v in cls.values())
swap = all(P[v[0]] == P[v[1]][::-1] for v in both)
print('passers %d, partner classes %d, classes with both members %d, swap-consistent %s; per class: E %d, E or G %d, '
      'not covered %d' % (len(P), len(cls), len(both), swap, E, EG, len(cls) - EG))
print('# matches' if (len(P), len(cls), len(both), swap, E, EG) == (3566, 2388, 1178, True, 1247, 2068) else '# DIFFERS')
