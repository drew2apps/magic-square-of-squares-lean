"""Written by an AI model (z50), not read by a person.

z50 task 4: one-to-one bookkeeping of round 14's cone closures against z49's combined residual list.
Reads (read only): pub16 reviews/checks/z49/residual_k6_l6_combined_z49.txt,
                   experiments/seven_squares/seven_cone_residual/{residual_k6_l6_round14.txt, closed_round14.txt}
"""
import re, sys
from collections import Counter

print("Written by an AI model (z50), not read by a person.")
import os
R = os.environ.get('Z50_REPO', os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))) + '/experiments/'   # (integrator I16c: default = the repository holding this file)
z49 = R + '../reviews/checks/z49/residual_k6_l6_combined_z49.txt'
r14 = R + 'seven_squares/seven_cone_residual/residual_k6_l6_round14.txt'
c14 = R + 'seven_squares/seven_cone_residual/closed_round14.txt'

vec = re.compile(r'\((-?\d+), (-?\d+)\)')
pat = re.compile(r'\((1), (-?1), (-?1)\)')

def parse_support(line):
    parts = line.split('|')
    k, l = map(int, parts[0].split())
    sup = tuple(tuple(map(int, m)) for m in vec.findall(parts[1]))
    assert len(sup) == 3
    return k, l, sup, parts

def canon(sup):
    """support modulo sign of each vector and sigma <-> sigmabar (beta -> -beta), as a frozenset"""
    def norm(v):
        a, b = v
        if a < 0 or (a == 0 and b < 0):
            a, b = -a, -b
        return (a, b)
    s1 = frozenset(norm(v) for v in sup)
    s2 = frozenset(norm((a, -b)) for a, b in sup)
    return min(sorted(s1), sorted(s2))

A = {}   # z49 open: (k,l,sup) -> set of patterns
for line in open(z49):
    if not re.match(r'^\d+ \d+ \|', line):
        continue
    k, l, sup, parts = parse_support(line)
    pats = set(tuple(map(int, m)) for m in pat.findall(parts[3]))
    A[(k, l, sup)] = pats
B_open, B_other = {}, {}
for line in open(r14):
    if not re.match(r'^\d+ \d+ \|', line):
        continue
    k, l, sup, parts = parse_support(line)
    st = parts[-1]
    items = re.findall(r'\((1, -?1, -?1)\):([^;]*)', st)
    opn = set()
    for ps, s in items:
        ps = tuple(map(int, ps.split(', ')))
        if s.strip().startswith('OPEN'):
            opn.add(ps)
    B_open[(k, l, sup)] = opn
C7H = {}
for line in open(c14):
    if not re.match(r'^\d+ \d+ \|', line):
        continue
    k, l, sup, parts = parse_support(line)
    st = parts[-1]
    items = re.findall(r'\((1, -?1, -?1)\):([^;]*)', st)
    cl = set()
    for ps, s in items:
        ps = tuple(map(int, ps.split(', ')))
        if '7H-' in s:
            cl.add(ps)
    if cl:
        C7H[(k, l, sup)] = (cl, re.findall(r'7H-[DS]-\d', st))

nA = sum(len(v) for v in A.values())
nB = sum(len(v) for v in B_open.values() if v)
nC = sum(len(v[0]) for v in C7H.values())
print(f"z49 combined: {len(A)} supports, {nA} sign patterns")
print(f"round 14 residual: {sum(1 for v in B_open.values() if v)} supports with an OPEN pattern, {nB} OPEN patterns")
print(f"round 14 closed by 7H-D / 7H-S: {len(C7H)} supports, {nC} patterns: " +
      "; ".join(f"{k} {l} {sup} {sorted(set(ids))}" for (k, l, sup), (cl, ids) in sorted(C7H.items())))
SA = set((key, p) for key, ps in A.items() for p in ps)
SB = set((key, p) for key, ps in B_open.items() for p in ps)
SC = set((key, p) for key, (ps, _) in C7H.items() for p in ps)
print(f"open(z49) == open(r14) + closed(7H): {SA == (SB | SC)};  open(r14) & closed(7H) empty: {not (SB & SC)}")
print(f"  in z49 but not accounted: {sorted(SA - (SB | SC))}")
print(f"  accounted but not open in z49: {sorted((SB | SC) - SA)}")
# shapes of the six closed supports
for (k, l, sup), (cl, ids) in sorted(C7H.items()):
    diag = canon(sup) == canon(((k, -k), (k, k), (k - 1, -(k - 1))))
    sym = canon(sup) == canon(((k, k), (k, -(k - 1)), (k - 1, -k)))
    print(f"  {k} {l} {sup}: l == k {l == k}; diagonal shape {diag}; symmetric shape {sym}; patterns {sorted(cl)} (all four: {len(cl) == 4}); label {sorted(set(ids))}")
# distribution by k + l
cnt = Counter(k + l for (k, l, sup), v in B_open.items() if v)
print(f"open supports by k + l: {dict(sorted(cnt.items()))}")
cntp = Counter(k + l for (k, l, sup), v in B_open.items() for _ in v)
print(f"open patterns by k + l: {dict(sorted(cntp.items()))}")
# minors / gcd recomputed for each open support
from math import gcd
def minors(sup):
    (a1, b1), (a2, b2), (a3, b3) = sup
    m = [abs(a1 * b2 - a2 * b1), abs(a1 * b3 - a3 * b1), abs(a2 * b3 - a3 * b2)]
    g = gcd(gcd(m[0], m[1]), m[2])
    return tuple(sorted(x // g for x in m)), g
cls = Counter()
for line in open(r14):
    if not re.match(r'^\d+ \d+ \|', line):
        continue
    k, l, sup, parts = parse_support(line)
    mm = re.search(r'm = \((\d+), (\d+), (\d+)\), index (\d+)', line)
    stated = tuple(sorted(map(int, mm.groups()[:3])))
    mine, gg = minors(sup)
    if mine != stated:
        print(f"  MINORS DIFFER {k} {l} {sup}: stated {stated}, recomputed {mine}")
    if B_open[(k, l, sup)]:
        cls[mine] += 1
print(f"recomputed minor classes of the open supports (all agree with the file unless listed above): {dict(sorted(cls.items()))}; {len(cls)} classes")
# separability criterion 7H-G-6: two of |minors| equal or one zero -- check on all 34
sep = []
for (k, l, sup) in A:
    (a1, b1), (a2, b2), (a3, b3) = sup
    m = [abs(a1 * b2 - a2 * b1), abs(a1 * b3 - a3 * b1), abs(a2 * b3 - a3 * b2)]
    if 0 in m or len(set(m)) < 3:
        sep.append((k, l, sup, tuple(m)))
print(f"supports of the z49 list with two equal |minors| or a zero minor (7H-G-6): {len(sep)}: {sep}")
