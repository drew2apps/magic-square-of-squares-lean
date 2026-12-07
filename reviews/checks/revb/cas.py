# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# REV-B independent Cassels pairing on S^2(E) for E: y^2 = (x-t1)(x-t2)(x-t3), t_i in Z.
# Written from FSS section 3 plus the tangent lemma (tangent_lemma.py):
#   <c, s> = prod_v prod_j (l_j(P_v), s_j)_v,
#   l_j = tangent plane (1/2 grad) at a rational point of the cone of D_c that forgets y_j,
#   D_c: c_j y_j^2 = X z^2 - t_j z^2 (X eliminated), P_v in D_c(Q_v) (homogeneous coords).
# Places: inf, 2, primes of disc, of c, of s, of the contents of the l_j, and all primes <= 50.
# Each local term is computed at TWO independently found local points; they must agree
# (the local term is independent of P_v when f is right: f(P')/f(P) is a local Kummer image).
# Selmer group computed independently (local images by random local points, F2 linear algebra).
import random
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def factor_primes(x):
    x = abs(int(x))
    if x <= 1:
        return []
    f = pari.factor(x)
    return [int(p) for p in f[0]]

def sqf(x):
    x = int(x)
    s = -1 if x < 0 else 1
    return s * int(pari.core(abs(x)))

def vp(x, p):
    # x int or (num, den)
    if isinstance(x, tuple):
        return vp(x[0], p) - vp(x[1], p)
    x = abs(int(x)); v = 0
    while x % p == 0:
        x //= p; v += 1
    return v

# ---------------- encodings of Q_v^x / squares ----------------
def enc(x, v):
    """x rational given as (num, den) or int; v prime or 0 (inf). returns tuple of bits."""
    if isinstance(x, int):
        x = (x, 1)
    a, b = x
    assert a != 0
    if v == 0:
        return ((1 if a * b < 0 else 0),)
    e = vp(a, v) - vp(b, v)
    ua, ub = a, b
    while ua % v == 0: ua //= v
    while ub % v == 0: ub //= v
    u = ua * ub  # same class as ua/ub
    if v == 2:
        r = u % 8
        return (e % 2, 1 if r in (3, 7) else 0, 1 if r in (5, 7) else 0)
    leg = pow(u % v, (v - 1) // 2, v)
    return (e % 2, 0 if leg == 1 else 1)

def is_sq(x, v):
    return not any(enc(x, v))

def nbits(v):
    return 1 if v == 0 else (3 if v == 2 else 2)

# ---------------- F2 linear algebra ----------------
def rank_f2(vecs):
    rows = [int(''.join(map(str, r)), 2) if r else 0 for r in vecs]
    basis = []
    for r in rows:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)

def span_basis(vecs):
    basis = []  # list of (int, vec)
    out = []
    for vv in vecs:
        r = int(''.join(map(str, vv)), 2) if vv else 0
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r); basis.sort(reverse=True); out.append(vv)
    return out

def kernel_f2(M, ncols):
    """M: list of rows (lists of 0/1) length ncols. returns basis of {x : M x = 0}."""
    rows = [r[:] for r in M]
    piv = []
    rix = 0
    for c in range(ncols):
        pr = None
        for i in range(rix, len(rows)):
            if rows[i][c]:
                pr = i; break
        if pr is None:
            continue
        rows[rix], rows[pr] = rows[pr], rows[rix]
        for i in range(len(rows)):
            if i != rix and rows[i][c]:
                rows[i] = [a ^ b for a, b in zip(rows[i], rows[rix])]
        piv.append(c); rix += 1
        if rix == len(rows):
            break
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        x = [0] * ncols; x[f] = 1
        for i, c in enumerate(piv):
            if rows[i][f]:
                x[c] = 1
        basis.append(x)
    return basis

def perp(W, n):
    """rows spanning W^perp in F2^n (standard dot)."""
    if not W:
        return [[1 if i == j else 0 for i in range(n)] for j in range(n)]
    return kernel_f2(W, n)

# ---------------- local points ----------------
def rand_X(theta, p, rng, vmax):
    """random rational X (num, den) p-adically spread, possibly near a root."""
    mode = rng.randrange(4)
    e = rng.randrange(-4, 2 * vmax + 6)
    if p == 0:
        base = 0 if mode == 3 else theta[mode]
        mag = rng.choice([1, 2, 3, 7, 10**rng.randrange(0, 30)])
        return (base * 1 + rng.choice([-1, 1]) * mag, 1)
    B = 8 * p * p if p < 1000 else 8 * p
    a = rng.randrange(1, B) * rng.choice([-1, 1])
    base = 0 if mode == 3 else theta[mode]
    if e >= 0:
        return (base + a * p**e, 1)
    return (base * p**(-e) + a, p**(-e))

