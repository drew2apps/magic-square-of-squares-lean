"""Written by an AI model, not read by a person.

Frobenius traces of the isotypic pieces of the Jacobians of the 12 cone curves C_Lambda under the visible group
G = <iota> or <iota, sigma0> (statement 7H-G-8, item 4, of CONE_CURVES.md): a consistency check of the
decomposition of 7H-G-5 and a search for coincidences that would point to hidden structure.

For a prime p (5 <= p < PMAX) and h in G let M_h = #{P on the smooth complete toric model over the algebraic
closure of F_p : Frob(P) = h(P)}, Frob the p-power map in the coordinates (X, Y).  The Frobenius of the Q-structure
(the circle torus) is Frob for p = 1 mod 4 and Frob.iota for p = 3 mod 4, so the number of points of the twist by g
is N_g = M_{g iota^[p = 3 mod 4]}, and the trace of Frobenius on the chi-isotypic piece of H^1 is
    t_chi = -(1/4) sum_g chi(g) N_g + (p + 1) [chi trivial]        (with 1/2 and two terms when G = <iota>).
Pieces: '++' = Jacobian of C/G (or of C/iota when there is no sigma0); with sigma0: '+-' (iota = +1, sigma0 = -1),
'-+' (iota = -1, sigma0 = +1), '--'; without: '-' (the complement of J(C/iota)).
Checks: every t_chi is an integer and |t_chi| <= 2 d sqrt(p), d the dimension from conegeo_quotients.py.
Reported: for each pair of pieces of one curve the number of primes at which the traces agree, the number of
primes with trace 0, with even trace, with negative and positive trace, the mean trace, and the Nagao-type sum
    -(1/log PMAX) sum_p t_chi(p) log(p)/p
(a heuristic indicator of the Mordell-Weil rank of the piece, printed with two decimals; it proves nothing).
(Good reduction is not tested prime by prime; a prime where a check fails
is reported and makes the last line '# DIFFERS'.)

Pure Python and numpy.  Run from the repository root:
    python3 -I experiments/research-pairing/seven_cone_curves/conegeo_traces.py
"""
import sys
from math import isqrt, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conegeo_lib as L   # noqa: E402
import numpy as np        # noqa: E402

PMAX = 150
ok = True
print("Written by an AI model, not read by a person.")


def primes(lo, hi):
    return [p for p in range(lo, hi) if all(p % d for d in range(2, isqrt(p) + 1))]


