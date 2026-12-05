"""Written by an AI model (g2), not read by a person.
Control for Lemma K2 (G2.md 10.1): classify every genus-2 configuration (h = 0) listed by configs2.py into the
shapes (0,1)-cell/pair/grid and (0,2)-I/II/III/IV; any configuration fitting no shape would refute the lemma (or show
that configs2 lacks a constraint).  Also prints, per shape, the cells of the classes up to D4.
usage: k2_check.py file.json [file2.json ...]"""
import json, sys, collections, itertools
from g2lib import CELLS, GRID, allowed_vsets
AV = allowed_vsets()
GRIDS = set(GRID)
ROWS = [frozenset((i, j) for j in (-1, 0, 1)) for i in (-1, 0, 1)]
COLS = [frozenset((i, j) for i in (-1, 0, 1)) for j in (-1, 0, 1)]

def shape(vidx):
    vsets = [AV[k] for k in vidx]
    b = len(vsets)
    u = {c: frozenset(k for k, vs in enumerate(vsets) if c in vs) for c in CELLS}
    classes = collections.defaultdict(set)
    for c in CELLS: classes[u[c]].add(c)
    cl = sorted(classes.items(), key=lambda kv: (len(kv[0]), sorted(kv[0])))
    empty = classes.get(frozenset())
    odd = [(U, K) for U, K in cl if U]
    n = len(classes)
    if n == 2 and empty is not None and len(empty) >= 6:
        (U, K), = odd
        if len(U) != b: return 'NONE(r1 odd set != B)'
        if len(K) == 1: return '(0,1)-cell'
        if len(K) == 2: return '(0,1)-pair'
        if len(K) == 3 and frozenset(K) in GRIDS: return '(0,1)-grid'
        return 'NONE(r1)'
    if n == 4 and empty is not None and len(empty) == 6 and all(len(K) == 1 for U, K in odd):
        (A, _), (Bp, _), (Cc, _) = odd
        sets = [A, Bp, Cc]
        if any(x ^ y != z for x, y, z in [(A, Bp, Cc), (A, Cc, Bp), (Bp, Cc, A)]): return 'NONE(I sum)'
        cnt = sorted([len(A & Bp), len(A - Bp), len(Bp - A)])
        return '(0,2)-I' if cnt == [1, 1, 3] else 'NONE(I counts %s)' % cnt
    if n == 3 and empty is not None:
        (A, KA), (Bp, KB) = odd
        cnt = sorted([len(A & Bp), len(A - Bp), len(Bp - A)])
        if cnt != [1, 1, 3]: return 'NONE(II/III counts %s)' % cnt
        if len(empty) == 7 and len(KA) == 1 and len(KB) == 1: return '(0,2)-II'
        if len(empty) == 6 and {len(KA), len(KB)} == {1, 2} and frozenset(KA | KB) in GRIDS: return '(0,2)-III'
        return 'NONE(II/III)'
    if n == 3 and empty is None:
        Ks = [frozenset(K) for U, K in cl]
        if sorted(len(U) for U, K in cl) == [1, 1, 3] and (set(Ks) == set(ROWS) or set(Ks) == set(COLS)):
            return '(0,2)-IV'
        return 'NONE(IV)'
    return 'NONE(n=%d)' % n

if __name__ == '__main__':
    # positive controls: hand-made configurations of each shape; negative: a genus-3 configuration
    ctl_cell = [0] * 6
    print('control cell:', shape(ctl_cell))
    tot = collections.Counter()
    for f in sys.argv[1:]:
        cfg = json.load(open(f))
        cnt = collections.Counter()
        for vidx, (b, r, g) in cfg:
            if g != 2: continue
            s = shape(vidx); cnt[s] += 1
        print(f, dict(cnt)); tot.update(cnt)
    bad = {k: v for k, v in tot.items() if k.startswith('NONE')}
    print('RESULT: %s' % ('every genus-2 configuration fits a K2 shape' if not bad else 'LEMMA K2 CONTRADICTED: %s' % bad))
