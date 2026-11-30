"""Written by an AI model, not read by a person.

ck_family.py: the bad-prime step of Theorem M1-H (ii) on true prime values of the six polynomials, one polynomial
at a time (a k with all six prime at once is out of reach; expected about one k in 10^8 for P = 43).

For each base ratio and degenerate point: N = 8 Phi D0 prod(p <= 43), m = m0 + N k, n = n0,
    f1 = m/m0, f2 = (m - n0)/(m0 - n0), f3 = (m + n0)/(m0 + n0), f4 = (m^2 + n0^2)/S0, f5 = Q1(m, n0)/Q1(m0, n0),
    f6 = Q2(m, n0)/Q2(m0, n0).
Part (i) of the theorem, checked for k = 1..50: integrality, f_i(k) = 1 modulo 8 and modulo every prime <= 43.
For each i the first three k >= 1 with q = f_i(k) prime (sympy.isprime: a strong pseudoprime test at this size, not a
proof of primality) are taken, and at the ratio (m0 + N k : n0) and the prime q:
    (a) every entry of tau0 is a square modulo q (the reciprocity step);
    (b) the tuple tau0 is locally soluble at q with five forms: for i != 4 a unit witness modulo q found by random
        search (all ten components times their d_j are non-zero squares modulo q); for i = 4 (q | S, valuation 1)
        the point u = iota v + q w of the proof of M1-B, certified with the third criterion of ck_lib.
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_family.py   (about 1 min)
"""
import sys, pathlib, random
from math import gcd
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
from sympy import isprime

random.seed(1616)
PB = 43
SMALL = [p for p in L.primes_upto(PB)]


def Q1(m, n):
    return m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4


def Q2(m, n):
    return Q1(m, n) + 4*m*n*(m*m - n*n)


def chi(a, q):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1)//2, q) == 1 else -1)


def sqrt_m1(q):
    g = 2
    while True:
        r = pow(g, (q - 1)//4, q)
        if (r*r + 1) % q == 0:
            return r
        g += 1


ok = True
for (m0, n0), pts in (((4, 3), [(1, 1), (-1, 1)]), ((12, 5), [(1, 1)]), ((7, 1), [(0, 1), (1, 0)]), ((17, 7), [(0, 1)])):
    S0 = m0*m0 + n0*n0
    cs = [m0, m0 - n0, m0 + n0, S0, Q1(m0, n0), Q2(m0, n0)]
    D0 = m0*n0*(m0*m0 - n0*n0)*S0*Q1(m0, n0)*Q2(m0, n0)
    for (u0, v0) in pts:
        vals = [L.gval(m0, n0, j, u0, v0) for j in range(5)]
        tau = tuple(L.sqfree_class(z) for z in vals)
        Phi = 1
        for (x, y) in vals:
            Phi *= x*x + y*y
        N = 8*Phi*D0
        for p in SMALL:
            N *= p

        def fs(k):
            m = m0 + N*k
            nums = [m, m - n0, m + n0, m*m + n0*n0, Q1(m, n0), Q2(m, n0)]
            return m, nums
        ident = True
        for k in range(1, 51):
            m, nums = fs(k)
            for num, c in zip(nums, cs):
                if num % c:
                    ident = False
                f = num // c
                if f % 8 != 1 or any(f % p != 1 for p in SMALL if p > 2):
                    ident = False
        print('base (%d,%d), point (%d,%d), tuple %s: part (i) for k = 1..50 (integral, = 1 mod 8 and mod every prime <= %d): %s' % (m0, n0, u0, v0, tau, PB, ident))
        if not ident:
            ok = False
        for i in range(6):
            found = []
            k = 0
            while len(found) < 3 and k < 20000:
                k += 1
                m, nums = fs(k)
                q = nums[i] // cs[i]
                if isprime(q):
                    found.append((k, m, q))
            res = []
            for (k, m, q) in found:
                n = n0
                sq = all(chi(x, q) == 1 for x in tau)
                io = sqrt_m1(q)
                wit = False
                if i != 3:
                    co = L.coeffs(m, n)
                    comps = []
                    for j in range(5):
                        (ar, ai), (br, bi) = co[j]
                        for s in (1, -1):
                            comps.append(((tau[j]*(ar + s*io*ai)) % q, (tau[j]*(br + s*io*bi)) % q))
                    for _ in range(6000):
                        uu = random.randrange(q); vv = random.randrange(1, q)
                        if all(chi(a*uu + b*vv, q) == 1 for (a, b) in comps):
                            wit = True; break
                else:
                    K = 4
                    ioK = L.iota(q, K)
                    if (m - ioK*n) % q:
                        ioK = (-ioK) % q**K
                    assert (m - ioK*n) % q == 0 and L.vp(m*m + n*n, q) == 1
                    for vv in range(1, 60):
                        for ww in range(1, 60):
                            uu = (ioK*vv) % q**K + q*ww
                            if L.certify(m, n, tau, q, (uu, vv)):
                                wit = True; break
                        if wit:
                            break
                res.append((k, len(str(q)), sq, wit))
                if not (sq and wit):
                    ok = False
            print('   f%d: k = %s; digits of the prime %s; every entry of the tuple a square modulo it: %s; witness found: %s'
                  % (i + 1, [r[0] for r in res], [r[1] for r in res], all(r[2] for r in res), all(r[3] for r in res)))
            if len(res) < 3:
                ok = False
print('# matches' if ok else '# DIFFERS')
