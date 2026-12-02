#!/usr/bin/env python3
# Written by an AI model (k14, run 20), not read by a person.
"""Generate LeanRank/M3K14Up.lean (K14-B) and LeanRank/M3K14R1.lean (K14-C) of the M3-12 second Lean pass.

Untrusted generator, pure Python (exact integer and rational arithmetic, no third-party package); every identity it
prints is re-checked by the Lean kernel (`ring`), so a wrong expansion here makes the Lean file fail, not a false
theorem.  Deterministic: CI regenerates both files and compares them byte for byte.

usage: python3 -I -B gen_m3k14.py up   > LeanRank/M3K14Up.lean
       python3 -I -B gen_m3k14.py r1   > LeanRank/M3K14R1.lean
       python3 -I -B gen_m3k14.py check     (positive and negative controls of the generator itself; exit 1 on failure)

The paper, cited as [M3]: D. Carlson, "Rational curves on the surface of 3x3 magic squares of squares",
aiXiv:2612.00004v1 (source Carlson_rational_curves_magic_squares_v3.tex, SHA-256 29f99be6...bc1ea).

K14-B (Computation 4.1(1) upstairs).  For a cell line L_c, c != (0,0): chart E = 1 (c' = (0,0)), w^2 = l_c, and s the
coordinate alpha (if j != 0, then beta = (w^2 - 1 - i s)/j) or beta (if j = 0, then alpha = (w^2 - 1)/i).  For the
centre line: chart l_(1,0) = E + alpha = 1, w^2 = l_(0,0)/l_(1,0) = E, x = (w^2, 1 - w^2, s).  Then
Ñ(x; x × dx) = w^v * sum_k w^(o_k) M_k(w, s) dw^(4-k) ds^k and E^2 prod_{c != 0} l_c = w^v U(w, s), with v the
w-order of the denominator (2, resp. 4), o = [2,1,0,1,0] (resp. [2,1,2,1,0]) and U(0, s), M_k(0, s) non-zero.

K14-C (Computation 4.1(2) in the chart (R1)).  At the triple point x of the grid line {P, M, Q} (P < Q in the
lexicographic order of cells), chart L0 = the first coordinate not vanishing at x, X the point with L0(X) = 1,
l_P(X) = t^2, l_Q(X) = t^2 s^2 (so A = t^2, B = t^2 s^2 as in (R1)), and the representative 2X (integer coefficients;
numerator and denominator both scale by 2^10).  Then Ñ(2X; d(2X)) = t^v * sum_k t^k M_k(t, s) dt^(4-k) ds^k and
denom(2X) = t^v U(t, s), v = 2e (8 on E = 0, 6 off it), U(0, s), M_k(0, s) non-zero.
"""
import sys
from fractions import Fraction

# ---------------------------------------------------------------- polynomials: dict exponent-tuple -> coefficient


class P:
    """A polynomial in NV variables with Fraction/int coefficients."""

    NV = 4

    def __init__(self, d=None):
        self.d = {k: v for k, v in (d or {}).items() if v != 0}

    @classmethod
    def const(cls, c):
        return cls({(0,) * cls.NV: c})

    @classmethod
    def var(cls, i):
        e = [0] * cls.NV
        e[i] = 1
        return cls({tuple(e): 1})

    def __add__(self, o):
        if not isinstance(o, P):
            o = P.const(o)
        r = dict(self.d)
        for k, v in o.d.items():
            r[k] = r.get(k, 0) + v
        return P(r)

    __radd__ = __add__

    def __neg__(self):
        return P({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-o if isinstance(o, P) else P.const(-o))

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, P):
            return P({k: v * o for k, v in self.d.items()})
        r = {}
        for k1, v1 in self.d.items():
            for k2, v2 in o.d.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2
        return P(r)

    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(1)
        for _ in range(n):
            r = r * self
        return r

    def __eq__(self, o):
        return isinstance(o, P) and self.d == o.d

    def diff(self, i):
        r = {}
        for k, v in self.d.items():
            if k[i] > 0:
                e = list(k)
                e[i] -= 1
                r[tuple(e)] = r.get(tuple(e), 0) + v * k[i]
        return P(r)

    def coeff(self, i, j, a, b):
        """The coefficient of x_i^a x_j^b (a polynomial in the other variables, with exponents i, j set to 0)."""
        r = {}
        for k, v in self.d.items():
            if k[i] == a and k[j] == b:
                e = list(k)
                e[i] = 0
                e[j] = 0
                r[tuple(e)] = v
        return P(r)

    def order(self, i):
        return min(k[i] for k in self.d)

    def shift(self, i, n):
        """Divide by x_i^n (exactly)."""
        r = {}
        for k, v in self.d.items():
            assert k[i] >= n
            e = list(k)
            e[i] -= n
            r[tuple(e)] = v
        return P(r)

    def at0(self, i):
        return P({k: v for k, v in self.d.items() if k[i] == 0})

    def ev(self, vals):
        tot = Fraction(0)
        for k, v in self.d.items():
            m = Fraction(v)
            for x, e in zip(vals, k):
                m *= Fraction(x) ** e
            tot += m
        return tot

    def is_int(self):
        return all(Fraction(v).denominator == 1 for v in self.d.values())

    def ints(self):
        assert self.is_int()
        return P({k: int(Fraction(v)) for k, v in self.d.items()})


