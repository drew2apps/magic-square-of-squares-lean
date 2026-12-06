"""qpoly.py -- small exact polynomial toolkit (Python standard library only).

Written for the w1 tier-promotion work (an AI model, Claude).  Not derived from any
repository script.  Everything is exact: Fractions or integers modulo a prime.

Conventions
  * A polynomial over Q is a tuple of Fractions, lowest degree first, no trailing zeros.
    The zero polynomial is ().
  * A "bivariate" polynomial in (r, t) is a list indexed by the t-degree whose entries are
    polynomials over Q in r ("Q[r][t]").
  * Polynomials over F_p are tuples of ints in [0, p), lowest degree first.
"""
from fractions import Fraction as Fr
from math import isqrt, gcd

# ----------------------------------------------------------------------------- Q[x]

def P(*c):
    return norm(tuple(Fr(x) for x in c))

def norm(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)

def deg(a):
    return len(a) - 1  # deg(0) = -1

def add(a, b):
    n = max(len(a), len(b))
    return norm(tuple((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)))

def neg(a):
    return tuple(-x for x in a)

def sub(a, b):
    return add(a, neg(b))

def scale(a, c):
    return norm(tuple(c * x for x in a))

def mul(a, b):
    if not a or not b:
        return ()
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] += x * y
    return norm(r)

def pw(a, e):
    r = (Fr(1),)
    for _ in range(e):
        r = mul(r, a)
    return r

def divmod_(a, b):
    if not b:
        raise ZeroDivisionError
    a = list(a)
    q = [Fr(0)] * max(len(a) - len(b) + 1, 1)
    lb = b[-1]
    while len(a) >= len(b) and a:
        c = a[-1] / lb
        k = len(a) - len(b)
        q[k] = c
        for i, y in enumerate(b):
            a[i + k] -= c * y
        a = list(norm(a))
    return norm(q), norm(a)

def monic(a):
    return scale(a, 1 / a[-1]) if a else a

def gcd_(a, b):
    while b:
        a, b = b, divmod_(a, b)[1]
    return monic(a)

def deriv(a):
    return norm(tuple(i * a[i] for i in range(1, len(a))))

def ev(a, x):
    r = Fr(0)
    for c in reversed(a):
        r = r * x + c
    return r

def compose(a, b):
    """a(b(x))"""
    r = ()
    for c in reversed(a):
        r = add(mul(r, b), (c,) if c else ())
    return r

def is_rat_square(q):
    q = Fr(q)
    if q < 0:
        return False
    return isqrt(q.numerator) ** 2 == q.numerator and isqrt(q.denominator) ** 2 == q.denominator

def poly_sqrt_monic(a):
    """If the monic polynomial a (even degree) is the square of a monic polynomial g, return g, else None."""
    if not a or deg(a) % 2:
        return None
    assert a[-1] == 1
    n = deg(a) // 2
    g = [Fr(0)] * (n + 1)
    g[n] = Fr(1)
    # coefficient of x^(2n-k) in g^2 determines g[n-k] for k = 1..n
    for k in range(1, n + 1):
        s = Fr(0)
        for i in range(1, k):
            s += g[n - i] * g[n - k + i]
        g[n - k] = (a[2 * n - k] - s) / 2
    g = norm(g)
    return g if mul(g, g) == norm(a) else None

def const_times_square(a):
    """Return (c, g) with a = c*g^2, g monic, if a is a constant times a square in Q[x]; else None."""
    if not a:
        return None
    c = a[-1]
    g = poly_sqrt_monic(monic(a))
    return None if g is None else (c, g)

def is_square_Qx(a):
    """a is a square in Q[x] (constant included)."""
    t = const_times_square(a)
    return t is not None and is_rat_square(t[0])

