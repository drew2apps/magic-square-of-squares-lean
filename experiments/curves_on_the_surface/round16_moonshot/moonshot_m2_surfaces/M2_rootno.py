"""Written by an AI model, not read by a person.

M2_rootno.py: analysis of the root numbers of the 17 live routes (data: M2_rootno_data_r<RMAX>.jsonl, written by
M2_rootno_data.py).  Run from the repository root:

    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_rootno.py 190 > .../M2_rootno_r190.txt
    python3 -I experiments/research-pairing/moonshot_m2_surfaces/M2_rootno.py 800 > .../M2_rootno_r800.txt

Parts:
  A. the square-type ratios with m <= 30000 among the pairs (count must be 5,356 when RMAX >= 190);
  B. the closed form for the Frey curve and its twist: w = (-1)^(om(alpha) + om1(beta) + om(k)), and w_2 = -1;
  C. the local root number at 2 of each route as a function of (r, s) modulo 2^j: the least j <= 7 that works on
     the data;
  D. the complete formula w = -w_2(table) * (product of the odd local root numbers) tested on 2,000 pairs that were
     not used to build the tables;
  E. the F_2-affine relations between the 17 root numbers; the residual set (all 17 equal to -1); the same for the
     four square-type routes only and for the Frey pair only;
  F. congruence classes: on how many populated classes of (r, s) modulo M the root number of the Frey curve, and
     the residual indicator, are constant.
Pure Python (no PARI).  Deterministic.  Reads M2_rootno_data_r<RMAX>.jsonl, or the same file gzipped (.jsonl.gz).
"""
import sys
import json
from pathlib import Path
from collections import Counter, defaultdict
HERE = Path(__file__).resolve().parent
RMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 190
LIVE = ['sq:1356:+', 'sq:1356:-', 'sq:+14:+', 'sq:+23:-',
        'tw:1235:0:-', 'tw:1346:0:-', 'tw:1236:0:-', 'tw:1345:0:-', 'tw:1356:0:-',
        'tw:+15:0:-', 'tw:+45:0:-', 'tw:+16:0:-', 'tw:+46:0:-', 'tw:+25:0:-', 'tw:+35:0:-', 'tw:+26:0:-', 'tw:+36:0:-']
_f = HERE / ('M2_rootno_data_r%d.jsonl' % RMAX)
if _f.exists():
    rows = [json.loads(l) for l in _f.read_text().splitlines()]
else:                                    # the larger data file is stored compressed (gzip of the script's output)
    import gzip
    rows = [json.loads(l) for l in gzip.open(str(_f) + '.gz', 'rt').read().splitlines()]
ok = True
NR = len(LIVE)
print('# pairs (r, s), r > s > 0 coprime of opposite parity, r <= %d: %d; routes: %d' % (RMAX, len(rows), NR))


def ratio(r, s):
    m, n = r * r - s * s, 2 * r * s
    return max(m, n), min(m, n)


# A
small = [x for x in rows if ratio(x['r'], x['s'])[0] <= 30000]
print('# A. square-type ratios with m <= 30000: %d (expected 5356 when RMAX >= 190)' % len(small))
if RMAX >= 190:
    ok = ok and len(small) == 5356

# B
badB = 0; w2bad = 0
for x in rows:
    oa, oa1, ob, ob1, okk = x['om']
    f1 = (-1) ** (oa + ob1 + okk); f2 = (-1) ** (ob + oa1 + okk)
    if (x['w'][0] == '+') != (f1 == 1) or (x['w'][1] == '+') != (f2 == 1):
        badB += 1
    if x['w2'][0] != '-' or x['w2'][1] != '-':
        w2bad += 1
print('# B. Frey closed form w(E(a,b)) = (-1)^(om(a)+om1(b)+om(k)), w(E(b,a)) = (-1)^(om(b)+om1(a)+om(k)): failures %d of %d pairs; w_2 = -1 on both: failures %d' % (badB, len(rows), w2bad))
ok = ok and badB == 0 and w2bad == 0