def lean(p, names):
    """Lean text of an integer polynomial: terms by decreasing total degree, then lexicographically decreasing."""
    if not p.d:
        return "0"
    keys = sorted(p.d, key=lambda k: (-sum(k), [-x for x in k]))
    out = []
    for n, k in enumerate(keys):
        c = int(p.d[k])
        mon = [names[i] + ("^" + str(e) if e > 1 else "") for i, e in enumerate(k) if e > 0]
        a = abs(c)
        body = "*".join(([str(a)] if (a != 1 or not mon) else []) + mon)
        if n == 0:
            out.append(("-" if c < 0 else "") + body)
        else:
            out.append((" - " if c < 0 else " + ") + body)
    return "".join(out)


# ---------------------------------------------------------------- univariate factoring (rational roots only)


def uni(p, i):
    """Coefficient list (index = exponent) of a polynomial in variable i only."""
    deg = max(k[i] for k in p.d)
    c = [0] * (deg + 1)
    for k, v in p.d.items():
        assert all(e == 0 for j, e in enumerate(k) if j != i)
        c[k[i]] = int(v)
    return c


def divisors(n):
    n = abs(n)
    return [d for d in range(1, n + 1) if n % d == 0]


def synth_div(c, r):
    """Divide c (low to high) by (x - r), r a Fraction; return (quotient, remainder)."""
    hi = list(reversed(c))
    q = []
    acc = Fraction(0)
    for a in hi:
        acc = acc * r + a
        q.append(acc)
    rem = q.pop()
    return list(reversed(q)), rem


def factor_uni(c):
    """c (int coefficients, low to high) = content * prod (q x - p)^m * rest; rational roots, then the rest."""
    from math import gcd
    c = list(c)
    cont = 0
    for a in c:
        cont = gcd(cont, a)
    if c[-1] < 0:
        cont = -cont
    c = [a // cont for a in c]
    facs = []
    m0 = 0
    while c and c[0] == 0:
        c = c[1:]
        m0 += 1
    if m0:
        facs.append(((0, 1), m0))  # x^m0
    changed = True
    while changed and len(c) > 1:
        changed = False
        for q in divisors(c[-1]):
            for p in divisors(c[0]):
                for sg in (1, -1):
                    r = Fraction(sg * p, q)
                    quo, rem = synth_div(c, r)
                    if rem == 0:
                        m = 0
                        while True:
                            quo, rem = synth_div(c, r)
                            if rem != 0:
                                break
                            # (x - r) = (q x - sg p)/q, so c/(q x - sg p) = quo/q, an integer polynomial (Gauss)
                            nc = [Fraction(a) / q for a in quo]
                            assert all(a.denominator == 1 for a in nc)
                            c = [int(a) for a in nc]
                            m += 1
                        facs.append(((-sg * p, q), m))
                        changed = True
                        break
                if changed:
                    break
            if changed:
                break
    # irreducible quadratic factors a x^2 + b x + c with small coefficients (e.g. x^2 + 1), each to its multiplicity
    quads = []
    for qa in (1, 2, 3):
        for qb in range(-3, 4):
            for qc in range(-4, 5):
                if qc == 0 or gcd(gcd(qa, abs(qb)), abs(qc)) != 1:
                    continue
                disc = qb * qb - 4 * qa * qc
                if disc >= 0 and int(disc ** 0.5 + 0.5) ** 2 == disc:
                    continue
                m = 0
                while len(c) > 3:
                    quo, rem = poly_divmod(c, [qc, qb, qa])
                    if any(r != 0 for r in rem) or any(Fraction(a).denominator != 1 for a in quo):
                        break
                    c = [int(a) for a in quo]
                    m += 1
                if len(c) == 3 and c == [qc, qb, qa] and m >= 0:
                    # the rest itself is this quadratic: count it
                    m += 1
                    c = [1]
                if m:
                    quads.append(((qc, qb, qa), m))
    rest = [int(a) for a in c]
    return cont, facs + quads, rest


def poly_divmod(num, den):
    """num / den for coefficient lists (low to high), over Q."""
    num = [Fraction(a) for a in num]
    q = [Fraction(0)] * max(len(num) - len(den) + 1, 1)
    while len(num) >= len(den) and any(num):
        sh = len(num) - len(den)
        f = num[-1] / den[-1]
        q[sh] = f
        for i, d in enumerate(den):
            num[i + sh] -= f * d
        while num and num[-1] == 0:
            num.pop()
    return q, num


def lean_factored(c, x):
    cont, facs, rest = factor_uni(c)
    parts = []
    for fac, m in sorted(facs, key=lambda f: (len(f[0]), f[0] != (0, 1), [-a for a in reversed(f[0])])):
        if fac == (0, 1):
            f = x
        else:
            terms = []
            for e in range(len(fac) - 1, -1, -1):
                a = fac[e]
                if a == 0:
                    continue
                mon = x + ("^" + str(e) if e > 1 else "") if e > 0 else ""
                body = (str(abs(a)) + ("*" if mon else "") if (abs(a) != 1 or not mon) else "") + mon
                terms.append((("-" if a < 0 else "") if not terms else (" - " if a < 0 else " + ")) + body)
            f = "(" + "".join(terms) + ")"
        parts.append(f + ("^" + str(m) if m > 1 else ""))
    if len(rest) > 1:
        names = [x]
        P.NV, old = 1, P.NV
        rp = P({(e,): v for e, v in enumerate(rest) if v != 0})
        parts.append("(" + lean(rp, names) + ")")
        P.NV = old
    if not parts:
        return str(cont)
    s = "*".join(parts)
    if cont == 1:
        return s
    if cont == -1:
        return "-" + s
    return str(cont) + "*" + s


# ---------------------------------------------------------------- [M3] formula (2)


def Nt(E, a, b, w0, w1, w2):
    return (E ** 2 * w0 ** 4 - a ** 2 * w1 ** 4 - b ** 2 * w2 ** 4 - 3 * (a ** 2 + b ** 2) * w1 ** 2 * w2 ** 2
            - 4 * a * b * w1 * w2 * (w1 ** 2 + w2 ** 2) + 3 * E ** 2 * w1 ** 2 * w2 ** 2)


def NtX(E, a, b, dE, da, db):
    return Nt(E, a, b, a * db - b * da, b * dE - E * db, E * da - a * dE)


NONCENTRE = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]