def field(p):
    """F_{p^2} = F_p[w]/(w^2 - n): tables of zeta^e for a generator zeta, as two integer arrays."""
    n = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)
    mul = lambda a, b: ((a[0] * b[0] + n * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)
    order = p * p - 1
    fac = [q for q in range(2, order + 1) if order % q == 0 and all(q % d for d in range(2, isqrt(q) + 1))]

    def power(a, e):
        r = (1, 0)
        while e:
            if e & 1:
                r = mul(r, a)
            a = mul(a, a)
            e >>= 1
        return r
    for c0 in range(p):
        for c1 in range(1, p):
            z = (c0, c1)
            if all(power(z, order // q) != (1, 0) for q in fac):
                tab0 = np.zeros(order, dtype=np.int64)
                tab1 = np.zeros(order, dtype=np.int64)
                cur = (1, 0)
                for e in range(order):
                    tab0[e], tab1[e] = cur
                    cur = mul(cur, z)
                return tab0, tab1
    raise ValueError(p)


def counts(ws, eta, p, group):
    """M_h for h in the group (list of (inv, (sX, sY)) with inv = True for a composition with iota)."""
    order = p * p - 1
    t0, t1 = field(p)
    idx = np.arange(order)
    v0 = (t0 - t0[(-idx) % order]) % p            # components of zeta^e - zeta^-e
    v1 = (t1 - t1[(-idx) % order]) % p
    hull, area2, Bd, I, edges = L.polygon_data(ws)
    coef = {}
    for (a, b), e in zip(ws, eta):
        coef[(a, b)] = e
        coef[(-a, -b)] = -e
    out = {}
    for inv, (sx, sy) in group:
        # X^p = sx * X^(+-1):  exponent e with e (p -+ 1) = 0 or (p^2-1)/2 mod p^2-1
        def exps(s):
            k = (p + 1) if inv else (p - 1)        # X^(p+1) = s  or  X^(p-1) = s
            step = order // k
            start = 0 if s == 1 else step // 2
            if s == -1 and step % 2:
                return np.array([], dtype=np.int64)
            return (start + step * np.arange(k)) % order
        ex, ey = exps(sx), exps(sy)
        EX, EY = np.meshgrid(ex, ey, indexing="ij")
        s0 = np.zeros(EX.shape, dtype=np.int64)
        s1 = np.zeros(EX.shape, dtype=np.int64)
        for (a, b), e in zip(ws, eta):
            ee = (a * EX + b * EY) % order
            s0 += e * v0[ee]
            s1 += e * v1[ee]
        n = int(np.count_nonzero((s0 % p == 0) & (s1 % p == 0)))
        if not inv:
            # boundary points: u = chi_d, u^ell = -c_P c_Q, u^(p-1) = chi_d(h)
            for P, Q, ell, _ in edges:
                d = ((Q[0] - P[0]) // ell, (Q[1] - P[1]) // ell)
                s = sx**(d[0] % 2) * sy**(d[1] % 2)
                c = -coef[P] * coef[Q]
                tc = 0 if c == 1 else order // 2
                ts = 0 if s == 1 else order // 2
                n += sum(1 for e in range(order) if (e * ell - tc) % order == 0 and (e * (p - 1) - ts) % order == 0)
        out[(inv, (sx, sy))] = n
    return out


cases = L.cone_cases()
classes = {}
for k, l, vs, sh, op in cases:
    if L.family(vs) != "other":
        continue
    for eps in op:
        g, m, eta, perm, flips, glob = L.invariant(vs, eps)
        ws = L.canonical_triple(m)
        orbit = set()
        for st in (1, -1):
            for sr in (1, -1):
                e2 = tuple(e * (st if a % 2 else 1) * (sr if b % 2 else 1) for (a, b), e in zip(ws, eta))
                if e2[2] < 0:
                    e2 = tuple(-e for e in e2)
                orbit.add(e2)
        classes.setdefault((m, min(orbit)), set()).add(eta)

PR = primes(5, PMAX)
print("primes: %d (5 <= p < %d)" % (len(PR), PMAX))
npieces = 0
for (m, rep), etas in sorted(classes.items()):
    eta = sorted(etas)[0]
    ws = L.canonical_triple(m)
    hull, area2, Bd, I, edges = L.polygon_data(ws)
    sig = None
    for sx in (1, -1):
        for sy in (1, -1):
            if all(sx**(a % 2) * sy**(b % 2) == -1 for a, b in ws):
                sig = (sx, sy)
    one = (1, 1)
    if sig is None:
        group = [(False, one), (True, one)]
        dims = {"+": (I - 1) // 2, "-": (I + 1) // 2}
    else:
        group = [(False, one), (True, one), (False, sig), (True, sig)]
        fixed = sum(ell for P, Q, ell, _ in edges if sig[0]**(((Q[0] - P[0]) // ell) % 2) * sig[1]**(((Q[1] - P[1]) // ell) % 2) == 1)
        g_s = (2 * I - 2 - fixed) // 4 + 1
        g_i, g_is = (I - 1) // 2, (I + 1) // 2
        g_G = (g_i + g_s + g_is - I) // 2
        dims = {"++": g_G, "+-": g_i - g_G, "-+": g_s - g_G, "--": g_is - g_G}
    traces = {name: [] for name in dims}
    bad = []
    for p in PR:
        M = counts(ws, eta, p, group)
        tw = (p % 4 == 3)
        N = {}
        for inv, s in group:
            N[(inv, s)] = M[(inv ^ tw, s)]
        if sig is None:
            vals = {"+": (2 * (p + 1) - N[(False, one)] - N[(True, one)], 2), "-": (-N[(False, one)] + N[(True, one)], 2)}
        else:
            a, b, c, d = N[(False, one)], N[(True, one)], N[(False, sig)], N[(True, sig)]
            vals = {"++": (4 * (p + 1) - a - b - c - d, 4), "+-": (-a - b + c + d, 4), "-+": (-a + b - c + d, 4), "--": (-a + b + c - d, 4)}
        for name, (num, den) in vals.items():
            if num % den or (num // den)**2 > 4 * dims[name]**2 * p:
                bad.append((p, name))
            traces[name].append(num // den if num % den == 0 else None)
    if bad:
        ok = False
    names = sorted(dims)
    npieces += len(names)
    desc = []
    for nm in names:
        tr = traces[nm]
        nagao = -sum(x * log(p) / p for x, p in zip(tr, PR) if x is not None) / log(PMAX)
        desc.append("%s: dim %d, zero at %d primes, even at %d primes, negative at %d, positive at %d, mean %.2f, Nagao-type sum %.2f, first traces %s" % (
            nm, dims[nm], sum(1 for x in tr if x == 0), sum(1 for x in tr if x is not None and x % 2 == 0), sum(1 for x in tr if x is not None and x < 0),
            sum(1 for x in tr if x is not None and x > 0), sum(x for x in tr if x is not None) / len(tr), nagao, tr[:8]))
    agree = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            agree.append("%s/%s: %d" % (names[i], names[j], sum(1 for x, y in zip(traces[names[i]], traces[names[j]]) if x == y)))
    print("m=%s eta=%s g=%d | integrality and Weil bound fail at: %s | %s | primes with equal traces: %s" % (m, eta, I, bad if bad else "none", " ; ".join(desc), ", ".join(agree)))
print("pieces: %d" % npieces)
print("# matches" if ok else "# DIFFERS")
