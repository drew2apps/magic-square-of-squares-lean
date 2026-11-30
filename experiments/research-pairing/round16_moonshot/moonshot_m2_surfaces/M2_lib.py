"""Written by an AI model, not read by a person.

M2_lib.py: common code of experiments/research-pairing/moonshot_m2_surfaces (round 16, lane M2).

The genus-one curves of the second-descent chain on the exceptional locus, as elliptic curves over Q(T), T = r/s.
  square type        (m, n) = (T^2 - 1, 2T)                 m^2 + n^2 = (T^2 + 1)^2
  twice-square type  (m, n) = (T^2 + 2T - 1, T^2 - 2T - 1)   m^2 + n^2 = 2 (T^2 + 1)^2   (the partner of the above)
The quartics are those of SECOND_DESCENT.md section 2 in the variable z (called s there; z = -i t):
  L1 = m - n z, L2 = m + n z, L3 = n + m z, L4 = n - m z, L5 = 1 - z, L6 = 1 + z,
  q+ = S z^2 - 2 D z + S, q- = S z^2 + 2 D z + S   (S = m^2 + n^2, D = m^2 - n^2).
The 24 keys (one per orbit of z -> -z) and the model x = A/(z - r) are taken from the repository's
nine_ratios_routes/NR_lib.py (family, weier); M2_inventory.py checks this file against NR_lib at numerical ratios.

Needs cypari2 (PARI as a library).  No Sage.
"""
import sys
from pathlib import Path
from fractions import Fraction as Fr
from math import gcd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'nine_ratios_routes'))
import NR_lib  # noqa: E402  (repository code: the 24 keys, the numerical quartics, weier)
import cypari2  # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(2 * 10 ** 9, silent=True)
pari.default('parisizemax', 3 * 10 ** 9)
T = pari('T'); Z = pari('z'); X = pari('x')

KEYS = list(NR_lib.family(5, 2).keys())          # 24 keys, in the repository's order
EVEN = ('1234', '1256', '3456')                   # the three quartics even in z (cannot close a ratio)
ROOT = {'1': 'm/n', '2': '-m/n', '3': '-n/m', '4': 'n/m', '5': '1', '6': '-1'}


def mn(typ):
    if typ == 'sq':
        return T ** 2 - 1, 2 * T
    if typ == 'tw':
        return T ** 2 + 2 * T - 1, T ** 2 - 2 * T - 1
    raise ValueError(typ)


def factors(m, n):
    S = m * m + n * n; D = m * m - n * n
    lin = {'1': (m - n * Z, m / n), '2': (m + n * Z, -m / n), '3': (n + m * Z, -n / m), '4': (n - m * Z, n / m),
           '5': (1 - Z, pari(1)), '6': (1 + Z, pari(-1))}
    quad = {'+': S * Z ** 2 - 2 * D * Z + S, '-': S * Z ** 2 + 2 * D * Z + S}
    return lin, quad


def quartic(m, n, key):
    """The quartic of the key and its first rational root (the convention of NR_lib.quartic)."""
    lin, quad = factors(m, n); Q = pari(1); r = None
    for c in key:
        if c in quad:
            Q = Q * quad[c]
        else:
            Q = Q * lin[c][0]
            if r is None:
                r = lin[c][1]
    return Q, r


def weier(Q, r, d):
    """Y^2 = d Q(z), Q(r) = 0; x = A/(z - r): y^2 = x^3 + a2 x^2 + a4 x + a6 (as NR_lib.weier)."""
    h = pari('h')
    P = pari.subst(Q, Z, r + h)
    c = [pari.polcoef(P, k, h) for k in range(5)]
    assert c[0] == 0
    A, B, C, E0 = d * c[1], d * c[2], d * c[3], d * c[4]
    return [B, A * C, A * A * E0], A


def subsT(f, t0):
    return pari.subst(f, T, pari(t0))


# ---------------------------------------------------------------------------------------------------------------
# classes
# ---------------------------------------------------------------------------------------------------------------

def is_gauss_square(w):
    """Is the Gaussian rational w = x + i y a square in Q(i)?  (a + bi)^2 = w  iff  N(w) = n^2 and (n + x)/2 = a^2."""
    x = pari.real(w); y = pari.imag(w)
    N = x * x + y * y
    if N == 0:
        return True
    if not pari.issquare(N):
        return False
    nn = pari.sqrt(N) if False else pari.sqrtint(pari.numerator(N)) / pari.sqrtint(pari.denominator(N))
    for sg in (1, -1):
        a2 = (sg * nn + x) / 2
        b2 = (sg * nn - x) / 2
        if a2 >= 0 and b2 >= 0 and pari.issquare(a2) and pari.issquare(b2):
            return True
    return False