def denom(E, a, b):
    p = E ** 2
    for (i, j) in NONCENTRE:
        p = p * (E + i * a + j * b)
    return p


def cname(c):
    return "_".join(("m" + str(-x)) if x < 0 else str(x) for x in c)


def pname(x):
    return "".join(("m" + str(-v)) if v < 0 else str(v) for v in x)


TRIPLE = [(0, 1, 0), (0, 0, 1), (0, 1, 1), (0, 1, -1), (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1)]

# variable indices: 0 = w or t, 1 = s, 2 = dw or dt, 3 = ds


def up_data(c):
    w, s = P.var(0), P.var(1)
    i, j = c
    if c == (0, 0):
        X = [w ** 2, 1 - w ** 2, s]
        chart = "chart `ℓ_(1,0) = E + α = 1`, `w² = ℓ_(0,0)/ℓ_(1,0) = E`, `s = β`"
    elif j != 0:
        X = [P.const(1), s, (w ** 2 - 1 - i * s) * Fraction(1, j)]
        chart = "chart `E = 1`, `w² = ℓ_c`, `s = α`"
    else:
        X = [P.const(1), (w ** 2 - 1) * Fraction(1, i), s]
        chart = "chart `E = 1`, `w² = ℓ_c`, `s = β`"
    X = [x.ints() for x in X]
    return X, chart


def r1_data(x):
    th = [c for c in CELLS if x[0] + c[0] * x[1] + c[1] * x[2] == 0]
    assert len(th) == 3
    Pc, Mc, Qc = sorted(th)
    L0 = [i for i in range(3) if x[i] != 0][0]
    t, s = P.var(0), P.var(1)
    # solve L0(X) = 1, l_P(X) = t^2, l_Q(X) = t^2 s^2 for X (Cramer's rule over Q)
    rows = [[1 if k == L0 else 0 for k in range(3)], [1, Pc[0], Pc[1]], [1, Qc[0], Qc[1]]]
    rhs = [P.const(1), t ** 2, t ** 2 * s ** 2]

    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
    d = det3(rows)
    assert d != 0
    X = []
    for col in range(3):
        acc = P()
        # cofactor expansion along the replaced column
        for r in range(3):
            minor = [[rows[a][b] for b in range(3) if b != col] for a in range(3) if a != r]
            cof = (-1) ** (r + col) * (minor[0][0] * minor[1][1] - minor[0][1] * minor[1][0])
            acc = acc + rhs[r] * cof
        X.append(acc * Fraction(2, d))
    X = [xx.ints() for xx in X]
    e = sum(2 if c == (0, 0) else 1 for c in th)
    return X, (Pc, Mc, Qc), L0, e


def expand_case(X):
    """Numerator N and denominator D of eta_4 at x = X(v0, v1), dx = dX."""
    dX = [xx.diff(0) * P.var(2) + xx.diff(1) * P.var(3) for xx in X]
    N = NtX(*X, *dX)
    D = denom(*X)
    return dX, N, D


def decompose(N, D):
    v = D.order(0)
    U = D.shift(0, v)
    Ms, ords = [], []
    for k in range(5):
        ck = N.coeff(2, 3, 4 - k, k)
        o = ck.order(0) - v
        Ms.append(ck.shift(0, v + o))
        ords.append(o)
    return v, U, Ms, ords


def recompose(v, U, Ms, ords, xn=0, dxn=2, dyn=3):
    """Check: N == x^v sum x^o_k M_k dx^(4-k) dy^k and D == x^v U (as polynomials)."""
    tot = P()
    for k in range(5):
        tot = tot + P.var(xn) ** (v + ords[k]) * Ms[k] * P.var(dxn) ** (4 - k) * P.var(dyn) ** k
    return tot, P.var(xn) ** v * U


def s_point(U, Ms):
    """The least integer s0 >= 2 with U(0, s0) != 0 and all M_k(0, s0) != 0."""
    s0 = 2
    while True:
        if U.ev([0, s0, 0, 0]) != 0 and all(m.ev([0, s0, 0, 0]) != 0 for m in Ms):
            return s0
        s0 += 1


def binders(p, x):
    """The binders `x s` of a def in two variables, with `_` before a name the polynomial does not use."""
    used = [any(k[i] > 0 for k in p.d) for i in (0, 1)]
    return " ".join((n if u else "_" + n) for n, u in zip((x, "s"), used))


HEAD_COMMON = """/-!
# Theorem M3-12, second Lean pass (K14): {title}

Written by an AI model (k14, run 20) on 2 December 2026 (UTC); not read by a person. **Generated** by
`lean_rank/scripts/gen_m3k14.py {mode}` (pure Python, exact arithmetic; CI regenerates this file and compares it byte for
byte); every identity is checked by the Lean kernel (`ring`), so the generator is not trusted.

The paper, cited as [M3] with its own numbering: D. Carlson, "Rational curves on the surface of 3×3 magic squares of
squares", aiXiv:2612.00004v1 (https://aixiv.online/abs/2612.00004; not peer reviewed); the source read is
`Carlson_rational_curves_magic_squares_v3.tex`, SHA-256
`29f99be6c2264c9095c28314246d64d7bf7ecef888c80fd171f04c0f0b8bc1ea` (the numbering of `LeanRank.M3Identities`).
Definitions (`Nt`, `NtX`, `denom`, `prodNC`) are those of `LeanRank.M3Identities`: `NtX E α β dE dα dβ` is the
numerator `Ñ(x; x × dx)` of formula (2) and `denom E α β = E² ∏_{{c ≠ (0,0)}} ℓ_c` its denominator.

{body}
-/
"""

