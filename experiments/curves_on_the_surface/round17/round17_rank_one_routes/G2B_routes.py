"""Written by an AI model, not read by a person.

G2B_routes.py: the rank-one routes G2B-V, G2B-W, G2B-B+, G2B-B-, G2B-D as data: integral Weierstrass model, the
section, the relation between X(phi_1) and X(phi_2), the constant "rel" of the height comparison, and the number
K = (B + U + rel) / (unit * hhat(section)).  Imported by G2B_K.py, G2B_coverage.py, G2B_demo.py; run directly it
prints the routes at five pairs (a smoke test).

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_routes.py

Routes (S = m^2 + n^2; a solution is a rational t with the named forms squares):
 V  (square type, S = k^2; uses F0, F8, F4):   E: Y^2 = X (X + 2 m^2)(X + 2 n^2),  G = (2 n^2, 4 n^2 k)
      phi_1 = (2 n^2 t^2, .) from y^2 = F0 F4,  phi_2 = (2 m^2 t^2, .) from y^2 = F8 F4:  X_2 = (m^2/n^2) X_1,
      rel = 2 log max(m, n);  phi_1 = a G, phi_2 = a' G + (0,0), a, a' odd  ->  list: odd a != a', |a^2 - a'^2| <= K;
      equation X(aG) X(a'G) = 4 n^4.
 W  (twice-square type, S = 2 k^2; uses F0, F8, F4):   E: Y^2 = X (X + m^2)(X + n^2),  G = (-k^2, k (m^2 - n^2)/2)
      phi_1 = (n^2 t^2, .), phi_2 = (m^2 t^2, .);  both in 2E(Q):  phi_i = 2 b_i G + eps_i (0,0);  unit = 4;
      list: b != b' >= 1, |b^2 - b'^2| <= K.
 B+ (twice-square type; uses F0, F8 squares and L U a square):
      E: Y^2 = (X + k^4 m^2)(X^2 + 2 n^2 (k^4 - 2 m^2 n^2) X + k^8 n^4),  Q0 = (0, k^6 m n^2) = 2R,
      phi_1 = (n^2 k^4 t^2, .) from y^2 = F0 L U,  phi_2 = (n^2 k^4 / t^2, .) from y^2 = F8 L U:  X_1 X_2 = (n^2 k^4)^2,
      rel = 2 log (n^2 k^4);  phi_i = b_i Q0;  list: b > b' >= 1, b^2 - b'^2 <= K.
 B- : the same with m and n exchanged (maps from w^2 = t^2 F8 L U and w^2 = t^2 F0 L U).
 D  (square type; uses F0 F4 L U and F8 F4 L U squares, and F0 F4, F8 F4 squares):
      quartic q(x) = 2 (n^2 x + m^2)(x + 1)(S^2 x^2 + (2 S^2 - 16 m^2 n^2) x + S^2), E = Weierstrass model with
      x = -1 at infinity, X = A/(x + 1), A = 32 m^2 n^2 (m^2 - n^2);  G = image of x = 1, y = 4 k (m^2 - n^2);
      phi_1 at x = t^2, phi_2 at x = 1/t^2:  X_1 + X_2 = A,  rel = log(2 |A|);  phi_i = a_i G;
      list: a > a' >= 1, a^2 - a'^2 <= K.
B, U: the formula of scripts/census/second_descent/exact_last_pair.height_bounds (Silverman 1990, Thm 1.1, doubled for
PARI's normalisation), in floating point, on the integral model named above (as M2c_uniform.py does for E_a).
Needs cypari2.
"""
import sys
from math import log, isqrt
from fractions import Fraction as Fr
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import G2B_lib as G  # noqa: E402
pari = G.pari


def lg(x):
    return float(pari.log(pari(abs(x)) * pari('1.')))


def BU(a2, a4, a6):
    """B + U of exact_last_pair.height_bounds on y^2 = x^3 + a2 x^2 + a4 x + a6 (floating point)."""
    E = pari.ellinit([0, a2, 0, a4, a6])
    D = int(E.disc()); c4 = int(E[9]); b2 = 4 * a2
    j = Fr(c4 ** 3, D); jsize = max(abs(j.numerator), j.denominator)
    common = lg(D) / 6 + (lg(j.numerator) - lg(j.denominator) if abs(j) > 1 else 0.0) / 6 + (max(0.0, lg(b2) - log(12)) if b2 else 0.0) + (log(2) if b2 else 0.0)
    return 2 * common + lg(jsize) / 12 + 1.946 + 2.14