def gauss_class(P):
    """P a non-zero polynomial in T with coefficients in Q(i).  Returns (d, True) with d in Q[T] squarefree and
    d * P a square in Q(i)[T], or (description, False) if the class of P in K(T)^*/K(T)^*2 is not rational."""
    fa = pari.factor(P, pari('I'))
    odd = pari(1); c = pari.pollead(P, T) if pari.poldegree(P, T) > 0 else P
    rows = len(fa[0])
    for k in range(rows):
        f, e = fa[0][k], int(fa[1][k])
        if pari.poldegree(f, T) <= 0:
            continue
        f = f / pari.pollead(f, T)
        if e % 2:
            odd = odd * f
    if pari.imag(odd) != 0:
        return (str(odd), False)
    # constant: c * (rational d0) must be a square in K, d0 squarefree; d0 and -d0 give the same class
    N = pari.norm(c)
    primes = sorted(set([2] + [int(p) for p in pari.factor(pari.numerator(N))[0]] + [int(p) for p in pari.factor(pari.denominator(N))[0]]))
    primes = [p for p in primes if p > 1]
    for mask in range(1 << len(primes)):
        d0 = 1
        for j, p in enumerate(primes):
            if (mask >> j) & 1:
                d0 *= p
        if is_gauss_square(c * d0):
            return (pari(d0) * odd, True)
    return ('constant ' + str(c) + ' * ' + str(odd), False)


def sqfree_poly(f):
    """Squarefree part of a rational function f in Q(T): (squarefree integer) * (primitive squarefree polynomial)."""
    f = pari(f)
    fa = pari.factor(f)
    out = pari(1)
    const = pari(1)
    for k in range(len(fa[0])):
        g, e = fa[0][k], int(fa[1][k])
        if pari.poldegree(g, T) <= 0 or g.type() in ('t_INT', 't_FRAC'):
            if e % 2:
                const = const * g
        else:
            c = pari.content(g)
            g0 = g / c
            if pari.pollead(g0, T) < 0:
                g0 = -g0; c = -c
            if e % 2:
                out = out * g0; const = const * c
            else:
                pass
    # the unit left over: f / prod g^e
    prod = pari(1)
    for k in range(len(fa[0])):
        prod = prod * fa[0][k] ** fa[1][k]
    const = const * (f / prod)
    num = int(pari.numerator(const)); den = int(pari.denominator(const))
    co = int(pari.core(num * den))
    return pari(co) * out


# ---------------------------------------------------------------------------------------------------------------
# invariants over Q(T)
# ---------------------------------------------------------------------------------------------------------------

def c4c6(ai):
    a2, a4, a6 = ai
    b2 = 4 * a2; b4 = 2 * a4; b6 = 4 * a6
    c4 = b2 * b2 - 24 * b4
    c6 = -b2 ** 3 + 36 * b2 * b4 - 216 * b6
    return c4, c6


def poly_factors(f):
    """Irreducible non-constant factors over Q (monic-normalised primitive) of the rational function f, with exponents."""
    out = {}
    if f == 0:
        return out
    fa = pari.factor(pari(f))
    for k in range(len(fa[0])):
        g, e = fa[0][k], int(fa[1][k])
        if g.type() == 't_POL' and pari.poldegree(g, T) > 0:
            g0 = g / pari.content(g)
            if pari.pollead(g0, T) < 0:
                g0 = -g0
            out[str(g0)] = out.get(str(g0), 0) + e
    return out


def val(f, pstr):
    if f == 0:
        return 10 ** 6
    p = pari(pstr)
    num = pari.numerator(pari(f)); den = pari.denominator(pari(f))
    v = 0
    if num.type() == 't_POL':
        v += int(pari.valuation(num, p))
    if den.type() == 't_POL':
        v -= int(pari.valuation(den, p))
    return v


def degr(f):
    if f == 0:
        return -10 ** 6
    num = pari.numerator(pari(f)); den = pari.denominator(pari(f))
    dn = int(pari.poldegree(num, T)) if num.type() == 't_POL' else 0
    dd = int(pari.poldegree(den, T)) if den.type() == 't_POL' else 0
    return dn - dd


