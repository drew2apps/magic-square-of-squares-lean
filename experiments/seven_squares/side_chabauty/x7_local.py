"""Written by an AI model (X7), not read by a person.

Exact local solubility of the curves  C_{mu}:  U(x, y) = mu * W^4,  (x : y) in P^1(Q_l),  W in Q_l (x) Q(i),
for the side families (K, m) with e1 = +1 and mu = +-3 (U = X^{4K} + Xbar^{4K} + e3 X^{2(K+m)} Xbar^{2(K-m)}).
A point exists iff for some (x : y) the element U(x, y) * mu^3 is a fourth power in every completion of Q(i) above l
(U(x, y) = 0 in one completion is allowed: then that coordinate of W is 0).
Method: recursion on residue disks of P^1(Z_l) with exact Gaussian-integer Taylor coefficients. A disk is decided when,
at each place P above l, either the value class is constant on the disk (v_P(d_0) + c_P < v_P(d_k), k >= 1, with
c_P = 0 for odd l and 6 for l = 2, since 1 + lambda^7 Z_2[i] consists of fourth powers), or (split l only) the
component has a simple root in the disk with linear dominance (then it takes every class). Pure integer arithmetic.
Usage: python3 -I x7_local.py  > x7_local.txt
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from math import comb
from x7lib import U_form, gmul, gadd, gscale, gconj

sys.setrecursionlimit(10000)


def vg(z, pi):
    """Valuation of Gaussian integer z at the Gaussian prime pi (norm l), and the quotient."""
    if z == (0, 0):
        return 10 ** 9, z
    l = pi[0] ** 2 + pi[1] ** 2
    pib = gconj(pi)
    v = 0
    while True:
        t = gmul(z, pib)
        if t[0] % l or t[1] % l:
            return v, z
        z = (t[0] // l, t[1] // l)
        v += 1


def vrat(z, l):
    if z == (0, 0):
        return 10 ** 9, z
    v = 0
    while z[0] % l == 0 and z[1] % l == 0:
        z = (z[0] // l, z[1] // l)
        v += 1
    return v, z


def sqrtm1(l):
    for r in range(2, l):
        if (r * r + 1) % l == 0:
            return r


def gauss_prime(l):
    for a in range(1, l):
        b2 = l - a * a
        if b2 <= 0:
            break
        b = int(round(b2 ** 0.5))
        for bb in (b - 1, b, b + 1):
            if bb > 0 and bb * bb == b2:
                return (a, bb)


class Place:
    """A place of Q(i) above l with valuation, constancy slack c, and the fourth-power test on units."""

    def __init__(self, l, kind, pi=None):
        self.l, self.kind, self.pi = l, kind, pi
        if kind == 'split':
            # residue map Z[i] -> F_l with i -> r, r chosen so that pi -> 0
            r = sqrtm1(l)
            if (pi[0] + pi[1] * r) % l != 0:
                r = l - r
            assert (pi[0] + pi[1] * r) % l == 0
            self.r = r
            self.c = 0
        elif kind == 'inert':
            self.c = 0
        else:  # l = 2
            self.c = 6
            self.lam = (1, 1)
            fp = set()
            for a in range(16):
                for b in range(16):
                    if (a + b) % 2 == 1:
                        w = (a, b)
                        w4 = gmul(gmul(w, w), gmul(w, w))
                        fp.add((w4[0] % 16, w4[1] % 16))
            self.fp16 = fp

    def val(self, z):
        if self.kind == 'split':
            return vg(z, self.pi)[0]
        if self.kind == 'inert':
            return vrat(z, self.l)[0]
        return vg(z, (1, 1))[0]

    def is4(self, z):
        """z != 0: is z a fourth power in the completion?"""
        if self.kind == 'split':
            v, w = vg(z, self.pi)
            if v % 4:
                return False
            u = (w[0] + w[1] * self.r) % self.l
            return pow(u, (self.l - 1) // 4, self.l) == 1
        if self.kind == 'inert':
            v, w = vrat(z, self.l)
            if v % 4:
                return False
            l = self.l
            # w mod l in F_l[i]; raise to (l^2-1)/4
            e = (l * l - 1) // 4
            res, b = (1, 0), (w[0] % l, w[1] % l)
            while e:
                if e & 1:
                    res = ((res[0] * b[0] - res[1] * b[1]) % l, (res[0] * b[1] + res[1] * b[0]) % l)
                b = ((b[0] * b[0] - b[1] * b[1]) % l, (2 * b[0] * b[1]) % l)
                e >>= 1
            return res == (1, 0)
        v, w = vg(z, (1, 1))
        if v % 4:
            return False
        w16 = (w[0] % 16, w[1] % 16)
        for s in self.fp16:
            d = ((w16[0] - s[0]), (w16[1] - s[1]))
            if vg(d, (1, 1))[0] >= 7 or d == (0, 0):
                return True
        return False


def places(l):
    if l == 2:
        return [Place(2, 'ram')]
    if l % 4 == 3:
        return [Place(l, 'inert')]
    pi = gauss_prime(l)
    return [Place(l, 'split', pi), Place(l, 'split', gconj(pi))]


def taylor(poly, a, l, n):
    """Coefficients d_k of poly(a + l^n t) (poly: list of Gaussian ints, poly[j] coefficient of tau^j)."""
    deg = len(poly) - 1
    out = []
    ln = l ** n
    for k in range(deg + 1):
        s = (0, 0)
        for j in range(k, deg + 1):
            if poly[j] != (0, 0):
                s = gadd(s, gscale(poly[j], comb(j, k) * a ** (j - k)))
        out.append(gscale(s, ln ** k))
    return out


def disk_status(d, P, mu3):
    """('const', ok) | ('lin',) | ('unk',) for one place."""
    v = [P.val(x) for x in d]
    if all(v[0] + P.c < v[k] for k in range(1, len(d))):
        return ('const', P.is4(gmul(d[0], (mu3, 0))))
    if P.kind == 'split' and len(d) > 2 and all(v[1] < v[k] for k in range(2, len(d))) and v[0] >= v[1]:
        return ('lin',)
    return ('unk',)


def solve_chart(poly, l, Ps, mu3, maxdepth, stats):
    """Return (found_point_witness or None, number of undecided disks)."""
    stack = [(a, 1) for a in range(l)]
    undecided = 0
    while stack:
        a, n = stack.pop()
        d = taylor(poly, a, l, n)
        sts = [disk_status(d, P, mu3) for P in Ps]
        stats['disks'] += 1
        if any(s[0] == 'const' and not s[1] for s in sts):
            continue  # some place fails on the whole disk
        if all(s[0] == 'const' for s in sts):
            return (a, n), undecided  # all places pass on the whole disk
        if len(Ps) == 2 and sorted(s[0] for s in sts) == ['const', 'lin']:
            return (a, n), undecided  # one constant and passing, the other has a simple root
        if n >= maxdepth:
            undecided += 1
            continue
        for b in range(l):
            stack.append((a + b * l ** n, n + 1))
    return None, undecided


def local_soluble(form, l, mu, maxdepth=60):
    Ps = places(l)
    mu3 = mu ** 3
    deg = len(form) - 1
    stats = {'disks': 0}
    # chart 1: (x, y) = (1, tau), tau in Z_l: poly[j] = form[j]
    p1 = list(form)
    w, u1 = solve_chart(p1, l, Ps, mu3, maxdepth, stats)
    if w is not None:
        return True, ('x=1, y in', w), stats['disks'], u1
    # chart 2: (x, y) = (l t, 1), t in Z_l: U = sum_j c_j (l t)^{deg-j}, as poly in t: coefficient of t^k is c_{deg-k} l^k
    p2 = [gscale(form[deg - k], l ** k) for k in range(deg + 1)]
    w, u2 = solve_chart(p2, l, Ps, mu3, maxdepth, stats)
    if w is not None:
        return True, ('y=1, x/l in', w), stats['disks'], u1 + u2
    return (False if u1 + u2 == 0 else None), None, stats['disks'], u1 + u2


if __name__ == '__main__':
    print('# Written by an AI model (X7), not read by a person.')
    print('# Local solubility of U(x,y) = mu*W^4 (W in Q_l (x) Q(i)), side families, e1 = +1.')
    print('# columns: K m e3 mu l : result (True = local point found, with the residue disk; False = no Q_l-point, '
          'proved by exhausting P^1(Z_l); None = undecided disks remain) ; disks examined')
    primes = [p for p in range(2, 200) if all(p % q for q in range(2, p))]
    for (K, m) in [(5, 4), (6, 5)]:
        for e3 in (1, -1):
            form = U_form(K, m, e3)
            for mu in (3, -3):
                bad = []
                for l in primes:
                    ok, wit, nd, und = local_soluble(form, l, mu)
                    print(K, m, e3, mu, l, ':', ok, wit, '; disks', nd, '; undecided', und)
                    if ok is False:
                        bad.append(l)
                print('SUMMARY', K, m, e3, mu, 'no local points at l in', bad)
    print('# end')