def resultant(a, b):
    """Resultant of two polynomials over Q (Euclidean algorithm)."""
    if not a or not b:
        return Fr(0)
    res = Fr(1)
    a, b = tuple(a), tuple(b)
    while True:
        da, db = deg(a), deg(b)
        if db == 0:
            return res * b[0] ** da
        q, r = divmod_(a, b)
        if not r:
            return Fr(0)
        dr = deg(r)
        # Res(a,b) = (-1)^(da*db) * lc(b)^(da-dr) * Res(b, r)
        res *= (-1) ** (da * db) * b[-1] ** (da - dr)
        a, b = b, r

def to_str(a, v="x"):
    if not a:
        return "0"
    out = []
    for i in range(len(a) - 1, -1, -1):
        c = a[i]
        if c == 0:
            continue
        mon = "" if i == 0 else (v if i == 1 else f"{v}^{i}")
        if mon == "":
            out.append(f"{c}")
        elif c == 1:
            out.append(mon)
        elif c == -1:
            out.append("-" + mon)
        else:
            out.append(f"{c}*{mon}")
    return " + ".join(out).replace("+ -", "- ")

# ----------------------------------------------------------------------------- Q[r][t]

def T(*coeffs_in_r):
    """Build a Q[r][t] polynomial from Q[r] coefficients (lowest t-degree first)."""
    return tnorm([norm(c) for c in coeffs_in_r])

def tnorm(a):
    a = list(a)
    while a and not a[-1]:
        a.pop()
    return a

def tadd(a, b):
    n = max(len(a), len(b))
    return tnorm([add(a[i] if i < len(a) else (), b[i] if i < len(b) else ()) for i in range(n)])

def tmul(a, b):
    if not a or not b:
        return []
    r = [()] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if not x:
            continue
        for j, y in enumerate(b):
            r[i + j] = add(r[i + j], mul(x, y))
    return tnorm(r)

def tscale(a, c):
    """multiply by c in Q[r]"""
    return tnorm([mul(x, c) for x in a])

def tpw(a, e):
    r = [(Fr(1),)]
    for _ in range(e):
        r = tmul(r, a)
    return r

def tprod(lst):
    r = [(Fr(1),)]
    for a in lst:
        r = tmul(r, a)
    return r

def tdeg(a):
    return len(a) - 1

def tcoef(a, k):
    return a[k] if k < len(a) else ()

def tspec(a, r0):
    """specialise r -> r0 (a Fraction): returns a polynomial over Q in t"""
    return norm(tuple(ev(c, r0) for c in a))

def treverse(a, D):
    """t^D a(1/t) for formal degree D"""
    a = list(a) + [()] * (D + 1 - len(a))
    assert len(a) == D + 1, "formal degree too small"
    return tnorm(a[::-1])

def tneg_t(a):
    """a(-t)"""
    return tnorm([scale(c, (-1) ** i) if c else () for i, c in enumerate(a)])

def tmobius_s(a, D):
    """(1-s)^D a((1+s)/(1-s)), a of formal degree D; returns a polynomial in s (same representation)."""
    onep = [(Fr(1),), (Fr(1),)]      # 1 + s
    onem = [(Fr(1),), (Fr(-1),)]     # 1 - s
    r = []
    for k in range(D + 1):
        c = tcoef(a, k)
        if not c:
            continue
        r = tadd(r, tscale(tmul(tpw(onep, k), tpw(onem, D - k)), c))
    return r

def teven_part_to_x(a):
    """a(t) even in t -> g with a(t) = g(t^2).  Raises if a is not even."""
    for i in range(1, len(a), 2):
        assert not a[i], "polynomial is not even"
    return tnorm([a[i] for i in range(0, len(a), 2)])

def tshift_x(a):
    """x * a(x)"""
    return tnorm([()] + list(a))

def tstr(a, v="t"):
    parts = []
    for i, c in enumerate(a):
        if c:
            parts.append(f"({to_str(c, 'r')})*{v}^{i}")
    return " + ".join(parts) if parts else "0"

# ----------------------------------------------------------------------------- binary quartic invariants

