"""Written by an AI model, not read by a person.

Theorem M of SEVEN_TWO_PRIMES.md needs, for a side family, the possible values of the content mu of
    U = e1 pi^{4k} + pibar^{4k} + e3 pi^{2(k+alpha)} pibar^{2(k-alpha)}          (0 < alpha < k, e1, e3 = +-1)
(the largest rational integer dividing the Gaussian integer U), for pi = m + n i primitive of odd norm.
With z = (pi/pibar)^2:  U/pibar^{4k} = P(z),  conj(U)/pibar^{4k} = Pstar(z),
    P(z) = e1 z^{2k} + e3 z^{k+alpha} + 1,   Pstar(z) = z^{2k} + e3 z^{k-alpha} + e1.
A prime power ell^j divides U iff it divides U and conj(U).  If gcd(P, Pstar) = 1 in Q[z] then ell^j divides
Res(P, Pstar) (ell does not divide N(pi), so z is a unit at ell).  The script
  1. computes G = gcd(P, Pstar) and Res(P/G, Pstar/G) exactly (sympy);
  2. for each prime ell dividing the resultant finds, by exhaustive lifting over the projective line
     (m : n) mod ell^j, the set of valuations v_ell(U') that occur (U' = the cofactor form of P/G), capped by
     v_ell(Res);
  3. prints the set of possible contents of U' and the verdict:
       CLOSED-M   gcd(P, Pstar) = 1 and every possible content is a perfect square (Theorem M: |mu| is not a square);
       residual   otherwise, with the possible non-square values of |mu| (when G = 1) or the note "cyclotomic".
  4. test: for all primitive m + n i with m <= 60 the actual content of U is in the predicted set (G = 1), and
     the form of P/G divides U with integer cofactor content in the predicted set (G != 1).
Also checked (hypotheses of the finiteness theorem F): P is squarefree and P is not +-Pstar.
Also checked (Theorem M (c), (d)): gcd(P, Pstar) != 1 exactly when the 2-adic/3-adic criterion of the note holds;
when gcd = 1 the possible contents are {1} for e1 = -1, and for e1 = +1 they are {1} or {1, 3} or {3}, with 3
possible exactly when e3 = +1 or k - alpha is odd.

Run from the repository root (6 s for KMAX = 12; default 8):
    python3 -I experiments/research-pairing/seven_two_primes/contents.py [KMAX]
"""
import sys
from math import gcd, isqrt
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import s7lib  # noqa: E402

z = sp.symbols("z")


def polys(k, al, e1, e3):
    P = sp.Poly(e1 * z ** (2 * k) + e3 * z ** (k + al) + 1, z)
    Ps = sp.Poly(z ** (2 * k) + e3 * z ** (k - al) + e1, z)
    return P, Ps


def gmul_mod(a, b, M):
    return ((a[0] * b[0] - a[1] * b[1]) % M, (a[0] * b[1] + a[1] * b[0]) % M)


def gpow_mod(a, n, M):
    r = (1, 0)
    b = a
    while n:
        if n & 1:
            r = gmul_mod(r, b, M)
        b = gmul_mod(b, b, M)
        n >>= 1
    return r


def form_value_mod(coeffs, m, n, M):
    """coeffs: list of (c, i) meaning c * z^i, degree d = max i; value of sum c pi^{2i} pibar^{2(d-i)} mod M."""
    d = max(i for c, i in coeffs)
    pi, pb = (m % M, n % M), (m % M, (-n) % M)
    tot = (0, 0)
    for c, i in coeffs:
        t = gmul_mod(gpow_mod(pi, 2 * i, M), gpow_mod(pb, 2 * (d - i), M), M)
        tot = ((tot[0] + c * t[0]) % M, (tot[1] + c * t[1]) % M)
    return tot


def valuations(coeffs, ell, cap):
    """Set of min(v_ell(F(m + n i)), cap + 1) over (m : n) with ell not dividing m^2 + n^2, by lifting."""
    found = set()
    # level 1: projective points mod ell
    pts = [(m, 1) for m in range(ell)] + [(1, 0)]
    pts = [(m, n) for m, n in pts if (m * m + n * n) % ell != 0]
    level = 1
    cur = []
    for m, n in pts:
        v = form_value_mod(coeffs, m, n, ell)
        if v == (0, 0):
            cur.append((m, n))
        else:
            found.add(0)
    while cur and level <= cap:
        M = ell ** (level + 1)
        nxt = []
        for m, n in cur:
            for t in range(ell):
                if n % ell != 0:          # chart n = 1 (n is a unit): lift m
                    mm, nn = m + t * ell ** level, n
                else:                     # chart m = 1: lift n
                    mm, nn = m, n + t * ell ** level
                v = form_value_mod(coeffs, mm, nn, M)
                if v == (0, 0):
                    nxt.append((mm, nn))
                else:
                    found.add(level)
        cur = nxt
        level += 1
    if cur:
        found.add(cap + 1)
    return found