UP_BODY = """**What this file checks** ([M3], Computation 4.1(1), first sentence: "in coordinates `(w, s)` upstairs with
`w² = f` as in Lemma 3.2, the orders in `w` of the coefficients of `(dw)^(4-k)(ds)^k`, `k = 0, …, 4`, are
`[2,1,0,1,0]` (the eight non-central lines) and `[2,1,2,1,0]` (the centre line)").  For each of the nine cell lines
`L_c`, in the chart `ℓ_c' = 1` with `c' = (0,0)` (i.e. `E = 1`; for the centre line `c' = (1,0)`, i.e. `E + α = 1`),
the point `x(w, s)` of `ℙ²` with `ℓ_c(x)/ℓ_c'(x) = w²` and a second coordinate `s` (`α` or `β`) is written down, and
the kernel checks, as polynomial identities in `w, s, dw, ds` over every commutative ring:

* `up_c`: `Ñ(x; dx) = w^v · Σ_k w^(o_k) · M_k(w, s) · dw^(4-k) · ds^k` with `dx = (∂x/∂w) dw + (∂x/∂s) ds`, the
  polynomials `M_k` written out (`upM0_c`, …, `upM4_c`), `o = [2,1,0,1,0]` (`[2,1,2,1,0]` on the centre line);
* `up_c_denom`: `E² ∏_{c ≠ (0,0)} ℓ_c (x) = w^v · U(w, s)` (`v = 2`, resp. `4` on the centre line, `U = upU_c`);
* `up_c_unit`, `up_c_lead`: `U(0, s)` and the five `M_k(0, s)` in factored form (non-zero polynomials in `s`), and
  `up_c_ne`: their values at one integer `s₀` are non-zero; so `U` is a unit at the generic point of each component
  `R` of `π⁻¹(L_c)` and the `w`-orders of the five coefficients are exactly `o`;
* `up_c_eta`: over any field, for `w ≠ 0`, `Ñ(x; dx)/denom(x) = Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k`.

In [M3]: with `w = z_c/z_c'` (so `w² = ℓ_c/ℓ_c'` is the function `f` of Lemma 3.2, and `w ∈ k(V)`), `π^*η₄` is the
pull-back of formula (2) along `(w, s) ↦ x(w, s)`, so these identities give `π^*η₄ = Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k`
with every `o_k ≥ 0`: regular at the generic point of `R`, without the "if" direction of Lemma 3.2 or the change of
`f` after it.

**What it does not check.** That `w` is a uniformiser of the discrete valuation ring `O_(V,R)`, that `dw, ds` is a
basis of `Ω_V` there (the proof of Lemma 3.2, with Lemma 2.2(2)), and that a polynomial in `w², s`
with `U(0, s) ≠ 0` is a unit at the generic point of `R`: these are the paper's, not Lean's.  The choice of `s`
(`α` if `j ≠ 0`, `β` if `j = 0`; `β` on the centre line) is that of `bp/K14_statements.lean.txt`, not necessarily that
of `v1_regularity.py`; the orders agree with the paper's.  Nothing about differentials on `V` is formalised."""

R1_BODY = """**What this file checks** ([M3], Computation 4.1(2), the cross-check "at one node over each of the eight triple
points, in the chart (R1), the coefficients of `(dt)^(4-k)(ds)^k` have `t`-orders exactly `[0,1,2,3,4]`", and Appendix
B).  At each triple point `x` of the grid line `{P, M, Q}` (Lemma 2.1; `P < Q` lexicographically), in the chart
`L₀ = 1` (`L₀` the first coordinate not vanishing at `x`), the point `X(t, s)` with `L₀(X) = 1`, `ℓ_P(X) = t²`,
`ℓ_Q(X) = t²s²` is the image of the point `(t, s)` of the chart (R1) (`y_P = t`, `y_Q = ts`, so `A = ℓ_P/L₀ = t²`,
`B = ℓ_Q/L₀ = t²s²`); the files use the representative `2X` (integer coefficients; numerator and denominator of
formula (2) both have weight 10, `NtX_weight` and `denom_weight` with `dl = 0`, so their ratio is unchanged).  The
kernel checks, as polynomial identities in `t, s, dt, ds` over every commutative ring:

* `r1_x`: `Ñ(2X; d(2X)) = t^(2e) · Σ_k t^k · M_k(t, s) · dt^(4-k) · ds^k`, the `M_k` written out (`r1M0_x`, …);
* `r1_x_denom`: `denom(2X) = t^(2e) · U(t, s)` (`e = 4` at the four triple points on `E = 0`, `e = 3` at the other
  four, as in `M3Finite.comp41_e`);
* `r1_x_unit`, `r1_x_lead`, `r1_x_ne`: `U(0, s)` and the `M_k(0, s)` in factored form, non-zero at one integer `s₀`;
* `r1_x_eta`: over any field, for `t ≠ 0`, `Ñ(2X; d(2X))/denom(2X) = Σ_k t^k (M_k/U) dt^(4-k) ds^k`;
* `r1_001_appendixB`: Appendix B's printed coefficients at `(0:0:1)` are these `t^k M_k/U`.

In [M3]: near a point of `𝓔_q` with `r ≠ 0`, `s ≠ ∞` (all but four points), `(t, s)` are local coordinates of `Ṽ`, `𝓔_q =
{t = 0}` and `π∘ρ` is `(t, s) ↦ X(t, s)` ((R1) in §2.3, with Lemma 2.2(3)); all 32 nodes over `x` have these local
formulas (the six other `z_c` do not enter).  So `ω₄ = Σ_k t^k (M_k/U) dt^(4-k) ds^k` with `U` a unit at the generic
point of `𝓔_q`: `ω₄` is regular along every exceptional curve, its coefficients have `t`-orders exactly `[0,1,2,3,4]`,
and `ω₄` does not vanish on `𝓔_q` (`M_0(0, s) ≠ 0`).  [M3] uses the chart (R1) only as a cross-check; its proof of
Proposition 4.2 goes through Lemma 3.5 (with §3.4, Lemma 3.3, Remark 3.6 and the plane computation of Computation
4.1(2)), which these identities, read in (R1), make unnecessary for `ω₄`.

**What it does not check.** That `(t, s)` are local coordinates on the resolution near the generic point of `𝓔_q`,
with `𝓔_q = {t = 0}` and `t` a uniformiser there, and that `π∘ρ` is `(t, s) ↦ X(t, s)` in them ((R1) and Lemma
2.2(3)); that a polynomial with `U(0, s) ≠ 0` is a unit at the generic point of `𝓔_q`; that regularity along `𝓔_q`
is a statement at its generic point.  These are the paper's, not Lean's."""


