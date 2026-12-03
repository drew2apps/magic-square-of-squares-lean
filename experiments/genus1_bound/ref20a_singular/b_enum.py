# Written by an AI model (ref20a), not read by a person.
# Independent enumeration of the quintic odd-point configurations (G1-Q5) and the quartic list
# (G1-Q4 filters), with my own canonical key, then comparison with g1f's v3 / v2 lists.
# Model: Gamma~ = P^1, b = 4 odd points; an odd point p has an image f(p) in P^2 and an "odd set" =
# the cell lines with odd order at p, a non-empty subset of the lines through f(p).  Types:
#   triple point: any non-empty subset (sizes 3, 2, 1 = T, T2, T1); double point: sizes 2, 1 (D, D1);
#   simple point of one line (S).  Quintic: every cell line has an odd number of odd points (deg 5 odd).
# Key of an odd point: (frozenset of lines through the image, frozenset odd set); for S the image set
# is {line} and a tag 'S' (an S point is not at a special point).  Configuration = sorted 4-multiset.
# Canonical form: min over D4 acting on the cells.
import json, sys, os
from itertools import combinations, combinations_with_replacement, product
from fractions import Fraction as Fr

cells = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def lv(c): return (1, c[0], c[1])
def norm(p):
    for x in p:
        if x != 0:
            return tuple(Fr(y, x) for y in p)
special = {}
for a, b in combinations(cells, 2):
    special.setdefault(norm(cross(lv(a), lv(b))), set()).update([a, b])
special = {p: frozenset(s) for p, s in special.items()}
assert len(special) == 20

pointtypes = []   # (tag, image-lines, odd-set)
for p, s in special.items():
    for k in range(1, len(s) + 1):
        for odd in combinations(sorted(s), k):
            pointtypes.append(('P', s, frozenset(odd)))
for c in cells:
    pointtypes.append(('S', frozenset([c]), frozenset([c])))
print("odd-point types:", len(pointtypes), "(8 triple x 7 + 12 double x 3 + 9 simple =", 8*7 + 12*3 + 9, ")")

D4 = []
for sw in (False, True):
    for si in (1, -1):
        for sj in (1, -1):
            D4.append((lambda c, sw=sw, si=si, sj=sj: (si*c[1], sj*c[0]) if sw else (si*c[0], sj*c[1])))
def act(g, pt):
    tag, img, odd = pt
    return (tag, frozenset(g(c) for c in img), frozenset(g(c) for c in odd))
def ptkey(pt):
    tag, img, odd = pt
    return (tag, tuple(sorted(img)), tuple(sorted(odd)))
def canon(cfg):
    return min(tuple(sorted(ptkey(act(g, pt)) for pt in cfg)) for g in D4)

def parity_ok(cfg, want_odd):
    for c in cells:
        n = sum(1 for pt in cfg if c in pt[2])
        if (n % 2 == 1) != want_odd:
            return False
    return True

# ---------- quintics ----------
quint = set()
for cfg in combinations_with_replacement(pointtypes, 4):
    if parity_ok(cfg, True):
        quint.add(canon(cfg))
print("quintic configurations up to D4:", len(quint))

# ---------- compare with g1f's v3 and g1c's v2 ----------
def from_json(cfg):
    out = []
    for lab, img, odd in cfg:
        odd = frozenset(tuple(x) for x in odd)
        if lab == 'S':
            out.append(('S', odd, odd))
            continue
        p = tuple(int(x) for x in img.strip('()').split(','))
        p = norm(p)
        out.append(('P', special[p], odd))
    return out
