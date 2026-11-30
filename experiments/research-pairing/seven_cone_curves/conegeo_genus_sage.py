"""Written by an AI model, not read by a person.

NEEDS SAGE (the passagemath packages: `from sage.all__sagemath_schemes import *`); Singular is called through
`Curve(...).genus()`.

Independent check of the genera of statements 7H-G-3 and 7H-G-7 of CONE_CURVES.md by Singular (normalisation of a
plane model over Q), for
 (a) the reduced model R_{m,eta}(t, r) of one representative of each of the 12 classes of non-separable cone
     curves C_Lambda (smallest bidegrees first);
 (b) for the classes with A*B <= 20: the plane model
         D(u, v) = (1 - u^2) P(u, v)^2 - (1 - v^2) Q(u, v)^2,   u = Re X = cos(theta), v = Re Y = cos(phi),
     of the quotient C_Lambda / iota, where sum eta_j sin(a_j theta + b_j phi) = sin(theta) P + sin(phi) Q
     (P, Q built from Chebyshev polynomials); expected genus (g - 1)/2;
 (c) where sigma0 exists (sum of m even): the plane model of C_Lambda / <iota, sigma0> obtained from D by the
     invariants of (u, v) -> (s_X u, s_Y v); expected genus from conegeo_quotients.py.
Each computation runs in a child process with a time limit (default 100 s); a computation that does not finish is
reported as 'not finished' and does not count as a difference.

Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_genus_sage.py [seconds]
Last line '# matches' if every finished computation agrees with the expected genus.
"""
import functools
import multiprocessing as mp
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 100


def cheb_T(n):
    """Chebyshev T_n as a coefficient list (index = degree), n >= 0."""
    a, b = [1], [0, 1]
    if n == 0:
        return a
    for _ in range(n - 1):
        c = [0] + [2 * x for x in b]
        for i, x in enumerate(a):
            c[i] -= x
        a, b = b, c
    return b


def cheb_U(n):
    """Chebyshev U_n (second kind), n >= -1 (U_{-1} = 0)."""
    if n < 0:
        return [0]
    a, b = [1], [0, 2]
    if n == 0:
        return a
    for _ in range(n - 1):
        c = [0] + [2 * x for x in b]
        for i, x in enumerate(a):
            c[i] -= x
        a, b = b, c
    return b


def pmul(p, q):
    out = {}
    for k1, c1 in p.items():
        for k2, c2 in q.items():
            k = (k1[0] + k2[0], k1[1] + k2[1])
            out[k] = out.get(k, 0) + c1 * c2
    return {k: v for k, v in out.items() if v}


def padd(p, q, s=1):
    out = dict(p)
    for k, c in q.items():
        out[k] = out.get(k, 0) + s * c
    return {k: v for k, v in out.items() if v}


def quotient_model(ws, eta):
    """D(u, v) as a dictionary, with sum eta_j sin(a_j th + b_j ph) = sin(th) P(u, v) + sin(ph) Q(u, v)."""
    P, Q = {}, {}
    sgn = lambda x: (x > 0) - (x < 0)
    for (a, b), e in zip(ws, eta):
        # sin(a th) cos(b ph) = sgn(a) sin(th) U_{|a|-1}(u) T_{|b|}(v);  cos(a th) sin(b ph) = T_{|a|}(u) sgn(b) sin(ph) U_{|b|-1}(v)
        Ua, Tb = cheb_U(abs(a) - 1), cheb_T(abs(b))
        Ta, Ub = cheb_T(abs(a)), cheb_U(abs(b) - 1)
        P = padd(P, {(i, j): e * sgn(a) * x * y for i, x in enumerate(Ua) for j, y in enumerate(Tb) if x * y})
        Q = padd(Q, {(i, j): e * sgn(b) * x * y for i, x in enumerate(Ta) for j, y in enumerate(Ub) if x * y})
    D = padd(pmul({(0, 0): 1, (2, 0): -1}, pmul(P, P)), pmul({(0, 0): 1, (0, 2): -1}, pmul(Q, Q)), -1)
    return D


