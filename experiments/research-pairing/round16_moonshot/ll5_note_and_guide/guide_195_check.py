#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

guide_195_check.py: the arithmetic facts that GUIDE_195_28.md states about the chain behind
LeanRank.NoMSS195Final.no_mss_195_28, recomputed.  This is NOT a re-proof of the theorem and it does not run Lean:
it checks the numbers and identities that the guide tells a reader to re-derive by hand.

Run from the repository root:   python3 -I experiments/research-pairing/ll5_note_and_guide/guide_195_check.py
Needs cypari2 (PARI) for section H only (ellrank, elltors: a cross-check by a program, not a proof); everything
else is pure Python integer arithmetic.  Deterministic; under 5 seconds.
Section F2 recomputes the local step (modulo 8 and modulo 25) by a brute force written from the definitions
(GSqP, P0, P8, PL, PU, candA, candB of CoverDescent.lean), not from the Lean checker's code.
"""
import random
import sys
from fractions import Fraction

OK = True
def check(cond, msg):
    global OK
    if not cond:
        OK = False
        print("  FAILED:", msg)
    return cond

def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

def gconj(a):
    return (a[0], -a[1])

M_, N_ = 195, 28
E2, E3 = 77618, 49729

def section_A():
    print("A. numbers")
    m, n = M_, N_
    check(m * m + n * n == 197 ** 2, "S = 197^2")
    check(197 ** 2 - 2 * m * n == 167 ** 2 and 197 ** 2 + 2 * m * n == 223 ** 2, "L, U at t = 1")
    check(E2 == 2 * 197 ** 2 == 223 ** 2 + 167 ** 2 and E3 == 223 ** 2 and E2 - E3 == 167 ** 2 == 27889, "e2, e3")
    check(m * n == 5460 and m * m - n * n == 37241 == 167 * 223 and m + n == 223 and m - n == 167, "mn, m^2-n^2")
    check(-(E2 + E3) == -127347 and E2 * E3 == 3859865522, "a2, a4 of W3")
    check(2 * 37241 == 74482, "74482")
    print("  195^2+28^2 = 197^2; 197^2 -+ 2*195*28 = 167^2, 223^2; e2 = 77618 = 2*197^2 = 223^2+167^2; e3 = 49729 = 223^2;")
    print("  e2 - e3 = 27889 = 167^2; mn = 5460; m^2-n^2 = 37241 = 167*223; y^2 = x^3 - 127347 x^2 + 3859865522 x")
    # primes of 2mn(m-n)(m+n) and the candidate classes
    ps = [2, 3, 5, 7, 13, 167, 223]
    x = 2 * m * n * (m - n) * (m + n)
    for p in ps:
        while x % p == 0:
            x //= p
    check(x == 1, "prime list of e195")
    keep = [p for p in ps if p == 2 or p % 8 in (1, 7)]
    A = [p for p in keep if (2 * m * n) % p == 0]
    B = [p for p in keep if (2 * (m + n) * (m - n)) % p == 0]
    print("  primes of 2mn(m-n)(m+n): %s; those that are 2 or +-1 mod 8: for P0, P8: %s; for PL, PU: %s; "
          "candidate tuples: %d" % (ps, A, B, (2 ** len(A)) ** 2 * (2 ** len(B)) ** 2))
    check(A == [2, 7] and B == [2, 167, 223], "candidates")

def section_B():
    print("B. identities (random integers, exact)")
    rnd = random.Random(195028)
    m, n = M_, N_
    cnt = 0
    for _ in range(500):
        u, v = rnd.randrange(-10 ** 6, 10 ** 6), rnd.randrange(-10 ** 6, 10 ** 6)
        P0 = (m * v, n * u)
        P8 = (n * v, m * u)
        Vb = (m * n * (u * u + v * v) ** 2, -((m * m - n * n) * u * v * (u * u + v * v)))
        check(gmul(gmul(P0, gconj(P8)), (u * u + v * v, 0)) == Vb, "Vb = P0 conj(P8) (u^2+v^2)")
        # step 5: with z N = 37241 N', N = v + iu, N' = v - iu, and Y N^2 = -74482 (a + ib), (a+ib)^2 = Vb:
        #   Y^2 N^4 = 74482^2 Vb   and   x (x - e2)(x - e3) N^4 = (zN + e3 N)(zN - 27889 N)(zN) N,  x = z + e3
        Nn, Np = (v, u), (v, -u)
        zN = (37241 * Np[0], 37241 * Np[1])
        f1 = (zN[0] + E3 * Nn[0], zN[1] + E3 * Nn[1])
        f2 = (zN[0] - 27889 * Nn[0], zN[1] - 27889 * Nn[1])
        rhs = gmul(gmul(gmul(f1, f2), zN), Nn)
        lhs = (74482 ** 2 * Vb[0], 74482 ** 2 * Vb[1])
        check(lhs == rhs, "the point of step 5 lies on the curve")
        # z zbar = 37241^2
        check(gmul(zN, gconj(zN)) == (37241 ** 2 * (u * u + v * v), 0), "z zbar = 37241^2")
        cnt += 1
    print("  Vb = P0*conj(P8)*(u^2+v^2); the point (z + 49729, Y) is on y^2 = x(x-77618)(x-49729); z*conj(z) = 37241^2: "
          "%d random (u, v)" % cnt)
    # the three translation formulas for y^2 = x(x-e2)(x-e3), checked over F_p with the chord law
    p = 10007
    e2, e3 = E2 % p, E3 % p
    def add(P, Q):
        (x1, y1), (x2, y2) = P, Q
        assert x1 != x2
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
        x3 = (lam * lam + (e2 + e3) - x1 - x2) % p
        return x3
    cnt = 0
    for x in range(1, p):
        if x in (e2, e3):
            continue
        rhs = x * (x - e2) * (x - e3) % p
        if pow(rhs, (p - 1) // 2, p) != 1:
            continue
        y = pow(rhs, (p + 1) // 4, p)
        assert y * y % p == rhs
        check(add((x, y), (0, 0)) == e2 * e3 * pow(x, -1, p) % p, "x(P + (0,0)) = e2 e3 / x")
        check(add((x, y), (e2, 0)) == (e2 + e2 * (e2 - e3) * pow(x - e2, -1, p)) % p, "x(P + (e2,0))")
        check(add((x, y), (e3, 0)) == (e3 + e3 * (e3 - e2) * pow(x - e3, -1, p)) % p, "x(P + (e3,0))")
        cnt += 1
    print("  x(P+(0,0)) = e2e3/x, x(P+(e2,0)) = e2 + e2(e2-e3)/(x-e2), x(P+(e3,0)) = e3 + e3(e3-e2)/(x-e3): "
          "%d points over F_10007 (chord law)" % cnt)
    # the three numerical coincidences that make step 8 short
    check(E2 * E3 - E3 ** 2 - 37241 ** 2 == 0, "case (0,0): z + zbar = 0")
    check(E2 * 27889 - 27889 ** 2 - 37241 ** 2 == 0, "case (e2,0): z + zbar = 0")
    check(E3 * (E3 - E2) == -37241 ** 2, "case (e3,0): z zbar = -37241^2")
    print("  e2*e3 - e3^2 = 37241^2; e2*(e2-e3) - (e2-e3)^2 = 37241^2; e3*(e3-e2) = -37241^2")
    # sharpness example of core_195
    u, v, a, b = -1, 1, 223, 167
    check(5460 * (u * u + v * v) ** 2 == a * a - b * b and -(37241 * u * v * (u * u + v * v)) == 2 * a * b, "sharp")
    print("  (u, v, a, b) = (-1, 1, 223, 167) satisfies the two equations of core_195")

def section_D():
    print("D. reduction modulo 3")
    pts = [(x, y) for x in range(3) for y in range(3) if (y * y - (x ** 3 + 2 * x)) % 3 == 0]
    check((-127347) % 3 == 0 and 3859865522 % 3 == 2, "W3 mod 3")
    check(len(pts) + 1 == 4, "4 points")
    disc = 16 * (E2 * E3 * (E2 - E3)) ** 2
    check(disc % 3 != 0, "good reduction at 3")
    print("  y^2 = x^3 + 2x over F_3: affine points %s, with O: %d; discriminant 16(e2 e3 (e2-e3))^2 is prime to 3"
          % (pts, len(pts) + 1))

def section_E():
    print("E. images of the points of order 2 (the classes left by the rank certificate)")
    def sqfree_class(x):
        x = Fraction(x)
        num = x.numerator * x.denominator
        s = 1 if num > 0 else -1
        num = abs(num)
        out = 1
        p = 2
        while p * p <= num:
            e = 0
            while num % p == 0:
                num //= p
                e += 1
            if e % 2:
                out *= p
            p += 1
        return s * out * num
    t0 = (sqfree_class(E2 * E3), sqfree_class(-E2))
    t2 = (sqfree_class(E2), sqfree_class(E2 * (E2 - E3)))
    t3 = (sqfree_class(E3), sqfree_class(E3 - E2))
    print("  (0,0) -> %s, (e2,0) -> %s, (e3,0) -> %s; with (1,1): the four classes of c_195_28.good" % (t0, t2, t3))
    check(t0 == (2, -2) and t2 == (2, 2) and t3 == (1, -1), "2-torsion images")
    check(77618 == 2 * 197 ** 2 and E2 * E3 == 2 * 197 ** 2 * 223 ** 2 and E2 * (E2 - E3) == 2 * 197 ** 2 * 167 ** 2,
          "S1, S2")
    print("  primes of e2*e3: 2, 197, 223; primes of e2*(e2-e3): 2, 167, 197; classes to test: 16 x 16 = 256")

def section_F():
    print("F. the local certificate's numbers")
    check(77618 * 1 * 2 == 394 ** 2 and 77618 * 7 * 14 == 2758 ** 2, "roots")
    check(gmul((14, 1), (14, 1)) == (195, 28), "195+28i = (14+i)^2")
    check(gmul((15, 13), (15, 13)) == (2 * 28, 2 * 195), "2(28+195i) = (15+13i)^2")
    print("  2S*1*2 = 394^2, 2S*7*14 = 2758^2 (2S = 77618); at (u,v) = (1,1): P0 = 195+28i = (14+i)^2 (class 1), "
          "2*P8 = 2(28+195i) = (15+13i)^2 (class 2)")

def section_F2():
    print("F2. the local step at 195:28, by an independent brute force (own code; not the Lean checker)")
    m, n = M_, N_
    A = [1, 2, 7, 14]
    B = [1, 2, 167, 334, 223, 446, 37241, 74482]
    def boxes(M, p):
        G = {((a * a - b * b) % M, (2 * a * b) % M) for a in range(M) for b in range(M)}
        out = set()
        npts = 0
        for u in range(M):
            for v in range(M):
                if u % p == 0 and v % p == 0:
                    continue
                npts += 1
                Ps = [(m * v, n * u), (n * v, m * u),
                      ((m + n) * (u - v), (m - n) * (u + v)), ((m - n) * (u - v), (m + n) * (u + v))]
                bx = tuple(frozenset(d for d in cand if ((d * P[0]) % M, (d * P[1]) % M) in G)
                           for cand, P in zip((A, A, B, B), Ps))
                if all(bx):
                    out.add(bx)
        return out, npts
    b8, n8 = boxes(8, 2)
    b25, n25 = boxes(25, 5)
    def pairs(bs):
        return sorted({(d0, d8) for x in bs for d0 in x[0] for d8 in x[1]})
    both = set()
    for x in b8:
        for y in b25:
            z = tuple(a & b for a, b in zip(x, y))
            if all(z):
                both.add(z)
    print("  points (u,v) not both divisible by p: %d modulo 8, %d modulo 25; distinct boxes: %d, %d; after both: %d"
          % (n8, n25, len(b8), len(b25), len(both)))
    print("  pairs (d0, d8) allowed modulo 8 alone:", pairs(b8))
    print("  pairs (d0, d8) allowed modulo 25 alone:", pairs(b25))
    print("  pairs (d0, d8) allowed by both:", pairs(both), "(the certificate's list: (1, 2), (7, 14))")
    check(pairs(both) == [(1, 2), (7, 14)], "local step")
    check(all(int((77618 * d0 * d8) ** 0.5 + 0.5) ** 2 == 77618 * d0 * d8 for d0, d8 in pairs(both)), "2S d0 d8 square")

def section_G():
    print("G. the control square and step 11")
    sq = [197, 223, 167, 167, 197, 223, 223, -167, 197]
    a, b, c, d, e, f, g, h, i = [x * x for x in sq]
    T = 116427
    lines = [a + b + c, d + e + f, g + h + i, a + d + g, b + e + h, c + f + i, a + e + i, c + e + g]
    check(all(L == T for L in lines), "control square is magic")
    check((223 + 167) * 28 == (-167 + 223) * 195, "control ratio")
    print("  197 223 167 / 167 197 223 / 223 -167 197: squares magic with sum 116427, (b+d)*28 = (h+f)*195 = %d, "
          "distinct squares: %d (so distinctness is needed)" % ((223 + 167) * 28, len({a, b, c, d, e, f, g, h, i})))
    # step 11, exhaustively on a box: b^2 + h^2 = d^2 + f^2, b != d, h + f = t (b - d), t in {0, 1, -1}
    R = range(-15, 16)
    tot = bad = 0
    for b_ in R:
        for d_ in R:
            if b_ == d_:
                continue
            for f_ in R:
                for h_ in R:
                    if b_ * b_ + h_ * h_ != d_ * d_ + f_ * f_:
                        continue
                    s = h_ + f_
                    if s not in (0, b_ - d_, d_ - b_):
                        continue
                    tot += 1
                    if not (s == 0 or b_ * b_ == f_ * f_):
                        bad += 1
    print("  step 11 on |b|,|d|,|f|,|h| <= 15: %d quadruples with b^2+h^2 = d^2+f^2, b != d, (h+f)/(b-d) in {0,1,-1}; "
          "without (h+f = 0 or b^2 = f^2): %d" % (tot, bad))
    check(bad == 0 and tot > 0, "step 11")

def section_H():
    print("H. PARI cross-check (a program's output, not a proof)")
    import cypari2
    pari = cypari2.Pari()
    E = pari("ellinit([0,-127347,0,3859865522,0])")
    r = pari.ellrank(E)
    t = pari.elltors(E)
    print("  ellrank bounds: %s <= rank <= %s; torsion order %s, structure %s; conductor %s"
          % (r[0], r[1], t[0], t[1], pari.ellglobalred(E)[0]))
    check(int(r[0]) == 0 and int(r[1]) == 0 and int(t[0]) == 4, "PARI")

def main():
    section_A()
    section_B()
    section_D()
    section_E()
    section_F()
    section_F2()
    section_G()
    section_H()
    print("# matches" if OK else "# DIFFERS")
    return 0 if OK else 1

if __name__ == "__main__":
    sys.exit(main())
