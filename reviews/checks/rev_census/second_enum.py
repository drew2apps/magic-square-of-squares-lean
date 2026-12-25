# second_enum.py -- control (i): a second, separately written enumeration of Ge1_l.
# Written with Claude (an AI model), from the prose definitions only.
#
# Part A (pure Python, no tables shared with the C program): for small primes, loop over
#   ALL nonzero (r, s) in F_l^2 and ALL nonzero (u, v) in F_l^2 (not projective
#   representatives), squares decided by Euler's criterion, and check that the answer is
#   constant on each projective class of (r : s).
# Part B (numpy, vectorised over sigma): all primes l = 1 mod 4 up to LMAX, representatives
#   (1 : k) and (0 : 1) for (r : s) and (1 : v), (0 : 1) for sigma, squares by table lookup.
# Both are compared with the dump of the C program ("rc dump LMAX": line "l bits", bit c is
# the class r/s = c for c < l, bit l is the class s = 0).
import sys

def root_minus_one(l):
    for j in range(2, l):
        if (j * j + 1) % l == 0:
            return j
    raise ValueError(l)

def sq_or_zero(x, l):
    x %= l
    return x == 0 or pow(x, (l - 1) // 2, l) == 1

def test_pair(l, j, r, s, u, v):
    s1 = r * r - s * s; s2 = 2 * r * s
    a = s1 + s2; b = s1 - s2
    t1 = u * u - v * v; t2 = 2 * u * v
    A = t1 + t2; B = t1 - t2
    Z1 = (a * t1, b * t2); Z2 = (b * t1, a * t2)
    Z3 = (A * s1, B * s2); Z4 = (B * s1, A * s2)
    for (x, y) in (Z1, Z2):
        if not (sq_or_zero(x + j * y, l) and sq_or_zero(x - j * y, l)):
            return False
    for (x, y) in (Z3, Z4):
        if not sq_or_zero(x * x + y * y, l):
            return False
    return True

def partA(l):
    j = l - root_minus_one(l)          # the other root than the smallest
    res = {}
    for r in range(l):
        for s in range(l):
            if r == 0 and s == 0:
                continue
            ok = False
            for u in range(l):
                for v in range(l):
                    if u == 0 and v == 0:
                        continue
                    if test_pair(l, j, r, s, u, v):
                        ok = True; break
                if ok: break
            cls = l if s == 0 else (r * pow(s, l - 2, l)) % l
            res.setdefault(cls, set()).add(ok)
    assert all(len(v) == 1 for v in res.values()), "not constant on projective classes"
    return ''.join('1' if next(iter(res[c])) else '0' for c in range(l + 1))

def partB(l):
    import numpy as np
    j = root_minus_one(l)
    sq = np.zeros(l, dtype=bool)
    sq[(np.arange(l, dtype=np.int64) ** 2) % l] = True
    U = np.concatenate([np.ones(l, dtype=np.int64), [0]])
    V = np.concatenate([np.arange(l, dtype=np.int64), [1]])
    t1 = (U * U - V * V) % l; t2 = (2 * U * V) % l
    A = (t1 + t2) % l; B = (t1 - t2) % l
    out = [None] * (l + 1)
    reps = [(1, k) for k in range(l)] + [(0, 1)]
    for (r, s) in reps:
        s1 = (r * r - s * s) % l; s2 = (2 * r * s) % l
        a = (s1 + s2) % l; b = (s1 - s2) % l
        x = a * t1 % l; y = b * t2 % l
        ok = sq[(x + j * y) % l] & sq[(x - j * y) % l]
        x = b * t1 % l; y = a * t2 % l
        ok &= sq[(x + j * y) % l] & sq[(x - j * y) % l]
        x = A * s1 % l; y = B * s2 % l
        ok &= sq[(x * x + y * y) % l]
        x = B * s1 % l; y = A * s2 % l
        ok &= sq[(x * x + y * y) % l]
        cls = l if s == 0 else (r * pow(s, l - 2, l)) % l
        out[cls] = '1' if ok.any() else '0'
    return ''.join(out)

if __name__ == '__main__':
    dump = {}
    for ln in open(sys.argv[1]):
        t = ln.split()
        dump[int(t[0])] = t[1]
    smallA = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else [5, 13, 17, 29, 37]
    bad = 0
    for l in smallA:
        mine = partA(l)
        same = (mine == dump[l])
        bad += (not same)
        print("partA l=%d true=%d of %d  %s" % (l, mine.count('1'), l + 1, "AGREES with C table" if same else "DIFFERS from C table"))
    try:
        import numpy  # noqa
        nB = 0
        for l in sorted(dump):
            mine = partB(l)
            nB += 1
            if mine != dump[l]:
                bad += 1
                print("partB l=%d DIFFERS" % l)
        print("partB: %d primes compared with the C tables" % nB)
    except ImportError:
        print("partB skipped: numpy not available")
    print("TOTAL DISAGREEMENTS:", bad)
