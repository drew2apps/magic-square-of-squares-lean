# REV-LR78 (AI referee): independent recount of the 60 rows. Reads files as data only.
import re, sys, glob, math, collections
INT26 = sys.argv[1]; LR = sys.argv[2]
hc = open(INT26 + '/lean_rank/LeanRank/HeadlineCensus.lean').read()
blk = hc[hc.index('def computationOnly192'):]
blk = blk[:blk.index(']')+1]
co192 = [tuple(map(int, t)) for t in re.findall(r'\((\d+),\s*(\d+)\)', blk)]
print('computationOnly192:', len(co192), 'distinct', len(set(co192)))
rows = collections.defaultdict(list)
for line in open(INT26 + '/scripts/census/g1_full/closing_curves_192.tsv'):
    if line.startswith('#') or line.startswith('row\t'): continue
    f = line.rstrip('\n').split('\t')
    rows[(int(f[1]), int(f[2]))].append((f[3], f[4], f[5], f[6], f[8]))
print('tsv pairs:', len(rows), ' equal to co192 set:', set(rows) == set(co192))
meth = collections.Counter()
for k, v in rows.items():
    meth[tuple(sorted(set(x[0] for x in v)))] += 1
print('methods per pair:', dict(meth))
rank0 = {k for k, v in rows.items() if any(x[0].startswith('rank 0') for x in v)}
rank0_ell = {k for k, v in rows.items() if any(x[0] == 'rank 0 (ellrank)' for x in v)}
rank0_L = {k for k, v in rows.items() if any(x[0] == 'rank 0 (L-value)' for x in v)}
print('rank0 pairs', len(rank0), 'ellrank', len(rank0_ell), 'L-value', len(rank0_L), 'both', len(rank0_ell & rank0_L))
# ratios of the batches
rat = []
for B in range(1, 12):
    s = open(f'{LR}/lean/LeanRank/QF78/Rows{B}.lean').read()
    m = re.search(r'def ratios : List \(ℤ × ℤ\) := \[(.*?)\]\n', s)
    rat += [tuple(map(int, t)) for t in re.findall(r'\((\d+),\s*(\d+)\)', m.group(1))]
print('ratiosQF78', len(rat), 'distinct', len(set(rat)))
cen = [r for r in rat if r[0] <= 1000]; big = [r for r in rat if r[0] > 1000]
print('m<=1000:', len(cen), ' m>1000:', len(big), sorted(big))
print('all coprime 0<n<m:', all(0 < n < m and math.gcd(m, n) == 1 for m, n in rat))
print('census in co192:', all(r in set(co192) for r in cen), ' in rank0 ellrank:', all(r in rank0_ell for r in cen),
      ' any in L-value:', [r for r in cen if r in rank0_L])
print('rank0 ellrank pairs not in batches:', sorted(rank0_ell - set(cen)))
print('rank0 L-value pairs:', sorted(rank0_L))
# classes proved: from C files' final theorem curves and Rows finrank statements
def partner(m, n):
    a, b = m + n, m - n; g = math.gcd(a, b); return (a // g, b // g)
cls = {}
for B in range(1, 12):
    s = open(f'{LR}/lean/LeanRank/QF78/Rows{B}.lean').read()
    for mm, nn, e2, e3 in re.findall(r'theorem finrank_(\d+)_(\d+) : Module\.finrank ℤ \(curve \((-?\d+)\) \((-?\d+)\)\)\.Point = 0', s):
        cls[(int(mm), int(nn))] = (int(e2), int(e3), B)
print('classes with finrank on curve(-m^4,-n^4):', len(cls))
bad = [(k, v) for k, v in cls.items() if (v[0], v[1]) != (-k[0]**4, -k[1]**4)]
print('class curve mismatches:', bad)
# match each census ratio to a class
tsvrun = {}
for k, v in rows.items():
    for x in v:
        if x[0] == 'rank 0 (ellrank)': tsvrun.setdefault(k, set()).add(x[1])
nomatch = []; via = collections.Counter()
for r in cen:
    p = partner(*r)
    if r in cls: via['direct'] += 1; c = r
    elif p in cls: via['partner'] += 1; c = p
    else: nomatch.append(r); continue
    run = f'{c[0]},{c[1]}'
    if run not in tsvrun.get(r, set()): print('TSV run differs for', r, '->', c, tsvrun.get(r))
print('via', dict(via), 'unmatched', nomatch)
# which batch excludes which ratio, and is it a ratio of its own batch's class or partner
for r in big:
    print('big', r, 'class' if r in cls else ('partner-of-class' if partner(*r) in cls else 'NONE'))
# classes used by no census ratio
used = {r if r in cls else partner(*r) for r in cen}
print('classes not used by a census ratio:', sorted(set(cls) - used))
print('36 classes:', sorted(cls))
