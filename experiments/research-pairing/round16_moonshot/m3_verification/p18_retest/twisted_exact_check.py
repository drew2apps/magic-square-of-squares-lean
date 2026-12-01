"""Written by an AI model (p18), not read by a person.

Independent exact check (PARI over Q, no use of the node conditions of sdx.py) for the characters with
dim H_m^T = 1 at m = 4 (the three D4-orbits of two-line characters: ten characters) and m = 5 (four orbits,
twelve characters): the unique tensor is NOT regular on the resolution.

1. The tensor: the kernel of the LINE conditions of sdx.py (one vector) modulo eight primes, normalised at its first
   non-zero coordinate, lifted to Q by the Chinese remainder theorem and rational reconstruction.  Phi = sum c x^a w^g
   (w = x cross dx), eta = Phi / prod l^e_l.
2. Check exactly over Q that eta is in H_m^T: along every cell line l (chart x = P0 + s P1 + f Q, f = l), with
   f = y^2 (the double cover), theta^2 = eta^2 * prod_{T} l has no pole in y (squaring removes the square root and
   keeps the pole/no-pole alternative: a symmetric tensor and its square have poles along the same divisors).
3. At each triple point, in the chart A = t^2, B = t^2 s^2 of the resolution (A, B = two of the three lines through
   the point divided by a linear form L with L(point) != 0), for s = 3/7: the minimal t-order of the coefficients of
   theta^2.  A negative order is a pole of theta^2, hence of theta = eta * sqrt(prod_T l), along the exceptional
   curves over that point: the tensor is not regular on V~.
Since dim H_m^T = 1 modulo a prime (an upper bound over Q) and the lifted tensor is a non-zero element of H_m^T
over Q, H_m^T is spanned by it, and step 3 shows that the regular subspace is 0, by a computation that does not
use sdx.node_conditions.
"""
import sys
from math import gcd
from pathlib import Path

import cypari2

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sdx  # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(4 * 10**9, silent=True)
P = pari
PRIMES = [1000000007, 998244353, 1000000009, 999999937, 999999929, 999999893, 999999883, 999999797]


