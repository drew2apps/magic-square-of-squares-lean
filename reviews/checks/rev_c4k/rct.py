# Written with Claude (an AI model), reviewer rev_c4k. Independent implementation (not importing next/c4k):
# 2-Selmer group of y^2 = (x-e1)(x-e2)(x-e3) over Q by local images + F2 linear algebra, and Cassels' 1998 pairing
#   <a,b> = prod_v prod_i (H_i(P_v), b_i)_v,  Q_i: a_j z_j^2 - a_l z_l^2 = (e_l - e_j) z0^2  ({j,l} = complement of i),
# H_i the tangent form at a rational point of Q_i, P_v a local point of C_a: x - e_i = a_i z_i^2.
# Matching conic -> b index is a parameter `perm` (identity = Q_i paired with b_i).
import cypari2, random
from fractions import Fraction as Fr
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
PREC = 40

def fac(n):
    n = abs(int(n)); return [int(p) for p in pari.factor(n)[0]] if n > 1 else []

def sqclass(x, v):
    """class of rational x != 0 in Q_v*/Q_v*^2 as tuple of bits."""
    x = Fr(x)
    if v == 0: return (1 if x < 0 else 0,)
    num, den = x.numerator, x.denominator
    e = 0
    while num % v == 0: num //= v; e += 1
    while den % v == 0: den //= v; e -= 1
    u = num * den  # same square class as num/den
    if v == 2:
        u8 = u % 8
        return (e & 1, 1 if u8 in (3, 7) else 0, 1 if u8 in (3, 5) else 0)   # u = (-1)^a 5^b mod 8
    return (e & 1, 0 if pow(u % v, (v - 1)//2, v) == 1 else 1)

def is_sq(x, v): return not any(sqclass(x, v))

def hilb(x, y, v):
    if v == 0: return -1 if (x < 0 and y < 0) else 1
    return int(pari.hilbert(pari(str(Fr(x))), pari(str(Fr(y))), v))

def padic_sqrt(x, p, prec=PREC):
    x = Fr(x); return pari(f"sqrt(({x.numerator})/({x.denominator}) + O({p}^{prec}))")

def padic_to_fr(z):
    t = pari.truncate(z); return Fr(int(pari.numerator(t)), int(pari.denominator(t)))

def local_x_candidates(v, e, a, rng):
    """rational x with x - e_i in a_i Q_v*^2 for all i (or x = e_i allowed) -- yields x."""
    if v == 0:
        lo, hi = min(e), max(e); span = max(1, hi - lo)
        cands = [Fr(lo) - span*t for t in (1, 3, 10)] + [Fr(hi) + span*t for t in (1, 3, 10)]
        cands += [Fr(lo) + span*Fr(j, 7) for j in range(1, 7)] + list(map(Fr, e))
        for x in cands:
            ok = all((x - e[i] == 0 and all(e[i]-e[j] != 0 and (e[i]-e[j])*a[j] > 0 for j in range(3) if j != i))
                     or (x - e[i] != 0 and (x - e[i]) * a[i] > 0) for i in range(3))
            if ok: yield x
        return
    js = range(-4, 5)
    for i0 in range(3):
        for _ in range(4000):
            j = rng.choice(js); u = rng.randrange(0, 8*v*v)
            w = Fr(u) * Fr(v)**j
            x = Fr(e[i0]) + a[i0] * w * w
            ok = True
            for i in range(3):
                d = x - e[i]
                if d == 0:
                    if not all(is_sq(Fr(e[i]-e[jj], a[jj]), v) for jj in range(3) if jj != i): ok = False; break
                elif not is_sq(d / a[i], v): ok = False; break
            if ok: yield x

def local_point(v, e, a, x):
    """z = (z0=1, z1, z2, z3) as p-adic (pari) or float."""
    if v == 0:
        return [1.0] + [((float(x) - e[i]) / a[i]) ** 0.5 for i in range(3)]
    return [pari(1)] + [pari(0) if x == e[i] else padic_sqrt((x - e[i]) / a[i], v) for i in range(3)]

def conic_point(c1, c2, c3):
    """primitive integer solution of c1 X^2 + c2 Y^2 + c3 Z^2 = 0."""
    M = pari.matdiagonal([c1, c2, c3]); s = pari.qfsolve(M)
    if str(pari.type(s)) != 't_COL': return None
    s = [int(t) for t in s]; g = abs(int(pari.gcd(pari.gcd(s[0], s[1]), s[2]))); return [t // g for t in s]

def tangent_forms(e, a):
    """for i = 0,1,2: coefficients (c0, c1, c2, c3) of H_i in (z0, z1, z2, z3)."""
    H = []
    for i in range(3):
        j, l = [t for t in range(3) if t != i]
        # a_j z_j^2 - a_l z_l^2 - (e_l - e_j) z0^2 = 0, variables (z_j, z_l, z0)
        R = conic_point(a[j], -a[l], -(e[l] - e[j]))
        if R is None: return None
        c = [0, 0, 0, 0]; c[1 + j] = a[j]*R[0]; c[1 + l] = -a[l]*R[1]; c[0] = -(e[l]-e[j])*R[2]
        H.append(c)
    return H

def evalH(c, z):
    return c[0]*z[0] + c[1]*z[1] + c[2]*z[2] + c[3]*z[3]

def local_factor(v, e, a, b, H, perm, rng, tries=3):
    """prod_i (H_i(P_v), b_perm(i))_v at one local point; returns list over up to `tries` distinct points (should agree)."""
    vals = []
    seen = set()
    for x in local_x_candidates(v, e, a, rng):
        if x in seen: continue
        seen.add(x)
        z = local_point(v, e, a, x)
        f = 1; good = True
        for i in range(3):
            if b[perm[i]] == 1 or (v != 0 and is_sq(b[perm[i]], v)) or (v == 0 and b[perm[i]] > 0): continue
            h = evalH(H[i], z)
            if v == 0:
                if abs(h) < 1e-9 * (1 + sum(abs(float(t)) for t in H[i])): good = False; break
                f *= hilb(h, b[perm[i]], 0)
            else:
                if h == 0 or int(pari.valuation(h, v)) > PREC - 8: good = False; break
                f *= hilb(padic_to_fr(h), b[perm[i]], v)
        if good:
            vals.append(f)
            if len(vals) >= tries: break
    return vals

def pairing(e, a, b, places, perm=(0, 1, 2), seed=1, tries=2, detail=False):
    rng = random.Random(seed)
    H = tangent_forms(e, a)
    if H is None: return None
    tot = 1; det = {}
    for v in places:
        vals = local_factor(v, e, a, b, H, perm, rng, tries)
        if not vals: raise RuntimeError(f'no local point at {v} for a={a}')
        if len(set(vals)) != 1: det[v] = ('INCONSISTENT', vals)
        det[v] = vals[0] if len(set(vals)) == 1 else ('INCONSISTENT', vals)
        tot *= vals[0]
    return (tot, det, H) if detail else tot

# ---------- 2-Selmer group by local images ----------
def kummer(x, e):
    """class of point with x-coordinate x: (x - e1, x - e2) (third = product); handles x = e_i."""
    d = [Fr(x) - t for t in e]
    for i in range(3):
        if d[i] == 0:
            o = [d[j] for j in range(3) if j != i]; d[i] = o[0]*o[1]
    return d

def local_image(v, e, rng, need):
    vecs = []
    def add(vec):
        M = vecs + [vec]
        if rank_f2(M) > len(vecs): vecs.append(vec)
    for t in e:  # torsion
        d = kummer(t, e); add(sqclass(d[0], v) + sqclass(d[1], v))
    tries = 0
    while len(vecs) < need and tries < 20000:
        tries += 1
        if v == 0: x = Fr(rng.randint(-10**6, 10**6), rng.randint(1, 1000)) * (1 + max(abs(t) for t in e))
        else: x = Fr(rng.randint(-10**4, 10**4)) * Fr(v) ** rng.randint(-5, 3)
        fx = (x - e[0])*(x - e[1])*(x - e[2])
        if fx == 0 or not is_sq(fx, v): continue
        d = kummer(x, e); add(sqclass(d[0], v) + sqclass(d[1], v))
    assert len(vecs) == need, (v, len(vecs), need)
    return vecs

def rank_f2(rows):
    rows = [int(''.join(map(str, r)), 2) for r in rows]; r = 0
    rows = list(rows)
    for bit in reversed(range(64)):
        piv = None
        for i in range(r, len(rows)):
            if rows[i] >> bit & 1: piv = i; break
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1: rows[i] ^= rows[r]
        r += 1
    return r

def nullspace_f2(A, ncols):
    """A: list of rows (lists of bits) -> basis of {x : A x = 0}."""
    A = [list(r) for r in A]; piv_cols = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(A)) if A[i][c]), None)
        if p is None: continue
        A[r], A[p] = A[p], A[r]
        for i in range(len(A)):
            if i != r and A[i][c]: A[i] = [x ^ y for x, y in zip(A[i], A[r])]
        piv_cols.append(c); r += 1
    free = [c for c in range(ncols) if c not in piv_cols]; basis = []
    for f in free:
        x = [0]*ncols; x[f] = 1
        for i, c in enumerate(piv_cols):
            if A[i][f]: x[c] = 1
        basis.append(x)
    return basis

