"""Written by an AI model, not read by a person.

CK2_polys.py (hostile review of Theorem M2-U, item 3): the 7 + 17 polynomials F_{a,a'}(T) recomputed by a second
method, and their rational roots by a second method.  Does not import M2c_uniform.py and does not use PARI's
ellmul, ellinit or nfroots.  Run from the repository root (about 3 minutes):

    python3 -I experiments/research-pairing/moonshot_m2_check/CK2_polys.py

Method.
 (i)  The lists of pairs are generated from the inequalities themselves over a range much larger than needed:
      square type: a, a' odd (both signs reduce to a > a' >= 1), 0 < a^2 - a'^2 < 48, searched for a < 200;
      twice-square type: b > b' >= 1 (any parity), b^2 - b'^2 < 24, searched for b < 200.
 (ii) X(aP) from the division polynomials of the short model y^2 = x^3 + A x + B (x = X + a2/3), evaluated at the
      section: psi_1 = 1, psi_2 = 2y, psi_3, psi_4 by the closed formulas, then
      psi_{2k+1} = psi_{k+2} psi_k^3 - psi_{k-1} psi_{k+1}^3,  psi_{2k} = psi_k (psi_{k+2} psi_{k-1}^2 - psi_{k-2} psi_{k+1}^2) / (2y),
      x(aP) = x - psi_{a-1} psi_{a+1} / psi_a^2.  All psi_a(P) are elements of Q[T]; PARI is used only for
      arithmetic, gcd and reduction mod p of polynomials in Q[T].
 (iii) Control of (ii): at T0 = 3/2, 5/2, 7/4 the value X(aP)(T0) equals the X-coordinate of a P(T0) computed with
      Python Fractions by repeated chord-tangent addition (my own code), for every a used.
 (iv) F = numerator of X(aP) X(a'P) - c^2 in lowest terms; F != 0; its degree (compared with the degrees printed
      in M2c_uniform_sections.txt, which this script reads as text only).
 (v)  Rational roots.  Write F = T^i (T - 1)^j (T + 1)^k F1 with F1(0) F1(1) F1(-1) != 0.  If for one prime p not
      dividing the leading coefficient of F1 the reduction F1 mod p has no root in F_p, then F1 has no rational
      root (a rational root u/v in lowest terms has p not dividing v, because p does not divide the leading
      coefficient, so it reduces to a root mod p).  The prime found is printed.
Last line "# matches" if every F is non-zero, the controls hold, the degrees agree with M2c's output, and the
rational roots are exactly {0, 1, -1} (square type; all three bad fibres) and none (twice-square type).
"""
import sys, re
from fractions import Fraction as Fr
from pathlib import Path
import cypari2
HERE = Path(__file__).resolve().parent
pari = cypari2.Pari(); pari.allocatemem(1200 * 10 ** 6, silent=True)
T = pari('T')
ok = True

# (i) the lists
LIST = {'sq': [(a, b) for a in range(1, 200, 2) for b in range(1, a, 2) if a * a - b * b < 48],
        'tw': [(a, b) for a in range(1, 200) for b in range(1, a) if a * a - b * b < 24]}
print('(i) square type: odd a > a\' >= 1 with a^2 - a\'^2 < 48, a < 200: %d pairs %s' % (len(LIST['sq']), LIST['sq']))
print('(i) twice-square type: b > b\' >= 1 with b^2 - b\'^2 < 24, b < 200: %d pairs %s' % (len(LIST['tw']), LIST['tw']))
# beyond the range: a^2 - a'^2 >= a^2 - (a-2)^2 = 4a - 4 >= 48 for a >= 13 (odd); b^2 - (b-1)^2 = 2b - 1 >= 24 for b >= 13
ok = ok and len(LIST['sq']) == 7 and len(LIST['tw']) == 17
their = {}
for l in (HERE.parent / 'moonshot_m2_surfaces' / 'M2c_uniform_sections.txt').read_text().splitlines():
    mm = re.match(r'(sq|tw) \(\s*(\d+),\s*(\d+)\): F is not zero, degree (\d+), rational roots: (.*)', l)
    if mm:
        their[(mm.group(1), int(mm.group(2)), int(mm.group(3)))] = (int(mm.group(4)), mm.group(5))


def fam(typ, t):
    if typ == 'sq':
        m, n = t ** 2 - 1, 2 * t
    else:
        m, n = t ** 2 + 2 * t - 1, t ** 2 - 2 * t - 1
    k = t ** 2 + 1
    S = m * m + n * n; c = 2 * S * m * m * n * n
    e = [-c, -2 * S * m ** 4, -2 * S * n ** 4]
    a2 = -(e[0] + e[1] + e[2]); a4 = e[0] * e[1] + e[0] * e[2] + e[1] * e[2]; a6 = -e[0] * e[1] * e[2]
    P = (c, 2 * c * k ** 3) if typ == 'sq' else (0 * t, 2 * c * m * n * k)
    return c, (a2, a4, a6), P