def ratrec(a, M):
    """rational reconstruction of a mod M (|num|, den <= sqrt(M/2))."""
    a %= M
    r0, r1, s0, s1 = M, a, 0, 1
    bound = int((M // 2) ** 0.5)
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound or gcd(r1, s1) != 1:
        return None
    return (r1 if s1 > 0 else -r1), abs(s1)


def lift(m, T):
    vecs, sp0 = [], None
    for p in PRIMES:
        sp = sdx.Space(m, T, p)
        K = sdx.null_basis(sp.all_line_rows(), sp.n, p)
        assert K.shape[1] == 1, K.shape
        v = [int(x) for x in K[:, 0]]
        piv = next(i for i, x in enumerate(v) if x)
        inv = pow(v[piv], -1, p)
        vecs.append((p, piv, [x * inv % p for x in v]))
        sp0 = sp
    assert len({piv for _, piv, _ in vecs}) == 1
    M, res = 1, [0] * sp0.n
    for p, _, v in vecs:
        res = [int(pari.chinese(pari.Mod(r, M), pari.Mod(x, p)).lift()) for r, x in zip(res, v)] if M > 1 else v[:]
        M *= p
    out = []
    for x in res:
        q = ratrec(x, M)
        assert q is not None
        out.append(q)
    return sp0, out


def run(m, T):
    sp, coeffs = lift(m, T)
    terms = []
    for (ia, ig), (num, den) in zip(sp.unk, coeffs):
        if num:
            a, g = sp.alphas[ia], sp.gammas[ig]
            terms.append('(%d/%d)*x0^%d*x1^%d*x2^%d*w0^%d*w1^%d*w2^%d' % ((num, den) + a + g))
    P('Phi = ' + ' + '.join(terms))
    G = '*'.join('(%d*x0+%d*x1+%d*x2)^%d' % (sdx.LINES[i] + (sp.e[i],)) for i in range(9))
    PT = '*'.join('(%d*x0+%d*x1+%d*x2)' % sdx.LINES[i] for i in sorted(T)) or '1'
    P('Gfull = ' + G)
    P('PT = ' + PT)
    out = []
    # 2. along the lines (double cover f = y^2)
    line_ok = []
    for i in range(9):
        P0, P1, Q = sdx.line_chart(sdx.LINES[i])
        P('xv = [%d,%d,%d]~ + (5/11)*[%d,%d,%d]~ + y^2*[%d,%d,%d]~' % (P0 + P1 + Q))
        P('dxv = [%d,%d,%d]~*dS + 2*y*[%d,%d,%d]~*dY' % (P1 + Q))
        P('wv = [xv[2]*dxv[3]-xv[3]*dxv[2], xv[3]*dxv[1]-xv[1]*dxv[3], xv[1]*dxv[2]-xv[2]*dxv[1]]')
        P('ph = substvec(Phi, [x0, x1, x2, w0, w1, w2], [xv[1], xv[2], xv[3], wv[1], wv[2], wv[3]])')
        P('num = ph^2 * substvec(PT, [x0, x1, x2], [xv[1], xv[2], xv[3]])')
        P('den = substvec(Gfull, [x0, x1, x2], [xv[1], xv[2], xv[3]])^2')
        vden = int(pari.valuation(P('den'), P('y')))
        vals = []
        for k in range(2 * m + 1):
            c = P('polcoef(polcoef(num, %d, dY), %d, dS)' % (k, 2 * m - k))
            vals.append(int(pari.valuation(c, P('y'))) - vden if c != 0 else 10**6)
        line_ok.append(min(vals) >= 0)
    out.append('in H_m^T (no pole of theta^2 along the nine cell lines, double-cover chart, s = 5/11): %s'
               % all(line_ok))
    # 3. at the triple points
    orders = []
    for pt, tr in sdx.triple_points():
        a, b = tr[0], tr[1]
        for Lc in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 2, 3)):
            if sdx.dot(Lc, pt) != 0:
                break
        P('Mt = [%d,%d,%d;%d,%d,%d;%d,%d,%d]' % (Lc + sdx.LINES[a] + sdx.LINES[b]))
        P('Mi = matsolve(Mt, matid(3))')
        P('xv = Mi * [1, t^2, t^2*(3/7)^2]~')
        P('dxv = Mi * [0, 2*t*dT, 2*t*(3/7)^2*dT + 2*t^2*(3/7)*dS]~')
        P('wv = [xv[2]*dxv[3]-xv[3]*dxv[2], xv[3]*dxv[1]-xv[1]*dxv[3], xv[1]*dxv[2]-xv[2]*dxv[1]]')
        P('ph = substvec(Phi, [x0, x1, x2, w0, w1, w2], [xv[1], xv[2], xv[3], wv[1], wv[2], wv[3]])')
        P('num = ph^2 * substvec(PT, [x0, x1, x2], [xv[1], xv[2], xv[3]])')
        P('den = substvec(Gfull, [x0, x1, x2], [xv[1], xv[2], xv[3]])^2')
        vden = int(pari.valuation(P('den'), P('t')))
        vals = []
        for k in range(2 * m + 1):
            c = P('polcoef(polcoef(num, %d, dT), %d, dS)' % (2 * m - k, k))
            vals.append(int(pari.valuation(c, P('t'))) - vden if c != 0 else 10**6)
        orders.append(min(vals))
    out.append('minimal t-order of theta^2 along the exceptional curves over the eight triple points %s: %s'
               % ([pt for pt, tr in sdx.triple_points()], orders))
    out.append('=> %s' % ('NOT regular on V~ (a pole along some exceptional curve)' if min(orders) < 0
                         else 'no pole found'))
    return out


if __name__ == '__main__':
    P('[x0, x1, x2, w0, w1, w2, s, y, t, dS, dY, dT]')
    print('Written by an AI model (p18), not read by a person: output of twisted_exact_check.py.')
    allbad = True
    for m in (4, 5):
        for T, size in sdx.d4_orbits():
            if not T:
                continue
            sp = sdx.Space(m, T, 1000000007)
            d0 = sp.n - sdx.rank(sp.all_line_rows(), 1000000007)
            if d0 != 1:
                continue
            res = run(m, T)
            print('m = %d, T = %s (orbit of %d), dim H_m^T = 1 (mod p):' % (m, sdx.tname(T), size))
            for line in res:
                print('   ' + line, flush=True)
            allbad &= res[-1].startswith('=> NOT')
    print('every such character has regular subspace 0:', allbad)