def gen_up():
    P.NV = 4
    names = ["w", "s", "dw", "ds"]
    out = ["import LeanRank.M3Identities", ""]
    out.append(HEAD_COMMON.format(title="Computation 4.1(1) upstairs, on the nine cell lines (K14-B)", mode="up",
                                  body=UP_BODY))
    out += ["namespace LeanRank.M3K14", "", "open LeanRank.M3Identities", "", "variable {R : Type*} [CommRing R]", ""]
    thms = []
    for c in CELLS:
        X, chart = up_data(c)
        dX, N, D = expand_case(X)
        v, U, Ms, ords = decompose(N, D)
        tot, DD = recompose(v, U, Ms, ords)
        assert tot == N and DD == D
        want = [2, 1, 2, 1, 0] if c == (0, 0) else [2, 1, 0, 1, 0]
        assert ords == want, (c, ords)
        assert v == (4 if c == (0, 0) else 2)
        s0 = s_point(U, Ms)
        n = cname(c)
        kind = "the centre line" if c == (0, 0) else ("a corner line" if 0 in c else "an edge line")
        xs = [lean(xx, names) for xx in X]
        dxs = [lean(dd, names) for dd in dX]
        out.append(f"/-! ## The cell line `L_({c[0]},{c[1]})` ({kind}); {chart} -/")
        out.append("")
        out.append(f"/-- `U(w, s)` on `L_({c[0]},{c[1]})`: `E² ∏_{{c ≠ (0,0)}} ℓ_c = w^{v} · U` at `x = ({xs[0]}, {xs[1]}, {xs[2]})`. -/")
        out.append(f"def upU_{n} ({binders(U, 'w')} : R) : R := {lean(U, names)}")
        out.append("")
        for k in range(5):
            out.append(f"/-- `M_{k}(w, s)` on `L_({c[0]},{c[1]})`: the coefficient of `dw^{4-k} ds^{k}` is `w^{v} · w^{ords[k]} · M_{k}`. -/")
            out.append(f"def upM{k}_{n} ({binders(Ms[k], 'w')} : R) : R := {lean(Ms[k], names)}")
            out.append("")
        Ms_names = [f"upM{k}_{n}" for k in range(5)]
        rhs = " + ".join(f"w ^ {ords[k]} * upM{k}_{n} w s * dw ^ {4 - k} * ds ^ {k}" for k in range(5))
        out.append(f"/-- [M3], Computation 4.1(1) upstairs, `L_({c[0]},{c[1]})`: {chart}, `x = ({xs[0]}, {xs[1]}, {xs[2]})`,")
        out.append(f"`dx = ({dxs[0]}, {dxs[1]}, {dxs[2]})`; the `w`-orders of the coefficients of `dw^(4-k) ds^k` after division by the")
        out.append(f"denominator's `w^{v}` are `{ords}`. -/")
        out.append(f"theorem up_{n} (w s dw ds : R) :")
        out.append(f"    NtX ({xs[0]}) ({xs[1]}) ({xs[2]}) ({dxs[0]}) ({dxs[1]}) ({dxs[2]})")
        out.append(f"      = w ^ {v} * ({rhs}) := by")
        out.append(f"  simp only [NtX, Nt, {', '.join(Ms_names)}]")
        out.append("  ring")
        out.append("")
        out.append(f"/-- The denominator `E² ∏_{{c ≠ (0,0)}} ℓ_c` of formula (2) at `x(w, s)` on `L_({c[0]},{c[1]})` is `w^{v} · U`. -/")
        out.append(f"theorem up_{n}_denom (w s : R) : denom ({xs[0]}) ({xs[1]}) ({xs[2]}) = w ^ {v} * upU_{n} w s := by")
        out.append(f"  simp only [denom, prodNC_eq, upU_{n}]")
        out.append("  ring")
        out.append("")
        U0 = uni(U.at0(0), 1)
        out.append(f"/-- `U(0, s)` on `L_({c[0]},{c[1]})`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `R`. -/")
        out.append(f"theorem up_{n}_unit (s : R) : upU_{n} 0 s = {lean_factored(U0, 's')} := by")
        out.append(f"  simp only [upU_{n}]")
        out.append("  ring")
        out.append("")
        leads = [lean_factored(uni(m.at0(0), 1), "s") for m in Ms]
        out.append(f"/-- The `M_k(0, s)` on `L_({c[0]},{c[1]})`, factored: non-zero polynomials, so the `w`-orders are exactly `{ords}`. -/")
        out.append(f"theorem up_{n}_lead (s : R) :")
        out.append("    " + " ∧\n    ".join(f"upM{k}_{n} 0 s = {leads[k]}" for k in range(5)) + " := by")
        out.append(f"  simp only [{', '.join(Ms_names)}]")
        out.append("  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring")
        out.append("")
        out.append(f"/-- At `s = {s0}`, `U(0, s)` and the five `M_k(0, s)` on `L_({c[0]},{c[1]})` are non-zero integers. -/")
        out.append(f"theorem up_{n}_ne : upU_{n} (0 : ℤ) {s0} ≠ 0 ∧ " + " ∧ ".join(f"upM{k}_{n} (0 : ℤ) {s0} ≠ 0" for k in range(5)) + " := by")
        out.append(f"  simp only [upU_{n}, {', '.join(Ms_names)}]")
        out.append("  norm_num")
        out.append("")
        rhs_eta = " + ".join(f"w ^ {ords[k]} * (upM{k}_{n} w s / upU_{n} w s) * dw ^ {4 - k} * ds ^ {k}" for k in range(5))
        out.append(f"/-- `π^*η₄` on `L_({c[0]},{c[1]})`, in the basis `dw^(4-k) ds^k`: over any field, for `w ≠ 0`, formula (2) at `x(w, s)` is")
        out.append(f"`Σ_k w^(o_k) (M_k/U) dw^(4-k) ds^k` with `o = {ords}`. -/")
        out.append(f"theorem up_{n}_eta {{K : Type*}} [Field K] (w s dw ds : K) (hw : w ≠ 0) :")
        out.append(f"    NtX ({xs[0]}) ({xs[1]}) ({xs[2]}) ({dxs[0]}) ({dxs[1]}) ({dxs[2]}) / denom ({xs[0]}) ({xs[1]}) ({xs[2]})")
        out.append(f"      = {rhs_eta} := by")
        out.append(f"  rw [up_{n}, up_{n}_denom, mul_div_mul_left _ _ (pow_ne_zero {v} hw)]")
        out.append("  ring")
        out.append("")
        thms += [f"up_{n}", f"up_{n}_denom", f"up_{n}_unit", f"up_{n}_lead", f"up_{n}_ne", f"up_{n}_eta"]
    out.append("end LeanRank.M3K14")
    out.append("")
    out += [f"#print axioms LeanRank.M3K14.{t}" for t in thms]
    return "\n".join(out) + "\n"


