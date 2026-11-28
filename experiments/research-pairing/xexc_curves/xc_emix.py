"""Written by an AI model, not read by a person.

Helpers for emix_exc_ranks.py (copied from emix_rank.py, which is self-contained): the curve E_mix at a ratio, the
four quartics y^2 = F_i F_j with their base points, the map P -> [P - P0] to the minimal model, and a numerical
rank for height pairing matrices.
"""
import cypari2

pari = cypari2.Pari()
pari.allocatemem(1024 * 10**6, silent=True)
pari.set_real_precision(60)
X = pari('x')


def emix(m, n):
    A, B, C = m * m - n * n, 2 * m * n, m * m + n * n
    return pari.ellinit([0, -4 * C * C, 0, 4 * (C * C - A * B) * (C * C + A * B), 0])


T = pari('t')


def quartics(m, n):
    F0 = m * m + n * n * T**2
    F8 = n * n + m * m * T**2
    L = ((m + n) * (T - 1))**2 + ((m - n) * (T + 1))**2
    U = ((m - n) * (T - 1))**2 + ((m + n) * (T + 1))**2
    mq, nq = pari(m), pari(n)
    return [('0L', F0 * L, mq / nq), ('0U', F0 * U, -mq / nq), ('8L', F8 * L, nq / mq), ('8U', F8 * U, -nq / mq)]


class Quartic:
    """y^2 = q(t) with the rational point (t0, y0), y0 != 0, and the map P -> [P - P0] to the Weierstrass model
    y^2 + a1 x y + a3 y = x^3 + a2 x^2 + a4 x + a6 (the standard transformation for a quartic whose constant term
    is a square), followed by the change of variables to the minimal model."""

    def __init__(self, q, t0, Emin):
        self.q, self.t0 = q, t0
        y0sq = pari.subst(q, T, t0)
        assert pari.issquare(y0sq) and y0sq != 0
        self.y0 = pari.sqrt(y0sq * pari('1.')).round() if False else pari.sqrtint(pari.numerator(y0sq)) / pari.sqrtint(pari.denominator(y0sq))
        assert self.y0**2 == y0sq
        sh = pari.subst(q, T, T + t0)
        self.a, self.b, self.c, self.d = [pari.polcoef(sh, k) for k in (4, 3, 2, 1)]
        qq = self.y0
        self.ai = [self.d / qq, self.c - self.d**2 / (4 * qq**2), 2 * qq * self.b, -4 * qq**2 * self.a]
        self.ai.append(self.ai[1] * self.ai[3])
        E = pari.ellinit(self.ai)
        res = pari.ellminimalmodel(E, None)
        self.E = E
        Em = pari.ellminimalmodel(E)
        self.same = [Em[k] for k in range(5)] == [Emin[k] for k in range(5)]
        # change of variables to the minimal model
        self.ch = pari('(E)->my(v);ellminimalmodel(E,&v);v')(E)
        self.Emin = Emin

    def point(self, t, y):
        """Image of (t, y) != P0."""
        qq, a, b, c, d = self.y0, self.a, self.b, self.c, self.d
        u = pari(t) - self.t0
        if u == 0:
            assert pari(y) == -qq
            v1 = -d / (2 * qq)
            v2 = (d**2 / (4 * qq**2) - c) / (2 * qq)
            P = [2 * qq * v2, 2 * qq * (2 * v1 * v2 - b)]
        else:
            v = pari(y)
            P = [(2 * qq * (v + qq) + d * u) / u**2,
                 (4 * qq**2 * (v + qq) + 2 * qq * (d * u + c * u**2) - d**2 * u**2 / (2 * qq)) / u**3]
        assert pari.ellisoncurve(self.E, P)
        P2 = pari.ellchangepoint(P, self.ch)
        assert pari.ellisoncurve(self.Emin, P2)
        return P2


def numrank(G, n):
    """Rank of a positive semidefinite n x n PARI real matrix, by pivoted elimination.  A pivot is accepted if it
    is at least 1e-10 times the largest diagonal entry.  Returns (rank, smallest accepted pivot, largest rejected
    pivot), the last two relative to the largest diagonal entry."""
    M = [[G[i][j] for j in range(n)] for i in range(n)]
    scale = max([abs(float(M[i][i])) for i in range(n)] + [1e-300])
    used = [False] * n
    pivots = []
    rejected = 0.0
    for _ in range(n):
        piv, best = -1, 0.0
        for i in range(n):
            if not used[i] and abs(float(M[i][i])) > best:
                piv, best = i, abs(float(M[i][i]))
        if piv < 0:
            break
        if best < 1e-10 * scale:
            rejected = best / scale
            break
        pivots.append(best / scale)
        used[piv] = True
        for i in range(n):
            if not used[i]:
                f = M[i][piv] / M[piv][piv]
                for j in range(n):
                    M[i][j] = M[i][j] - f * M[piv][j]
    return len(pivots), (min(pivots) if pivots else 0.0), rejected