# C
print('# C. w_2 of each route as a function of (r, s) mod 2^j (least j <= 7 consistent with the data; "classes" = populated classes; "-1 classes" = classes with w_2 = -1)')
tables = {}
for i, nm in enumerate(LIVE):
    found = None
    for j in range(1, 8):
        M = 1 << j; d = {}; cons = True
        for x in rows:
            key = (x['r'] % M, x['s'] % M)
            v = x['w2'][i]
            if d.setdefault(key, v) != v:
                cons = False; break
        if cons:
            found = (j, d); break
    if found:
        j, d = found
        tables[i] = (j, d)
        vals = Counter(d.values())
        print('%-13s j = %d, classes %d, w_2 = -1 on %d, +1 on %d' % (nm, j, len(d), vals['-'], vals['+']))
    else:
        # second rule: rs = 2^v u (u odd); key (v mod 2, u mod 8)
        d = {}; cons = True
        for x in rows:
            n_ = x['r'] * x['s']; v_ = 0
            while n_ % 2 == 0:
                n_ //= 2; v_ += 1
            pred = '-' if (v_ % 2 == 0 or n_ % 8 in (1, 7)) else '+'
            if pred != x['w2'][i]:
                cons = False; break
        if cons:
            tables[i] = ('rule', None)
            print('%-13s not a function of (r, s) mod 128; w_2 = -(2/u)^v with rs = 2^v u, u odd: holds on all %d pairs' % (nm, len(rows)))
        else:
            print('%-13s no rule found' % nm)
            ok = False

# D: tables from the pairs with index % 3 != 0, test on the first 2000 pairs with index % 3 == 0
test = [x for k, x in enumerate(rows) if k % 3 == 0][:2000]
train = [x for k, x in enumerate(rows) if k % 3 != 0]
agree = 0; total = 0; missing = 0
for i in range(NR):
    if i not in tables:
        continue
    j = tables[i][0]; d = {}
    M = (1 << j) if j != 'rule' else None
    for x in train:
        if M:
            d[(x['r'] % M, x['s'] % M)] = x['w2'][i]
    for x in test:
        if M:
            key = (x['r'] % M, x['s'] % M)
            if key not in d:
                missing += 1; continue
            w2 = 1 if d[key] == '+' else -1
        else:
            n_ = x['r'] * x['s']; v_ = 0
            while n_ % 2 == 0:
                n_ //= 2; v_ += 1
            w2 = -1 if (v_ % 2 == 0 or n_ % 8 in (1, 7)) else 1
        wo = 1 if x['wodd'][i] == '+' else -1
        total += 1
        agree += ((-w2 * wo) == (1 if x['w'][i] == '+' else -1))
print('# D. formula w = -w_2(table from the other pairs) * prod_{p odd} w_p(own formula) against PARI ellrootno: %d pairs x %d routes: agree %d of %d (classes absent from the training part: %d)' % (len(test), NR, agree, total, missing))
ok = ok and agree == total


# E
def bits(x):
    return [1 if c == '-' else 0 for c in x['w']]


def affine_rank(vectors):
    """Rank over F_2 of the vectors (1, b_1, ..., b_n): n + 1 - (number of affine relations)."""
    basis = {}
    for v in vectors:
        x = 1
        for b in v:
            x = (x << 1) | b
        while x:
            hb = x.bit_length() - 1
            if hb in basis:
                x ^= basis[hb]
            else:
                basis[hb] = x; break
    return len(basis)


def relations(vectors, n):
    """All affine relations sum_{i in I} b_i = c that hold on every vector, as a basis (bitmask over columns, c)."""
    # columns as bit-vectors over the samples, with the constant column
    cols = []
    for i in range(n + 1):
        cols.append(0)
    for k, v in enumerate(vectors):
        cols[0] |= 1 << k
        for i, b in enumerate(v):
            if b:
                cols[i + 1] |= 1 << k
    # Gaussian elimination on the columns, tracking combinations
    piv = {}; rels = []
    for i, c in enumerate(cols):
        comb = 1 << i
        while c:
            hb = c.bit_length() - 1
            if hb in piv:
                pc, pcomb = piv[hb]; c ^= pc; comb ^= pcomb
            else:
                piv[hb] = (c, comb); break
        if c == 0:
            rels.append(comb)
    return rels