APPENDIX_B = """/-- [M3], Appendix B (the hand check at `(0:0:1)`, chart `β = 1`, `A = E - α = t²`, `B = E + α = t²s²`): the printed
coefficients `c₀, …, c₄` of `ω₄ = Σ c_k (dt)^(4-k) (ds)^k` are `t^k M_k/U`, as cross-multiplied polynomial identities,
with `Δ = (s²t² - 1)(s²t² + 1)(s²t² + t² - 2)(s²t² + t² + 2)` and `U = 64 s² (s² + 1)² (t⁴ - 1) Δ`:
`c₀ = -16(s² - 1)²/((t⁴ - 1)Δ)`, `c₁ = -64st(s² - 1)/((t⁴ - 1)Δ)`, `c₂ = 48t²(s²t⁴ - 2s² + 1)/((t⁴ - 1)Δ)`,
`c₃ = 32st³(2s² + 1)/((s² + 1)Δ)`, `c₄ = 16s²t⁴/((s² + 1)Δ)`. -/
theorem r1_001_appendixB (t s : R) :
    r1U_001 t s = 64 * s ^ 2 * (s ^ 2 + 1) ^ 2 * (t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)) ∧
    t ^ 0 * r1M0_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = -16 * (s ^ 2 - 1) ^ 2 * r1U_001 t s ∧
    t ^ 1 * r1M1_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = -64 * s * t * (s ^ 2 - 1) * r1U_001 t s ∧
    t ^ 2 * r1M2_001 t s * ((t ^ 4 - 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = 48 * t ^ 2 * (s ^ 2 * t ^ 4 - 2 * s ^ 2 + 1) * r1U_001 t s ∧
    t ^ 3 * r1M3_001 t s * ((s ^ 2 + 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = 32 * s * t ^ 3 * (2 * s ^ 2 + 1) * r1U_001 t s ∧
    t ^ 4 * r1M4_001 t s * ((s ^ 2 + 1) * ((s ^ 2 * t ^ 2 - 1) * (s ^ 2 * t ^ 2 + 1) * (s ^ 2 * t ^ 2 + t ^ 2 - 2) * (s ^ 2 * t ^ 2 + t ^ 2 + 2)))
      = 16 * s ^ 2 * t ^ 4 * r1U_001 t s := by
  simp only [r1U_001, r1M0_001, r1M1_001, r1M2_001, r1M3_001, r1M4_001]
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩ <;> ring

""".split("\n")


