"""Written by an AI model, not read by a person.

Small kill tests for W-1 (Frey curves), W-4 (halving as a descent map) and W-8 (orthogonal matrices).

W-1.  For a line of three squares x^2, e^2, y^2 in arithmetic progression (x^2 + y^2 = 2 e^2) the Frey curve
      F: Y^2 = X (X - x^2)(X + y^2) has discriminant 64 (x y e)^4.  The script computes conductors (PARI) and the
      valuations of the minimal discriminant at the odd primes of x y e for the lines of two near misses, and counts
      for l = 3, 5, 7 the primes at which l divides the valuation (only there is the mod-l representation
      unramified, so only those primes could be removed from the level).  It also checks that the curve
      Y^2 = (X - x^2)(X - e^2)(X - y^2) has j = 1728.
W-4.  P = (e^2, e x y) lies on E_alpha: Y^2 = X^3 - alpha^2 X, alpha = (y^2 - x^2)/2, and is the double of the four
      points with X(Q) = (e +- x)(e +- y).  Test: is some Q again a double (X, X - alpha, X + alpha all squares)?
W-8.  The polynomial J(E, a, b) = 4 p1 p2 - (p3 - p1 - p2)^2, p_k = products of the cells of two rows, is the same
      for all pairs of rows and of columns (checked by exact expansion), and the signed root matrix R of a magic
      square of squares can never be orthogonal up to scale over Q, because det(R R^T) = 27 e^6 is not a square.

Run from the repository root:  python3 -I experiments/research-pairing/moonshot_wild/w1_w4_w8_small.py
Needs sympy and cypari2.  Run time: seconds.  Deterministic.  Last line "# matches" or "# DIFFERS".
"""
import math
from fractions import Fraction
from itertools import combinations
import sympy as sp
import cypari2

pari = cypari2.Pari()


def is_sq(q):
    q = Fraction(q)
    if q < 0:
        return False
    return math.isqrt(q.numerator) ** 2 == q.numerator and math.isqrt(q.denominator) ** 2 == q.denominator


def lines(sq):
    flat = [v for row in sq for v in row]
    res = []
    for x, y in combinations(flat, 2):
        if (x + y) % 2 == 0 and (x + y) // 2 in flat:
            m = (x + y) // 2
            if all(math.isqrt(v) ** 2 == v for v in (x, y, m)):
                rx, ry, re = math.isqrt(x), math.isqrt(y), math.isqrt(m)
                g = math.gcd(math.gcd(rx, ry), re)
                res.append((rx // g, re // g, ry // g))
    return res


def main():
    out = []
    P = out.append
    ok = True
    bremner = [[373**2, 289**2, 565**2], [360721, 425**2, 23**2], [205**2, 527**2, 222121]]
    sallows = [[127**2, 46**2, 58**2], [2**2, 113**2, 94**2], [74**2, 82**2, 97**2]]
    allines = []
    for name, sq in (("Bremner", bremner), ("Sallows", sallows)):
        for (x, e, y) in lines(sq):
            allines.append((name, x, e, y))
    P("W-1  Frey curves Y^2 = X(X - x^2)(X + y^2) of %d lines of three squares" % len(allines))
    removable = {3: 0, 5: 0, 7: 0}
    nprimes = 0
    for name, x, e, y in allines:
        assert x * x + y * y == 2 * e * e
        F = pari.ellinit([0, y * y - x * x, 0, -x * x * y * y, 0])
        cond = int(pari.ellglobalred(F)[0])
        dmin = int(pari.ellminimalmodel(F).disc())
        vals = {}
        for p in sp.factorint(x * y * e):
            if p == 2:
                continue
            v = 0
            d = abs(dmin)
            while d % p == 0:
                d //= p
                v += 1
            vals[p] = v
            nprimes += 1
            for l in removable:
                if v % l == 0:
                    removable[l] += 1
        j = pari.ellinit([0, -(x * x + e * e + y * y), 0, x * x * e * e + x * x * y * y + e * e * y * y,
                          -x * x * e * e * y * y]).j()
        ok &= (int(j) == 1728)
        P("  %s (x, e, y) = (%d, %d, %d): conductor %d, v_p(minimal discriminant) at odd p | xye: %s; "
          "j of Y^2 = (X-x^2)(X-e^2)(X-y^2): %s" % (name, x, e, y, cond, sorted(vals.items()), j))
    P("  odd primes of x y e in total: %d; primes where l divides the valuation: %s" % (nprimes, removable))
    ok &= all(v == 0 for v in removable.values())

    P("")
    P("W-4  halving on E_alpha")
    again = 0
    for name, x, e, y in allines:
        alpha = Fraction(y * y - x * x, 2)
        Pt = (Fraction(e * e), Fraction(e * x * y))
        assert Pt[1] ** 2 == Pt[0] ** 3 - alpha ** 2 * Pt[0]
        hal = []
        for sx in (1, -1):
            for sy in (1, -1):
                X = Fraction((e + sx * x) * (e + sy * y))
                rhs = X ** 3 - alpha ** 2 * X
                assert is_sq(rhs)
                # doubling formula: X(2Q) = (X^2 + alpha^2)^2 / (4 Y^2)
                assert (X * X + alpha ** 2) ** 2 == 4 * rhs * Pt[0]
                dbl = is_sq(X) and is_sq(X - alpha) and is_sq(X + alpha)
                hal.append((int(X), dbl))
                again += dbl
        P("  %s (%d, %d, %d): alpha = %s, X of the four halves and 'is again a double': %s"
          % (name, x, e, y, alpha, hal))
    P("  halves that are again doubles: %d of %d" % (again, 4 * len(allines)))
    ok &= again == 0

    P("")
    P("W-8  orthogonality")
    E, a, b = sp.symbols('E a b')
    B = [[E + a, E - a - b, E + b], [E - a + b, E, E + a - b], [E - b, E + a + b, E - a]]
    Js = set()
    for r, s in ((0, 1), (0, 2), (1, 2)):
        for rows in (True, False):
            p = [B[r][k] * B[s][k] if rows else B[k][r] * B[k][s] for k in range(3)]
            Js.add(sp.expand(4 * p[0] * p[1] - (p[2] - p[0] - p[1]) ** 2))
    J = sp.expand(3 * E**4 - 6 * E**2 * (a**2 + b**2) - (a**2 - b**2) ** 2)
    P("  J is the same polynomial for the three pairs of rows and the three pairs of columns: %s" % (len(Js) == 1))
    P("  J = 3E^4 - 6E^2(a^2 + b^2) - (a^2 - b^2)^2: %s" % (Js == {J}))
    ok &= Js == {J}
    P("  J at the Sallows near miss cannot be evaluated (not magic); at a real magic point E=1, a=0.3, b=0.2: %s"
      % J.subs({E: 1, a: sp.Rational(3, 10), b: sp.Rational(1, 5)}))
    P("  det(R R^T) = det(3 e^2 I) = 27 e^6 for an orthogonal-up-to-scale root matrix; 27 is not a square: %s"
      % (not is_sq(27)))
    P("# matches" if ok else "# DIFFERS")
    print("\n".join(out))


if __name__ == "__main__":
    main()