def content_data(k, al, e1, e3):
    """Returns (degG, G, squarefree, dict ell -> set of valuations of the cofactor content, resultant)."""
    P, Ps = polys(k, al, e1, e3)
    G = sp.gcd(P, Ps)
    Pq, _ = sp.div(P, G)
    Psq, _ = sp.div(Ps, G)
    res = abs(int(sp.resultant(Pq, Psq)))
    sqf = sp.gcd(P, P.diff()).degree() == 0
    coeffs = [(int(c), int(mon[0])) for mon, c in Pq.terms()]
    vals = {}
    for ell, j in s7lib.factor(res).items():
        if ell == 2:
            vals[2] = {0}       # U' is odd: each monomial is 1 modulo (1+i) and the number of monomials is odd
            continue
        vs = valuations(coeffs, ell, j)
        vals[ell] = vs
    return G, sqf, vals, res, coeffs


def possible_contents(vals):
    out = {1}
    for ell, vs in vals.items():
        out = {c * ell ** v for c in out for v in vs}
    return sorted(out)


def v2(n):
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def v3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def is_square(n):
    r = isqrt(n)
    return r * r == n


def verdict(k, al, e1, e3):
    G, sqf, vals, res, coeffs = content_data(k, al, e1, e3)
    conts = possible_contents(vals)
    nonsq = [c for c in conts if not is_square(c)]
    if G.degree() == 0 and not nonsq:
        return "CLOSED-M", conts, G, sqf, res, vals
    return "residual", conts, G, sqf, res, vals


if __name__ == "__main__":
    KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    ok = True
    prim = s7lib.primitive_gauss(60)
    print("sigma-side family (k,l),(k,-l),(alpha,+-l): U = e1 pi^{4k} + pibar^{4k} + e3 pi^{2(k+alpha)} pibar^{2(k-alpha)}"
          " = mu sigma^{4l};  e1 = -1: sin-cos type, e1 = +1: cos-sin type.")
    print("genus = 6 (2k - deg gcd) - 3 is the genus of xi^4 = Pstar(tau^2)/P(tau^2) (Theorem F), valid because P is "
          "squarefree and P != +-Pstar.")
    print("k alpha e1 e3 | deg gcd(P,P*) | genus | P squarefree | |Res| | possible contents of the cofactor | verdict | "
          "contents seen for %d primitive pi (m <= 60)" % len(prim))
    nclosed = 0
    ntot = 0
    for k in range(2, KMAX + 1):
        for al in range(1, k):
            for e1 in (-1, 1):
                for e3 in (1, -1):
                    v, conts, G, sqf, res, vals = verdict(k, al, e1, e3)
                    P, Ps = polys(k, al, e1, e3)
                    if not sqf or (P - Ps).is_zero or (P + Ps).is_zero:
                        ok = False
                    # empirical contents
                    Pq, _ = sp.div(P, G)
                    cq = [(int(c), int(mon[0])) for mon, c in Pq.terms()]
                    seen = set()
                    for (m, n) in prim:
                        pi, pb = (m, n), (m, -n)
                        d = max(i for c, i in cq)
                        tot = (0, 0)
                        for c, i in cq:
                            t = s7lib.gmul(s7lib.gpow(pi, 2 * i), s7lib.gpow(pb, 2 * (d - i)))
                            tot = (tot[0] + c * t[0], tot[1] + c * t[1])
                        seen.add(gcd(abs(tot[0]), abs(tot[1])))
                    if not seen <= set(conts):
                        ok = False
                    # the criteria of Theorem M (c), (d) for gcd(P, Pstar) != 1 and for the prime 3
                    g_ = k - al
                    if e1 == -1:
                        pred = (v2(g_) > v2(al) and v3(al) > v3(g_) and ((e3 == 1) == (v2(g_) == v2(al) + 1)))
                    else:
                        pred = (v3(al) > v3(g_) and (e3 == 1 or v2(g_) <= v2(al)))
                    if pred != (G.degree() > 0):
                        ok = False
                    if G.degree() == 0:
                        if e1 == -1 and conts != [1]:
                            ok = False
                        if e1 == 1:
                            three_possible = (e3 == 1 or g_ % 2 == 1)
                            if any(c_ != 1 and c_ != 3 for c_ in conts) or ((3 in conts) != three_possible):
                                ok = False
                    ntot += 1
                    nclosed += (v == "CLOSED-M")
                    cs = str(conts) if len(conts) <= 12 else "%d values, max %d" % (len(conts), conts[-1])
                    print("%d %d %+d %+d | %d | %d | %s | %d | %s | %s | %s"
                          % (k, al, e1, e3, G.degree(), 6 * (2 * k - G.degree()) - 3, sqf, res, cs, v, sorted(seen)[:12]))
    print("families (k, alpha, e1, e3) with k <= %d: %d; closed by Theorem M alone: %d" % (KMAX, ntot, nclosed))
    v21 = [verdict(2, 1, -1, e3)[0] for e3 in (1, -1)]
    if v21 != ["CLOSED-M", "CLOSED-M"]:
        ok = False
    print("# matches" if ok else "# DIFFERS")