def gen_r1():
    P.NV = 4
    names = ["t", "s", "dt", "ds"]
    out = ["import LeanRank.M3Identities", ""]
    out.append(HEAD_COMMON.format(title="Computation 4.1(2) in the chart (R1), at the eight triple points (K14-C)",
                                  mode="r1", body=R1_BODY))
    out += ["namespace LeanRank.M3K14", "", "open LeanRank.M3Identities", "", "variable {R : Type*} [CommRing R]", ""]
    thms = []
    for x in TRIPLE:
        X, (Pc, Mc, Qc), L0, e = r1_data(x)
        dX, N, D = expand_case(X)
        v, U, Ms, ords = decompose(N, D)
        tot, DD = recompose(v, U, Ms, ords)
        assert tot == N and DD == D
        assert ords == [0, 1, 2, 3, 4], (x, ords)
        assert v == 2 * e
        s0 = s_point(U, Ms)
        n = pname(x)
        xs = [lean(xx, names) for xx in X]
        dxs = [lean(dd, names) for dd in dX]
        coord = ["E", "α", "β"][L0]
        xt = f"({x[0]}:{x[1]}:{x[2]})"
        out.append(f"/-! ## The triple point `{xt}`: grid line `P = {Pc}, M = {Mc}, Q = {Qc}`, chart `{coord} = 1`, `e = {e}` -/")
        out.append("")
        out.append(f"/-- `U(t, s)` at `{xt}`: `denom(2X) = t^{v} · U`. -/")
        out.append(f"def r1U_{n} ({binders(U, 't')} : R) : R := {lean(U, names)}")
        out.append("")
        for k in range(5):
            out.append(f"/-- `M_{k}(t, s)` at `{xt}`: the coefficient of `dt^{4-k} ds^{k}` in `Ñ(2X; d(2X))` is `t^{v} · t^{k} · M_{k}`. -/")
            out.append(f"def r1M{k}_{n} ({binders(Ms[k], 't')} : R) : R := {lean(Ms[k], names)}")
            out.append("")
        Ms_names = [f"r1M{k}_{n}" for k in range(5)]
        rhs = " + ".join(f"t ^ {k} * r1M{k}_{n} t s * dt ^ {4 - k} * ds ^ {k}" for k in range(5))
        out.append(f"/-- [M3], Computation 4.1(2) in the chart (R1) at a node over `{xt}`: `ℓ_P = ℓ_{Pc}`, `ℓ_Q = ℓ_{Qc}`, chart")
        out.append(f"`{coord} = 1`; `2X = ({xs[0]}, {xs[1]}, {xs[2]})` (so `ℓ_P(X) = t²`, `ℓ_Q(X) = t²s²`), `d(2X) = ({dxs[0]}, {dxs[1]}, {dxs[2]})`;")
        out.append(f"the coefficient of `dt^(4-k) ds^k` is `t^{v}` (`= t^(2e)`, `e = {e}`) times `t^k M_k`. -/")
        out.append(f"theorem r1_{n} (t s dt ds : R) :")
        out.append(f"    NtX ({xs[0]}) ({xs[1]}) ({xs[2]}) ({dxs[0]}) ({dxs[1]}) ({dxs[2]})")
        out.append(f"      = t ^ {v} * ({rhs}) := by")
        out.append(f"  simp only [NtX, Nt, {', '.join(Ms_names)}]")
        out.append("  ring")
        out.append("")
        out.append(f"/-- The denominator of formula (2) at `2X(t, s)` over `{xt}` is `t^{v} · U` (`t^(2e)`, `e = {e}`). -/")
        out.append(f"theorem r1_{n}_denom (t s : R) : denom ({xs[0]}) ({xs[1]}) ({xs[2]}) = t ^ {v} * r1U_{n} t s := by")
        out.append(f"  simp only [denom, prodNC_eq, r1U_{n}]")
        out.append("  ring")
        out.append("")
        U0 = uni(U.at0(0), 1)
        out.append(f"/-- `U(0, s)` at `{xt}`, factored: a non-zero polynomial in `s`, so `U` is a unit at the generic point of `𝓔_q`. -/")
        out.append(f"theorem r1_{n}_unit (s : R) : r1U_{n} 0 s = {lean_factored(U0, 's')} := by")
        out.append(f"  simp only [r1U_{n}]")
        out.append("  ring")
        out.append("")
        leads = [lean_factored(uni(m.at0(0), 1), "s") for m in Ms]
        out.append(f"/-- The `M_k(0, s)` at `{xt}`, factored: non-zero polynomials, so the `t`-orders are exactly `[0,1,2,3,4]`")
        out.append("(and `ω₄` does not vanish on `𝓔_q`: `M_0(0, s) ≠ 0`). -/")
        out.append(f"theorem r1_{n}_lead (s : R) :")
        out.append("    " + " ∧\n    ".join(f"r1M{k}_{n} 0 s = {leads[k]}" for k in range(5)) + " := by")
        out.append(f"  simp only [{', '.join(Ms_names)}]")
        out.append("  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring")
        out.append("")
        out.append(f"/-- At `s = {s0}`, `U(0, s)` and the five `M_k(0, s)` at `{xt}` are non-zero integers. -/")
        out.append(f"theorem r1_{n}_ne : r1U_{n} (0 : ℤ) {s0} ≠ 0 ∧ " + " ∧ ".join(f"r1M{k}_{n} (0 : ℤ) {s0} ≠ 0" for k in range(5)) + " := by")
        out.append(f"  simp only [r1U_{n}, {', '.join(Ms_names)}]")
        out.append("  norm_num")
        out.append("")
        rhs_eta = " + ".join(f"t ^ {k} * (r1M{k}_{n} t s / r1U_{n} t s) * dt ^ {4 - k} * ds ^ {k}" for k in range(5))
        out.append(f"/-- `ω₄` in the chart (R1) at a node over `{xt}`, in the basis `dt^(4-k) ds^k`: over any field, for `t ≠ 0`,")
        out.append("formula (2) at `2X(t, s)` is `Σ_k t^k (M_k/U) dt^(4-k) ds^k`. -/")
        out.append(f"theorem r1_{n}_eta {{K : Type*}} [Field K] (t s dt ds : K) (ht : t ≠ 0) :")
        out.append(f"    NtX ({xs[0]}) ({xs[1]}) ({xs[2]}) ({dxs[0]}) ({dxs[1]}) ({dxs[2]}) / denom ({xs[0]}) ({xs[1]}) ({xs[2]})")
        out.append(f"      = {rhs_eta} := by")
        out.append(f"  rw [r1_{n}, r1_{n}_denom, mul_div_mul_left _ _ (pow_ne_zero {v} ht)]")
        out.append("  ring")
        out.append("")
        thms += [f"r1_{n}", f"r1_{n}_denom", f"r1_{n}_unit", f"r1_{n}_lead", f"r1_{n}_ne", f"r1_{n}_eta"]
        if x == (0, 0, 1):
            out += APPENDIX_B
            thms.append("r1_001_appendixB")
    out.append("end LeanRank.M3K14")
    out.append("")
    out += [f"#print axioms LeanRank.M3K14.{t}" for t in thms]
    return "\n".join(out) + "\n"