def route(name, r, s):
    """dict: E = [a2, a4, a6], G = (x, y) the section the list is written in, gen = the candidate generator
    modulo torsion (a point with G = unit_g * gen), rel, unit, kind."""
    if name in ('V', 'D'):
        m, n = G.ratio(r, s, 'sq'); S = m * m + n * n; k = isqrt(S); assert k * k == S
    else:
        m, n = G.ratio(r, s, 'tw'); S = m * m + n * n; k = isqrt(S // 2); assert 2 * k * k == S
    if name == 'B-':
        m, n = n, m
    if name == 'V':
        return {'E': [2 * S, 4 * m * m * n * n, 0], 'G': (2 * n * n, 4 * n * n * k), 'rel': 2 * log(max(m, n)), 'unit': 1,
                'kind': 'odd', 'mn': (m, n), 'half': False}
    if name == 'W':
        return {'E': [S, m * m * n * n, 0], 'G': (-k * k, k * (m * m - n * n) // 2), 'rel': 2 * log(max(m, n)), 'unit': 4,
                'kind': 'any', 'mn': (m, n), 'half': False}
    if name in ('B+', 'B-'):
        e = k ** 4 * m * m; a = 2 * n * n * (k ** 4 - 2 * m * m * n * n); b = k ** 8 * n ** 4
        return {'E': [e + a, e * a + b, e * b], 'G': (0, k ** 6 * abs(m) * n * n), 'rel': 2 * log(n * n * k ** 4), 'unit': 1,
                'kind': 'any', 'mn': (m, n), 'half': True}
    if name == 'D':
        x = pari('x'); h = pari('h')
        q = 2 * (n * n * x + m * m) * (x + 1) * (S * S * x ** 2 + (2 * S * S - 16 * m * m * n * n) * x + S * S)
        P = pari.subst(q, x, -1 + h)
        c = [int(pari.polcoef(P, i, h)) for i in range(5)]
        assert c[0] == 0 and c[1] == 32 * m * m * n * n * (m * m - n * n)
        A = c[1]
        y1 = 4 * k * (m * m - n * n)
        return {'E': [c[2], c[1] * c[3], c[1] ** 2 * c[4]], 'G': (Fr(A, 2), Fr(A * y1, 4)), 'rel': log(2 * abs(A)), 'unit': 1,
                'kind': 'any', 'mn': (m, n), 'A': A, 'half': None}
    raise ValueError(name)


def analyse(name, r, s, primes=(3, 5, 7, 11, 13, 17, 19), effort=1, need_rank=True, only_rank1=False):
    R = route(name, r, s)
    a2, a4, a6 = R['E']
    E = pari.ellinit([0, a2, 0, a4, a6])
    P = [pari(R['G'][0].numerator) / R['G'][0].denominator if isinstance(R['G'][0], Fr) else R['G'][0],
         pari(R['G'][1].numerator) / R['G'][1].denominator if isinstance(R['G'][1], Fr) else R['G'][1]]
    assert pari.ellisoncurve(E, P), (name, r, s)
    red = pari('(E)->my(v);[ellminimalmodel(E,&v),v]')(E)
    Em = pari.ellinit(red[0]); Pm = pari.ellchangepoint(P, red[1])
    out = {'route': name, 'r': r, 's': s, 'w': int(pari.ellrootno(Em))}
    if need_rank:
        pari.setrand(1)
        rk = pari.ellrank(Em, effort); out['hi'] = int(rk[1])     # only the proved upper bound is kept: PARI's lower bound depends on its random state (review, item 1)
        if only_rank1 and out['hi'] != 1:
            return out
    tors = pari.elltors(Em)
    out['tors'] = [int(v) for v in tors[1]]
    hG = float(pari.ellheight(Em, Pm))
    out['h'] = hG
    out['BU'] = BU(a2, a4, a6) + R['rel']
    out['K'] = out['BU'] / (R['unit'] * hG) if hG > 1e-9 else None
    # candidate generator: G divided by 2 as often as possible modulo torsion
    tg = list(tors[2])
    tp = [None]
    if len(tg) >= 1:
        o1 = int(tors[1][0]); tp = []
        for i in range(o1):
            base = pari.ellmul(Em, tg[0], i)
            if len(tg) == 2:
                for jx in range(int(tors[1][1])):
                    tp.append(pari.elladd(Em, base, pari.ellmul(Em, tg[1], jx)))
            else:
                tp.append(base)
    half = pari('(E,P)->my(Q);if(ellisdivisible(E,P,2,&Q),Q,0)')
    gen = Pm; two = 0
    while True:
        nxt = None
        for Tt in tp:
            Q = half(Em, pari.elladd(Em, gen, Tt))
            if Q != 0:
                nxt = Q; break
        if nxt is None:
            break
        gen = nxt; two += 1
    out['two'] = two                      # G = 2^two * gen + torsion, gen not in 2E + torsion
    out['div'] = [p for p in primes if pari.ellisdivisible(Em, gen, p)]
    # routes with one rational point of order 2 (B+, B-, D): the 2-isogeny map alpha = X - e modulo squares.
    # alpha(gen), alpha(T), alpha(gen + T) for B (must be non-squares: then ker alpha on <gen> + <T> is <2 gen>);
    # alpha(T) for D (must be a non-square: then ker alpha on <G> + <T> is <G>).
    if name in ('B+', 'B-', 'D'):
        x_ = pari('x')
        f = x_ ** 3 + a2 * x_ ** 2 + a4 * x_ + a6
        rts = pari.nfroots(None, f)
        assert len(rts) == 1
        e = rts[0]
        aT = pari.subst(pari.deriv(f, x_), x_, e)
        g0 = pari.ellchangepointinv(gen, red[1])
        aG = g0[0] - e
        sq = lambda v: bool(pari.issquare(v))
        out['alpha'] = [sq(aT), sq(aG), sq(aG * aT)]
    return out


def pair_list(kind, K):
    """The finite list of the route: 'odd': odd a > a' >= 1 with a^2 - a'^2 <= K; 'any': a > a' >= 1."""
    out = []
    a = 2
    while 2 * a - 1 <= K:
        for b in range(1, a):
            if a * a - b * b <= K and (kind == 'any' or (a % 2 == 1 and b % 2 == 1)):
                out.append((a, b))
        a += 1
    return out


if __name__ == '__main__':
    print('Written by an AI model, not read by a person.')
    for (r, s) in ((2, 1), (5, 2), (7, 4), (56, 5), (25, 24), (104, 33)):
        for name in ('V', 'W', 'B+', 'B-', 'D'):
            A = analyse(name, r, s)
            print('%-2s (%3d,%3d): rank upper bound %d, torsion %s, hhat(section) = %.3f, section = 2^%d * gen + torsion, gen divisible by %s, B+U+rel = %.1f, K = %.2f' % (
                name, r, s, A['hi'], A['tors'], A['h'], A['two'], A['div'], A['BU'], A['K']))
    print('# matches')