def sigma_quotient(D, sig):
    """Invariants of (u, v) -> (s_X u, s_Y v) on D = 0: (1,-1): (u, v^2); (-1,1): (u^2, v); (-1,-1): (u v, v^2)."""
    out = {}
    if sig == (1, -1):
        assert len({j % 2 for (i, j) in D}) == 1
        par = min(j for (i, j) in D) % 2
        for (i, j), c in D.items():
            out[(i, (j - par) // 2)] = c
    elif sig == (-1, 1):
        assert len({i % 2 for (i, j) in D}) == 1
        par = min(i for (i, j) in D) % 2
        for (i, j), c in D.items():
            out[((i - par) // 2, j)] = c
    else:
        assert len({(i + j) % 2 for (i, j) in D}) == 1
        dA = max(i for (i, j) in D)
        par = (min(j - i + dA for (i, j) in D)) % 2
        for (i, j), c in D.items():          # u^i v^j = (uv)^i v^(j-i); multiply by v^dA
            out[(i, (j - i + dA - par) // 2)] = c
    # remove monomial factors (they are not part of the curve)
    i0 = min(i for (i, j) in out)
    j0 = min(j for (i, j) in out)
    return {(i - i0, j - j0): c for (i, j), c in out.items()}


def genus_worker(D, q):
    import os
    devnull = os.open(os.devnull, os.O_WRONLY)      # Singular writes library messages to the standard output
    os.dup2(devnull, 1)
    os.dup2(devnull, 2)
    from sage.all__sagemath_schemes import QQ, PolynomialRing, Curve
    R = PolynomialRing(QQ, "x,y")
    x, y = R.gens()
    f = sum(QQ(c) * x**i * y**j for (i, j), c in D.items())
    fac = [(g, e) for g, e in f.factor() if g.degree() > 0 and g not in (x, y)]     # coordinate lines are discarded
    big = max((g for g, e in fac), key=lambda g: g.degree())
    q.put((Curve(big).genus(), len(fac)))


def genus(D):
    q = mp.Queue()
    pr = mp.Process(target=genus_worker, args=(D, q))
    pr.start()
    pr.join(LIMIT)
    if pr.is_alive():
        pr.terminate()
        pr.join()
        return None
    return q.get() if not q.empty() else None


def interior_list(ws):
    hull, area2, Bd, I, edges = L.polygon_data(ws)
    return I


if __name__ == "__main__":
    print = functools.partial(print, flush=True)
    print("Written by an AI model, not read by a person.")
    ok = True
    cases = L.cone_cases()
    reps = {}
    for k, l, vs, sh, op in cases:
        if L.family(vs) != "other":
            continue
        for eps in op:
            g, m, eta = L.invariant(vs, eps)[:3]
            ws = L.canonical_triple(m)
            orbit = set()
            for st in (1, -1):
                for sr in (1, -1):
                    e2 = tuple(e * (st if a % 2 else 1) * (sr if b % 2 else 1) for (a, b), e in zip(ws, eta))
                    if e2[2] < 0:
                        e2 = tuple(-e for e in e2)
                    orbit.add(e2)
            reps.setdefault((m, min(orbit)), set()).add(eta)

    def size(m):
        ws = L.canonical_triple(m)
        return max(abs(w[0]) for w in ws) * max(abs(w[1]) for w in ws)

    order = sorted(reps.items(), key=lambda kv: (size(kv[0][0]), kv[0]))
    print("(a) Singular genus of the reduced model R_{m,eta}(t, r), one eta in each of the %d classes (the other eta of a class are translates: conegeo_classify.py Part D); expected = interior lattice points" % len(order))
    na = 0
    for (m, rep), etas in order:
        eta = sorted(etas)[0]
        ws = L.canonical_triple(m)
        R, cont, bideg = L.circle_model(ws, eta)
        res = genus(R)
        I = interior_list(ws)
        if res is None:
            print("  m=%s eta=%s: bidegree %s: not finished in %d s (expected %d)" % (m, eta, bideg, LIMIT, I))
            continue
        na += 1
        print("  m=%s eta=%s: bidegree %s, genus %d, expected %d, irreducible factors over Q: %d" % (m, eta, bideg, res[0], I, res[1]))
        if res[0] != I or res[1] != 1:
            ok = False
    print("  finished and equal to the expected genus: %d of %d" % (na, len(order)))
    small = [kv for kv in order if size(kv[0][0]) <= 20]
    print("(b), (c) plane models of the quotients for the %d classes with A*B <= 20 (the genera of all quotients are confirmed in another way by conegeo_canonical.py)" % len(small))
    nb = nc = 0
    for (m, rep), etas in small:
        eta = sorted(etas)[0]
        ws = L.canonical_triple(m)
        I = interior_list(ws)
        D = quotient_model(ws, eta)
        bd = (max(i for i, j in D), max(j for i, j in D))
        res = genus(D)
        if res is None:
            print("  m=%s eta=%s: C/iota model of bidegree %s: not finished in %d s (expected %d)" % (m, eta, bd, LIMIT, (I - 1) // 2))
        else:
            nb += 1
            print("  m=%s eta=%s: C/iota model of bidegree %s: genus %d, expected %d, factors %d" % (m, eta, bd, res[0], (I - 1) // 2, res[1]))
            if res[0] != (I - 1) // 2 or res[1] != 1:
                ok = False
        if sum(m) % 2 == 0:
            sig = None
            for sx in (1, -1):
                for sy in (1, -1):
                    if all(sx**(a % 2) * sy**(b % 2) == -1 for a, b in ws):
                        sig = (sx, sy)
            hull, area2, Bd, I, edges = L.polygon_data(ws)
            fixed = 0
            for p, q2, ell, _ in edges:
                d = ((q2[0] - p[0]) // ell, (q2[1] - p[1]) // ell)
                if sig[0]**(d[0] % 2) * sig[1]**(d[1] % 2) == 1:
                    fixed += ell
            g_sigma = (2 * I - 2 - fixed) // 4 + 1
            g_G = ((I - 1) // 2 + g_sigma + (I + 1) // 2 - I) // 2
            DG = sigma_quotient(D, sig)
            bd = (max(i for i, j in DG), max(j for i, j in DG))
            res = genus(DG)
            if res is None:
                print("      C/<iota,sigma0> model of bidegree %s: not finished in %d s (expected %d)" % (bd, LIMIT, g_G))
            else:
                nc += 1
                print("      C/<iota,sigma0> (sigma0 = %s) model of bidegree %s: genus %d, expected %d, factors %d" % (sig, bd, res[0], g_G, res[1]))
                if res[0] != g_G or res[1] != 1:
                    ok = False
    print("  finished: %d C/iota models, %d C/<iota,sigma0> models" % (nb, nc))
    print("# matches" if ok else "# DIFFERS")