def check():
    """Controls of the generator: the decompositions recompose; Appendix B's c_0 at (0:0:1); negative controls."""
    ok = True
    P.NV = 4
    # positive: Appendix B, at (0:0:1): c_0|_{t=0} = 4(s^2-1)^2 for omega_4 = N/D (2X scaling cancels)
    X, _, _, e = r1_data((0, 0, 1))
    dX, N, D = expand_case(X)
    v, U, Ms, ords = decompose(N, D)
    for s0 in (2, 3, 5):
        c0 = Ms[0].ev([0, s0, 0, 0]) / U.ev([0, s0, 0, 0])
        ok &= c0 == 4 * (s0 * s0 - 1) ** 2
    print("Appendix B, c_0(t=0) = 4(s^2-1)^2 at (0:0:1):", ok)
    # positive: Appendix B's c_1 at t = 1/3, s = 2 (the printed formula), from the decomposition
    t0, s0 = Fraction(1, 3), Fraction(2)
    Delta = (s0 ** 2 * t0 ** 2 - 1) * (s0 ** 2 * t0 ** 2 + 1) * (s0 ** 2 * t0 ** 2 + t0 ** 2 - 2) * (s0 ** 2 * t0 ** 2 + t0 ** 2 + 2)
    c1_printed = -64 * s0 * t0 * (s0 ** 2 - 1) / ((t0 ** 4 - 1) * Delta)
    c1 = t0 * Ms[1].ev([t0, s0, 0, 0]) / U.ev([t0, s0, 0, 0])
    ok1 = c1 == c1_printed
    c4_printed = 16 * s0 ** 2 * t0 ** 4 / ((s0 ** 2 + 1) * Delta)
    ok1 &= t0 ** 4 * Ms[4].ev([t0, s0, 0, 0]) / U.ev([t0, s0, 0, 0]) == c4_printed
    print("Appendix B, c_1 and c_4 at (t, s) = (1/3, 2):", ok1)
    ok &= ok1
    # negative: the order fails with the centre's exponent 1 in the denominator (E instead of E^2) at (0:0:1)
    D1 = D.shift(0, 0) * P.const(1)
    Dbad = P()
    E = X[0]
    pr = P.const(1)
    for (i, j) in NONCENTRE:
        pr = pr * (X[0] + i * X[1] + j * X[2])
    Dbad = E * pr
    vb = Dbad.order(0)
    neg1 = vb != v and any(N.coeff(2, 3, 4 - k, k).order(0) - vb != k for k in range(5))
    print("negative control, exponent 1 of E in the denominator changes the orders at (0:0:1):", neg1)
    ok &= neg1
    # negative: a non-integral curve direction: at a corner line, eta_4 * E / l_(1,0) has a pole (o_0 < 0)
    Xc, _ = up_data((1, 0))
    dXc, Nc, Dc = expand_case(Xc)
    w2 = Xc[0] + Xc[1]  # l_(1,0) = E + alpha = w^2 in the chart E = 1
    vb2 = (Dc * w2).order(0)
    neg2 = min(Nc.coeff(2, 3, 4 - k, k).order(0) - vb2 for k in range(5)) < 0
    print("negative control, eta_4 * E / l_(1,0) has a pole upstairs on L_(1,0):", neg2)
    ok &= neg2
    # negative: the factoring helper must not accept a wrong factorisation
    cont, facs, rest = factor_uni([0, 0, -2, 0, 2])  # 2 s^4 - 2 s^2 = 2 s^2 (s-1)(s+1)
    neg3 = cont == 2 and rest == [1] and sorted(facs) == sorted([((0, 1), 2), ((-1, 1), 1), ((1, 1), 1)])
    print("factoring control 2s^4 - 2s^2 = 2 s^2 (s - 1)(s + 1):", neg3)
    ok &= neg3
    return ok


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "up":
        sys.stdout.write(gen_up())
    elif mode == "r1":
        sys.stdout.write(gen_r1())
    elif mode == "check":
        sys.exit(0 if check() else 1)
    else:
        sys.stderr.write(__doc__)
        sys.exit(2)