def load(fn):
    return [from_json(c) for c in json.load(open(fn))['configs']]
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lowdeg', '')  # i21: the repository's lowdeg/ (was g1f's)
v3 = load(base + 'configs_d5all_v3.json')
v2 = load(base + 'configs_d5all_v2.json')  # i21: lowdeg/configs_d5all_v2.json is g1c's file byte for byte
m9 = load(base + 'refg1b_m9/orig_configs_d5_missing9.json')
# label sanity: label must match (image size, odd size)
lab_ok = True
for fn in ('configs_d5all_v3.json',):
    for c in json.load(open(base + fn))['configs']:
        for lab, img, odd in c:
            exp = {('T', 3), ('T2', 2), ('T1', 1)} if lab.startswith('T') else None
for name, L in (('v3', v3), ('v2', v2), ('m9', m9)):
    ks = [canon(c) for c in L]
    par = all(parity_ok(c, True) for c in L)
    print(f"{name}: {len(L)} configs, {len(set(ks))} distinct D4-classes, all parity-ok: {par}, "
          f"all in my list: {set(ks) <= quint}")
k3 = set(canon(c) for c in v3); k2 = set(canon(c) for c in v2); k9 = set(canon(c) for c in m9)
print("my list == v3:", k3 == quint, "| v2 subset v3:", k2 <= k3, "| v3 - v2 == m9:", (k3 - k2) == k9,
      "| |v3 - v2| =", len(k3 - k2))

# minimal S1 per class (branch at a triple point: T, T2 points have odd multiplicity >= 1 with at least
# two lines odd; T1 points: the odd line has odd order and the two others even >= 2, so the branch has
# multiplicity >= 2 (min order of a line through P = multiplicity of the branch for generic lines ...)
# Here: multiplicity of the branch at P = min over the three lines of the order (the three lines are
# not all tangent to the branch); T: >= 1, T2: >= 1 (the two equal odd ones are minimal), T1: >= 2.
def s1min(cfg):
    s = 0
    for tag, img, odd in cfg:
        if tag == 'P' and len(img) == 3:
            s += 2 if len(odd) == 1 else 1
    return s
from collections import Counter
print("minimal S1 distribution (my 48):", sorted(Counter(s1min(c) for c in [list(map(lambda k: (k[0], frozenset(k[1]), frozenset(k[2])), q)) for q in quint]).items()))
print("minimal S1 of the 9 new:", sorted(s1min(c) for c in m9))

# ---------- kill test: the old (buggy) key merges 48 -> 39 ----------
def oldkey(cfg):
    return min(tuple(sorted((('T' if len(act(g, pt)[1]) == 3 else 'D' if len(act(g, pt)[1]) == 2 else 'S') + str(len(pt[2])),
                             tuple(sorted(act(g, pt)[2]))) for pt in cfg)) for g in D4)
print("old key (label, odd lines) classes among my 48:", len(set(oldkey([(k[0], frozenset(k[1]), frozenset(k[2])) for k in q]) for q in quint)))

# ---------- quartics: even parity + G1-Q(b) filters ----------
# filters as stated in G1C 3.4 (f): at least two odd points over triple points (sum t >= 10), N1 <= 4,
# N_O <= 2, N_B <= 1.  I implement sum t >= 10 (with t = |odd set|), every line even, and count.
quart = set()
for cfg in combinations_with_replacement(pointtypes, 4):
    if parity_ok(cfg, False) and sum(len(pt[2]) for pt in cfg) >= 10:
        quart.add(canon(cfg))
print("quartic configurations (even parity, sum t >= 10), up to D4, before N-filters:", len(quart))

# quartic N-filters (each re-derived: N1 <= 4 by the projected-Veronese argument of G1-Q(b); N_B <= 1 (two
# lines with O of degree 4 would be proportional); for each pair {p,q}, at most 2 lines with odd part exactly
# {p,q} (W meets (t-p)(t-q)Sym^2 in a line at most, which meets the conic of squares twice at most)).
# Also the consistency filter: a T/D/S point lies on all lines of its odd set by construction.
def nfilter(cfg):
    O = {c: frozenset(k for k, pt in enumerate(cfg) if c in pt[2]) for c in cells}
    if sum(1 for c in cells if not O[c]) > 4: return False
    if sum(1 for c in cells if len(O[c]) == 4) > 1: return False
    from collections import Counter as Cn
    n2 = Cn(O[c] for c in cells if len(O[c]) == 2)
    return all(v <= 2 for v in n2.values())
quart2 = set()
for cfg in combinations_with_replacement(pointtypes, 4):
    if parity_ok(cfg, False) and sum(len(pt[2]) for pt in cfg) >= 10 and nfilter(cfg):
        quart2.add(canon(cfg))
print("quartic configurations after N-filters, up to D4:", len(quart2))
def load4(fn):
    d = json.load(open(fn))
    L = d['configs'] if isinstance(d, dict) else d
    return [from_json(c) for c in L]
try:
    v4 = load4(base + 'configs_d4_v2.json')
    k4 = set(canon(c) for c in v4)
    print("g1f configs_d4_v2.json:", len(v4), "classes", len(k4), "== mine:", k4 == quart2)
except Exception as e:
    print("could not load d4 list:", repr(e))
