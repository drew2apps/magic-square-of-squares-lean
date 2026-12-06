# Written by an AI model (m3v), not read by a person.
# Item 4: a test of M3-12 that does not use omega_4.
# A rational curve on V is a map P^1 -> P^2, x = (E, al, be) binary forms, on which all nine cell forms
# E + i al + j be pull back to (common factor) * square. The common factor has no zero (E, al, be have no common
# zero), so every cell form is a CONSTANT times a square and the plane degree d = 2e is even (e = degree of the
# curve's parametrisation in P^8). We search all such x over F_p (exhaustive for given p, e, up to PGL2(F_p)) by
# meet-in-the-middle: fix E = Y0^2 (Y0 over PGL2-orbit representatives), list all G = c Y^2 with 2E - G = const*square
# (so E+al = G, E-al = 2E-G), and test the four corner-diagonal forms E+-al+-be on pairs (G1, G2).
# Hits are classified by their image: point (constant map), line (which), or curve of degree >= 2 (flagged).
import numpy as np, sys, itertools, time

def all_forms(n, p):
    """all nonzero binary forms of degree n over F_p, normalised (first nonzero coefficient = 1)"""
    out = []
    for k in range(n + 1):
        rest = n - k
        grid = (np.array(list(itertools.product(range(p), repeat=rest)), dtype=np.int64).reshape(-1, rest)
                if rest > 0 else np.zeros((1, 0), dtype=np.int64))
        block = np.zeros((grid.shape[0], n + 1), dtype=np.int64)
        block[:, k] = 1
        block[:, k + 1:] = grid
        out.append(block)
    return np.vstack(out)

def encode(A, p):
    w = p ** np.arange(A.shape[1], dtype=np.int64)
    return (A % p) @ w

def normalize(A, p):
    A = A % p
    nz = A != 0
    first = np.argmax(nz, axis=1)
    lead = A[np.arange(A.shape[0]), first]
    inv = np.array([pow(int(x), p - 2, p) if x else 0 for x in range(p)], dtype=np.int64)
    return (A * inv[lead][:, None]) % p, nz.any(axis=1)

def square(Y, p):
    n = Y.shape[1] - 1
    out = np.zeros((Y.shape[0], 2 * n + 1), dtype=np.int64)
    for i in range(n + 1):
        for j in range(n + 1):
            out[:, i + j] += Y[:, i] * Y[:, j]
    return out % p

def subst_matrix(n, p, kind, g=None):
    """matrix M with f(new) = M f for f = sum a_k S^(n-k) T^k under S->S+T, S->g S, or S<->T"""
    from math import comb
    M = np.zeros((n + 1, n + 1), dtype=np.int64)
    for k in range(n + 1):        # monomial S^(n-k) T^k
        if kind == 'shift':       # (S+T)^(n-k) T^k = sum_j C(n-k,j) S^(n-k-j) T^(k+j)
            for j in range(n - k + 1): M[k + j, k] += comb(n - k, j)
        elif kind == 'scale':
            M[k, k] = pow(g, n - k, p)
        elif kind == 'swap':
            M[n - k, k] = 1
    return M % p

def orbit_reps(n, p):
    F = all_forms(n, p)
    codes = encode(F, p)
    idx = {int(c): i for i, c in enumerate(codes)}
    g = next(x for x in range(2, p) if all(pow(x, (p - 1) // q, p) != 1 for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, q))))
    gens = [subst_matrix(n, p, 'shift'), subst_matrix(n, p, 'scale', g), subst_matrix(n, p, 'swap')]
    parent = list(range(len(F)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    for M in gens:
        img, _ = normalize(F @ M.T, p)
        ic = encode(img, p)
        for i, c in enumerate(ic):
            a, b = find(i), find(idx[int(c)])
            if a != b: parent[a] = b
    roots = sorted(set(find(i) for i in range(len(F))))
    return F[roots]

def rank_mod_p(M, p):
    M = [list(map(int, r)) for r in M]; rk = 0
    for c in range(len(M[0])):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], p - 2, p)
        M[rk] = [(x * iv) % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]; M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def line_of(E, al, be, p):
    """left kernel vector (c0,c1,c2) with c0 E + c1 al + c2 be = 0, normalised"""
    for c in itertools.product(range(p), repeat=3):
        if c == (0, 0, 0): continue
        if all((c[0] * x + c[1] * y + c[2] * z) % p == 0 for x, y, z in zip(E, al, be)):
            first = next(v for v in c if v)
            iv = pow(first, p - 2, p)
            return tuple((v * iv) % p for v in c)

def search(p, e, chunk=4000):
    t0 = time.time()
    F = all_forms(e, p)
    Fsq = square(F, p)
    SQN = np.unique(encode(Fsq, p))
    reps = orbit_reps(e, p)
    hits = {}
    nconst = 0
    for Y0 in reps:
        E = square(Y0[None, :], p)[0]
        L = []
        for c in range(1, p):
            G = (c * Fsq) % p
            R = (2 * E[None, :] - G) % p
            Rn, nz = normalize(R, p)
            ok = nz & np.isin(encode(Rn, p), SQN)
            L.append(G[ok])
        L = np.vstack(L)
        m = L.shape[0]
        for i0 in range(0, m, max(1, chunk // max(1, m) + 1)):
            I = np.arange(i0, min(m, i0 + max(1, chunk // max(1, m) + 1)))
            G1 = np.repeat(L[I], m, axis=0); G2 = np.tile(L, (len(I), 1))
            ok = np.ones(G1.shape[0], dtype=bool)
            for form in (G1 + G2 - E, G1 - G2 + E, -G1 + G2 + E, 3 * E - G1 - G2):
                Fn, nz = normalize(form, p)
                ok &= nz
                ok[ok] &= np.isin(encode(Fn[ok], p), SQN)
            for g1, g2 in zip(G1[ok], G2[ok]):
                al = (g1 - E) % p; be = (g2 - E) % p
                rk = rank_mod_p([E, al, be], p)
                if rk == 1: nconst += 1; continue
                key = ('line', line_of(E, al, be, p)) if rk == 2 else ('curve', 'rank3')
                hits.setdefault(key, []).append((tuple(E), tuple(al), tuple(be)))
    return hits, nconst, len(reps), time.time() - t0

def name_line(c, p):
    names = {}
    for nm, v in (('al=0', (0, 1, 0)), ('be=0', (0, 0, 1)), ('al=be', (0, 1, -1)), ('al=-be', (0, 1, 1)),
                  ('al=2be', (0, 1, -2)), ('al=-2be', (0, 1, 2)), ('be=2al', (0, -2, 1)), ('be=-2al', (0, 2, 1))):
        v = tuple(x % p for x in v); first = next(x for x in v if x); iv = pow(first, p - 2, p)
        names[tuple((x * iv) % p for x in v)] = nm
    return names.get(c, 'OTHER line %s' % (c,))

if __name__ == '__main__':
    jobs = [tuple(map(int, a.split(':'))) for a in sys.argv[1:]]
    for p, e in jobs:
        hits, nconst, nreps, dt = search(p, e)
        print(f'p={p} e={e} (plane degree d={2*e}): {nreps} PGL2-orbit reps of Y0; constant maps {nconst}; time {dt:.1f}s')
        if not hits: print('   no non-constant hit')
        for key, lst in sorted(hits.items(), key=lambda kv: str(kv[0])):
            nm = name_line(key[1], p) if key[0] == 'line' else 'CURVE OF DEGREE >= 2 (FLAG)'
            print(f"   image {nm}: {len(lst)} hits; example E,al,be = {[list(map(int,v)) for v in lst[0]]}")
        sys.stdout.flush()
