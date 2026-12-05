"""Written by an AI model (g2), not read by a person.
Hyperelliptic route, step 1: count the orbifold symmetric m-differentials of (V, nodes) = the iota-invariant part of
H^0(Z, S^m Omega_Z), character by character of G = (Z/2)^8 (even subsets T of the nine cells).
A chi_T-eigen section is f_T pi^* eta, f_T = prod_{c in T} z_c, eta = N(x; w) / prod_c l_c^{e_c}, x = (E, al, be),
w = x cross dx, N bihomogeneous of bidegree (a_x, m), a_x = sum e_c - 2m - |T|/2 (weight 0).
Regularity on V minus the nodes (M3-12 Lemma lem:ram, both directions proved there): along L_c, in a frame (df, ds)
with f = l_c, the coefficient c_k of df^k ds^(m-k) has ord >= -floor(k/2) (c not in T), >= -floor((k+1)/2) (c in T);
we take the maximal e_c allowed (floor(m/2), floor((m+1)/2)) and impose ord_{L_c}(n_k) >= e_c - floor(.).  Over the
nodes nothing (Z is smooth there and Hartogs).  V minus nodes is smooth, so codimension 1 suffices.
Local frame on L_c: y = (l_c, al, be), x = (eps - i s - j t, s, t), tangent v_y = (B, A, 0) (B transverse = d eps),
v_x = (B - iA, A, 0), w = x cross v_x = (-tA, t(B - iA), (eps - jt)A - sB).  Condition: the coefficient of
A^(m-k) B^k eps^i vanishes identically in (s, t) for i < req_k.
h_T = dim ker - dim (x.w)-multiples (the kernel of N -> N(x; x cross v)).  Ranks over GF(p) (p = 2^31 - 1):
rank mod p <= rank over Q, so these counts are UPPER bounds for the dimensions over Q (equality for all but finitely
many p; EVIDENCE).  usage: orbi_count.py m [T as comma list of cell indices | all]"""
import sys, itertools, time
from sage.all__sagemath_singular import PolynomialRing, GF, matrix, binomial
P = 2147483647
F = GF(P)
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
R = PolynomialRing(F, 'e,s,t,A,B', order='degrevlex')
e, s, t, A, B = R.gens()

def monomials(deg, nvar=3):
    return [mono for mono in itertools.product(range(deg + 1), repeat=nvar) if sum(mono) == deg]

def images(c, ax, m, maxreq):
    """for each monomial (a, b) of N: dict {(k, i, (ps, pt)): coeff}  (only eps-order i < maxreq)"""
    i_, j_ = c
    X = [e - i_ * s - j_ * t, s, t]
    W = [-t * A, t * (B - i_ * A), (e - j_ * t) * A - s * B]
    def trunc(p):
        return sum((cf * mn for cf, mn in zip(p.coefficients(), p.monomials()) if mn.degree(e) < maxreq), R(0))
    Xp = [[R(1)] for _ in range(3)]; Wp = [[R(1)] for _ in range(3)]
    for q in range(3):
        for k in range(ax): Xp[q].append(trunc(Xp[q][-1] * X[q]))
        for k in range(m): Wp[q].append(trunc(Wp[q][-1] * W[q]))
    out = []
    xm = monomials(ax); wm = monomials(m)
    for a in xm:
        xa = trunc(Xp[0][a[0]] * Xp[1][a[1]] * Xp[2][a[2]])
        for b in wm:
            pol = trunc(xa * Wp[0][b[0]] * Wp[1][b[1]] * Wp[2][b[2]])
            d = {}
            for cf, mn in zip(pol.coefficients(), pol.monomials()):
                ex = mn.exponents()[0]   # (e, s, t, A, B)
                k = ex[4]
                d[(k, ex[0], ex[1], ex[2])] = cf
            out.append(d)
    return out, xm, wm

