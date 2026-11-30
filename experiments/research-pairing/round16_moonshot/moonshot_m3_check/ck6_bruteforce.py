"""Written by an AI model, not read by a person.

CK3-6: searches for algebraic leaves of the web of omega_4 that do not use the first integral or the dual
pencil (tests, not proofs: they are over finite fields).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m3_check/ck6_bruteforce.py
numpy and sympy; about 1 minute.

Part 1 (all smooth conics over F_l, l = 7, 11, 13).  A conic P^T A P = 0 in the plane (E : al : be) has tangent
line c = A P at P; the web condition at P for the line c is N4(c; P) = 0, where
N4(c; P) = E^2 c0^4 - al^2 c1^4 - be^2 c2^4 - 3(al^2+be^2) c1^2 c2^2 - 4 al be c1 c2 (c1^2+c2^2) + 3 E^2 c1^2 c2^2
(the numerator of omega_4 in line coordinates c = P x dP; it vanishes identically for E = 0).  Every symmetric
matrix A over F_l up to scalars with det != 0 is tested on all its F_l-points; the survivors are then tested
exactly (N4(A P; P) divisible by the conic, over F_l).  Expected from the claim: exactly the two conics
4(al^2 -+ al be + be^2) = 3 E^2.

Part 2 (leaves of degree <= 5 through a tangent line of given slope, over F_l, l = 211, 1009).  For a slope p0
and every t in F_l: the initial condition (a0, b0, p0) with u = a0 p0 - b0 = t and Q(a0, b0, p0) = 0 (Q is
linear in a0); if dQ/dp != 0 there, the solution b(a) of Q(a, b, b') = 0 is unique as a power series; it is
computed modulo x^(N+1), x = a - a0, and the rank of the 21 series x^i b^j (i + j <= 5) is computed: rank < 21
means that the leaf satisfies an equation of degree <= 5 up to that order.  Every algebraic leaf of degree
<= 5 that is not a line has a tangent line of slope p0 (over the algebraic closure; the search sees those with
t in F_l).  Expected from the claim: rank < 21 exactly for t^2 = p0^2 -+ p0 + 1 (the two conics).
Positive control: with degree 6 (28 monomials) EVERY t gives a deficient rank (the general leaf is the dual of a
smooth cubic, of degree 6).
"""
import sys

sys.dont_write_bytecode = True
import numpy as np
import sympy as sp

ok = True

# ------------------------------------------------------------------ Part 1
print("Part 1: all smooth conics over F_l whose F_l-points all satisfy the web condition")


def n4(c0, c1, c2, E, A, B, l):
    return (E * E * c0**4 - A * A * c1**4 - B * B * c2**4 - 3 * (A * A + B * B) * c1 * c1 * c2 * c2
            - 4 * A * B * c1 * c2 * (c1 * c1 + c2 * c2) + 3 * E * E * c1 * c1 * c2 * c2) % l


