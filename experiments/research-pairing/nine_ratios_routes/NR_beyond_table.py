#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_beyond_table.py: for the distinct twice-square members of the 45 ratios left with 1000 < m <= 3000, the full
table of PARI rank bounds [PARI, trusted]: every one of the 21 quartics that are not even in s, case 0 (class
d = squarefree part of |Q(0)|), both signs, every curve of the 2-isogeny class of Jac(Y^2 = +-d Q):
[ellrank upper bound, s, torsion order].  Case infinity of Q is case 0 of the mirror quartic (NR-1, part 4), so
this table covers both cases.  Output: NR_beyond_table.jsonl (one line per member; a checkpoint: members already
in the file are skipped).  Deterministic (effort 0: only the upper bound and s are kept).  Needs cypari2.
usage (from the repository root):  python3 -I experiments/research-pairing/nine_ratios_routes/NR_beyond_table.py
"""
import sys, pathlib, json
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from math import gcd, isqrt
import cypari2
from NR_lib import family, sqfree, weier, mirror, in_family
print("Written by an AI model, not read by a person.")

LEFT = """1015,192 1044,517 1100,141 1103,529 1107,476 1127,697 1161,560 1207,823 1219,1140 1241,313 1241,959 1305,592
1505,312 1561,73 1561,527 1583,631 1591,240 1672,1575 1687,23 1721,601 1817,1193 1831,1351 1833,344 1836,427 1871,103
1897,713 2067,644 2077,1764 2177,1489 2257,1176 2263,1409 2303,96 2337,784 2359,79 2399,2207 2400,1679 2583,1144
2624,657 2703,104 2711,1423 2775,2128 2793,424 2805,212 2807,2599 2993,1824"""

def member(m, n):
    S = m * m + n * n
    if S % 2 == 0 and isqrt(S // 2) ** 2 == S // 2: return (m, n)
    a, b = m + n, m - n; g = gcd(a, b); return (a // g, b // g)

def main():
    pari = cypari2.Pari(); pari.allocatemem(10 ** 9, silent=True)
    pairs = [tuple(int(x) for x in a.split(',')) for a in LEFT.split()]
    members = sorted(set(member(*p) for p in pairs))
    out = HERE / 'NR_beyond_table.jsonl'
    done = set()
    if out.exists():
        for l in out.read_text().splitlines():
            if l.startswith('{'): done.add(tuple(json.loads(l)['member']))
    with open(out, 'a') as fh:
        if not done: fh.write('# Written by an AI model, not read by a person. Output of NR_beyond_table.py.\n')
        for (M, N) in members:
            if (M, N) in done: continue
            row = {'member': [M, N], 'quartics': {}}
            for key, (Q, r) in family(M, N).items():
                if key in ('1234', '1256', '3456'): continue
                d0 = sqfree(Q[0]); dinf = sqfree(Q[4]); ent = {'d0': d0, 'dinf': dinf, 'mirror': in_family(M, N, mirror(key))}
                for sg in (1, -1):
                    ai, A = weier(Q, r, sg * d0)
                    E = pari.ellinit([pari(str(c)) for c in ai]); E = pari.ellinit(pari.ellminimalmodel(E))
                    rows = []
                    for F in pari.ellisomat(E, 2, 1)[0]:
                        F = pari.ellinit(pari.ellminimalmodel(pari.ellinit(F))); rk = pari.ellrank(F)
                        rows.append([int(rk[1]), int(rk[2]), int(pari.elltors(F)[0])])
                    ent['+' if sg == 1 else '-'] = sorted(rows)
                row['quartics'][key] = ent
            fh.write(json.dumps(row, sort_keys=True) + '\n'); fh.flush()
    print('members in the table: %d' % len(members))
    print('# matches')

main()
