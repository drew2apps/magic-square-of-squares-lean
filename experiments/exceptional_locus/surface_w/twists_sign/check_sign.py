# Written with Claude (an AI model) for this project (agent PACKQ, integration INT095, 24 December 2026 UTC).
"""check_sign.py: one checker for the sign law of the twisted surfaces W_k (SIGN_LAW.md).

Run from the repository root:
    python3 -I -B experiments/exceptional_locus/surface_w/twists_sign/check_sign.py           # prints the summary
    python3 -I -B experiments/exceptional_locus/surface_w/twists_sign/check_sign.py --write   # also writes check_sign.txt
    python3 -I -B experiments/exceptional_locus/surface_w/twists_sign/check_sign.py --plant NAME   # NAME in PLANTS: must end REFUSED, exit 1

Python 3 standard library only; exact arithmetic (integers, fractions, Gaussian integers); no network; deterministic
(fixed seeds).  Parts (the section numbers are those of SIGN_LAW.md):
  1. exact symbolic identities (own polynomial arithmetic over Q(i)): the reduction square -> (T, S) (section 1),
     the swap, the trace identities of proof A (section 3.3), the identities I1-I7 of proof B (section 4.2);
  2. identity 2.1 and the core identity of Theorem R, with quartic residue symbols computed in Z[i] (section 3.1);
  3. the local lemmas (a)-(e) at sampled local points, and Theorem R end to end on the locally admissible f-classes
     found by sampling, with the chain contradiction at sign -1 and the positive control at sign +1 (a test, not a proof);
  4. the exhaustive 2-adic computation of proof B (lemma L_2), for two representatives of each class of pi mod 4(1+i),
     with a mutation control;
  5. the assembly of proof B (flag(pi) and Gauss's criterion) on every admissible pi of small k;
  6. step (3) of Theorem C4 at q = 3, 5, 7 (the finite check), which C4_d uses unchanged.
Cassels' pairing itself is not evaluated here (SIGN_LAW.md section 6).
"""
import sys, time, random, itertools
from fractions import Fraction as Fr
from math import gcd, isqrt

PLANTS = ('id21', 'reduction', 'l2', 'admissible')
PLANT = None
if '--plant' in sys.argv:
    PLANT = sys.argv[sys.argv.index('--plant') + 1]
    if PLANT not in PLANTS:
        sys.exit('unknown plant; choose from ' + ', '.join(PLANTS))
WRITE = '--write' in sys.argv
OUT = []
FAIL = []


def say(s=''):
    OUT.append(s)
    print(s, flush=True)


def check(cond, what):
    if not cond:
        FAIL.append(what)
    return cond

# ---------------------------------------------------------------------------------------------------------------
# Part 1: polynomials over Q(i) in real variables (coefficient = (re, im) of Fractions); rational functions num/den.
# ---------------------------------------------------------------------------------------------------------------


class P:
    __slots__ = ('t',)

    def __init__(self, t=None):
        self.t = {k: v for k, v in (t or {}).items() if v != (0, 0)}

    @staticmethod
    def const(re, im=0, n=0):
        return P({(0,) * n: (Fr(re), Fr(im))})

    @staticmethod
    def var(i, n):
        e = [0] * n
        e[i] = 1
        return P({tuple(e): (Fr(1), Fr(0))})

    def __add__(a, b):
        b = lift(b, a)
        t = dict(a.t)
        for k, (x, y) in b.t.items():
            u, v = t.get(k, (0, 0))
            t[k] = (u + x, v + y)
        return P(t)

    __radd__ = __add__

    def __neg__(a):
        return P({k: (-x, -y) for k, (x, y) in a.t.items()})

    def __sub__(a, b):
        return a + (-lift(b, a))

    def __rsub__(a, b):
        return lift(b, a) - a

    def __mul__(a, b):
        b = lift(b, a)
        t = {}
        for k1, (x1, y1) in a.t.items():
            for k2, (x2, y2) in b.t.items():
                k = tuple(i + j for i, j in zip(k1, k2))
                u, v = t.get(k, (0, 0))
                t[k] = (u + x1 * x2 - y1 * y2, v + x1 * y2 + y1 * x2)
        return P(t)

    __rmul__ = __mul__

    def __pow__(a, n):
        r = lift(1, a)
        for _ in range(n):
            r = r * a
        return r

    def conj(a):
        return P({k: (x, -y) for k, (x, y) in a.t.items()})

    def iszero(a):
        return not a.t

    def nvars(a):
        return len(next(iter(a.t))) if a.t else None


NV = [0]


def lift(b, a):
    if isinstance(b, P):
        return b
    if isinstance(b, complex):
        return P.const(Fr(b.real), Fr(b.imag), NV[0])
    return P.const(b, 0, NV[0])


class R:
    """num / den, both P."""
    __slots__ = ('n', 'd')

    def __init__(self, n, d=None):
        self.n = n if isinstance(n, P) else lift(n, None)
        self.d = d if d is not None else lift(1, None)

    def __add__(a, b):
        b = rlift(b)
        return R(a.n * b.d + b.n * a.d, a.d * b.d)

    __radd__ = __add__

    def __neg__(a):
        return R(-a.n, a.d)

    def __sub__(a, b):
        return a + (-rlift(b))

    def __rsub__(a, b):
        return rlift(b) - a

    def __mul__(a, b):
        b = rlift(b)
        return R(a.n * b.n, a.d * b.d)

    __rmul__ = __mul__

    def __truediv__(a, b):
        b = rlift(b)
        return R(a.n * b.d, a.d * b.n)

    def __rtruediv__(a, b):
        return rlift(b) / a

    def __pow__(a, k):
        r = rlift(1)
        for _ in range(k):
            r = r * a
        return r

    def conj(a):
        return R(a.n.conj(), a.d.conj())

    def re(a):
        return (a + a.conj()) * Fr(1, 2)

    def im(a):
        return (a - a.conj()) * R(lift(complex(0, -0.5), None))