for l in (7, 11, 13):
    pts = []
    for E in range(l):
        for A in range(l):
            for B in range(l):
                v = (E, A, B)
                nz = [x for x in v if x][:1]
                if nz and nz[0] == 1:
                    pts.append(v)
    pts = np.array(pts, dtype=np.int64)                       # l^2 + l + 1 points
    E_, A_, B_ = pts[:, 0], pts[:, 1], pts[:, 2]
    # all normalised symmetric matrices (a00, a11, a22, a01, a02, a12), first non-zero entry 1
    grids = np.indices((l,) * 6).reshape(6, -1).T
    first = np.argmax(grids != 0, axis=1)
    keep = (grids.any(axis=1)) & (grids[np.arange(len(grids)), first] == 1)
    con = grids[keep].astype(np.int64)
    a00, a11, a22, a01, a02, a12 = [con[:, k] for k in range(6)]
    det = (a00 * (a11 * a22 - a12 * a12) - a01 * (a01 * a22 - a12 * a02) + a02 * (a01 * a12 - a11 * a02)) % l
    con = con[det != 0]
    survivors = []
    for start in range(0, len(con), 20000):
        ch = con[start:start + 20000]
        a00, a11, a22, a01, a02, a12 = [ch[:, k][:, None] for k in range(6)]
        c0 = (a00 * E_ + a01 * A_ + a02 * B_) % l
        c1 = (a01 * E_ + a11 * A_ + a12 * B_) % l
        c2 = (a02 * E_ + a12 * A_ + a22 * B_) % l
        q = (c0 * E_ + c1 * A_ + c2 * B_) % l
        on = (q == 0)
        bad = on & (n4(c0, c1, c2, E_, A_, B_, l) != 0)
        good = ~bad.any(axis=1)
        for row in ch[good]:
            survivors.append(tuple(int(x) for x in row))
    # exact test of the survivors
    Es, As, Bs = sp.symbols('E A B')
    exact = []
    for (x00, x11, x22, x01, x02, x12) in survivors:
        qq = x00 * Es**2 + x11 * As**2 + x22 * Bs**2 + 2 * x01 * Es * As + 2 * x02 * Es * Bs + 2 * x12 * As * Bs
        c0 = x00 * Es + x01 * As + x02 * Bs
        c1 = x01 * Es + x11 * As + x12 * Bs
        c2 = x02 * Es + x12 * As + x22 * Bs
        nn = (Es**2 * c0**4 - As**2 * c1**4 - Bs**2 * c2**4 - 3 * (As**2 + Bs**2) * c1**2 * c2**2
              - 4 * As * Bs * c1 * c2 * (c1**2 + c2**2) + 3 * Es**2 * c1**2 * c2**2)
        _, rem = sp.reduced(sp.Poly(nn, Es, As, Bs, modulus=l), [sp.Poly(qq, Es, As, Bs, modulus=l)])
        if rem.is_zero:
            exact.append(sp.Poly(qq, Es, As, Bs, modulus=l))
    # the two expected conics, normalised in the same way
    expected = []
    for sgn in (1, -1):
        e = sp.Poly(4 * (As**2 - sgn * As * Bs + Bs**2) - 3 * Es**2, Es, As, Bs, modulus=l)
        expected.append(e.monic() if hasattr(e, 'monic') else e)
    def normal(P):
        co = [P.coeff_monomial(mn) % l for mn in (Es**2, As**2, Bs**2, Es * As, Es * Bs, As * Bs)]
        lead = [x for x in co if x][0]
        inv = pow(int(lead), -1, l)
        return tuple(int(x * inv) % l for x in co)
    found = sorted(normal(P) for P in exact)
    exp = sorted(normal(P) for P in expected)
    print("  l = %2d: %d smooth conics; %d pass on all their F_l-points; %d of these are exactly invariant; "
          "they are the two expected conics: %s" % (l, len(con), len(survivors), len(exact), found == exp))
    ok &= (found == exp)

# ------------------------------------------------------------------ Part 2
print("Part 2: leaves with a tangent line of slope p0 through the initial condition u = t, all t in F_l")


def mul(x, y, n, l):
    return np.convolve(x, y)[:n] % l


def q_series(a0, bser, n, l):
    """Q(a0 + x, b(x), b'(x)) modulo x^n; bser has n+1 coefficients"""
    aser = np.zeros(n, dtype=np.int64)
    aser[0] = a0
    if n > 1:
        aser[1] = 1
    pser = (bser[1:n + 1] * np.arange(1, n + 1)) % l
    user = (mul(aser, pser, n, l) - bser[:n]) % l
    p2 = mul(pser, pser, n, l)
    u2 = mul(user, user, n, l)
    onev = np.zeros(n, dtype=np.int64)
    onev[0] = 1
    t1 = mul(mul(mul(aser, pser, n, l), user, n, l), (p2 - onev) % l, n, l)
    t2 = mul((u2 - onev) % l, (u2 - 3 * p2) % l, n, l)
    return (2 * t1 + t2) % l