def frac_mul(a2, a4, a6, P, N):
    """X-coordinates of jP, j = 1..N, with Fractions: repeated addition of P (None = O)."""
    def add(P1, P2):
        if P1 is None: return P2
        if P2 is None: return P1
        x1, y1 = P1; x2, y2 = P2
        if x1 == x2:
            if y1 + y2 == 0: return None
            lam = (3 * x1 * x1 + 2 * a2 * x1 + a4) / (2 * y1)
        else:
            lam = (y2 - y1) / (x2 - x1)
        x3 = lam * lam - a2 - x1 - x2
        return (x3, lam * (x1 - x3) - y1)
    out = {}; Q = None
    for j in range(1, N + 1):
        Q = add(Q, P); out[j] = Q[0]
    return out


def deg(f):
    return -1 if f == 0 else int(pari.poldegree(f))


for typ in ('sq', 'tw'):
    c, (a2, a4, a6), P = fam(typ, T)
    N = max(a for pr in LIST[typ] for a in pr)
    # short model
    A = a4 - a2 * a2 / 3; B = a6 - a2 * a4 / 3 + 2 * a2 ** 3 / 27
    x = P[0] + a2 / 3; y = P[1]
    assert y * y == x ** 3 + A * x + B
    psi = {0: 0 * T, 1: 1 + 0 * T, 2: 2 * y, 3: 3 * x ** 4 + 6 * A * x * x + 12 * B * x - A * A,
           4: 4 * y * (x ** 6 + 5 * A * x ** 4 + 20 * B * x ** 3 - 5 * A * A * x * x - 4 * A * B * x - 8 * B * B - A ** 3)}
    for j in range(5, N + 2):
        k = j // 2
        if j % 2:
            psi[j] = psi[k + 2] * psi[k] ** 3 - psi[k - 1] * psi[k + 1] ** 3
        else:
            num = psi[k] * (psi[k + 2] * psi[k - 1] ** 2 - psi[k - 2] * psi[k + 1] ** 2)
            psi[j] = num / (2 * y)
            assert psi[j].type() == "t_POL" and psi[j] * (2 * y) == num
    X = {}
    for a in range(1, N + 1):
        assert psi[a] != 0, 'the section is torsion'
        X[a] = x - psi[a - 1] * psi[a + 1] / psi[a] ** 2 - a2 / 3
    # (iii) control with Fractions
    nchk = 0
    for T0 in (Fr(3, 2), Fr(5, 2), Fr(7, 4)):
        c0, (b2, b4, b6), P0 = fam(typ, T0)
        ref = frac_mul(b2, b4, b6, (Fr(P0[0]), Fr(P0[1])), N)
        for a in range(1, N + 1):
            v = pari.subst(X[a], T, pari('%d/%d' % (T0.numerator, T0.denominator)))
            vf = Fr(int(pari.numerator(v)), int(pari.denominator(v)))
            if vf != ref[a]:
                ok = False; print('CONTROL FAILS', typ, a, T0)
            nchk += 1
    print('%s: (iii) X(aP)(T0) from the division polynomials = X(a P(T0)) by Fractions: %d of %d comparisons (a <= %d, three T0)' % (typ, nchk, nchk, N))
    print('%s: degrees (numerator, denominator) of X(aP): %s' % (typ, {a: (deg(pari.numerator(X[a])), deg(pari.denominator(X[a]))) for a in sorted({a for pr in LIST[typ] for a in pr})}))
    allroots = set()
    for (a, b) in LIST[typ]:
        F = pari.numerator(X[a] * X[b] - c * c)
        if F == 0:
            ok = False; print('%s (%d, %d): IDENTITY' % (typ, a, b)); continue
        F = F / pari.content(F)
        d = deg(F)
        mult = {}
        F1 = F
        for r0 in (0, 1, -1):
            lin = T - r0; e = 0
            while pari.subst(F1, T, r0) == 0:
                F1 = F1 / lin; e += 1
            if e:
                mult[r0] = e; allroots.add(r0)
        lc = int(pari.pollead(F1)); pfound = None
        for p in pari.primes(400):
            p = int(p)
            if lc % p == 0:
                continue
            Fp = F1 * pari.Mod(1, p)
            if all(pari.subst(Fp, T, z) != 0 for z in range(p)):
                pfound = p; break
        if pfound is None:
            ok = False
        th = their.get((typ, a, b))
        same_deg = th is not None and th[0] == d
        ok = ok and same_deg
        print('%s (%2d, %2d): F != 0, degree %d (M2c: %s, %s); F = T^%d (T-1)^%d (T+1)^%d F1, deg F1 = %d; F1 has no root mod p = %s, so no rational root' % (
            typ, a, b, d, th[0] if th else '?', 'same' if same_deg else 'DIFFERENT', mult.get(0, 0), mult.get(1, 0), mult.get(-1, 0), deg(F1), pfound))
        sys.stdout.flush()
    print('%s: rational roots over all %d pairs: %s' % (typ, len(LIST[typ]), sorted(allroots)))
    ok = ok and (sorted(allroots) == [-1, 0, 1] if typ == 'sq' else not allroots)
print('# matches' if ok else '# DIFFERS')
