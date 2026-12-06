"""Written by an AI model, not read by a person.

ck_lib.py: the reviewer's own local test for the five Gaussian linear forms (sub-agent m1check, round 16).

It imports nothing from moonshot_m1_local/m1_lib.py and nothing from scripts/census/cover_descent/tuple_descent.py.

Forms (coefficients of u and of v as Gaussian integers (re, im)):
    g0 = m v + i n u,  g8 = n v - i m u,  gL = (m+n)(u-v) + i (m-n)(u+v),  gU = (m-n)(u-v) + i (m+n)(u+v),
    g4 = (1+i)(m+in)(u+iv).
A tuple d = (d0, d8, dL, dU, d4) of non-zero integers is "locally soluble at p" for (m, n) if some primitive
(u, v) in Z_p^2 makes every d_j g_j(u, v) a non-zero square in every component of Q_p (x) Q(i).
NOTE: (u, v) is a vector, not a point of P^1: scaling by a unit lam that is not a square in Q_p (x) Q(i) changes
all five classes at once.  The projective search below is therefore run for each class of lam (`scalings`).
(The reviewer's first version forgot this and disagreed with the closed forms at once; see NOTES.md.)

Method ("disc recursion", exact): P^1(Z_p) is cut into discs.  On a disc t = t0 + p^k s (chart (t, 1) or (1, t)) a
linear form l = a t + b equals l(t0) + a p^k s.
  p = 1 mod 4: ten forms over Z_p (i -> +iota, -iota).  If v(l(t0)) < v(a) + k the valuation and the leading unit of
     l are constant on the disc ("determined").  Otherwise l takes every value of p^(v(a)+k) Z_p on the disc.
     - all determined: the disc is a witness iff every d_j l has even valuation and square unit part;
     - exactly one undetermined and the others pass: witness (the free form takes values of both parities of the
       valuation and both classes of units);
     - two or more undetermined: subdivide into p discs.
  p = 3 mod 4: five forms over Z_p[i] (unramified field).  d g is a square iff v_p is even and the norm of the unit
     part is a square modulo p (d's unit part is a square in F_{p^2}).  Undetermined discs are subdivided; a Gaussian
     form of a non-degenerate ratio has no root in P^1(Q_p), so this stops.
  p = 2: Z_2[i], uniformiser pi = 1 + i.  A value x is determined on the disc when the perturbation has pi-valuation
     at least v_pi(x) + 5 (1 + pi^5 Z_2[i] consists of squares).  It is a square iff v_pi even and the unit part is
     congruent modulo 8 to the square of a unit.
The first level (all residues modulo p) is done with numpy.

A second, independent function `naive` enumerates all primitive (u, v) modulo p^K and tests squares against a list of
all squares modulo p^K; it is used only to cross-check the disc recursion (ck_selftest.py).
"""
import numpy as np

FORMS = ('0', '8', 'L', 'U', '4')


def coeffs(m, n):
    """[(alpha, beta)] with g_j = alpha u + beta v, alpha = (re, im), beta = (re, im)."""
    return [((0, n), (m, 0)),
            ((0, -m), (n, 0)),
            ((m + n, m - n), (-(m + n), m - n)),
            ((m - n, m + n), (-(m - n), m + n)),
            ((m - n, m + n), (-(m + n), m - n))]


def gval(m, n, j, u, v):
    """g_j(u, v) as (re, im), exact."""
    (ar, ai), (br, bi) = coeffs(m, n)[j]
    return (ar*u + br*v, ai*u + bi*v)


def vp(x, p, cap=10**6):
    if x == 0:
        return cap
    w = 0
    while x % p == 0:
        x //= p; w += 1
    return w


_QR = {}


def qr_table(p):
    t = _QR.get(p)
    if t is None:
        t = np.zeros(p, dtype=bool)
        a = np.arange(1, p, dtype=np.int64)
        t[(a*a) % p] = True
        _QR[p] = t
    return t


