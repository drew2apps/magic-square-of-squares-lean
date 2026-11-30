"""Written by an AI model, not read by a person.

ck_selftest.py: three-way cross-check of the reviewer's local test.

 (1) ck_lib.witness / soluble: the disc recursion (exact; uses iota in Z_p, F_{p^2}, pi = 1 + i at 2);
 (2) ck_lib.naive_all: all primitive (u, v) modulo p^K, squares from a list of all squares of Z[i]/p^K;
 (3) ck_lib.certify: the explicit integer witness (u, v) returned by (1) is tested with a criterion that uses Q_p
     only: x + iy is a square iff N = r^2 and (x + r)/2 or (x - r)/2 is a square of Q_p.

For each prime and each ratio the WHOLE set of locally soluble tuples is computed: entries run over representatives
of Q_p^* modulo the rational numbers that are squares in Q_p (x) Q(i)
(2: {1,2,3,6}; p = 1 mod 4: {1, r, p, rp} with r a non-residue; p = 3 mod 4: {1, p}).
Required: naive is a subset of disc (a naive witness is certain); every tuple of disc has a witness passing (3).
Reported: the tuples of disc that the naive enumeration does not reach at precision K (their witnesses are deeper
than p^K; they are certified by (3) only).  What this does NOT check: that the disc recursion misses no witness
deeper than p^K; for that see the comparisons with closed forms in the other scripts.
Ratios: random ones, ratios with p | mn(m^2-n^2)(m^2+n^2), and ratios close to (4,3), (12,5), (7,1).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_selftest.py   (about 10 s)
"""
import sys, random, pathlib
from math import gcd
from itertools import product
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L

random.seed(1601)
ok = True
CONF = {2: (7, 8), 3: (4, 5), 5: (3, 4), 7: (3, 3), 11: (2, 3), 13: (2, 2), 17: (2, 2)}
CL = {2: [1, 2, 3, 6], 3: [1, 3], 5: [1, 2, 5, 10], 7: [1, 7], 11: [1, 11], 13: [1, 2, 13, 26], 17: [1, 3, 17, 51]}


def degenerate(m, n):
    S = m*m + n*n
    r = int(round(S**0.5)); r2 = int(round((S/2)**0.5))
    return r*r == S or 2*r2*r2 == S


def ratios(p, count):
    out = []
    for (m0, n0) in ((4, 3), (12, 5), (7, 1)):
        for e in (1, 2, 3):
            m = m0 + p**e*random.randint(1, 5); n = n0 + p**e*random.randint(0, 3)
            if m > n and gcd(m, n) == 1 and not degenerate(m, n):
                out.append((m, n))
    while len(out) < count:
        m = random.randint(2, 300); n = random.randint(1, m - 1)
        if gcd(m, n) != 1 or degenerate(m, n):
            continue
        bad = (m*n*(m*m - n*n)*(m*m + n*n)) % p == 0
        if bad or random.random() < 0.4:
            out.append((m, n))
    return out


tot = 0; totsol = 0; totdeep = 0
for p, (K0, K1) in CONF.items():
    for nf, forms, cnt in ((4, (0, 1, 2, 3), 24), (5, (0, 1, 2, 3, 4), 8)):
        tuples = list(product(CL[p], repeat=nf))
        cases = 0; sol = 0; nonempty = 0; bad = []; deep = 0; cert = 0; nai = 0
        for (m, n) in ratios(p, cnt):
            A = set()
            for t in tuples:
                d = t + (1,)*(5 - nf)
                w = L.witness(m, n, d, p, forms)
                if w is not None:
                    A.add(t)
                    if L.certify(m, n, d, p, w, forms):
                        cert += 1
                    else:
                        bad.append((m, n, 'witness fails the third criterion', t, w))
            B = L.naive_all(m, n, p, K0, CL[p], forms)
            if A - B and K1 > K0:
                B |= L.naive_all(m, n, p, K1, CL[p], forms)
            if not (B <= A):
                bad.append((m, n, 'naive witness missed by disc', sorted(B - A)[:3]))
            cases += len(tuples); sol += len(A); nonempty += bool(A); deep += len(A - B); nai += len(B)
        tot += cases; totsol += sol; totdeep += deep
        print('p = %2d, %d forms: %2d ratios (%2d with a soluble tuple), %5d (ratio, tuple) cases; disc: soluble %4d, all %4d witnesses certified by the third criterion: %s; naive (K = %d, %d): %4d, all inside disc: %s; disc tuples deeper than the naive precision: %d'
              % (p, nf, cnt, nonempty, cases, sol, sol, cert == sol, K0, K1, nai, not any('naive' in x[2] for x in bad), deep))
        for x in bad[:5]:
            print('    FAIL', x)
        if bad:
            ok = False
exp = {(4, 3, 1, 1): (2, 1, 1, 7, 2), (4, 3, -1, 1): (2, 1, 14, 2, 1), (12, 5, 1, 1): (2, 1, 7, 17, 2), (7, 1, 0, 1): (7, 1, 1, 2, 1)}
for (m, n, u, v), t in exp.items():
    got = tuple(L.sqfree_class(L.gval(m, n, j, u, v)) for j in range(5))
    print('classes of the five forms at ratio (%d,%d), point (%d,%d): %s; MOONSHOT_M1 / m1_family.txt: %s; equal: %s' % (m, n, u, v, got, t, got == t))
    if got != t:
        ok = False
print('total (ratio, tuple) cases %d, of them soluble %d (certified by the third criterion), of them beyond the naive precision %d' % (tot, totsol, totdeep))
print('# matches' if ok else '# DIFFERS')