tws = [x for x in rows if x['r'] ** 2 + 2 * x['r'] * x['s'] - x['s'] ** 2 <= 30000]     # twice-square ratio (b, |a|), b <= 30000
for label, data in (('square-type ratios with m <= 30000 (%d ratios)' % len(small), small),
                    ('twice-square ratios (b, |a|) with b <= 30000 (%d ratios)' % len(tws), tws),
                    ('all pairs r <= %d (%d)' % (RMAX, len(rows)), rows)):
    V = [bits(x) for x in data]
    rk = affine_rank(V)
    rels = relations(V, NR)
    print('# E. %s: affine F_2-rank of (1, the 17 signs) = %d of 18; relations: %d' % (label, rk, len(rels)))
    for comb in rels:
        I = [LIVE[i - 1] for i in range(1, NR + 1) if (comb >> i) & 1]
        print('#    relation: product of w over {%s} = %s on every pair' % (', '.join(I), '-1' if (len(I) + (comb & 1)) % 2 else '+1'))
    nplus = Counter(NR - sum(v) for v in V)
    print('#    number of routes with w = +1 -> number of pairs: %s' % dict(sorted(nplus.items())))
    res = [x for x, v in zip(data, V) if sum(v) == NR]
    res4 = sum(1 for v in V if sum(v[:4]) == 4)
    res2 = sum(1 for v in V if sum(v[:2]) == 2)
    res13 = sum(1 for v in V if sum(v[4:]) == 13)
    print('#    residual (all 17 routes have w = -1): %d of %d = %.5f%%; expected for 16 independent fair signs (17 signs, one relation): %.2f' % (len(res), len(data), 100.0 * len(res) / len(data), len(data) / 2.0 ** 16))
    print('#    both Frey curves w = -1: %d (%.2f%%); all four square-type routes w = -1: %d (%.2f%%); all 13 twice-square-only routes w = -1: %d (%.3f%%)' % (
        res2, 100.0 * res2 / len(data), res4, 100.0 * res4 / len(data), res13, 100.0 * res13 / len(data)))
    print('#    residual pairs (r, s) -> ratio: %s' % [((x['r'], x['s']), ratio(x['r'], x['s'])) for x in res[:60]])
    allplus = sum(1 for v in V if sum(v) == 0)
    print('#    pairs with all 17 root numbers +1: %d' % allplus)
    # pairwise correlations: the largest |E[w_i w_j]|
    best = []
    n = len(V)
    for i in range(NR):
        for j in range(i + 1, NR):
            c = sum(1 if v[i] == v[j] else -1 for v in V) / n
            best.append((abs(c), c, LIVE[i], LIVE[j]))
    best.sort(reverse=True)
    print('#    largest pairwise correlations E[w_i w_j]: %s' % ['%s,%s: %.3f' % (a, b, c) for _, c, a, b in best[:5]])
    means = [1 - 2 * sum(v[i] for v in V) / n for i in range(NR)]
    print('#    mean of w per route: %s' % ' '.join('%.3f' % mu for mu in means))
    # distribution of the number of +1 against the binomial(17, 1/2)
    from math import comb as C
    # model: 5 free fair signs and 12 fair signs with an even number of -1 (the relation), independent
    model = {}
    for j5 in range(6):
        for j12 in range(0, 13, 2):
            model[j5 + j12] = model.get(j5 + j12, 0.0) + C(5, j5) / 32.0 * C(12, j12) / 2048.0
    print('#    model (5 free fair signs, 12 fair signs with product +1) expectation for the same table: %s' % {j: round(n * model.get(j, 0.0), 1) for j in range(NR + 1)})
    chi = sum((nplus.get(j, 0) - n * model[j]) ** 2 / (n * model[j]) for j in model if n * model[j] >= 5)
    print('#    chi-square against the model over the cells with expectation >= 5: %.1f on %d cells' % (chi, sum(1 for j in model if n * model[j] >= 5)))
    low = sum(c for j, c in nplus.items() if j <= 2)
    print('#    pairs with at most 2 routes of root number +1: %d (model: %.1f)' % (low, n * sum(model.get(j, 0.0) for j in range(3))))

# F
print('# F. congruence classes of (r, s) modulo M (classes with at least MINC pairs, MINC = 8 for RMAX < 300, else 30): on how many is w constant')
for M in (4, 8, 16, 32, 3, 5, 7, 15, 21, 35, 105, 24, 40, 56, 120):
    cls = defaultdict(list)
    for x in rows:
        cls[(x['r'] % M, x['s'] % M)].append(x)
    pop = {k: v for k, v in cls.items() if len(v) >= (8 if RMAX < 300 else 30)}
    cF = sum(1 for v in pop.values() if len({x['w'][0] for x in v}) == 1)
    cF2 = sum(1 for v in pop.values() if len({x['w'][1] for x in v}) == 1)
    cany = 0; call = 0
    for i in range(NR):
        cany += sum(1 for v in pop.values() if len({x['w'][i] for x in v}) == 1)
    cres = sum(1 for v in pop.values() if all(('+' in x['w']) for x in v))
    print('M = %3d: populated classes %4d; w(Frey) constant on %d; w(Frey twist) constant on %d; (route, class) pairs with constant w: %d of %d; classes containing no residual pair: %d' % (
        M, len(pop), cF, cF2, cany, NR * len(pop), cres))
    if M in (4, 8, 16, 3, 5, 7):
        ok = ok and cF == 0 and cF2 == 0
print('# matches' if ok else '# DIFFERS')
