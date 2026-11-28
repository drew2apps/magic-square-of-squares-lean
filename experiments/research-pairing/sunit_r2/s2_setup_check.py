"""Written by an AI model, not read by a person.

Checks of the set-up of SUNIT_R2.md (consistency tests, not proofs). Run from the repository root:
    python3 -I experiments/research-pairing/sunit_r2/s2_setup_check.py

Part 1. For e = p^k q^l: the set of x > 0 with e^2 - x and e^2 + x both squares equals the set of
        |e^2 Im(z^alpha w^beta)|, (alpha, beta) != 0 in [-k,k] x [-l,l] modulo sign, and
        v_p(x) = 2(k - |alpha|) if alpha != 0 and v_p(x) >= 2k if alpha = 0; the same for q and beta
        (so a primitive configuration has A = k, B = l).
Part 2. The first ultrametric step as an equivalence that can be tested without a solution: for a pattern with
        alpha_a = alpha_b = A > |alpha_c| (signs normalised), E = sum eps_x Im(G_x^2) satisfies
        p^{2g} | E  <=>  p^{2g} | R, where g = A - |alpha_c|, u = |beta_a - beta_b|, and
        R = Re(sigma^{2u}) if eps_a = eps_b, R = Im(sigma^{2u}) otherwise.
Part 3. Bremner's square (centre root 425 = 5^2 * 17): exponents of its two full lines, and why it is not a
        seven-square configuration in the sense of the note.
"""
import sys
import itertools
import math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from s2lib import gmul, gconj, gpow, gauss_prime, half_plane, x_table  # noqa: E402

ok = True


def val(n, p):
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


# ---- Part 1
cases1 = [(5, 13, 1, 1), (5, 13, 2, 1), (5, 13, 1, 2), (5, 17, 2, 1), (13, 17, 1, 1), (5, 29, 2, 1),
          (5, 13, 2, 2), (5, 13, 3, 1), (13, 5, 1, 3), (17, 29, 1, 1), (5, 37, 3, 1), (5, 41, 1, 2)]
n_x = 0
for (p, q, k, l) in cases1:
    e = p ** k * q ** l
    brute = set()
    s = 1
    while 2 * s * s < 2 * e * e:
        t2 = 2 * e * e - s * s
        t = math.isqrt(t2)
        if t * t == t2 and t > s:
            brute.add((t * t - s * s) // 2)
        s += 1
    tab = x_table(gauss_prime(p), gauss_prime(q), k, l)
    form = set(abs(v) for v in tab.values())
    if brute != form or len(form) != len(tab):
        ok = False
        print("PART 1 FAILS", p, q, k, l)
    for (al, be), v in tab.items():
        n_x += 1
        bad_p = (val(v, p) != 2 * (k - abs(al))) if al != 0 else (val(v, p) < 2 * k)
        bad_q = (val(v, q) != 2 * (l - abs(be))) if be != 0 else (val(v, q) < 2 * l)
        if bad_p or bad_q:
            ok = False
            print("PART 1 valuation FAILS", p, q, k, l, al, be)
print("part 1: %d centre roots e = p^k q^l, %d values x; brute-force list of x equals the formula list: %s"
      % (len(cases1), n_x, ok))

# ---- Part 2
n2 = 0
n2_div = 0
for (p, q) in [(5, 13), (13, 5), (5, 17), (17, 5), (13, 17), (5, 29), (29, 13), (5, 37), (41, 5)]:
    pi, si = gauss_prime(p), gauss_prime(q)
    for (k, l) in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 2), (2, 3), (3, 3)]:
        tab = x_table(pi, si, k, l)
        vecs = [v for v in half_plane(k, l)]
        top = [v for v in vecs if v[0] == k]
        low = [v for v in vecs if v[0] < k]
        for va, vb in itertools.combinations(top, 2):
            u = abs(va[1] - vb[1])
            s2u = gpow(si, 2 * u)
            for vc in low:
                g = k - vc[0]
                for ea, eb in [(1, 1), (1, -1)]:
                    R = s2u[0] if ea == eb else s2u[1]
                    for ec in (1, -1):
                        E = ea * tab[va] + eb * tab[vb] + ec * tab[vc]
                        n2 += 1
                        lhs = (E % p ** (2 * g) == 0)
                        rhs = (R % p ** (2 * g) == 0)
                        n2_div += lhs
                        if lhs != rhs:
                            ok = False
                            print("PART 2 FAILS", p, q, k, l, va, vb, vc, ea, eb, ec)
print("part 2: %d (primes, exponents, pattern, signs) cases; equivalence p^{2g} | E <=> p^{2g} | R holds in all: %s;"
      " the divisibility itself holds in %d of them" % (n2, ok, n2_div))

# ---- Part 3
e = 425
tab = x_table(gauss_prime(5), gauss_prime(17), 2, 1)
inv = {abs(v): key for key, v in tab.items()}
full = [97104, 138600]
rest = [41496, 180096]
for d in full:
    if d not in inv:
        ok = False
print("part 3: Bremner's square, centre root 425 = 5^2 * 17. Full lines 97104, 138600 have exponents (alpha, beta) =",
      [inv.get(d) for d in full])
print("        the other two deviations 41496 = 138600 - 97104 and 180096 are full lines:",
      [d in inv for d in rest], "(so it has two full lines, not three)")
allx = sorted(inv)
best = min((abs(a + b - c), a, b, c) for a in allx for b in allx for c in allx if a <= b)
print("        all 7 deviations of full lines for e = 425:", allx)
print("        smallest |x1 + x2 - x3| over them:", best[0], "at", best[1:])
if best[0] == 0:
    ok = False

print("# matches" if ok else "# DIFFERS")
