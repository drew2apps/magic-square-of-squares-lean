"""Written by an AI model, not read by a person.

Summary tables of the scan (round 17, sub-agent g1x) from the raw result files results_trivial.jsonl, results_all_b.jsonl,
results_all.jsonl (written by ts_scan.py; prime 67108763) and results_p2.jsonl (second prime 67108859, the rows
with a non-zero regular space), and comparison of the controls with the values known before:
  sum over the 256 characters of dim H_m^T = 0, 1, 16, 12, 226, 1076, 3626, 6880 for m = 2..9;
  trivial character: dim H_m = 6, 10, 10, 33, 68, 81 for m = 4, 6, 7, 8, 10, 11; regular on V~ for m <= 11: 1 at m = 4, 8,
  else 0;
  no regular tensor in any character for m <= 9 except at m = 4, 8 (trivial character).
The timings are not printed (they depend on the load of the machine); they are in the .jsonl files and in NOTES.md.
Run from the repository root:  python3 -I experiments/research-pairing/round17_tensor_scan/ts_summary.py
Pure Python (no numpy needed).  Last line: # matches / # DIFFERS against ts_summary.txt.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
P1, P2 = 67108763, 67108859
NSECT = {'klein': 4, 'sig': 2, 'nu': 2, 'signu': 2, None: 1}


def tname(T):
    return '{' + ', '.join('(%d,%d)' % tuple(c) for c in T) + '}'


def load(name):
    f = HERE / name
    return [json.loads(l) for l in f.read_text().splitlines() if l.startswith('{')] if f.exists() else []


def aggregate(rows, p):
    """(m, T) -> dict of sums over the eigenspaces; only complete (all eigenspaces present) entries."""
    acc = {}
    for r in rows:
        if r['p'] != p:
            continue
        key = (r['m'], tuple(map(tuple, r['T'])))
        kind = r['sym'][0] if r['sym'] else None
        a = acc.setdefault(key, {'n': 0, 'need': NSECT[kind], 'orbit': r['orbit'], 'unknowns': 0, 'rows': 0,
                                 'dimH': 0, 'conds': 0, 'rank': 0, 'dreg': 0, 'six': 0, 'sectors': set()})
        s = json.dumps(r['sym'])
        if s in a['sectors']:
            continue
        a['sectors'].add(s)
        a['n'] += 1
        a['unknowns'] += r['unknowns']
        a['rows'] += r['rows_H']
        a['dimH'] += r['dimH']
        a['conds'] += r['node_conds']
        a['rank'] += r['rank']
        a['dreg'] += r['dreg']
        a['six'] += r['trace'][5][1] if r.get('trace') else 0
    return {k: v for k, v in acc.items() if v['n'] == v['need']}


out = []
ok = True
triv = aggregate(load('results_trivial.jsonl') + load('results_all.jsonl') + load('results_all_b.jsonl'), P1)
allc = aggregate(load('results_all.jsonl') + load('results_all_b.jsonl') + load('results_trivial.jsonl'), P1)
sec = aggregate(load('results_p2.jsonl'), P2)

out.append('A. Trivial character (prime %d; four eigenspaces of the Klein group added):' % P1)
out.append('   m | unknowns | condition rows for H | dim H_m | node conditions | rank | regular on V~ | regular '
           'except possibly over the two triple points E = 0, alpha = +-beta (by-product)')
mt = sorted(m for (m, T) in triv if T == ())
for m in mt:
    a = triv[(m, ())]
    out.append('  %2d | %6d | %6d | %4d | %5d | %4d | %d | %d' % (m, a['unknowns'], a['rows'], a['dimH'], a['conds'],
                                                                 a['rank'], a['dreg'], a['six']))
known_H = {4: 6, 6: 10, 7: 10, 8: 33, 10: 68, 11: 81}
for m, v in known_H.items():
    if (m, ()) in triv:
        ok &= triv[(m, ())]['dimH'] == v
contig = 1
while (contig + 1, ()) in triv:
    contig += 1
nonzero = {m: triv[(m, ())]['dreg'] for m in mt if triv[(m, ())]['dreg']}
out.append('   trivial character done for every m from 2 to %d; degrees with a non-zero regular space and its '
           'dimension modulo the prime: %s; number of monomials omega_4^i eta_20^j of that degree (4i + 20j = m): %s'
           % (contig, nonzero, {m: sum(1 for j in range(m // 20 + 1) if (m - 20 * j) % 4 == 0) for m in nonzero}))
ok &= all(triv[(m, ())]['dreg'] == (1 if m in (4, 8) else 0) for m in mt if m <= 11)

out.append('B. All characters (51 orbits under the group of order 8; prime %d):' % P1)
out.append('   m | orbits done | characters done | sum of dim H_m^T | sum of node conditions | sum of regular dim | '
           'orbits with a regular tensor')
ms = sorted({m for (m, T) in allc})
known_tot = {2: 0, 3: 1, 4: 16, 5: 12, 6: 226, 7: 1076, 8: 3626, 9: 6880}
complete = []
for m in ms:
    items = [(T, a) for (mm, T), a in allc.items() if mm == m]
    norb = len(items)
    nch = sum(a['orbit'] for T, a in items)
    tot = sum(a['orbit'] * a['dimH'] for T, a in items)
    totc = sum(a['orbit'] * a['conds'] for T, a in items)
    totr = sum(a['orbit'] * a['dreg'] for T, a in items)
    reg = [tname(T) for T, a in sorted(items) if a['dreg']]
    out.append('  %2d | %2d of 51 | %3d of 256 | %6d | %7d | %d | %s' % (m, norb, nch, tot, totc, totr,
                                                                       ', '.join(reg) if reg else '-'))
    if norb == 51:
        complete.append(m)
        if m in known_tot:
            ok &= tot == known_tot[m]
        if m <= 9:
            ok &= totr == (1 if m in (4, 8) else 0)
out.append('   all 51 orbits done for m in %s' % complete)
out.append('   every non-zero regular space found lies in the trivial character and in a degree divisible by 4: %s'
           % all(T == () and m % 4 == 0 for (m, T), a in allc.items() if a['dreg']))

out.append('C. Per orbit, m >= 10 (T as a set of cells (i,j); orbit size; unknowns; dim H; node conditions; rank; '
           'regular):')
for (m, T), a in sorted(allc.items(), key=lambda kv: (kv[0][0], len(kv[0][1]), kv[0][1])):
    if m >= 10:
        out.append('  m = %2d  T = %s (orbit %d): %d; %d; %d; %d; %d' % (m, tname(T), a['orbit'], a['unknowns'],
                                                                        a['dimH'], a['conds'], a['rank'], a['dreg']))
out.append('D. Second prime %d (rows computed):' % P2)
for (m, T), a in sorted(sec.items(), key=lambda kv: (kv[0][0], len(kv[0][1]), kv[0][1])):
    b = allc.get((m, T))
    same = b is not None and (b['dimH'], b['dreg']) == (a['dimH'], a['dreg'])
    ok &= same
    out.append('  m = %2d  T = %s: dim H = %d, regular = %d; same as for the first prime: %s'
               % (m, tname(T), a['dimH'], a['dreg'], same))

# E. per-orbit comparison with the research session's scan (other code, other prime, criterion nu >= m)
import re


def canon(T):
    best = None
    for sx in (1, -1):
        for sy in (1, -1):
            for sw in (0, 1):
                S = tuple(sorted(((sy * j, sx * i) if sw else (sx * i, sy * j)) for (i, j) in T))
                best = S if best is None or S < best else best
    return best


old_dir = HERE.parent / 'round16_moonshot' / 'moonshot_m3_bombieri_lang'
mine = {}
for (m, T), a in allc.items():
    mine[(m, canon(T))] = (a['dimH'], a['dreg'])
ncmp = nbad = 0
seen_old = set()
for name in ('sd_scan_m345.txt', 'sd_scan_m6.txt', 'sd_scan_m7.txt', 'sd_scan_m8.txt'):
    f = old_dir / name
    if not f.exists():
        continue
    for line in f.read_text().splitlines():
        mo = re.match(r'm = (\d+), T = \{(.*)\} \(orbit of (\d+)\): d0 = (\d+), regular on V~: (\d+)', line)
        if not mo:
            continue
        m = int(mo.group(1))
        T = tuple(tuple(int(c) for c in t.split(',')) for t in re.findall(r'\(([-0-9,]+)\)', mo.group(2)))
        key = (m, canon(T))
        seen_old.add(key)
        if key in mine:
            ncmp += 1
            nbad += mine[key] != (int(mo.group(4)), int(mo.group(5)))
missing = [k for k, v in mine.items() if 3 <= k[0] <= 8 and v[0] > 0 and k not in seen_old]
out.append('E. Comparison per orbit with sd_scan_m345.txt, sd_scan_m6.txt, sd_scan_m7.txt, sd_scan_m8.txt (round 16; '
           'other code, prime 67108859, criterion nu >= m): %d orbits (m, T) with dim H > 0 there, compared here: '
           'same dim H and same regular dimension in %d; orbits with dim H > 0 here (3 <= m <= 8) and not listed '
           'there: %d' % (ncmp, ncmp - nbad, len(missing)))
ok &= nbad == 0 and not missing and ncmp > 0

body = 'Written by an AI model, not read by a person.\n' + '\n'.join(out) + '\n'
print(body, end='')
txt = HERE / 'ts_summary.txt'
if not ok:
    print('# DIFFERS')
elif not txt.exists():
    txt.write_text(body + '# matches\n')
    print('# matches')
else:
    print('# matches' if txt.read_text() == body + '# matches\n' else '# DIFFERS')