def rank_mod(M, l):
    M = M.copy() % l
    rk = 0
    rows, cols = M.shape
    for c in range(cols):
        piv = None
        for r in range(rk, rows):
            if M[r, c]:
                piv = r
                break
        if piv is None:
            continue
        M[[rk, piv]] = M[[piv, rk]]
        M[rk] = (M[rk] * pow(int(M[rk, c]), -1, l)) % l
        for r in range(rows):
            if r != rk and M[r, c]:
                M[r] = (M[r] - M[r, c] * M[rk]) % l
        rk += 1
        if rk == rows:
            break
    return rk


def leaf_series(p0, t, N, l):
    G = (2 * p0 * t * (p0 * p0 - 1)) % l
    F = ((t * t - 1) * (t * t - 3 * p0 * p0)) % l
    if G == 0:
        return None
    a0 = (-F * pow(G, -1, l)) % l
    b0 = (a0 * p0 - t) % l
    # dQ/dp at the initial point, Q = 2 a p u (p^2-1) + (u^2-1)(u^2-3p^2), u = a p - b
    u = t
    dudp = a0
    Qp = (2 * a0 * (u * (p0 * p0 - 1) + p0 * dudp * (p0 * p0 - 1) + p0 * u * 2 * p0)
          + 2 * u * dudp * (u * u - 3 * p0 * p0) + (u * u - 1) * (2 * u * dudp - 6 * p0)) % l
    if Qp == 0:
        return None
    bser = np.zeros(N + 2, dtype=np.int64)
    bser[0], bser[1] = b0, p0
    assert q_series(a0, bser, 1, l)[0] == 0
    for n in range(1, N + 1):
        r = q_series(a0, bser, n + 1, l)[n]
        bser[n + 1] = (-r * pow(int((n + 1) * Qp % l), -1, l)) % l
    assert not q_series(a0, bser, N + 1, l).any()
    return bser[:N + 1]


def monomial_matrix(bser, deg, N, l):
    n = N + 1
    xpow = []
    bpow = [np.zeros(n, dtype=np.int64)]
    bpow[0][0] = 1
    for j in range(1, deg + 1):
        bpow.append(mul(bpow[-1], bser, n, l))
    rows = []
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            r = np.zeros(n, dtype=np.int64)
            r[i:] = bpow[j][:n - i]
            rows.append(r)
    return np.array(rows, dtype=np.int64)


for l, slopes in ((211, (2, 3)), (1009, (2, 5))):
    for p0 in slopes:
        N = 44
        deficient, skipped, control_bad = [], 0, 0
        for t in range(l):
            ser = leaf_series(p0, t, N, l)
            if ser is None:
                skipped += 1
                continue
            M5 = monomial_matrix(ser, 5, N, l)
            if rank_mod(M5, l) < 21:
                deficient.append(t)
            if l == 211:
                M6 = monomial_matrix(ser, 6, N, l)
                if rank_mod(M6, l) == 28:
                    control_bad += 1
        expect = sorted(t for t in range(l)
                        if (t * t - (p0 * p0 - p0 + 1)) % l == 0 or (t * t - (p0 * p0 + p0 + 1)) % l == 0)
        # remove from the expectation the t that were skipped
        expect = [t for t in expect if leaf_series(p0, t, 2, l) is not None]
        print("  l = %4d, slope %d: %d initial conditions, %d skipped (singular initial condition); leaf of degree "
              "<= 5 up to order %d for %d values of t; these are exactly the t with t^2 = p0^2 -+ p0 + 1 (%d "
              "values): %s%s" % (l, p0, l - skipped, skipped, N, len(deficient), len(expect), deficient == expect,
                                 ("; control: degree-6 relation found for all but %d" % control_bad)
                                 if l == 211 else ""))
        ok &= (deficient == expect)
        if l == 211:
            ok &= (control_bad == 0)
print("# matches" if ok else "# DIFFERS")
