"""Written by an AI model (p18), not read by a person.

Compares, orbit by orbit, the dimensions d0 = dim H_m^T and the "nu >= m" counts of this retest (scan_*.txt) with
the research session's scan (../../moonshot_m3_bombieri_lang/sd_scan_m345.txt, sd_scan_m6.txt, _m7.txt, _m8.txt;
other code, other prime).  Characters are compared as sets of cells.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / '../../moonshot_m3_bombieri_lang'
pat_r = re.compile(r'm = (\d+), T = (\{[^}]*\}) \(orbit of (\d+)\): d0 = (\d+), regular on V~: (\d+)')
pat_m = re.compile(r'm = (\d+), T = (\{[^}]*\}) \(orbit of (\d+)\): unknowns \d+, d0 = (\d+), nu >= m: (\d+), '
                   r'regular on V~ \(exact\): (\d+)')


def key(m, T):
    cells = frozenset(tuple(int(x) for x in c.split(',')) for c in re.findall(r'\((-?\d+),(-?\d+)\)', T) for c in [','.join(c)])
    return int(m), cells


research, mine = {}, {}
for f in ('sd_scan_m345.txt', 'sd_scan_m6.txt', 'sd_scan_m7.txt', 'sd_scan_m8.txt'):
    for mt in pat_r.finditer((RES / f).read_text()):
        research[key(mt[1], mt[2])] = (int(mt[3]), int(mt[4]), int(mt[5]))
for f in ('scan_m2345.txt', 'scan_m678.txt'):
    for mt in pat_m.finditer((HERE / f).read_text()):
        mine[key(mt[1], mt[2])] = (int(mt[3]), int(mt[4]), int(mt[5]), int(mt[6]))
ok = True
for m in range(3, 9):
    ks = sorted(k for k in set(research) | set(mine) if k[0] == m)
    same = sum(1 for k in ks if k in research and k in mine and research[k][:3] == mine[k][:3])
    diff = [k for k in ks if not (k in research and k in mine and research[k][:3] == mine[k][:3])]
    ok &= not diff
    print('m = %d: %d characters (orbits) with d0 > 0 in either scan; orbit size, d0 and the nu >= m count agree '
          'for %d; differ for %d%s' % (m, len(ks), same, len(diff), (': %s' % diff) if diff else ''))
    print('       exact-criterion count differs from the nu >= m count for %d orbits'
          % sum(1 for k in ks if k in mine and mine[k][2] != mine[k][3]))
print('all equal:', ok)