def minimal_c4c6(c4, c6):
    """Polynomials (c4, c6) in Q[T], minimal at every finite place: no irreducible p with v(c4) >= 4 and v(c6) >= 6."""
    fs = set(poly_factors(c4)) | set(poly_factors(c6))
    u = pari(1)
    for p in fs:
        k = min(val(c4, p) // 4, val(c6, p) // 6)
        u = u * pari(p) ** k
    return c4 / u ** 4, c6 / u ** 6


def kodaira(v4, v6, vd):
    """Kodaira type from the valuations of a minimal (c4, c6, Delta); residue characteristic 0."""
    if vd == 0:
        return 'I0', 1, 0
    if v4 == 0:
        return 'I%d' % vd, vd, vd
    table = {2: ('II', 1), 3: ('III', 2), 4: ('IV', 3), 8: ('IV*', 7), 9: ('III*', 8), 10: ('II*', 9)}
    if vd in table and not (v4 == 2 and v6 == 3):
        name, mv = table[vd]
        return name, mv, vd
    if vd == 6 and (v4 > 2 or v6 > 3 or (v4 >= 2 and v6 >= 3)):
        if v4 == 2 and v6 == 3:
            return 'I0*', 5, 6
        return 'I0*', 5, 6
    if v4 == 2 and v6 == 3 and vd > 6:
        return 'I%d*' % (vd - 6), vd - 6 + 5, vd
    raise ValueError((v4, v6, vd))


def surface_data(ai):
    """Minimal model data of the elliptic surface of y^2 = x^3 + a2 x^2 + a4 x + a6 over P^1_T."""
    c4, c6 = c4c6(ai)
    c4, c6 = minimal_c4c6(c4, c6)
    D = (c4 ** 3 - c6 ** 2) / 1728
    assert D != 0
    N = 0
    while not (degr(c4) <= 4 * N and degr(c6) <= 6 * N):
        N += 1
    N = max(N, 1) if (degr(c4) > 0 or degr(c6) > 0) else N
    j = c4 ** 3 / D
    fibres = []
    for p, e in sorted(poly_factors(D).items()):
        name, mv, eu = kodaira(val(c4, p), val(c6, p), e)
        fibres.append((p, int(pari.poldegree(pari(p), T)), name, mv, eu))
    v4, v6, vd = 4 * N - degr(c4), 6 * N - degr(c6), 12 * N - degr(D)
    assert not (v4 >= 4 and v6 >= 6)
    if vd > 0:
        name, mv, eu = kodaira(v4, v6, vd)
        fibres.append(('1/T', 1, name, mv, eu))
    euler = sum(d * eu for (_, d, _, _, eu) in fibres)
    assert euler == 12 * N, (euler, N)
    triv = 2 + sum(d * (mv - 1) for (_, d, _, mv, _) in fibres)
    tw = sqfree_poly(c4 * c6) if (c4 != 0 and c6 != 0) else None
    return {'c4': c4, 'c6': c6, 'disc': D, 'N': N, 'euler': 12 * N, 'j': j, 'fibres': fibres, 'trivial_rank': triv,
            'twist_class': tw}


def two_isogenous(ai):
    """The curves 2-isogenous over Q(T): for each root e in Q(T) of the cubic, y^2 = x(x^2 - 2a x + a^2 - 4b)."""
    a2, a4, a6 = ai
    f = X ** 3 + a2 * X ** 2 + a4 * X + a6
    fa = pari.factor(pari.numerator(f) if False else f * pari.denominator(pari.content(f)))
    out = []
    for k in range(len(fa[0])):
        g = fa[0][k]
        if g.type() == 't_POL' and pari.variable(g) == X and pari.poldegree(g, X) == 1:
            e = -pari.polcoef(g, 0, X) / pari.polcoef(g, 1, X)
            a = 3 * e + a2; b = 3 * e * e + 2 * a2 * e + a4
            out.append(([-2 * a, a * a - 4 * b, pari(0)], e))
    return out


def fourth_free(c):
    """c4 of a minimal model with c6 = 0 (j = 1728), modulo fourth powers of Q(T)^*: a canonical string."""
    fa = pari.factor(pari(c)); out = pari(1); const = pari(c)
    for k in range(len(fa[0])):
        g, e = fa[0][k], int(fa[1][k])
        if g.type() == 't_POL' and pari.poldegree(g, T) > 0:
            g0 = g / pari.content(g)
            if pari.pollead(g0, T) < 0:
                g0 = -g0
            out = out * g0 ** (e % 4); const = const / g ** e * (g / g0) ** 0
    const = pari(c) / pari.pollead(pari(c), T) * pari.pollead(pari(c), T)
    lead = pari(c) / out
    # lead is a rational function equal to (constant) * (fourth powers); evaluate the constant by leading coefficients
    num = pari.numerator(lead); den = pari.denominator(lead)
    cst = (pari.pollead(num, T) if num.type() == 't_POL' else num) / (pari.pollead(den, T) if den.type() == 't_POL' else den)
    sgn = -1 if cst < 0 else 1
    cst = abs(cst); n_, d_ = int(pari.numerator(cst)), int(pari.denominator(cst))
    val_ = 1
    fa2 = pari.factor(n_ * d_ ** 3)
    for k in range(len(fa2[0])):
        val_ *= int(fa2[0][k]) ** (int(fa2[1][k]) % 4)
    return str(pari(sgn * val_) * out)


def iso_key(sd):
    if sd['c6'] == 0:
        return ('1728', fourth_free(sd['c4']))
    return (str(sd['j']), str(sd['twist_class']))


def numeric_model(ai, t0):
    return [0, subsT(ai[0], t0), 0, subsT(ai[1], t0), subsT(ai[2], t0)]
