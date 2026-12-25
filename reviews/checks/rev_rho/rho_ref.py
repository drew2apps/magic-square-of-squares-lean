#!/usr/bin/env python3
# Written with Claude (an AI model) (a separate AI reviewer's program; this line added by the integrator PACKW, the rest unchanged except machine paths replaced by <workspace>/).
# REV_RHO reference implementation (own derivation; rev_pi1 code NOT read).
# Run with: python3 -I rho_ref.py <command>
# Local test for the two diagonal class labels rho_1, rho_2 on a fibre tau = r + s i.
import sys
from math import gcd, isqrt


def primes_upto(n):
    sv = bytearray([1]) * (n + 1)
    sv[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sv[i]:
            sv[i * i :: i] = bytearray(len(sv[i * i :: i]))
    return [i for i in range(n + 1) if sv[i]]


class Ctx:
    """tables for one odd prime l"""

    def __init__(self, l):
        self.l = l
        self.qr = [-1] * l
        self.qr[0] = 0
        self.sq = [None] * l
        self.sq[0] = 0
        for x in range(1, l):
            y = x * x % l
            self.qr[y] = 1
            if self.sq[y] is None:
                self.sq[y] = x
        self.iota = None
        if l % 4 == 1:
            self.iota = self.sq[l - 1]
        self.inv2 = (l + 1) // 2

    def fl2pow(self, x, y, e):
        """(x + i y)^e in F_l[i], i^2 = -1 (used for l = 3 mod 4)"""
        l = self.l
        rx, ry = 1, 0
        while e:
            if e & 1:
                rx, ry = (rx * x - ry * y) % l, (rx * y + ry * x) % l
            x, y = (x * x - y * y) % l, (2 * x * y) % l
            e >>= 1
        return rx, ry


_ctx = {}


def ctx(l):
    if l not in _ctx:
        _ctx[l] = Ctx(l)
    return _ctx[l]


def eval_sigma(c, r, s, u, v):
    l = c.l
    s1 = (r * r - s * s) % l
    s2 = 2 * r * s % l
    t1 = (u * u - v * v) % l
    t2 = 2 * u * v % l
    a = (s1 + s2) % l
    b = (s1 - s2) % l
    A = (t1 + t2) % l
    B = (t1 - t2) % l
    M = (r * r + s * s) * (u * u + v * v) % l
    Z = [(a * t1 % l, b * t2 % l), (b * t1 % l, a * t2 % l), (A * s1 % l, B * s2 % l), (B * s1 % l, A * s2 % l)]
    F = [(x * x + y * y) % l for x, y in Z]
    return M, Z, F


def class_ok(c, Zj, Fj, dj):
    """Z_j in d_j * squares (or 0) at the primes above l; dj None = unknown class (only F_j square or 0).
    Caller must make sure l does not divide dj."""
    l = c.l
    if c.qr[Fj] < 0:
        return False
    if dj is None or l % 4 == 3:
        return True
    x, y = Zj
    qd = c.qr[dj % l]
    for z in ((x + c.iota * y) % l, (x - c.iota * y) % l):
        if z != 0 and c.qr[z] != qd:
            return False
    return True


def root(c, Zj, Fj, dj):
    """r_j mod l. For l = 3 mod 4 and known class d_j: r_j = (|d_j|/l) * Z_j^((l+1)/2) (pinned).
    Otherwise: any square root of F_j (sign not determined locally)."""
    l = c.l
    if l % 4 == 3 and dj is not None:
        x, y = c.fl2pow(Zj[0], Zj[1], (l + 1) // 2)
        assert y == 0 and (x * x - Fj) % l == 0
        return x * c.qr[abs(dj) % l] % l
    return c.sq[Fj]


def chi(c, M, Rj, Rk, par, pinned):
    """Legendre symbol that rho must have at l, or 0 = no condition.
    par = 0 if |d_j| = |d_k| mod 4 (then M +- (r_j - r_k)/2 are rho * squares and M +- (r_j + r_k)/2 are 2 rho * squares),
    par = 1 otherwise (roles exchanged). pinned: the roots are the true ones mod l (not just up to sign)."""
    l = c.l
    m8 = l % 8
    if m8 == 5:
        return 0  # sign of each root free, 2 a non-residue: both classes reachable
    if m8 == 3 and not pinned:
        return 0
    Y = (Rj - Rk) * c.inv2 % l
    X = (Rj + Rk) * c.inv2 % l
    two = c.qr[2 % l]  # +1 for l = +-1 mod 8, -1 for l = 3 mod 8
    sY = 1 if par == 0 else two
    sX = two if par == 0 else 1
    vals = [((M + Y) % l, sY), ((M - Y) % l, sY), ((M + X) % l, sX), ((M - X) % l, sX)]
    res = 0
    for h, sgn in vals:
        if h != 0:
            q = c.qr[h] * sgn
            if res == 0:
                res = q
            elif res != q:
                # two expressions that are globally in the same class disagree mod l:
                # no l-adic point with these roots; signal by a special value
                return 2
    return res


def local_set(l, r, s, d, mutate=None, only_sigma=None):
    """Set of (chi1, chi2) reachable at l on the fibre tau = r + s i for the fine class d = (d1, d2, d3, d4)
    (entries None = unknown). chi = 0 means no condition. Returns a set of pairs."""
    c = ctx(l)
    out = set()
    pts = [(1, v) for v in range(l)] + [(0, 1)]
    if only_sigma is not None:
        pts = [only_sigma]
    for u, v in pts:
        M, Z, F = eval_sigma(c, r, s, u, v)
        ok = True
        for j in range(4):
            if not class_ok(c, Z[j], F[j], d[j]):
                ok = False
                break
        if not ok:
            continue
        ch = []
        for j, k in ((0, 1), (2, 3)):
            pinned = d[j] is not None and d[k] is not None
            Rj = root(c, Z[j], F[j], d[j] if pinned else None)
            Rk = root(c, Z[k], F[k], d[k] if pinned else None)
            par = 0
            if pinned and (abs(d[j]) - abs(d[k])) % 4 != 0:
                par = 1
            if mutate == "par":
                par ^= 1
            if mutate == "negM":
                x = chi(c, (-M) % l, Rj, Rk, par, pinned)
            elif mutate == "noflip" and pinned and l % 4 == 3:
                # ignore the (|d|/l) sign of the pinned root
                x0, _ = c.fl2pow(Z[j][0], Z[j][1], (l + 1) // 2)
                x1, _ = c.fl2pow(Z[k][0], Z[k][1], (l + 1) // 2)
                x = chi(c, M, x0, x1, par, pinned)
            else:
                x = chi(c, M, Rj, Rk, par, pinned)
            ch.append(x)
        if 2 in ch:
            continue
        out.add(tuple(ch))
    return out


def legendre(n, l):
    n %= l
    if n == 0:
        return 0
    return 1 if pow(n, (l - 1) // 2, l) == 1 else -1


def passes(S, e1, e2):
    for c1, c2 in S:
        if (c1 == 0 or e1 == 0 or c1 == e1) and (c2 == 0 or e2 == 0 or c2 == e2):
            return True
    return False


def sqfree(n):
    n = abs(n)
    out = 1
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e & 1:
            out *= p
        p += 1 if p == 2 else 2
    return out * n


def small_fibres(count):
    """normalized small fibres: r > s > 0 coprime, r - s odd, in order of r"""
    out = []
    r = 2
    while len(out) < count:
        for s in range(1, r):
            if gcd(r, s) == 1 and (r - s) % 2 == 1:
                out.append((r, s))
                if len(out) == count:
                    break
        r += 1
    return out


def control(nf=300, lmax=400):
    """Positive control on the trivial point (tau, sigma = 1): fine class (sqf a, sqf b, 1, 1),
    (rho_1, rho_2) = (1, sqf N(tau))."""
    P = [p for p in primes_upto(lmax) if p > 2]
    fibs = small_fibres(nf)
    muts = [None, "par", "negM", "noflip", "rho1x2", "rho2=1", "rho1=5", "swap"]
    fails = {m: 0 for m in muts}
    pointfail = 0
    firstfail = {m: [] for m in muts}
    for r, s in fibs:
        s1 = r * r - s * s
        s2 = 2 * r * s
        a, b, N = s1 + s2, s1 - s2, r * r + s * s
        d = (sqfree(a), sqfree(b), 1, 1)
        rho_true = (1, sqfree(N))
        for m in muts:
            rho = rho_true
            mm = m
            if m == "rho1x2":
                rho, mm = (2, rho_true[1]), None
            elif m == "rho2=1":
                rho, mm = (1, 1), None
            elif m == "rho1=5":
                rho, mm = (5, rho_true[1]), None
            elif m == "swap":
                rho, mm = (rho_true[1], 1), None
            bad = None
            for l in P:
                if any(dj % l == 0 for dj in d):
                    continue
                S = local_set(l, r, s, d, mutate=mm)
                e1 = legendre(rho[0], l)
                e2 = legendre(rho[1], l)
                if not passes(S, e1, e2):
                    bad = l
                    break
                if m is None:
                    # pointwise: the trivial sigma = (1:0) itself must pass
                    S0 = local_set(l, r, s, d, only_sigma=(1, 0))
                    if not passes(S0, e1, e2):
                        pointfail += 1
                        print("POINT FAIL", r, s, l, S0, e1, e2, d, rho)
            if bad is not None:
                fails[m] += 1
                if len(firstfail[m]) < 5:
                    firstfail[m].append((r, s, bad))
        # degenerate rho_2 = 1 fibres (N(tau) a square) make "rho2=1" and "swap" trivially true: counted as is
    print("control: %d fibres, primes 3..%d" % (len(fibs), lmax))
    print("pointwise failures of the trivial sigma (true class):", pointfail)
    for m in muts:
        print("  identity %-8s : fails on %d of %d fibres; first: %s" % (m or "TRUE", fails[m], len(fibs), firstfail[m]))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "control"
    if cmd == "control":
        control(int(sys.argv[2]) if len(sys.argv) > 2 else 300, int(sys.argv[3]) if len(sys.argv) > 3 else 400)


def control_pointwise(nf=300, lmax=400):
    """pointwise at the trivial sigma = (1:0): true identity must hold at every l; each mutation must fail somewhere"""
    P = [p for p in primes_upto(lmax) if p > 2]
    fibs = small_fibres(nf)
    muts = [None, "par", "negM", "noflip"]
    fails = {m: 0 for m in muts}
    where = {m: {1: 0, 3: 0, 5: 0, 7: 0} for m in muts}
    for r, s in fibs:
        s1 = r * r - s * s
        s2 = 2 * r * s
        a, b, N = s1 + s2, s1 - s2, r * r + s * s
        d = (sqfree(a), sqfree(b), 1, 1)
        rho = (1, sqfree(N))
        for m in muts:
            bad = False
            for l in P:
                if any(dj % l == 0 for dj in d):
                    continue
                S0 = local_set(l, r, s, d, mutate=m, only_sigma=(1, 0))
                if not passes(S0, legendre(rho[0], l), legendre(rho[1], l)):
                    bad = True
                    where[m][l % 8] += 1
            fails[m] += bad
    print("pointwise control at sigma=(1:0): %d fibres, primes 3..%d" % (len(fibs), lmax))
    for m in muts:
        print("  identity %-7s: fails on %d of %d fibres; failing (fibre, l) pairs by l mod 8: %s" % (m or "TRUE", fails[m], len(fibs), where[m]))


def control2(rmax=30, umax=80, lmax=300):
    """Non-trivial exact points of the intermediate cover: (tau, sigma) with F1 and F2 both perfect squares
    (F3, F4 not required). rho_1 := sqfree(gcd(M, r1, r2)) computed exactly; checks
    (G) the global statement sqfree(M + (r1 - r2)/2) = rho_1 * 2^par, par = [|d1| != |d2| mod 4];
    (L) the local identity for rho_1 at every odd l < lmax not dividing d1 d2, at the point sigma mod l.
    By the symmetry (tau, s) <-> (sigma, t) the same statement for (Z3, Z4) follows; tested too by swapping roles."""
    P = [p for p in primes_upto(lmax) if p > 2]
    npts = 0
    gfail = 0
    lfail = 0
    lchecks = {1: 0, 3: 0, 5: 0, 7: 0}
    lfailw = {1: 0, 3: 0, 5: 0, 7: 0}
    mutfail = {"par": 0, "negM": 0, "noflip": 0}
    e1pts = 0
    rho_seen = {}
    examples = []
    for r in range(2, rmax + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            s1 = r * r - s * s
            s2 = 2 * r * s
            a, b = s1 + s2, s1 - s2
            for u in range(1, umax + 1):
                for v in range(1, umax + 1):
                    if gcd(u, v) != 1 or (u - v) % 2 == 0:
                        continue
                    t1 = u * u - v * v
                    t2 = 2 * u * v
                    Z1 = (a * t1, b * t2)
                    Z2 = (b * t1, a * t2)
                    F1 = Z1[0] ** 2 + Z1[1] ** 2
                    F2 = Z2[0] ** 2 + Z2[1] ** 2
                    r1 = isqrt(F1)
                    if r1 * r1 != F1:
                        continue
                    r2 = isqrt(F2)
                    if r2 * r2 != F2:
                        continue
                    M = (r * r + s * s) * (u * u + v * v)
                    g1 = gcd(Z1[0], Z1[1])
                    g2 = gcd(Z2[0], Z2[1])
                    d1 = sqfree(g1)
                    d2 = sqfree(g2)
                    # check Z_j / g_j = +- w^2 type: (n + x)/2 a perfect square
                    for (Zj, gj, rj) in ((Z1, g1, r1), (Z2, g2, r2)):
                        n = rj // gj
                        x = abs(Zj[0] // gj)
                        h = (n + x) // 2
                        assert (n + x) % 2 == 0 and isqrt(h) ** 2 == h, ("not +-square type", r, s, u, v)
                    g = gcd(M, gcd(r1, r2))
                    rho1 = sqfree(g)
                    par = 0 if (d1 - d2) % 4 == 0 else 1
                    Y2 = r1 - r2
                    assert Y2 % 2 == 0
                    H = M + Y2 // 2
                    npts += 1
                    if d1 == 1 and d2 == 1:
                        e1pts += 1
                    rho_seen[rho1] = rho_seen.get(rho1, 0) + 1
                    if sqfree(H) != rho1 * (2 if par else 1):
                        gfail += 1
                        print("GLOBAL FAIL", r, s, u, v, d1, d2, rho1, sqfree(H), par)
                    if len(examples) < 12 and rho1 > 1:
                        examples.append((r, s, u, v, d1, d2, rho1))
                    for l in P:
                        if d1 % l == 0 or d2 % l == 0:
                            continue
                        e1 = legendre(rho1, l)
                        for m in (None, "par", "negM", "noflip"):
                            S0 = local_set(l, r, s, (d1, d2, None, None), mutate=m, only_sigma=(u % l, v % l))
                            ok = passes({(c1, 0) for c1, c2 in S0}, e1, 0)
                            if m is None:
                                lchecks[l % 8] += 1
                                if not ok:
                                    lfail += 1
                                    lfailw[l % 8] += 1
                                    if lfail < 10:
                                        print("LOCAL FAIL", r, s, u, v, l, d1, d2, rho1, S0, e1)
                            elif not ok:
                                mutfail[m] += 1
    print("control2: %d exact points with F1, F2 squares (r <= %d, u, v <= %d); of these d1 = d2 = 1: %d" % (npts, rmax, umax, e1pts))
    print("  rho_1 values seen:", dict(sorted(rho_seen.items())))
    print("  examples (r, s, u, v, d1, d2, rho1):", examples)
    print("  global identity failures:", gfail)
    print("  local identity: (point, l) checks by l mod 8:", lchecks, " failures:", lfail, lfailw)
    print("  mutated identities: failing (point, l) pairs:", mutfail)


if __name__ == "__main__":
    if cmd == "pointwise":
        control_pointwise(int(sys.argv[2]) if len(sys.argv) > 2 else 300, int(sys.argv[3]) if len(sys.argv) > 3 else 400)
    if cmd == "control2":
        control2(*[int(x) for x in sys.argv[2:]])