def is_qr(a, p):
    a %= p
    return a != 0 and pow(a, (p - 1)//2, p) == 1


_IOTA = {}


def iota(p, K):
    """A square root of -1 modulo p^K (p = 1 mod 4), the same one for every call with the same p."""
    key = (p, K)
    if key in _IOTA:
        return _IOTA[key]
    g = 2
    while True:
        r = pow(g, (p - 1)//4, p)
        if (r*r + 1) % p == 0:
            break
        g += 1
    r = min(r, p - r)
    M = p
    for _ in range(K.bit_length() + 1):
        M = M*M
        r = (r - (r*r + 1)*pow(2*r, -1, M)) % M
    r %= p**K
    assert (r*r + 1) % p**K == 0
    _IOTA[key] = r
    return r


def precision(p):
    K = 6
    while p**K < 2**90:
        K += 1
    return K


# ----------------------------------------------------------------------------------------------- split primes
def _split(m, n, d, p, forms):
    K = precision(p); M = p**K; io = iota(p, K); qr = qr_table(p)
    co = coeffs(m, n)
    comps = []                                     # (a, b, parity, unit of d mod p), content removed
    for j in forms:
        (ar, ai), (br, bi) = co[j]
        dj = d[j]; wd = vp(dj, p); du = (dj // p**wd) % p
        for s in (1, -1):
            a = (ar + s*io*ai) % M; b = (br + s*io*bi) % M
            c0 = min(vp(a, p, K), vp(b, p, K))
            if c0 >= K - 3:
                raise ArithmeticError('content too deep: degenerate form?')
            a //= p**c0; b //= p**c0
            comps.append((a, b, (c0 + wd) % 2, du))
    # level 1, chart (t, 1), t = 0..p-1, and the point (1, 0) as index p
    t = np.arange(p, dtype=np.int64)
    allok = np.ones(p + 1, dtype=bool)             # every unit form passes
    nzero = np.zeros(p + 1, dtype=np.int64)        # number of forms vanishing mod p
    for (a, b, par, du) in comps:
        val = np.empty(p + 1, dtype=np.int64)
        val[:p] = ((a % p)*t + (b % p)) % p
        val[p] = a % p
        z = val == 0
        nzero += z
        if par:
            allok &= z
        else:
            allok &= z | qr[(val*du) % p]
    w0 = np.nonzero(allok & (nzero == 0))[0]
    if len(w0):
        idx = int(w0[0])
        return (idx, 1) if idx < p else (1, 0)
    cand = np.nonzero(allok & (nzero > 0))[0]
    for idx in cand:
        if idx < p:
            t = _split_rec(comps, int(idx), 1, p, K, M, 0)
            if t is not None:
                return (t, 1)
        else:
            sw = [(b, a, par, du) for (a, b, par, du) in comps]      # chart (1, t), t = 0 mod p
            t = _split_rec(sw, 0, 1, p, K, M, 0)
            if t is not None:
                return (1, t)
    return None


def _split_rec(comps, t0, k, p, K, M, depth):
    """A witness t (an integer, to be read modulo p^K) in the disc t0 + p^k Z_p, or None."""
    und = []
    for (a, b, par, du) in comps:
        val = (a*t0 + b) % M
        w = vp(val, p, K)
        c = vp(a, p, K) + k
        if w < c:
            if w >= K - 2:
                raise ArithmeticError('precision exhausted')
            if (w + par) % 2:
                return None
            if not is_qr((val // p**w)*du, p):
                return None
        else:
            und.append((a, b, par, du, val, c))
    if not und:
        return t0
    if len(und) == 1:
        # the free form: l(t0 + p^k s) = p^c (val/p^c + a' s), a' = a/p^v(a) a unit; s = root + x p^e gives p^(c+e) a' x
        a, b, par, du, val, c = und[0]
        if c >= K - 4:
            raise ArithmeticError('precision exhausted at the free form')
        a1 = a // p**(c - k); v1 = val // p**c
        root = (-v1*pow(a1, -1, M)) % M
        e = (c + par) % 2
        for x in range(1, p):
            if is_qr(a1*x*du, p):
                return t0 + p**k*(root + x*p**e)
        raise ArithmeticError('no unit class found')
    if k >= K - 5:
        raise ArithmeticError('precision exhausted in subdivision')
    pk = p**k
    for j in range(p):
        t = _split_rec(comps, t0 + j*pk, k + 1, p, K, M, depth + 1)
        if t is not None:
            return t
    return None


# ----------------------------------------------------------------------------------------------- inert primes
def _inert(m, n, d, p, forms):
    qr = qr_table(p)
    co = coeffs(m, n)
    fl = []
    for j in forms:
        (ar, ai), (br, bi) = co[j]
        c0 = min(vp(ar, p), vp(ai, p), vp(br, p), vp(bi, p))
        q = p**c0
        fl.append(((ar//q, ai//q), (br//q, bi//q), (c0 + vp(d[j], p)) % 2))
    t = np.arange(p, dtype=np.int64)
    allok = np.ones(p + 1, dtype=bool)
    nzero = np.zeros(p + 1, dtype=np.int64)
    for ((ar, ai), (br, bi), par) in fl:
        x = np.empty(p + 1, dtype=np.int64); y = np.empty(p + 1, dtype=np.int64)
        x[:p] = ((ar % p)*t + (br % p)) % p; x[p] = ar % p
        y[:p] = ((ai % p)*t + (bi % p)) % p; y[p] = ai % p
        nr = (x*x + y*y) % p
        z = nr == 0
        nzero += z
        if par:
            allok &= z
        else:
            allok &= z | qr[nr]
    w0 = np.nonzero(allok & (nzero == 0))[0]
    if len(w0):
        idx = int(w0[0])
        return (idx, 1) if idx < p else (1, 0)
    cand = np.nonzero(allok & (nzero > 0))[0]
    for idx in cand:
        if idx < p:
            t = _inert_rec(fl, int(idx), 1, p)
            if t is not None:
                return (t, 1)
        else:
            sw = [(be, al, par) for (al, be, par) in fl]
            t = _inert_rec(sw, 0, 1, p)
            if t is not None:
                return (1, t)
    return None


def _inert_rec(fl, t0, k, p):
    und = 0
    for ((ar, ai), (br, bi), par) in fl:
        x = ar*t0 + br; y = ai*t0 + bi
        w = min(vp(x, p), vp(y, p))
        c = min(vp(ar, p), vp(ai, p)) + k
        if w < c:
            if (w + par) % 2:
                return None
            q = p**w
            if not is_qr((x//q)**2 + (y//q)**2, p):
                return None
        else:
            und += 1
    if und == 0:
        return t0
    if k > 80:
        raise ArithmeticError('inert recursion too deep: degenerate form?')
    pk = p**k
    for j in range(p):
        t = _inert_rec(fl, t0 + j*pk, k + 1, p)
        if t is not None:
            return t
    return None


# ----------------------------------------------------------------------------------------------- the prime 2
def _vpi(x, y):
    """pi-adic valuation of x + iy (non-zero) and the unit part."""
    w = 0
    while (x + y) % 2 == 0:
        x, y = (x + y)//2, (y - x)//2
        w += 1
    return w, x, y


_SQ8 = None


def sq8():
    global _SQ8
    if _SQ8 is None:
        s = set()
        for x in range(8):
            for y in range(8):
                if (x + y) % 2:
                    s.add(((x*x - y*y) % 8, (2*x*y) % 8))
        _SQ8 = s
    return _SQ8


def _two(m, n, d, forms):
    co = coeffs(m, n)
    fl = [(co[j][0], co[j][1], d[j]) for j in forms]
    t = _two_rec(fl, 0, 0)
    if t is not None:
        return (t, 1)
    sw = [(be, al, dj) for (al, be, dj) in fl]
    t = _two_rec(sw, 0, 1)
    if t is not None:
        return (1, t)
    return None


def _two_rec(fl, t0, k):
    S = sq8()
    und = 0
    for ((ar, ai), (br, bi), dj) in fl:
        x = ar*t0 + br; y = ai*t0 + bi
        if x == 0 and y == 0:
            und += 1
            continue
        w, ux, uy = _vpi(x, y)
        c = _vpi(ar, ai)[0] + 2*k if (ar or ai) else 10**6
        if c - w >= 5:
            wd = vp(dj, 2); du = dj >> wd              # v_pi(d) = 2 v_2(d): even; 2 = -i pi^2, and -i is a unit
            if w % 2:
                return None
            # d = du * 2^wd = du * (-i)^wd * pi^(2 wd): the unit part of d is du * (-i)^wd
            ex, ey = [(1, 0), (0, -1), (-1, 0), (0, 1)][wd % 4]
            gx = du*(ux*ex - uy*ey); gy = du*(ux*ey + uy*ex)
            # pi^w with w even: pi^2 = 2i, so x + iy = (2i)^(w/2) (ux + i uy): the unit of the pi-expansion is ux + i uy
            if (gx % 8, gy % 8) not in S:
                return None
        else:
            und += 1
    if und == 0:
        return t0
    if k > 200:
        raise ArithmeticError('2-adic recursion too deep: degenerate form?')
    for j in range(2):
        t = _two_rec(fl, t0 + j*2**k, k + 1)
        if t is not None:
            return t
    return None


_NONRES = {}


def scalings(p):
    """Representatives of Z_p^* modulo the units that are squares in Q_p (x) Q(i).  The point (u, v) is a primitive
    vector of Z_p^2, NOT a point of P^1: (lam u, lam v) multiplies every g_j by lam.  p = 3 mod 4: every unit of Z_p
    is a square in Q_p(i), so {1}.  p = 1 mod 4: {1, a non-residue}.  p = 2: {1, 3} (-1 = i^2; 5 = -3 (mod squares))."""
    if p == 2:
        return (1, 3)
    if p % 4 == 3:
        return (1,)
    r = _NONRES.get(p)
    if r is None:
        r = next(x for x in range(2, p) if pow(x, (p - 1)//2, p) == p - 1)
        _NONRES[p] = r
    return (1, r)


def witness(m, n, d, p, forms=(0, 1, 2, 3, 4)):
    """Exact: an integer point (u, v), primitive at p (to be read modulo a high power of p), at which every d_j g_j
    is a non-zero square in every component of Q_p (x) Q(i); None if the tuple is not locally soluble at p.
    The search is over P^1(Z_p) for each scaling class lam of `scalings(p)` (tuple lam*d, point lam*(u, v))."""
    for lam in scalings(p):
        dl = tuple(lam*x for x in d)
        if p == 2:
            w = _two(m, n, dl, forms)
        elif p % 4 == 1:
            w = _split(m, n, dl, p, forms)
        else:
            w = _inert(m, n, dl, p, forms)
        if w is not None:
            return (lam*w[0], lam*w[1])
    return None


def soluble(m, n, d, p, forms=(0, 1, 2, 3, 4)):
    """Exact: is the tuple d (length 5; entries of unused forms ignored) locally soluble at p for (m, n)?"""
    return witness(m, n, d, p, forms) is not None


# ------------------------------------------------- third criterion (Q_p only: no iota, no F_{p^2}, no pi)
def qp_is_square(a, p, T):
    """Is the integer a, known modulo p^T, a non-zero square in Q_p?  None if the precision does not decide."""
    a %= p**T
    if a == 0:
        return None
    w = vp(a, p)
    if p == 2:
        if w + 3 > T:
            return None
        return w % 2 == 0 and (a >> w) % 8 == 1
    if w + 1 > T:
        return None
    return w % 2 == 0 and is_qr(a // p**w, p)


def sqrt_mod_p(a, p):
    """A square root of the quadratic residue a modulo the odd prime p (Tonelli-Shanks)."""
    a %= p
    if p % 4 == 3:
        r = pow(a, (p + 1)//4, p)
    else:
        q = p - 1; s = 0
        while q % 2 == 0:
            q //= 2; s += 1
        z = 2
        while pow(z, (p - 1)//2, p) != p - 1:
            z += 1
        c = pow(z, q, p); r = pow(a, (q + 1)//2, p); t = pow(a, q, p); mm = s
        while t != 1:
            i = 0; t2 = t
            while t2 != 1:
                t2 = t2*t2 % p; i += 1
            b = pow(c, 1 << (mm - i - 1), p)
            r = r*b % p; c = b*b % p; t = t*c % p; mm = i
    assert (r*r - a) % p == 0
    return r


def qp_sqrt(a, p, T):
    """r with r^2 = a modulo p^T (a an integer that is a square in Q_p, v_p(a) = 2h); returns (r, precision of r)."""
    w = vp(a, p)
    h = w // 2
    b = a // p**w
    if p == 2:
        r = 1
        for k in range(3, T + 2):                     # r^2 = b mod 2^k  ->  mod 2^(k+1)
            if (r*r - b) % 2**(k + 1):
                r += 2**(k - 1)
        return r * 2**h, T - 1 + h
    r = sqrt_mod_p(b % p, p)
    M = p**T
    for _ in range(T.bit_length() + 1):
        r = (r - (r*r - b)*pow(2*r, -1, M)) % M
    return r * p**h, T + h


def third_is_square(x, y, p, T=None):
    """Is x + iy (integers, not both 0) a non-zero square in each component of Q_p (x) Q(i)?  Criterion: with
    N = x^2 + y^2 = r^2 in Q_p, x + iy = (a + ib)^2 with a, b in Q_p iff (x + r)/2 or (x - r)/2 is a non-zero square
    of Q_p (then a^2 is that number and b = y/(2a)); if y = 0: iff x or -x is a square in Q_p."""
    if T is None:
        T = 40
        while p**T < 2**400:
            T += 10
    if y == 0:
        return bool(qp_is_square(x, p, T)) or bool(qp_is_square(-x, p, T))
    N = x*x + y*y
    if not qp_is_square(N, p, T):
        return False
    r, prec = qp_sqrt(N, p, T)
    for sg in (1, -1):
        num = x + sg*r                                 # known modulo p^prec; (x + r)(x - r) = -y^2
        if p == 2:
            if num % 2**prec == 0:
                raise ArithmeticError('precision')
            w = vp(num % 2**prec, 2)
            if w + 4 > prec:
                raise ArithmeticError('precision')
            # (x + r)/2: valuation w - 1
            if (w - 1) % 2 == 0 and ((num % 2**prec) >> w) % 8 == 1:
                return True
        else:
            res = qp_is_square(num * pow(2, -1, p**prec), p, prec)
            if res is None:
                raise ArithmeticError('precision')
            if res:
                return True
    return False


def certify(m, n, d, p, pt, forms=(0, 1, 2, 3, 4)):
    """Check a witness (u, v) with the third criterion, on the exact Gaussian integers d_j g_j(u, v)."""
    u, v = pt
    for j in forms:
        x, y = gval(m, n, j, u, v)
        if not third_is_square(d[j]*x, d[j]*y, p):
            return False
    return True


# ------------------------------------------------------------------- independent naive version (cross-check)
_SQL = {}


def naive(m, n, d, p, K, forms=(0, 1, 2, 3, 4)):
    """Certain witnesses among the primitive (u, v) modulo p^K, squares tested against the list of all squares of
    Z[i]/p^K.  A value z = d g(u, v) is decided by the list when
      p = 3 mod 4: z is not 0 modulo p^K (then v_p(z) < K and z = s^2 (1 + p(...)));
      p = 1 mod 4: neither component x + iota y, x - iota y is 0 modulo p^K;
      p = 2: the pi-adic valuation w of z (= v_2 of the norm) is at most 2K - 5.
    Returns True if a certain witness exists (then the tuple is locally soluble); False means that no class modulo
    p^K is a certain witness (a deeper point may still exist)."""
    M = p**K
    sq = _SQL.get(M)
    if sq is None:
        sq = set()
        for x in range(M):
            for y in range(M):
                sq.add(((x*x - y*y) % M, (2*x*y) % M))
        _SQL[M] = sq
    co = coeffs(m, n)
    io = iota(p, K) if p % 4 == 1 else None
    pts = [(lam*t, lam) for lam in scalings(p) for t in range(M)] + [(lam, lam*t) for lam in scalings(p) for t in range(0, M, p)]
    for (u, v) in pts:
        good = True
        for j in forms:
            (ar, ai), (br, bi) = co[j]
            x = d[j]*(ar*u + br*v); y = d[j]*(ai*u + bi*v)
            if p == 2:
                nr = x*x + y*y
                dec = nr != 0 and vp(nr, 2) <= 2*K - 5
            elif p % 4 == 3:
                dec = (x % M, y % M) != (0, 0)
            else:
                dec = (x + io*y) % M != 0 and (x - io*y) % M != 0
            if not dec or (x % M, y % M) not in sq:
                good = False; break
        if good:
            return True
    return False


def naive_all(m, n, p, K, classes, forms=(0, 1, 2, 3)):
    """The set of tuples (entries from `classes`, one per form in `forms`) that have a certain witness modulo p^K
    (same decision rule as `naive`)."""
    from itertools import product
    M = p**K
    naive(1, 1, (1, 1, 1, 1, 1), p, K, ())          # fills the list of squares
    sq = _SQL[M]
    co = coeffs(m, n)
    io = iota(p, K) if p % 4 == 1 else None
    pts = [(lam*t, lam) for lam in scalings(p) for t in range(M)] + [(lam, lam*t) for lam in scalings(p) for t in range(0, M, p)]
    out = set()
    for (u, v) in pts:
        per = []
        for j in forms:
            (ar, ai), (br, bi) = co[j]
            x0 = ar*u + br*v; y0 = ai*u + bi*v
            okc = []
            for dd in classes:
                x = dd*x0; y = dd*y0
                if p == 2:
                    nr = x*x + y*y
                    dec = nr != 0 and vp(nr, 2) <= 2*K - 5
                elif p % 4 == 3:
                    dec = (x % M, y % M) != (0, 0)
                else:
                    dec = (x + io*y) % M != 0 and (x - io*y) % M != 0
                if dec and (x % M, y % M) in sq:
                    okc.append(dd)
            if not okc:
                per = None; break
            per.append(okc)
        if per:
            out.update(product(*per))
    return out


def primes_upto(N):
    s = np.ones(N + 1, dtype=bool); s[:2] = False
    for i in range(2, int(N**0.5) + 1):
        if s[i]:
            s[i*i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]


def sqfree_class(z):
    """The squarefree positive integer d with d*z a square in Q(i), for a Gaussian integer z = (x, y) whose norm is
    a non-zero rational square.  Found by search over the divisors of 2*norm (own code, by a square root in Z[i])."""
    from sympy import factorint
    x, y = z
    N = x*x + y*y
    ps = sorted(set(factorint(2*N).keys()))
    best = None
    for mask in range(1 << len(ps)):
        dd = 1
        for i, q in enumerate(ps):
            if mask >> i & 1:
                dd *= q
        if _gauss_is_square(dd*x, dd*y):
            if best is None or dd < best:
                best = dd
    if best is None:
        raise ValueError('no class')
    return best


def _gauss_is_square(x, y):
    """Is x + iy a square in Z[i]? (a + bi)^2 = x + iy: a^2 - b^2 = x, 2ab = y, a^2 + b^2 = sqrt(N)."""
    from math import isqrt
    N = x*x + y*y
    r = isqrt(N)
    if r*r != N:
        return False
    a2 = r + x
    if a2 % 2:
        return False
    a2 //= 2
    a = isqrt(a2)
    if a*a != a2:
        return False
    b2 = (r - x)//2
    b = isqrt(b2)
    if b*b != b2:
        return False
    return 2*a*b == y or -2*a*b == y
