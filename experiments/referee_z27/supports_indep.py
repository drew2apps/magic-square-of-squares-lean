"""Written by an AI model (z27), not read by a person.

Review z27: own enumeration of the supports of SUNIT_R2.md section 3 from the prose (not from s2_patterns.py), to
check the table counts, and the counts up to the symmetry beta -> -beta (sigma <-> sigmabar; on vectors modulo
sign it is the same as pi <-> pibar), which the bundle's table does not quotient by.
"""
import itertools
from fractions import Fraction
from math import gcd

KMAX = 6


def norm(v):
    a, b = v
    if a < 0 or (a == 0 and b < 0):
        return (-a, -b)
    return (a, b)


def flipbeta(vs):
    return tuple(sorted(norm((a, -b)) for a, b in vs))


def P_closed(K, al):
    f = Fraction(2 * K, al)
    N, D = f.numerator, f.denominator
    return not (N % 2 and D % 2 and ((N - D) % 32 == 0 or (N + D) % 32 == 0))


def Q_closed(K, al):
    return (al // gcd(K, al)) % 2 == 1


def status(vs, k, l):
    if sum(abs(v[0]) == k for v in vs) < 2 or sum(abs(v[1]) == l for v in vs) < 2:
        return "U"
    if len(set(vs)) < 3:
        return "C"
    a, b, c = vs
    for s1 in (1, -1):
        for s2 in (1, -1):
            if all(a[i] + s1 * b[i] + s2 * c[i] == 0 for i in (0, 1)):
                return "L"
    for i, j, m in itertools.permutations(range(3)):
        for s in (1, -1):
            w = tuple(vs[i][t] + s * vs[j][t] for t in (0, 1))
            if w == tuple(2 * vs[m][t] for t in (0, 1)) or w == tuple(-2 * vs[m][t] for t in (0, 1)):
                return "F"
    corners = [v for v in vs if v[0] == k and abs(v[1]) == l]
    if len(corners) == 2:
        third = [v for v in vs if v not in corners]
        assert len(third) == 1 and corners[0][1] == -corners[1][1]
        al, be = third[0]
        if be == 0:
            sc = "closed" if P_closed(k, al) else "open"
            cs = "closed" if (Q_closed(k, al) or (k, al) == (3, 2)) else "open"
        elif al == 0:
            cs = "closed" if P_closed(l, be) else "open"
            sc = "closed" if (Q_closed(l, be) or (l, be) == (3, 2)) else "open"
        else:
            sc = cs = "open"
        return "2a-closed" if sc == cs == "closed" else "2a-open"
    assert len(corners) == 1
    A = corners[0]
    B = [v for v in vs if v[0] == k and abs(v[1]) < l]
    Cc = [v for v in vs if v[0] < k and abs(v[1]) == l]
    assert len(B) == 1 and len(Cc) == 1
    B, Cc = B[0], Cc[0]
    g = k - Cc[0]
    h = l - abs(B[1])
    u = abs(A[1] - B[1])
    up = k - Cc[0] if (Cc[0] == 0 or (Cc[1] > 0) == (A[1] > 0)) else k + Cc[0]
    return "2b-closed-I" if 4 * g * h >= u * up else "2b-open"


reps = lambda k, l: [(a, b) for a in range(0, k + 1) for b in range(-l, l + 1) if (a, b) != (0, 0) and norm((a, b)) == (a, b)]
tot = {}
print("k l | supports | U | C | 2a closed | 2a open | 2b closed | 2b open | open | open up to beta -> -beta")
G = {"n": 0, "open": 0, "open_sym": 0, "U": 0, "C": 0}
for k in range(1, KMAX + 1):
    for l in range(1, KMAX + 1):
        cnt = {}
        opens = []
        for vs in itertools.combinations_with_replacement(reps(k, l), 3):
            if max(abs(v[0]) for v in vs) != k or max(abs(v[1]) for v in vs) != l:
                continue
            st = status(vs, k, l)
            cnt[st] = cnt.get(st, 0) + 1
            if "open" in st:
                opens.append(tuple(sorted(vs)))
        n = sum(cnt.values())
        o = len(opens)
        osym = len({min(v, flipbeta(v)) for v in opens})
        closed2a = cnt.get("2a-closed", 0) + cnt.get("L", 0) * 0
        G["n"] += n
        G["open"] += o
        G["open_sym"] += osym
        G["U"] += cnt.get("U", 0)
        G["C"] += cnt.get("C", 0)
        print("%d %d | %6d | %5d | %3d | LF %4d, 2a-closed %3d | %4d | %4d | %4d | %4d | %4d" % (
            k, l, n, cnt.get("U", 0), cnt.get("C", 0), cnt.get("L", 0) + cnt.get("F", 0), cnt.get("2a-closed", 0),
            cnt.get("2a-open", 0), cnt.get("2b-closed-I", 0), cnt.get("2b-open", 0), o, osym))
        if (k, l) in ((2, 1), (1, 2), (3, 1)):
            print("     open:", opens)
print("total %d supports, U-excluded %d, two equal (C) %d, not closed %d, not closed up to beta -> -beta %d"
      % (G["n"], G["U"], G["C"], G["open"], G["open_sym"]))
print("# matches" if (G["n"], G["U"], G["C"], G["open"]) == (102228, 96306, 2268, 1654) else "# DIFFERS")