def rlift(b):
    return b if isinstance(b, R) else R(lift(b, None))


def eq(a, b):
    a, b = rlift(a), rlift(b)
    return (a.n * b.d - b.n * a.d).iszero()


def rvars(names):
    NV[0] = len(names)
    return [R(P.var(i, len(names))) for i in range(len(names))]


I_ = None


def part1():
    global I_
    say('== Part 1: exact symbolic identities (own polynomial arithmetic over Q(i), all variables real)')
    # 1a. the reduction square -> (T, S) and its converse (SIGN_LAW.md section 1)
    s1, s2, t1, t2 = rvars(['s1', 's2', 't1', 't2'])
    I = R(lift(1j, None))
    I_ = I
    T, S = s1 + I * s2, t1 + I * t2

    def N(z):
        return z * z.conj()
    Z1, Z2 = s1 * S + s2 * S.conj(), s1 * S - s2 * S.conj()
    Z3, Z4 = t1 * T + t2 * T.conj(), t1 * T - t2 * T.conj()
    nred = 0
    for eps in (1, 0):
        al = (1 + I) * T if eps else T
        be = S if eps else (1 + I) * S
        m, n, mp, np_ = al.re(), al.im(), be.re(), be.im()
        b, d = m * mp + n * np_, m * mp - n * np_
        f, h = n * mp + m * np_, n * mp - m * np_
        e2 = N(al) * N(be) * Fr(1, 2)
        a2, i2 = n * n * mp * mp + m * m * np_ * np_, m * m * mp * mp + n * n * np_ * np_
        sgn = -1 if PLANT == 'reduction' else 1
        c2, g2 = e2 - sgn * 2 * m * n * mp * np_, e2 + 2 * m * n * mp * np_
        sq = [[a2, b * b, c2], [d * d, e2, f * f], [g2, h * h, i2]]
        lines = sq + [[r[j] for r in sq] for j in range(3)] + [[sq[0][0], sq[1][1], sq[2][2]], [sq[0][2], sq[1][1], sq[2][0]]]
        ok = all(eq(L[0] + L[1] + L[2], 3 * e2) for L in lines)
        ok &= eq(e2, N(T) * N(S))
        want = [N(Z1), N(Z2), N(Z4), N(Z3)] if eps else [N(Z3), N(Z4), N(Z2), N(Z1)]
        ok &= all(eq(x, y) for x, y in zip([a2, i2, c2, g2], want))
        ok &= eq((b + d) * n, (h + f) * m)            # (b + d) : (h + f) = m : n
        ok &= eq(b + I * h, al * be.conj()) and eq(d + I * f, al * be)
        nred += check(ok, 'reduction identity, eps = %d' % eps)
    say('  1a reduction: for all Gaussian T = s1 + i s2, S = t1 + i t2 (both choices of the factor 1 + i), the nine '
        'entries form a magic square with line sum 3e^2, e^2 = N(T)N(S), corners {N(Z1), N(Z2), N(Z4), N(Z3)}, '
        '(b + d):(h + f) = m:n: %d/2' % nred)
    # 1b. the swap
    ok = eq(t1 * T + t2 * T.conj(), Z3) and eq(s1 * S + s2 * S.conj(), Z1)
    Z1s, Z2s = t1 * T + t2 * T.conj(), t1 * T - t2 * T.conj()       # Z1, Z2 with the roles of tau, sigma exchanged
    Z3s, Z4s = s1 * S + s2 * S.conj(), s1 * S - s2 * S.conj()
    ok &= eq(Z1s, Z3) and eq(Z2s, Z4) and eq(Z3s, Z1) and eq(Z4s, Z2)
    say('  1b swap Z_j(sigma, tau) = Z_{j+2}(tau, sigma): %s' % ('holds' if check(ok, 'swap') else 'FAILS'))
    # 1c. the trace identities of proof A (SIGN_LAW.md section 3.3), for the four units u
    x, y, p1, p2, s1, s2, d, h, yy = rvars(['x', 'y', 'p1', 'p2', 's1', 's2', 'd', 'h', 'yy'])
    I = R(lift(1j, None))
    ntr = 0
    for u in (R(lift(1, None)), I, R(lift(-1, None)), -I):
        Pp = p1 + I * p2
        k = Pp * Pp.conj()
        sig = x + I * y
        Tt = u * Pp * sig * sig / h
        Tb = Tt.conj()
        Z1t, Z2t = s1 * Tt + s2 * Tb, s1 * Tt - s2 * Tb
        rho = (u * Pp) / (u * Pp).conj()
        S1 = s1 * rho
        W = sig / sig.conj()
        e1 = eq(Z1t * Z2t, Tb * Tb * (S1 * S1 * W ** 4 - s2 * s2))
        X = d * S1 * S1 * W * W
        Y = d * d * S1 * S1 * W * yy
        # on d yy^2 = S1^2 W^4 - s2^2: Y^2 - X^3 + (d S1 s2)^2 X = d^3 S1^4 W^2 (d yy^2 - (S1^2 W^4 - s2^2))
        e2 = eq(Y * Y - X ** 3 + (d * S1 * s2) ** 2 * X, d ** 3 * S1 ** 4 * W * W * (d * yy * yy - (S1 * S1 * W ** 4 - s2 * s2)))
        lam = u * Pp / k
        m = d * s1 * s2 * k
        e3 = eq(rho, k * lam * lam)
        Xp = X / (lam * lam)
        c2 = eq(Xp - m, (d * S1 * Z2t / Tb) / (lam * lam))
        c3 = eq(Xp + m, (d * S1 * Z1t / Tb) / (lam * lam))
        nt = eq(Tt * Tb, k * (x * x + y * y) ** 2 / (h * h))
        nr = eq(rho * rho.conj(), 1)
        ntr += check(all([e1, e2, e3, c2, c3, nt, nr]), 'trace identities')
    say('  1c trace (proof A; S = u pi\' sigma^2/h): Z1Z2 = conj(S)^2 (S1^2 W^4 - s2^2); Q = (d S1^2 W^2, d^2 S1^2 W y) on '
        'Y^2 = X^3 - (d S1 s2)^2 X; rho = k lam^2; X\' -/+ m = d S1 Z_{2,1}/(conj(S) lam^2); N(S) = k N(sigma)^2/h^2; N(rho) = 1: '
        '%d/4 units' % ntr)
    # 1d. identities of proof B (SIGN_LAW.md section 4.2)
    s1, s2, t1, t2 = rvars(['s1', 's2', 't1', 't2'])
    I = R(lift(1j, None))
    T, S = s1 + I * s2, t1 + I * t2
    A, B = t1 + t2, t1 - t2
    Z3, Z4 = A * s1 + I * B * s2, B * s1 + I * A * s2
    okb = eq(Z3, t1 * T + t2 * T.conj()) and eq(Z4, t1 * T - t2 * T.conj())
    okb &= eq(Z3 * Z3.conj() + Z4 * Z4.conj(), 2 * (S * S.conj()) * (T * T.conj()))                       # I1
    X34, Y34 = (Z3 * Z4).re(), (Z3 * Z4).im()
    okb &= eq(X34, A * B * (s1 * s1 - s2 * s2)) and eq(Y34, 2 * (S * S.conj()) * s1 * s2)                # I5
    okb &= eq(Z4 * Z3.conj(), A * B * (T * T.conj()) + 4 * I * t1 * t2 * s1 * s2)
    # generic points of {y3^2 = N(Z3), y4^2 = N(Z4), w^2 = 2d(y3 y4 + X34)}: conic parametrisations, d = w^2/(2(..))
    a, b, c, a2, b2, c2, w = rvars(['a', 'b', 'c', 'a2', 'b2', 'c2', 'w'])
    I = R(lift(1j, None))
    X3, Y3, y3 = c * (a * a - b * b), c * 2 * a * b, c * (a * a + b * b)
    X4, Y4, y4 = c2 * (a2 * a2 - b2 * b2), c2 * 2 * a2 * b2, c2 * (a2 * a2 + b2 * b2)
    Z3, Z4 = X3 + I * Y3, X4 + I * Y4
    Z34 = Z3 * Z4
    X34, Y34 = Z34.re(), Z34.im()
    y34 = y3 * y4
    d = w * w / (2 * (y34 + X34))
    okb &= eq(2 * (y3 + X3) * (y3 + Y3), (X3 + Y3 + y3) ** 2)                                           # I2
    okb &= eq((y3 + Z3) * (y3 + Z3).conj(), 2 * y3 * (y3 + X3)) and eq((y3 + Z3) ** 2, 2 * Z3 * (y3 + X3))  # I4
    okb &= eq((y3 - I * Z3) * (y3 - I * Z3).conj(), 2 * y3 * (y3 + Y3))
    zeta = (y34 + Z34) / w
    okb &= eq(zeta * zeta, Z34 / d) and eq(zeta * zeta.conj(), y34 / d)                                  # I3
    eta = (y3 + Z3) * (y4 + Z4) * w / (2 * (y34 + Z34))
    okb &= eq(eta * eta, d * (y3 + X3) * (y4 + X4)) and eq(eta, eta.conj())
    wp = 2 * d * Y34 / w
    okb &= eq(wp * wp, 2 * d * (y34 - X34))                                                              # I6
    xi = zeta * Z3.conj() / y3
    okb &= eq(xi * xi, Z4 * Z3.conj() / d) and eq(xi * xi.conj(), y34 / d)                               # I7
    okb &= eq(2 * d * (y34 + (Z4 * Z3.conj()).re()), (2 * d * xi.re()) ** 2)
    say('  1d proof B: I1, I2, I4, I5, I3 (eta^2 = d(y3 + X3)(y4 + X4) with eta real), I6, I7 (generic form '
        '2d(y34 + Re(Z4 conj Z3)) = (2d Re xi)^2): %s' % ('all hold' if check(okb, 'proof B identities') else 'FAIL'))