def sub(X, t):
    return (X[0] - t * X[1], X[1])

def div(x, c):
    return (x[0], x[1] * c) if c > 0 else (-x[0], x[1] * (-c))

def find_X_on_cover(theta, c, p, rng, tries=60000, avoid=None):
    vmax = max([vp(theta[i] - theta[j], p) for i in range(3) for j in range(i + 1, 3)] + [0]) if p else 0
    for _ in range(tries):
        X = rand_X(theta, p, rng, vmax)
        ok = True
        for j in range(3):
            d = sub(X, theta[j])
            if d[0] == 0:
                ok = False; break
            if not is_sq(div(d, c[j]), p):
                ok = False; break
        if ok:
            return X
    return None

def padic_sqrt_rat(x, p, prec):
    """x=(num,den) nonzero square in Q_p. returns PARI p-adic sqrt."""
    t = pari(f"({x[0]})/({x[1]}) + O({p}^{prec})")
    return pari.sqrt(t)

def local_point(theta, c, p, rng, prec):
    X = find_X_on_cover(theta, c, p, rng)
    if X is None:
        return None, None
    if p == 0:
        pari.set_real_precision(200)
        ys = []
        for j in range(3):
            d = div(sub(X, theta[j]), c[j])
            y = pari.sqrt(pari(f"({d[0]})/({d[1]})*1.0"))
            ys.append(y * rng.choice([-1, 1]))
        return X, ys + [pari(1)]
    ys = []
    for j in range(3):
        d = div(sub(X, theta[j]), c[j])
        y = padic_sqrt_rat(d, p, prec) * rng.choice([-1, 1])
        ys.append(y)
    return X, ys + [pari(f"1+O({p}^{prec})")]

# ---------------- Selmer group ----------------
def kummer_local_image(theta, p, rng, tries=40000):
    target = 1 if p == 0 else (3 if p == 2 else 2)
    vecs = []
    # 2-torsion images
    for i in range(3):
        comps = []
        for j in range(3):
            if j != i:
                comps.append(theta[i] - theta[j])
        prod = comps[0] * comps[1]
        img = []
        k = 0
        full = []
        for j in range(3):
            if j == i:
                full.append(prod)
            else:
                full.append(theta[i] - theta[j])
        vecs.append(list(enc(full[0], p)) + list(enc(full[1], p)))
    vmax = max([vp(theta[i] - theta[j], p) for i in range(3) for j in range(i + 1, 3)] + [0]) if p else 0
    n = 0
    while rank_f2(vecs) < target and n < tries:
        n += 1
        X = rand_X(theta, p, rng, vmax)
        ds = [sub(X, t) for t in theta]
        if any(d[0] == 0 for d in ds):
            continue
        prod = (ds[0][0] * ds[1][0] * ds[2][0], ds[0][1] ** 3)
        if is_sq(prod, p):
            vecs.append(list(enc(ds[0], p)) + list(enc(ds[1], p)))
    r = rank_f2(vecs)
    if r != target:
        raise RuntimeError(f"local image at {p}: rank {r} != {target}")
    return span_basis(vecs)

def selmer2(theta, rng):
    D = (theta[0] - theta[1]) * (theta[0] - theta[2]) * (theta[1] - theta[2])
    S = sorted(set([2] + factor_primes(D)))
    gens = [-1] + S
    k = len(gens)
    places = [0] + S
    cons = []
    for v in places:
        W = kummer_local_image(theta, v, rng)
        nb = nbits(v)
        H = perp(W, 2 * nb)
        # encoding of each generator at v
        ge = [list(enc(g, v)) for g in gens]
        for h in H:
            row = []
            # candidate x = (bits for a1 over gens, bits for a2 over gens)
            for part in range(2):
                for gi in range(k):
                    val = 0
                    for b in range(nb):
                        val ^= h[part * nb + b] & ge[gi][b]
                    row.append(val)
            cons.append(row)
    ker = kernel_f2(cons, 2 * k)
    out = []
    for x in ker:
        a1 = 1; a2 = 1
        for gi in range(k):
            if x[gi]: a1 *= gens[gi]
            if x[k + gi]: a2 *= gens[gi]
        out.append((a1, a2, sqf(a1 * a2)))
    return out, S

