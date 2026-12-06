# reviewer r3: independent enumeration of the configurations of G2.md sec. 4.1 (rational Gamma, degree d), by a
# depth-first search over multisets of odd-point types with span pruning (different algorithm from enum_configs.py).
import sys, itertools
from fractions import Fraction
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
CI = {c: n for n, c in enumerate(CELLS)}
FULL = (1 << 9) - 1
def collinear(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0]) == 0
PROGS = [frozenset(S) for S in itertools.combinations(CELLS, 3) if collinear(*S)]
assert len(PROGS) == 8
mask = lambda S: sum(1 << CI[c] for c in S)
TYPES = [mask([c]) for c in CELLS] + [mask(S) for S in itertools.combinations(CELLS, 2)] + [mask(P) for P in PROGS]
assert len(TYPES) == 53
# special points: intersection of the lines of a type with >= 2 cells
def line(c): return (1, c[0], c[1])
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def norm(p):
    p = [Fraction(x) for x in p]; piv = next(x for x in p if x != 0); return tuple(x / piv for x in p)
def cells_of(m): return [CELLS[n] for n in range(9) if m >> n & 1]
def spt(m):
    cs = cells_of(m); return norm(cross(line(cs[0]), line(cs[1])))
SPECIAL = sorted({spt(m) for m in TYPES if bin(m).count('1') >= 2})
assert len(SPECIAL) == 20
LINES = {norm(cross(p, q)) for p, q in itertools.combinations(SPECIAL, 2)}
CELLLINES = {norm(line(c)) for c in CELLS}
assert len(LINES) == 69 and CELLLINES <= LINES
NLINES = [L for L in LINES if L not in CELLLINES]
assert len(NLINES) == 60
def on(L, p): return sum(a*b for a, b in zip(L, p)) == 0
SYM = []
for s in (1, -1):
    for t in (1, -1):
        for w in (0, 1):
            f = (lambda c, s=s, t=t, w=w: (s*c[1], t*c[0]) if w else (s*c[0], t*c[1]))
            SYM.append([CI[f(c)] for c in CELLS])
def act(g, m): return sum(1 << g[n] for n in range(9) if m >> n & 1)
def canon(ms): return min(tuple(sorted(act(g, m) for m in ms)) for g in SYM)
TARGET = {(5, 2): 2, (6, 1): 2, (5, 3): 3, (6, 2): 3, (8, 1): 3, (7, 2): 4, (10, 1): 4}
def reduce(v, basis):
    for bv in basis: v = min(v, v ^ bv)
    return v
def check(ms, d):
    b = len(ms)
    u = [frozenset(n for n, m in enumerate(ms) if m >> c & 1) for c in range(9)]
    # affine rank of the columns u_c
    vec = [sum(1 << n for n in uc) for uc in u]
    basis = []
    for v in vec[1:]:
        v = reduce(v ^ vec[0], basis)
        if v: basis.append(v)
    r = len(basis)
    if (b, r) not in TARGET: return None
    # N1
    if any(len(uc) > d or (len(uc) - d) % 2 for uc in u): return None
    # N2
    for c in range(9):
        extra = 0
        for m in ms:
            if bin(m).count('1') == 2 and any(mask(P) == m | (1 << c) for P in PROGS) and not m >> c & 1:
                extra += 1
        if len(u[c]) + 2*extra > d: return None
    # N3 (even d >= 4)
    if d >= 4 and d % 2 == 0 and sum(1 for uc in u if not uc) > 2**(d//2): return None
    base = (b, r, TARGET[(b, r)])
    # N5
    ok5 = True
    classes = {}
    for c in range(9): classes.setdefault(u[c], []).append(c)
    for uu, cl in classes.items():
        k = len(uu)
        if len(cl) >= 2 and k > d - 2: ok5 = False
        if uu and len(cl) >= 4: ok5 = False
        if uu and len(cl) == 3 and mask([CELLS[c] for c in cl]) not in [mask(P) for P in PROGS]: ok5 = False
        for P in PROGS:
            if all(CI[c] in cl for c in P) and k > d - 4: ok5 = False
    # N6
    ok6 = True
    multi = [spt(m) for m in ms if bin(m).count('1') >= 2]
    for L in NLINES:
        if sum(1 for p in multi if on(L, p)) > d: ok6 = False
    # N7
    from collections import Counter
    ok7 = sum(n*(n-1)//2 for n in Counter(multi).values()) <= (d-1)*(d-2)//2
    return base, ok5, ok6, ok7
def enumerate_d(d):
    found = {}
    def rec(start, ms, sizes, basis):
        b = len(ms)
        if b in (5, 6, 7, 8, 10):
            res = check(ms, d)
            if res is not None:
                key = canon(ms)
                found.setdefault(key, res)
        if b == 10: return
        for ti in range(start, len(TYPES)):
            m = TYPES[ti]
            ns = list(sizes)
            bad = False
            for c in range(9):
                if m >> c & 1:
                    ns[c] += 1
                    if ns[c] > d: bad = True
            if bad: continue
            v = reduce(m, basis)
            nb = basis + [v] if v else basis
            if len(nb) > 4: continue          # dim(span(types) + <1>) = r + 1 <= 4
            rec(ti, ms + [m], ns, nb)
    rec(0, [], [0]*9, [FULL])
    return found
for d in [int(x) for x in sys.argv[1:]]:
    f = enumerate_d(d)
    from collections import Counter
    n13 = len(f); all7 = [k for k, v in f.items() if v[1] and v[2] and v[3]]
    only5 = [k for k, v in f.items() if v[1]]
    print("d=%d: N1-N3: %d %s; N1-N3+N5: %d; N1-N7: %d %s" % (d, n13, dict(Counter(v[0] for v in f.values())),
          len(only5), len(all7), dict(Counter(f[k][0] for k in all7))), flush=True)