# ---------------------------------------------------------------------------------------------------------------
# Gaussian integers, primes, symbols
# ---------------------------------------------------------------------------------------------------------------


def gm(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gcj(a):
    return (a[0], -a[1])


def gN(a):
    return a[0] * a[0] + a[1] * a[1]


def isprime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % q == 0:
            return n == q
    dd, s = n - 1, 0
    while dd % 2 == 0:
        dd //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        xx = pow(a, dd, n)
        if xx in (1, n - 1):
            continue
        for _ in range(s - 1):
            xx = xx * xx % n
            if xx == n - 1:
                break
        else:
            return False
    return True


def factor(n):
    n = abs(n)
    f = {}
    q = 2
    while q * q <= n:
        while n % q == 0:
            f[q] = f.get(q, 0) + 1
            n //= q
        q += 1 if q == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def leg(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def two_squares(p):
    """p = a^2 + b^2 with a odd, b even, b > 0, a > 0."""
    for b in range(2, isqrt(p) + 1, 2):
        a2 = p - b * b
        a = isqrt(a2)
        if a * a == a2:
            return a, b
    raise ValueError(p)


def quart_rat(x, p):
    """(x/p)_4 for p = 1 mod 4 and (x/p) = 1: +1 or -1 (x^((p-1)/4) mod p); None if (x/p) != 1."""
    v = pow(x % p, (p - 1) // 4, p)
    return 1 if v == 1 else (-1 if v == p - 1 else None)


UNITS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def unit_index(val, iota, p):
    """the j with iota^j = val mod p (val a 4th root of unity mod p)."""
    for j in range(4):
        if pow(iota, j, p) == val % p:
            return j
    raise ValueError


def qsym_split(alpha, q, iota):
    """[alpha / (q, i - iota)]_4 as an exponent j of i (alpha prime to q)."""
    val = pow((alpha[0] + alpha[1] * iota) % q, (q - 1) // 4, q)
    return unit_index(val, iota, q)


def sqrtm1(q):
    for g in range(2, q):
        r = pow(g, (q - 1) // 4, q)
        if r * r % q == q - 1:
            return r
    raise ValueError


def qsym_inert(alpha, q):
    """[alpha / q]_4 in F_{q^2} = F_q[i] (q = 3 mod 4), as an exponent j of i."""
    e = (q * q - 1) // 4
    r, b = (1, 0), (alpha[0] % q, alpha[1] % q)
    while e:
        if e & 1:
            r = ((r[0] * b[0] - r[1] * b[1]) % q, (r[0] * b[1] + r[1] * b[0]) % q)
        b = ((b[0] * b[0] - b[1] * b[1]) % q, (2 * b[0] * b[1]) % q)
        e >>= 1
    for j, u in enumerate(UNITS):
        if (u[0] % q, u[1] % q) == r:
            return j
    raise ValueError


def chi_q(alpha, q):
    """chi_q(alpha) = prod over primes Q | q of [alpha/Q]_4, as an exponent of i."""
    if q % 4 == 3:
        return qsym_inert(alpha, q)
    io = sqrtm1(q)
    return (qsym_split(alpha, q, io) + qsym_split(alpha, q, q - io)) % 4


def sym_over_pi(x, pis):
    """[x/pi]_4 = prod_{p|k} [x/pi_p]_4 for rational x, as an exponent of i; pis = [(a, b), ...]."""
    j = 0
    for (a, b) in pis:
        p = a * a + b * b
        iota = (-a * pow(b, -1, p)) % p          # i = -a/b mod pi_p
        val = pow(x % p, (p - 1) // 4, p)
        j += unit_index(val, iota, p)
    return j % 4


def make_pi(ps, rng):
    """an admissible pi of norm prod(ps): odd real part, imaginary part = 0 mod 4; random conjugate per prime."""
    pis, pi = [], (1, 0)
    for p in ps:
        a, b = two_squares(p)
        if rng.random() < 0.5:
            b = -b
        pis.append((a, b))
        pi = gm(pi, (a, b))
    assert pi[0] % 2 == 1 and pi[1] % 4 == 0
    return pi, pis


def sign_of(ps):
    s = 1
    for p in ps:
        s *= quart_rat(2, p)
    return s


def fibres(pi, rmax, rng=None, smax=None):
    """W_k fibres: tau = r + i s, 1 <= r <= rmax, |s| < r... primitive with r - s odd; T = pi tau^2 / g primitive."""
    out = []
    for r in range(1, rmax + 1):
        for s in range(-r + 1, r):
            if s == 0 or gcd(r, s) != 1 or (r - s) % 2 == 0:
                continue
            u = gm(pi, gm((r, s), (r, s)))
            g = gcd(u[0], u[1])
            s1, s2 = u[0] // g, u[1] // g
            out.append(((r, s), g, s1, s2))
    return out

# ---------------------------------------------------------------------------------------------------------------
# Part 2: identity 2.1 and the core identity of Theorem R
# ---------------------------------------------------------------------------------------------------------------


KS = [(17,), (41,), (97,), (977,), (2753,), (17, 89), (17, 73), (73,), (89,), (113,), (617,), (5233,), (17, 41)]


def part2():
    say('== Part 2: identity 2.1 and the core identity of Theorem R (quartic symbols in Z[i], exact)')
    rng = random.Random(20261224)
    nq = nq_ok = nf = nf_ok = ng = 0
    for ps in KS:
        k = 1
        for p in ps:
            k *= p
        pi, pis = make_pi(ps, rng)
        for (tau, g, s1, s2) in fibres(pi, 14):
            Nt = gN(tau)
            ng += 1
            check(k % g == 0, 'g | k')
            N2 = (s1 * s1 + s2 * s2)
            assert N2 % k == 0 and isqrt(N2 // k) ** 2 == N2 // k
            Nn = isqrt(N2 // k)
            qs = sorted(q for q in factor(s1 * s2) if q != 2)
            for q in qs:
                nq += 1
                lhs = sym_over_pi(q, pis)
                rhs_pm = (leg(2, q) if s1 % q == 0 else 1) * leg(Nt, q)
                if PLANT == 'id21':
                    rhs_pm = leg(Nt, q)
                rhs = 0 if rhs_pm == 1 else 2
                ch = chi_q(pi, q)
                nq_ok += check(lhs == rhs and ch == rhs, 'identity 2.1 at k=%d tau=%s q=%d' % (k, tau, q))
            # core identity: f squarefree, odd primes of s1 s2, (2/q) = 1 for q | s1 (lemma (d))
            allowed = [q for q in qs if not (s1 % q == 0 and leg(2, q) != 1)]
            for rr in range(1, len(allowed) + 1):
                for sub in itertools.combinations(allowed, rr):
                    f = 1
                    for q in sub:
                        f *= q
                    nf += 1
                    lhs = sym_over_pi(f, pis)
                    v1 = jacobi(g, f) * jacobi(Nn, f)
                    v2 = jacobi(f, g) * jacobi(f, Nn)
                    nf_ok += check(lhs == (0 if v1 == 1 else 2) and v1 == v2, 'core identity k=%d tau=%s f=%d' % (k, tau, f))
    say('  fibres: %d (13 values of k, r <= 14; random conjugate choice of pi_p per prime)' % ng)
    say('  identity 2.1, [q/pi]_4 = chi_q(pi) = (2/q)^[q|s1] (N(tau)/q) for odd q | s1 s2: %d/%d' % (nq_ok, nq))
    say('  core identity [f/pi]_4 = (g/f)(N/f) = (f/g)(f/N) (f squarefree, odd primes of s1 s2, (2/q) = 1 at q | s1): '
        '%d/%d' % (nf_ok, nf))

# ---------------------------------------------------------------------------------------------------------------
# Part 3: local lemmas and Theorem R end to end, by sampling exact local points
# ---------------------------------------------------------------------------------------------------------------


def val(n, l):
    v = 0
    while n % l == 0:
        n //= l
        v += 1
    return v, n


def sq_Ql(n, l):
    """is the nonzero integer n a square in Q_l?"""
    v, u = val(n, l)
    if v % 2:
        return False
    if l == 2:
        return u % 8 == 1
    return leg(u, l) == 1


SQ8 = set()
for _x in range(8):
    for _y in range(8):
        if (_x + _y) % 2:
            SQ8.add(((_x * _x - _y * _y) % 8, (2 * _x * _y) % 8))


def sq_K2(z):
    """is the nonzero Gaussian integer z a square in Q_2(i)?"""
    v = 0
    x, y = z
    while (x - y) % 2 == 0:                  # divisible by 1 + i
        x, y = (x + y) // 2, (y - x) // 2
        v += 1
    if v % 2:
        return False
    return (x % 8, y % 8) in SQ8


def hensel_iota(l, M):
    io = sqrtm1(l)
    mod = l
    for _ in range(M):
        mod2 = mod * l
        # Newton step for x^2 + 1
        io = (io - (io * io + 1) * pow(2 * io, -1, mod2)) % mod2
        mod = mod2
        if mod >= l ** M:
            break
    return io % (l ** M)


def comps(z, l, M, io):
    m = l ** M
    return ((z[0] + io * z[1]) % m, (z[0] - io * z[1]) % m)


def rat_class(n, l):
    """class of the l-adic number n (integer mod l^M given exactly as a nonzero residue below precision): (v mod 2, unit
    square?) for odd l."""
    v, u = val(n, l)
    return (v % 2, leg(u, l))


def part3():
    say('== Part 3: the local lemmas at sampled local points; Theorem R and the chain on sampled admissible classes')
    say('   (a test, not the proof: local points are found by sampling sigma in Z[i]; a class counts as locally admissible')
    say('   at a place when a sampled point of that class exists there; a point found is a genuine local point)')
    rng = random.Random(1224)
    lem = {'a': [0, 0], 'bc': [0, 0], 'd': [0, 0], 'e': [0, 0]}
    adm_tot = {1: 0, -1: 0}
    adm_big = {1: 0, -1: 0}
    viol = 0
    chain_contra = {1: 0, -1: 0}
    nfib = 0
    AUX = [3, 5, 7, 11, 13, 19, 23, 29, 31, 37, 43]
    M = 40
    sel = [(17,), (41,), (977,), (17, 89), (73,), (89,), (113,), (17, 41)]
    for ps in sel:
        k = 1
        for p in ps:
            k *= p
        sgn = sign_of(ps)
        pi, pis = make_pi(ps, rng)
        fl = fibres(pi, 9)
        rng.shuffle(fl)
        fl = [x for x in fl if len([q for q in factor(x[2] * x[3]) if q != 2]) <= 6][:10]
        for (tau, g, s1, s2) in fl:
            nfib += 1
            T = (s1, s2)
            Tb = gcj(T)
            NT2 = s1 * s1 + s2 * s2
            primesN = sorted(factor(NT2))
            primesS = sorted(q for q in factor(s1 * s2) if q != 2)
            aux = [q for q in AUX if q not in primesN and q not in primesS]
            places = [2] + primesN + primesS + aux
            io = {l: hensel_iota(l, M) for l in places if l % 4 == 1}
            reach = {l: set() for l in places}       # rational classes of Z3Z4 reached at l (by sampled points)
            for _ in range(400):
                u = rng.randint(-60, 60)
                v = rng.randint(-60, 60)
                if gcd(u, v) != 1 or u * v == 0:
                    continue
                S = gm(pi, gm((u, v), (u, v)))
                h = gcd(S[0], S[1])
                t1, t2 = S[0] // h, S[1] // h
                Z3 = (t1 * T[0] + t2 * Tb[0], t1 * T[1] + t2 * Tb[1])
                Z4 = (t1 * T[0] - t2 * Tb[0], t1 * T[1] - t2 * Tb[1])
                F3, F4 = gN(Z3), gN(Z4)
                if F3 == 0 or F4 == 0:
                    continue
                Z = gm(Z3, Z4)
                for l in places:
                    if not (sq_Ql(F3, l) and sq_Ql(F4, l)):
                        continue                      # not a local point of the one-diagonal fibre at l
                    if l == 2:
                        cl = frozenset(c for c in (1, 3, 5, 7, 2, 6, 10, 14) if sq_K2(gm(Z, (c, 0))))
                        lem['a'][0] += 1
                        lem['a'][1] += check(1 in cl, 'lemma (a)')
                        reach[2].add(cl)
                        continue
                    if l % 4 == 1:
                        cp, cm = comps(Z, l, M, io[l])
                        if cp == 0 or cm == 0:
                            continue
                        c1, c2 = rat_class(cp, l), rat_class(cm, l)
                        if c1 != c2:
                            continue                  # not of a rational class (cannot happen at a point; skipped)
                        cl = c1
                    else:
                        vz = min(val(Z[0], l)[0] if Z[0] else 99, val(Z[1], l)[0] if Z[1] else 99)
                        un = (Z[0] // l ** vz, Z[1] // l ** vz)
                        if leg(gN(un), l) != 1:
                            continue                  # not of a rational class
                        cl = (vz % 2, 0)              # any rational unit is a square in F_{l^2}
                    reach[l].add(cl)
                    if l in primesN:
                        lem['bc'][0] += 1
                        lem['bc'][1] += check(cl == (0, 1), 'lemma (b, c) l=%d' % l)
                    elif l in primesS:
                        if cl[0] == 1:
                            lem['d'][0] += 1
                            lem['d'][1] += check(leg(2, l) == 1, 'lemma (d) q=%d' % l)
                    else:
                        lem['e'][0] += 1
                        lem['e'][1] += check(cl[0] == 0, 'lemma (e) q=%d' % l)
            # candidates f = eps * product of a subset of the odd primes of s1 s2 and of two auxiliary primes
            cand_primes = primesS + aux[:2]
            for rr in range(0, len(cand_primes) + 1):
                for sub in itertools.combinations(cand_primes, rr):
                    for eps in (1, -1, 2, -2):
                        f = eps
                        for q in sub:
                            f *= q
                        ok = True
                        # at 2: the Q_2 class of f, as one of the representatives 1, 3, 5, 7, 2, 6, 10, 14
                        e2, u2 = val(f, 2)
                        rep = (u2 % 8) * (2 if e2 % 2 else 1)
                        ok &= any(rep in cl for cl in reach[2])
                        for l in ([] if PLANT == 'admissible' else primesN) + list(sub):
                            if l == 2:
                                continue
                            vf, uf = val(f, l)
                            want = (vf % 2, leg(uf, l)) if l % 4 == 1 else (vf % 2, 0)
                            ok &= want in reach[l]
                        if not ok:
                            continue
                        adm_tot[sgn] += 1
                        adm_big[sgn] += abs(f) > 1
                        fq = abs(f)
                        good = all(leg(fq, p) == 1 for p in ps)
                        prod = 1
                        if good:
                            for p in ps:
                                prod *= quart_rat(fq, p)
                        viol += 0 if check(good and prod == 1, 'Theorem R k=%d tau=%s f=%d' % (k, tau, f)) else 1
                        # the chain: C4_d on the sigma-fibre needs prod (2f/p)_4 = +1; Theorem R gives sign
                        q2 = 1
                        for p in ps:
                            q2 *= quart_rat(2, p) * (quart_rat(fq, p) or 0)
                        if q2 != 1:
                            chain_contra[sgn] += 1
    say('  fibres: %d (8 values of k, r <= 9, at most 10 per k); 400 sampled sigma per fibre; places 2, the primes of '
        's1^2 + s2^2, of s1 s2, and 11 auxiliary primes' % nfib)
    say('  lemma (a) at 2 (Z3Z4 a square in Q_2(i)): %d/%d points' % (lem['a'][1], lem['a'][0]))
    say('  lemmas (b, c) at l | s1^2 + s2^2 (class trivial): %d/%d points' % (lem['bc'][1], lem['bc'][0]))
    say('  lemma (d) at q | s1 s2 (odd valuation only if (2/q) = 1): %d/%d points with odd valuation' % (lem['d'][1], lem['d'][0]))
    say('  lemma (e) at auxiliary q (even valuation): %d/%d points' % (lem['e'][1], lem['e'][0]))
    say('  locally admissible f found by the sample: %d on sign -1 fibres (%d with |f| > 1), %d on sign +1 fibres (%d with |f| > 1)'
        % (adm_tot[-1], adm_big[-1], adm_tot[1], adm_big[1]))
    say('  Theorem R ((f/p) = 1 and prod (f/p)_4 = +1) violated: %d' % viol)
    say('  the chain (C4_d on the sigma-fibre needs prod (2f/p)_4 = +1): contradiction on %d of %d sign -1 classes; '
        'on %d of %d sign +1 classes (positive control: must be 0)' % (chain_contra[-1], adm_tot[-1], chain_contra[1], adm_tot[1]))
    check(chain_contra[-1] == adm_tot[-1] and chain_contra[1] == 0 and adm_tot[1] > 0 and adm_tot[-1] > 0, 'chain/control')

# ---------------------------------------------------------------------------------------------------------------
# Part 4: lemma L_2 by exhaustion of P^1(Q_2)^2 into residue cells (exact polynomials in the cell variables)
# ---------------------------------------------------------------------------------------------------------------


def v2(n):
    if n == 0:
        return 10 ** 9
    return (n & -n).bit_length() - 1


def padd(Pa, Qa, s=1):
    Rr = dict(Pa)
    for kk, c in Qa.items():
        Rr[kk] = Rr.get(kk, 0) + s * c
    return {kk: c for kk, c in Rr.items() if c}


def pmul(Pa, Qa):
    Rr = {}
    for (i, j), c in Pa.items():
        for (k2, l2), dd in Qa.items():
            Rr[(i + k2, j + l2)] = Rr.get((i + k2, j + l2), 0) + c * dd
    return {kk: c for kk, c in Rr.items() if c}


def psc(c, Pa):
    return {kk: c * x for kk, x in Pa.items() if c * x}


def bnd(Pa):
    """(c00, e): the polynomial equals c00 modulo 2^e at every point of the cell (cell variables in Z_2)."""
    c0 = Pa.get((0, 0), 0)
    e = min([v2(c) for kk, c in Pa.items() if kk != (0, 0)] + [10 ** 6])
    return c0, e


def q2class(c, e):
    """(v mod 2, unit mod 8) of a 2-adic number known as c mod 2^e; None if not determined."""
    if c % (1 << min(e, 10 ** 5)) == 0:
        return None
    v = v2(c)
    if v + 3 > e:
        return None
    return (v % 2, (c >> v) % 8)


def h2(a, b):
    (al, u), (be, w) = a, b
    ep = lambda x: ((x - 1) // 2) % 2
    om = lambda x: ((x * x - 1) // 8) % 2
    return (ep(u) * ep(w) + al * om(w) + be * om(u)) % 2


def k2sq(X, eX, Y, eY):
    P_ = min(eX, eY, 10 ** 5)
    X %= 1 << P_
    Y %= 1 << P_
    if X == 0 and Y == 0:
        return None
    v = 0
    while (X - Y) % 2 == 0:
        if P_ < 2:
            return None
        X, Y = (X + Y) // 2, (Y - X) // 2
        P_ -= 1
        X %= 1 << P_
        Y %= 1 << P_
        v += 1
        if X == 0 and Y == 0:
            return None
    if P_ < 3:
        return None
    if v % 2:
        return False
    return (X % 8, Y % 8) in SQ8


def sqrt_u2(u, m):
    w = 1
    for j in range(3, m):
        if (w * w - u) % (1 << (j + 1)):
            w += 1 << (j - 1)
    return w


def l2_run(c, d, mut=False, maxlevel=12):
    def forms(cell, which):
        ch, t, n = cell
        var = (1, 0) if which == 0 else (0, 1)
        Xc = {(0, 0): t, var: 1 << n}
        one = {(0, 0): 1}
        r, s = (Xc, one) if ch == 0 else (one, Xc)
        q = padd(pmul(r, r), pmul(s, s), -1)
        w = psc(2, pmul(r, s))
        return padd(psc(c, q), psc(d, w), -1), padd(psc(d, q), psc(c, w))   # Re, Im of (c + d i)(r + i s)^2
    st = {'leaves': 0, 'empty': 0, 'undec': 0, 'W': 0, 'vals': {}, 'maxn': 0}
    start = [(0, t, 2) for t in range(4)] + [(1, t, 2) for t in (0, 2)]
    stack = [(a, b) for a in start for b in start]
    while stack:
        tc, sc = stack.pop()
        s1, s2 = forms(tc, 0)
        t1, t2 = forms(sc, 1)
        A, B = padd(t1, t2), padd(t1, t2, -1)
        a, b = padd(s1, s2), padd(s1, s2, -1)
        X3, Y3, X4, Y4 = pmul(A, s1), pmul(B, s2), pmul(B, s1), pmul(A, s2)
        F3 = padd(pmul(X3, X3), pmul(Y3, Y3))
        F4 = padd(pmul(X4, X4), pmul(Y4, Y4))
        X34 = padd(pmul(X3, X4), pmul(Y3, Y4), -1)
        Y34 = padd(pmul(X3, Y4), pmul(X4, Y3))
        F1 = padd(pmul(pmul(a, t1), pmul(a, t1)), pmul(pmul(b, t2), pmul(b, t2)))
        F2 = padd(pmul(pmul(b, t1), pmul(b, t1)), pmul(pmul(a, t2), pmul(a, t2)))
        res = None
        f3, e3 = bnd(F3)
        c3, c4 = q2class(f3, e3), q2class(*bnd(F4))
        kz = k2sq(*bnd(X34), *bnd(Y34))
        c1, c2 = q2class(*bnd(F1)), q2class(*bnd(F2))
        if None not in (c3, c4, kz, c1, c2):
            if c3 != (0, 1) or c4 != (0, 1) or not kz:
                res = ('empty',)
            else:
                v = v2(f3)
                m = e3 - v
                y0 = sqrt_u2((f3 >> v) % (1 << m), m) << (v // 2)
                ey = v // 2 + m - 1                 # every root of F3 on the cell is +-y0 mod 2^ey
                x3, ex3 = bnd(X3)
                yy3, eyy3 = bnd(Y3)
                cs1, cs2 = q2class(*bnd(s1)), q2class(*bnd(s2))
                vals = set()
                for sg in (1, -1):
                    y = sg * y0
                    cy = q2class(y, ey)
                    cx = q2class(y + x3, min(ey, ex3)) or q2class(y - x3, min(ey, ex3))     # (y+X)(y-X) = Y^2
                    cyy = q2class(y + yy3, min(ey, eyy3)) or q2class(y - yy3, min(ey, eyy3))
                    if cy is None or cx is None or cyy is None:
                        vals = None
                        break
                    al = ((cy[0] + cx[0]) % 2, (cy[1] * cx[1]) % 8)       # class of y3 (y3 + X3)
                    be = ((cy[0] + cyy[0]) % 2, (cy[1] * cyy[1]) % 8)     # class of y3 (y3 + Y3)
                    inv = 0 if (mut or PLANT == 'l2') else h2((1, 1), cy)      # (2, y3)_2 ((2k, .)_2 = (2, .)_2)
                    bad = False
                    for cs, cc in ((cs1, al), (cs2, be)):
                        if cs is None:
                            if cc == (0, 1):
                                continue                                     # (s, square) = 0 whatever s is
                            bad = True
                            break
                        inv ^= h2(cs, cc)
                    if bad:
                        vals = None
                        break
                    vals.add(inv)
                if vals is not None:
                    res = ('ok', vals, c1 == (0, 1) and c2 == (0, 1))
        if res is None:
            if max(tc[2], sc[2]) >= maxlevel:
                st['undec'] += 1
                continue
            kt = [tc] if tc[2] > sc[2] else [(tc[0], tc[1], tc[2] + 1), (tc[0], tc[1] + (1 << tc[2]), tc[2] + 1)]
            ks = [sc] if sc[2] > tc[2] else [(sc[0], sc[1], sc[2] + 1), (sc[0], sc[1] + (1 << sc[2]), sc[2] + 1)]
            stack.extend((x, y) for x in kt for y in ks)
            continue
        st['leaves'] += 1
        st['maxn'] = max(st['maxn'], tc[2], sc[2])
        if res[0] == 'empty':
            st['empty'] += 1
            continue
        st['W'] += res[2]
        for x in res[1]:
            st['vals'][x] = st['vals'].get(x, 0) + 1
    return st


def flag(c, d):
    return ((c % 8 in (3, 5)) + (d % 8 == 4)) % 2


def part4():
    say('== Part 4: lemma L_2 of proof B, exhaustion of P^1(Q_2) x P^1(Q_2) into residue cells')
    reps = [((31, 4), (3, 8)), ((5, 4), (-27, 28)), ((5, 8), (1, 4)), ((7, 8), (3, 52))]
    nok = 0
    for cls_ in reps:
        for (c, d) in cls_:
            st = l2_run(c, d)
            ok = st['undec'] == 0 and st['empty'] == 0 and st['W'] == st['leaves'] and list(st['vals']) == [flag(c, d)]
            nok += check(ok, 'L_2 at pi = %d + %di' % (c, d))
            say('  pi = %3d + %2di (mod 4(1+i): (%d, %d)), flag %d: %d leaves, max level %d, undecided %d, empty %d, '
                'in W_k(Q_2) %d, values of inv_2 Gamma1 %s' % (c, d, (c + (4 if d % 8 == 4 else 0)) % 8, 0, flag(c, d), st['leaves'], st['maxn'],
                                                            st['undec'], st['empty'], st['W'], sorted(st['vals'].items())))
    say('  L_2 (one value = flag(pi) on every cell, both signs of y3; no cell outside W_k(Q_2)): %d/8' % nok)
    st = l2_run(31, 4, mut=True)
    two = len(st['vals']) == 2
    say('  mutation control (the term (2, y3) dropped), pi = 31 + 4i: values %s (must take both values): %s'
        % (sorted(st['vals'].items()), 'refused as it must be' if two else 'NOT DETECTED'))
    check(two or PLANT == 'l2', 'L_2 mutation control')

# ---------------------------------------------------------------------------------------------------------------
# Part 5: the assembly of proof B
# ---------------------------------------------------------------------------------------------------------------


def part5():
    say('== Part 5: the assembly of proof B (S13): flag(pi) + #{p | k: p = 9 mod 16} = #{p | k: (2/p)_4 = -1} mod 2')
    ps1 = [p for p in range(17, 1200, 8) if isprime(p)]
    ks = [(p,) for p in ps1] + [c for c in itertools.combinations(ps1[:14], 2)] + [c for c in itertools.combinations(ps1[:8], 3)]
    npi = nok = 0
    ntot = 0
    for ps in ks:
        base = [two_squares(p) for p in ps]
        for signs in itertools.product((1, -1), repeat=len(ps)):
            pi = (1, 0)
            for (a, b), s in zip(base, signs):
                pi = gm(pi, (a, s * b))
            for unit in ((1, 0), (-1, 0)):
                c, d = gm(pi, unit)
                npi += 1
                lhs = (flag(c, d) + sum(1 for p in ps if p % 16 == 9)) % 2
                rhs = sum(1 for p in ps if quart_rat(2, p) == -1) % 2
                nok += check(lhs == rhs, 'assembly at pi = %d + %di' % (c, d))
        # totals: Gamma'_d total [(2d/k)_4 = -1], beta_d total [(d/k)_4 = -1]: their sum is [(2/k)_4 = -1]
        k = 1
        for p in ps:
            k *= p
        for dd in (1, 7, 23, 31, 47, 79, 103):
            if all(leg(dd, p) == 1 for p in ps):
                ntot += 1
                qd = 1
                for p in ps:
                    qd *= quart_rat(dd, p)
                q2d = 1
                for p in ps:
                    q2d *= quart_rat(2 * dd, p)
                check((q2d * qd == sign_of(ps)), 'totals')
    say('  %d values of k (one to three primes = 1 mod 8 below 1200), %d admissible pi (every conjugate and sign): %d/%d'
        % (len(ks), npi, nok, npi))
    say('  (2d/k)_4 (d/k)_4 = (2/k)_4 on %d pairs (k, d) with (d/p) = 1 for p | k' % ntot)

# ---------------------------------------------------------------------------------------------------------------
# Part 6: step (3) of Theorem C4 at q = 3, 5, 7
# ---------------------------------------------------------------------------------------------------------------


def part6():
    say('== Part 6: step (3) of Theorem C4 at q = 3, 5, 7 (used unchanged by C4_d)')
    say('   for every non-residue kbar, every mbar != 0 and every point Rbar of Q_2: z1^2 - k z3^2 + m z0^2 = 0, some smooth')
    say('   point Pbar of C_A: z1^2 - m = k z2^2, z1^2 + m = k z3^2 (z0 = 1) has H1 H2 != 0, H1 = z2 - z3,')
    say('   H2 = m R0 + R1 z1 - k R3 z3')
    bad = []
    mins = {}
    for q in (3, 5, 7):
        nonres = [x for x in range(1, q) if leg(x, q) == -1]
        for kb in nonres:
            for mb in range(1, q):
                pts = [(z1, z2, z3) for z1 in range(q) for z2 in range(q) for z3 in range(q)
                       if (z1 * z1 - mb - kb * z2 * z2) % q == 0 and (z1 * z1 + mb - kb * z3 * z3) % q == 0]
                mins[q] = min(mins.get(q, 99), len(pts))
                Rs = [(r0, r1, r3) for r0 in range(q) for r1 in range(q) for r3 in range(q)
                      if (r0, r1, r3) != (0, 0, 0) and (r1 * r1 - kb * r3 * r3 + mb * r0 * r0) % q == 0]
                for (r0, r1, r3) in Rs:
                    good = False
                    for (z1, z2, z3) in pts:
                        # smooth: the Jacobian of the two equations has rank 2 at the point (q odd)
                        J = [(2 * z1, -2 * kb * z2, 0), (2 * z1, 0, -2 * kb * z3)]
                        minors = [(J[0][i] * J[1][j] - J[0][j] * J[1][i]) % q for i, j in ((0, 1), (0, 2), (1, 2))]
                        if not any(minors):
                            continue
                        H1 = (z2 - z3) % q
                        H2 = (mb * r0 + r1 * z1 - kb * r3 * z3) % q
                        if H1 and H2:
                            good = True
                            break
                    if not good:
                        bad.append((q, kb, mb, (r0, r1, r3)))
    say('  configurations with no good point: %s; fewest affine points of C_A mod q: %s' % (bad, mins))
    check(not bad, 'step (3) small q')


def main():
    t0 = time.time()
    say('check_sign.py (SIGN_LAW.md): exact checks of the sign law for the twisted surfaces W_k')
    if PLANT:
        say('PLANTED FAULT: %s' % PLANT)
    part1()
    part2()
    part3()
    part4()
    part5()
    part6()
    if FAIL:
        say('REFUSED: %d check(s) failed; first: %s' % (len(FAIL), FAIL[0]))
    else:
        say('ALL CHECKS PASS')
    sys.stderr.write('time %.1f s\n' % (time.time() - t0))
    if WRITE and not PLANT:
        import os
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check_sign.txt'), 'w') as fh:
            fh.write('\n'.join(OUT) + '\n')
    sys.exit(1 if FAIL else 0)


if __name__ == '__main__':
    main()