def quartic_IJ(q):
    """q: Q[r][x] polynomial of formal degree 4 (coefficients e,d,c,b,a low->high).
    Returns (I, J) in Q[r] with I = 12ae - 3bd + c^2, J = 72ace + 9bcd - 27ad^2 - 27eb^2 - 2c^3.
    Jacobian of y^2 = q(x):  Y^2 = X^3 - 27 I X - 27 J."""
    e, d, c, b, a = [tcoef(q, k) for k in range(5)]
    I = add(add(scale(mul(a, e), 12), scale(mul(b, d), -3)), mul(c, c))
    J = add(add(add(scale(mul(mul(a, c), e), 72), scale(mul(mul(b, c), d), 9)),
                add(scale(mul(a, mul(d, d)), -27), scale(mul(e, mul(b, b)), -27))),
            scale(mul(c, mul(c, c)), -2))
    return I, J

# ----------------------------------------------------------------------------- F_p

def modp(x, p):
    x = Fr(x)
    if x.denominator % p == 0:
        raise ZeroDivisionError("denominator divisible by p")
    return x.numerator * pow(x.denominator, -1, p) % p

def pmodp(a, p):
    r = [modp(c, p) for c in a]
    while r and r[-1] == 0:
        r.pop()
    return tuple(r)

def fp_divmod(a, b, p):
    a = list(a)
    inv = pow(b[-1], -1, p)
    q = [0] * max(len(a) - len(b) + 1, 1)
    while len(a) >= len(b) and a:
        c = a[-1] * inv % p
        k = len(a) - len(b)
        q[k] = c
        for i, y in enumerate(b):
            a[i + k] = (a[i + k] - c * y) % p
        while a and a[-1] == 0:
            a.pop()
    return q, a

def fp_gcd(a, b, p):
    a, b = list(a), list(b)
    while b:
        a, b = b, fp_divmod(a, b, p)[1]
    return a

def fp_deriv(a, p):
    r = [(i * a[i]) % p for i in range(1, len(a))]
    while r and r[-1] == 0:
        r.pop()
    return r

def good_model_modp(f, D, p):
    """f over Q (tuple of Fractions) seen as a binary form of even formal degree D.
    True iff p is odd, coefficients are p-integral and the form is squarefree mod p
    (no repeated root on P^1 over the algebraic closure of F_p)."""
    if p == 2:
        return False
    try:
        g = pmodp(f, p)
    except ZeroDivisionError:
        return False
    d = len(g) - 1
    if d < D - 1:          # root of multiplicity >= 2 at infinity (or zero form)
        return False
    return len(fp_gcd(g, fp_deriv(g, p), p)) == 1

def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def count_Fp(f, D, p):
    """Number of F_p-points on the smooth projective model of y^2 = f(x), f of even formal degree D,
    assuming good reduction.  f is given over Q."""
    g = pmodp(f, p)
    tot = 0
    for x in range(p):
        v = 0
        for c in reversed(g):
            v = (v * x + c) % p
        tot += 1 + legendre(v, p)
    lc = g[D] if len(g) > D else 0
    tot += 1 + legendre(lc, p)  # points over x = infinity
    return tot

def nonresidue(p):
    for a in range(2, p):
        if legendre(a, p) == -1:
            return a

def count_Fp2(f, D, p):
    """Number of F_{p^2}-points, F_{p^2} = F_p[i]/(i^2 - nr).  The quadratic character of
    F_{p^2} is chi_p(Norm)."""
    g = pmodp(f, p)
    nr = nonresidue(p)
    tot = 0
    rng = range(p)
    for x0 in rng:
        for x1 in rng:
            a0, a1 = 0, 0
            for c in reversed(g):
                # (a0 + a1 i)(x0 + x1 i) + c
                a0, a1 = (a0 * x0 + a1 * x1 * nr + c) % p, (a0 * x1 + a1 * x0) % p
            n = (a0 * a0 - nr * a1 * a1) % p
            if n == 0:
                tot += 1
            elif pow(n, (p - 1) // 2, p) == 1:
                tot += 2
    lc = g[D] if len(g) > D else 0
    tot += 1 + (1 if lc % p else 0)   # every element of F_p is a square in F_{p^2}
    return tot