def selmer2(e, seed=0):
    """basis of Sel^2 as list of triples (a1, a2, a3) of squarefree ints."""
    rng = random.Random(seed)
    S = [-1, 2] + [p for p in fac(2 * (e[0]-e[1]) * (e[0]-e[2]) * (e[1]-e[2])) if p != 2]
    S = list(dict.fromkeys(S)); n = len(S)
    places = [0] + [p for p in S if p > 0]
    rows = []
    for v in places:
        dv = 1 if v == 0 else (3 if v == 2 else 2)
        need = 1 if v == 0 else (3 if v == 2 else 2)
        Im = local_image(v, e, rng, need)
        # functionals vanishing on Im: nullspace of Im (as matrix rows) in F2^{2dv}
        ann = nullspace_f2(Im, 2*dv)
        # loc_v(a): a = sum x_s s (coord1) + y_s s (coord2)
        cls = [sqclass(s, v) for s in S]
        for f in ann:
            row = []
            for coord in range(2):
                for s in range(n):
                    vec = [0]*(2*dv); vec[coord*dv:(coord+1)*dv] = cls[s]
                    row.append(sum(fi*vi for fi, vi in zip(f, vec)) & 1)
            rows.append(row)
    B = nullspace_f2(rows, 2*n)
    out = []
    for x in B:
        a1 = 1; a2 = 1
        for s in range(n):
            if x[s]: a1 *= S[s]
            if x[n+s]: a2 *= S[s]
        a3 = a1*a2
        for p in fac(a3):
            while a3 % (p*p) == 0: a3 //= p*p
        out.append((a1, a2, a3))
    return out, places