def cls_mul(a, b):
    return tuple(sqf(x * y) for x, y in zip(a, b))

def span_classes(basis):
    out = {(1, 1, 1)}
    for b in basis:
        out |= {cls_mul(x, b) for x in out}
    return out

# ---------------- conic points and tangent forms ----------------
def conic_point(A, B, C):
    M = pari.matdiagonal([A, B, C])
    sol = pari.qfsolve(M)
    if str(sol.type()) != 't_COL':
        return None
    v = [int(x) for x in sol]
    g = 0
    import math
    for x in v: g = math.gcd(g, x)
    return [x // g for x in v]

def tangent_forms(theta, c):
    """l_j as coefficient 4-vectors over (y1,y2,y3,z), j = 0,1,2 (cone forgetting y_j)."""
    import math
    L = []
    for j in range(3):
        a, b = [i for i in range(3) if i != j]
        # c_a y_a^2 - c_b y_b^2 - (t_b - t_a) z^2 = 0
        A, B, C = c[a], -c[b], -(theta[b] - theta[a])
        pt = conic_point(A, B, C)
        if pt is None:
            return None
        Ya, Yb, Z = pt
        assert A * Ya**2 + B * Yb**2 + C * Z**2 == 0
        vec = [0, 0, 0, 0]
        vec[a] = A * Ya; vec[b] = B * Yb; vec[3] = C * Z
        g = 0
        for x in vec: g = math.gcd(g, x)
        L.append([x // g for x in vec])
    return L

def evalform(l, P):
    return sum(pari(l[i]) * P[i] for i in range(4))

def local_term(theta, c, s, L, v, rng, prec, assign=(0, 1, 2)):
    """prod_j (l_{assign[j]}(P_v), s_j)_v at one random local point."""
    if all(is_sq(s[j], v) for j in range(3)):
        return 1, None
    for attempt in range(40):
        X, P = local_point(theta, c, v, rng, prec)
        if P is None:
            return None, None
        vals = []
        bad = False
        for j in range(3):
            if is_sq(s[j], v):
                vals.append(1); continue
            lv = evalform(L[assign[j]], P)
            if v == 0:
                if abs(float(lv)) < 1e-30:
                    bad = True; break
                vals.append(int(pari.hilbert(1 if lv > 0 else -1, s[j], 0)))
            else:
                if lv == 0 or int(pari.padicprec(lv, v)) - int(pari.valuation(lv, v)) < 5:
                    bad = True; break
                try:
                    vals.append(int(pari.hilbert(lv, s[j], v)))
                except Exception:
                    bad = True; break
        if bad:
            continue
        r = 1
        for x in vals: r *= x
        return r, X
    return None, None

def pairing(theta, c, s, rng, prec=None, assign=(0, 1, 2), npts=2, extra=()):
    L = tangent_forms(theta, c)
    if L is None:
        return None, "no conic point"
    D = (theta[0] - theta[1]) * (theta[0] - theta[2]) * (theta[1] - theta[2])
    S = set([2]) | set(factor_primes(D))
    for x in list(c) + list(s):
        S |= set(factor_primes(x))
    for l in L:
        import math
        g = 0
        for x in l: g = math.gcd(g, x)
        S |= set(factor_primes(g))
    S |= set(int(p) for p in pari.primes(15))  # primes <= 47
    S |= set(extra)
    vmaxall = max(vp(D, p) for p in S) if S else 0
    if prec is None:
        prec = 60 + 4 * vmaxall
    total = 1
    detail = {}
    consistent = True
    for v in [0] + sorted(S):
        terms = []
        for k in range(npts):
            t, X = local_term(theta, c, s, L, v, rng, prec, assign)
            if t is None:
                return None, f"no local point at {v}"
            terms.append(t)
        if len(set(terms)) != 1:
            consistent = False
        detail[v] = terms[0]
        total *= terms[0]
    return total, {"consistent": consistent, "minus": [v for v in detail if detail[v] == -1]}

def els(theta, c, rng):
    D = (theta[0] - theta[1]) * (theta[0] - theta[2]) * (theta[1] - theta[2])
    S = set([2]) | set(factor_primes(D))
    for x in c:
        S |= set(factor_primes(x))
    for v in [0] + sorted(S):
        if find_X_on_cover(theta, c, v, rng, tries=20000) is None:
            return False, v
    return True, None

def Eprime(m, n):
    b = m * m + n * n
    return (-2 * b * m * m * n * n, -2 * b * m**4, -2 * b * n**4)