_cache = {}
AMID = {(1, 0), (-1, 0), (0, 1), (0, -1)}   # middle cells of rows/columns +-1: sqrt F may have a simple pole upstairs
MODE = 'inv'
def shift(c, T):
    # extra allowed upstairs pole order along L_c: 0 (orbifold) or, for the anti-invariant bound, 1 on AMID
    return 1 if (MODE == 'anti' and c in AMID) else 0
def count(T, m):
    T = set(T)
    ec = {c: (m + [c in T][0] * 1 + shift(c, T)) // 2 if False else (m + (1 if c in T else 0) + shift(c, T)) // 2 for c in CELLS}
    ax = sum(ec.values()) - 2 * m - len(T) // 2
    if ax < 0: return 0, ax
    rows = []
    ncols = None
    for c in CELLS:
        req = {}
        for k in range(m + 1):
            r = ec[c] - ((k + (1 if c in T else 0) + shift(c, T)) // 2)
            if r > 0: req[k] = r
        if not req: continue
        maxreq = max(req.values())
        key = (c, ax, m, maxreq)
        if key not in _cache: _cache[key] = images(c, ax, m, maxreq)
        imgs, xm, wm = _cache[key]
        ncols = len(imgs)
        eqs = {}
        for col, d in enumerate(imgs):
            for (k, i, ps, pt), cf in d.items():
                if k in req and i < req[k]:
                    eqs.setdefault((k, i, ps, pt), {})[col] = cf
        rows += list(eqs.values())
    nx = len(monomials(ax)); nw = len(monomials(m)); ncols = nx * nw
    M = matrix(F, len(rows), ncols, sparse=True)
    for r, d in enumerate(rows):
        for col, cf in d.items(): M[r, col] = cf
    rk = M.rank() if rows else 0
    ker = ncols - rk
    xw = (len(monomials(ax - 1)) * len(monomials(m - 1))) if ax >= 1 else 0
    return ker - xw, ax

if __name__ == '__main__':
    if '--anti' in sys.argv: sys.argv.remove('--anti'); MODE = 'anti'
    m = int(sys.argv[1])
    if len(sys.argv) > 2 and sys.argv[2] != 'all':
        T = [CELLS[int(x)] for x in sys.argv[2].split(',')] if sys.argv[2] else []
        t0 = time.time(); print('m=%d T=%s: h = %s  (%.1f s)' % (m, T, count(T, m), time.time() - t0))
    else:
        # all even subsets up to D4
        D4 = []
        for a, b in ((0, 1), (1, 0)):
            for sa in (1, -1):
                for sb in (1, -1):
                    D4.append(lambda c, a=a, b=b, sa=sa, sb=sb: (sa * c[a], sb * c[b]))
        seen = {}; tot = 0
        for r in range(0, 10, 2):
            for T in itertools.combinations(CELLS, r):
                key = min(tuple(sorted(CELLS.index(g(c)) for c in T)) for g in D4)
                seen.setdefault(key, 0); seen[key] += 1
        import json, os
        cfile = 'cache_%s_m%d.json' % (MODE, m)
        done = json.load(open(cfile)) if os.path.exists(cfile) else {}
        print('Written by an AI model (g2), not read by a person. orbi_count.py mode=%s m=%d: %d D4-classes of characters' % (MODE, m, len(seen)))
        for key, orb in sorted(seen.items(), key=lambda kv: (len(kv[0]), kv[0])):
            T = [CELLS[i] for i in key]
            ks = ','.join(map(str, key))
            if ks in done: h, ax = done[ks]
            else:
                h, ax = count(T, m); done[ks] = [h, ax]; json.dump(done, open(cfile, 'w'))
            tot += orb * h
            print('  T=%s |T|=%d orbit %d: h = %d (a_x = %d)' % (key, len(key), orb, h, ax)); sys.stdout.flush()
        print('m=%d mode=%s: total = %d  (inv: orbifold = iota-invariant part of H^0(Z); anti: upper bound for the anti-invariant part)' % (m, MODE, tot))
