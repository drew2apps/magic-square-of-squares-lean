"""Round 12, task A: an exhaustive check of the local step of the second descent (SECOND_DESCENT_CHAIN.md step 3).
EXPERIMENT, written by an AI model (Claude); not read by a person; tier D; nothing here changes the census.

Written from the prose of SECOND_DESCENT_CHAIN.md step 3, LAST_PAIR.md sections 12 and 14 and GAUSS_DESCENT.md section 1
only, before reading scripts/census/cover_descent/tuple_descent.py, scripts/census/second_descent/indep_fourclass.py,
scripts/census/second_descent/indep_class.py, scripts/census/gauss_descent/*.py or tuple_bruteforce.py.  No code is shared with them.
Python integers and numpy only; sympy only to factor m, n, m^2 - n^2 and m^2 + n^2 and to list the primes.

The systems (t0 = u/v, (u, v) coprime integers):
  five  (GAUSS_DESCENT.md section 1): alpha0 = m v + i n u, alpha8 = n v + i m u, gamma4 = u + i v,
        gammaL = (m + i n) u - i (m - i n) v, gammaU = (m + i n) u + i (m - i n) v; a solution has
        ell_j(u, v) = delta_j * beta_j^2 in Q(i) with delta_j in the finite sets D_j of the Lemma:
        D_0, D_8 = {i^a d : d | odd part of mn, squarefree}, D_4 = {i^a (1+i)^b prod(pi_p or conj)} (b = 1 + v_2(S) mod 2,
        p | S to an odd power), D_L, D_U = {i^a (1+i) d : d | odd part of m^2 - n^2, squarefree}.
  four  (LAST_PAIR.md section 12): alpha0, alpha8, (1+i) gammaL, (1+i) gammaU, each with a RATIONAL class d0, d8, dL, dU:
        positive squarefree, on the primes of 2mn (d0, d8) and of 2(m^2 - n^2) (dL, dU).
A tuple survives the prime p if some primitive (u, v) in Z_p^2 gives all its classes at every place above p.

The exhaustion.  For each prime p an exponent N (below) is fixed and every primitive pair modulo p^N is taken: every such
pair is lam*(t, 1) (t mod p^N) or lam*(1, w) (w = 0 mod p) with lam a unit mod p^N, and lam = r * mu^2 with r in a list
of representatives of Z_p*/Z_p*^2 ({1, g} for odd p, g the least non-residue; {1, 3, 5, 7} for p = 2).  Multiplying by
mu^2 does not change any square class, so the pairs r*(t, 1), r*(1, w) give the same set of class tuples as all
primitive pairs; the self-test (--selftest) checks this against a literal enumeration of all primitive pairs modulo p^N
for the small primes.  This is the scaling by a unit of Z_p of LAST_PAIR.md section 12: it is here by construction.
A value x known modulo p^N "has the class c = (k, eps)" (k in {0, 1}, eps a unit representative) if
x * eps^-1 = pi^k * y^2 modulo p^N for some y (pi = p at an odd place, 1 + i at 2); this is a test on residues only
(odd p: the squares of the residue field, listed by squaring every element, and the lemma 'sq' below; p = 2: the list
of all pi^k y^2 modulo 2^N, made by squaring every y).  A true point of class c passes the test for c, so the set of
tuples a prime allows can only be too large, never too small: the step is sound for any N.

The exponent N, and why it makes the sets exact (not only sound):
  * p = 2: for primitive (u, v) in Z_2^2, v_pi(ell(u, v)) <= v_pi(R) - v_pi(content(ell)) =: w_max, from
    conj(B) ell - B conj(ell) = R u, A conj(ell) - conj(A) ell = R v and v_pi(ell) = v_pi(conj ell) (R the resultant of ell
    and its conjugate).  A unit of Z_2[i] that is 1 mod pi^5 is a square (Hensel: v(y^2 - x) > 2 v(2y) = 4 at y = 1), so
    the class of x = pi^w eta is fixed by x mod pi^(w+5); with 2N >= w_max + 5 (and >= 3 + 5 for the global classes, whose
    valuation is <= 3, and N >= 3 for the four rational unit classes) every value has exactly one class:
    N_2 = max(4, ceil((w_max + 5)/2)).
  * odd p inert in Q(i): at a point of Z_p^2, v_p(ell) = v_p(conj ell), so v_p(ell) <= v_p(R); a unit that is a square
    modulo p is a square (Hensel), so x = p^w eta with w < N has its class fixed by x mod p^N.  N_p = max_j v_p(R_j) + 1.
  * odd p split, p = (iota) with iota^2 = -1 mod p^N: Z_p[i] = Z_p x Z_p, each form gives two linear forms over Z_p (both
    primitive: content 1, checked), each with one zero in P^1(Q_p).  For primitive (u, v), v_p(component) is the p-adic
    distance of (u : v) to that zero.  With N = c_p + 1, c_p the largest v_p of the resultant of two of these component
    forms (a form with its own conjugate included), a residue disc of P^1 modulo p^N contains at most one zero; outside
    it every component has valuation < N, so its class is constant on the disc and the test gives exactly it; on the disc
    that holds a zero, that component takes every class (it is a unit times the distance, which runs over p^N Z_p) and
    the test passes every class (the value is 0 mod p^N).  So the allowed set is exactly the set of the local points.
Lemma 'sq' (unramified ring O, uniformizer p odd, residue field F): x mod p^N is a square mod p^N iff x = 0 mod p^N, or
x is a unit and x mod p is a square in F, or (N >= 2) p^2 | x and x/p^2 is a square mod p^(N-2).  (A unit square mod p
lifts by Hensel; if p | x is a square y^2 mod p^N with N >= 2, p | y, so p^2 | x and x/p^2 = (y/p)^2 mod p^(N-2).)  Checked
against the full list of squares for small p^N by --selftest.
Positive control in every run: the tuples of the two degenerate solutions (t = 1, -1 when S is a square; t = 0, inf when
it is twice a square), whose global classes are found exactly (the element of D_j with ell_j * delta square in Z[i]),
must survive every prime; the run stops if one does not.

usage: local_bf.py MODE [m,n ...] [--pmax=200] [--write]     MODE: four | five | --selftest | --mutation
       with no ratios: the nine open ratios of the census.  Output local_bf_<mode>.txt (with --write)."""
import sys, os, math, itertools
import numpy as np
from sympy import factorint, primerange

HERE = os.path.dirname(os.path.abspath(__file__))
NINE = [(195, 28), (223, 167), (440, 279), (609, 200), (627, 364), (719, 161), (809, 409), (861, 620), (991, 263)]

# ---------- Gaussian integers as pairs
def gmul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gconj(a): return (a[0], -a[1])
def gsub(a, b): return (a[0] - b[0], a[1] - b[1])
I = (0, 1); PI = (1, 1)
def gpow(a, k):
    r = (1, 0)
    for _ in range(k): r = gmul(r, a)
    return r

def gsquare_exact(z):
    """True iff z (a nonzero Gaussian integer) is a square in Z[i]."""
    a, b = z; nn = a * a + b * b; s = math.isqrt(nn)
    if s * s != nn: return False
    if (a + s) % 2: return False
    c = math.isqrt((a + s) // 2); d = math.isqrt((s - a) // 2)
    return any(gmul((c, e * d), (c, e * d)) == z for e in (1, -1))

def forms(m, n, mode):
    gL = ((m, n), gmul((0, -1), (m, -n))); gU = ((m, n), gmul((0, 1), (m, -n)))
    f = [('alpha0', (0, n), (m, 0)), ('alpha8', (0, m), (n, 0))]
    if mode == 'five': f += [('gamma4', (1, 0), (0, 1)), ('gammaL',) + gL, ('gammaU',) + gU]
    else: f += [('(1+i)gammaL', gmul(PI, gL[0]), gmul(PI, gL[1])), ('(1+i)gammaU', gmul(PI, gU[0]), gmul(PI, gU[1]))]
    return f

def ev(A, B, u, v): return (A[0] * u + B[0] * v, A[1] * u + B[1] * v)

def sqfree_divisors(primes):
    return sorted(math.prod(c) for k in range(len(primes) + 1) for c in itertools.combinations(primes, k))

def dsets(m, n, mode):
    S = m * m + n * n
    if mode == 'four':
        D0 = sqfree_divisors(sorted(set(factorint(2 * m * n)))); DL = sqfree_divisors(sorted(set(factorint(2 * (m * m - n * n)))))
        return [[(d, 0) for d in D] for D in (D0, D0, DL, DL)]
    odd = lambda x: sorted(q for q in factorint(x) if q > 2)
    units = [(1, 0), I]
    D0 = [gmul(u, (d, 0)) for u in units for d in sqfree_divisors(odd(m * n))]
    DL = [gmul(u, gmul(PI, (d, 0))) for u in units for d in sqfree_divisors(odd(m * m - n * n))]
    oddS = [q for q, e in factorint(S).items() if e % 2 and q > 2]
    gp = []
    for q in oddS:   # a Gaussian prime above q (q = 1 mod 4), by search
        a = next(a for a in range(1, math.isqrt(q) + 1) if math.isqrt(q - a * a) ** 2 == q - a * a); gp.append(((a, math.isqrt(q - a * a)), (a, -math.isqrt(q - a * a))))
    b = (1 + (factorint(S).get(2, 0))) % 2
    D4 = []
    for u in units:
        for choice in itertools.product(*gp):
            x = gmul(u, gpow(PI, b))
            for c in choice: x = gmul(x, c)
            D4.append(x)
    return [D0, D0, D4, DL, DL]

def degenerate_points(m, n):
    S = m * m + n * n
    if math.isqrt(S) ** 2 == S: return [(1, 1), (-1, 1)]
    if S % 2 == 0 and math.isqrt(S // 2) ** 2 == S // 2: return [(0, 1), (1, 0)]
    return []

def global_class(x, D):
    hits = [k for k, d in enumerate(D) if gsquare_exact(gmul(x, d))]
    assert len(hits) == 1, ('global class not unique', x, hits)
    return hits[0]

def bad_primes(m, n):
    return sorted(set(factorint(2 * m * n)) | set(factorint(m * m - n * n)) | set(factorint(m * m + n * n)))

def vp_int(x, p):
    if x == 0: return 10 ** 9
    k = 0
    while x % p == 0: x //= p; k += 1
    return k

def vp_g(z, p): return min(vp_int(z[0], p), vp_int(z[1], p))
def vpi(z):   # valuation at 1 + i
    k = 0
    if z == (0, 0): return 10 ** 9
    while (z[0] + z[1]) % 2 == 0:      # pi | a + bi iff a = b mod 2; divide: (a + bi)/(1 + i) = ((a + b) + (b - a) i)/2
        z = ((z[0] + z[1]) // 2, (z[1] - z[0]) // 2); k += 1
    return k

# ---------- local machinery
class Local:
    """Square classes at the places above p, decided from residues modulo p^N."""
    def __init__(self, p, N):
        self.p, self.N, self.q = p, N, p ** N
        if p == 2: self.kind = 'ram'
        elif p % 4 == 1: self.kind = 'split'
        else: self.kind = 'inert'
        q = self.q
        if self.kind == 'ram':
            assert N >= 3
            y = np.arange(q * q, dtype=np.int64); ya, yb = y % q, y // q
            sa, sb = (ya * ya - yb * yb) % q, (2 * ya * yb) % q          # y^2
            self.S = [np.zeros(q * q, bool), np.zeros(q * q, bool)]
            self.S[0][sa + q * sb] = True
            pa, pb = (sa - sb) % q, (sa + sb) % q                       # (1 + i) y^2
            self.S[1][pa + q * pb] = True
            units = [(a, b) for a in range(q) for b in range(q) if (a + b) % 2]
            reps = []
            for e in units:
                if not any(self._in(gmul(e, self.ginv(r)), 0) for r in reps): reps.append(e)
                if len(reps) == 8: break
            assert len(reps) == 8
            self.reps = [(k, e) for k in (0, 1) for e in reps]
            self.lams = [1, 3, 5, 7]
        else:
            if self.kind == 'split':
                self.sqtab = np.zeros(p, bool); self.sqtab[(np.arange(p) ** 2) % p] = True
                g = next(x for x in range(2, p) if not self.sqtab[x])
                r = next(x for x in range(2, p) if (x * x + 1) % p == 0)
                for _ in range(8): r = (r - (r * r + 1) * pow(2 * r, -1, q)) % q        # Newton, then checked
                assert (r * r + 1) % q == 0; self.iota = r
                self.reps = [(k, e) for k in (0, 1) for e in (1, g)]
            else:
                a = np.arange(p * p, dtype=np.int64); aa, ab = a // p, a % p
                self.sqtab = np.zeros(p * p, bool); self.sqtab[((aa * aa - ab * ab) % p) * p + (2 * aa * ab) % p] = True
                eta = next((x, y) for x in range(p) for y in range(p) if (x, y) != (0, 0) and not self.sqtab[x * p + y])
                self.reps = [(k, e) for k in (0, 1) for e in ((1, 0), eta)]
            gg = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1) if False else None
            sq = np.zeros(p, bool); sq[(np.arange(p) ** 2) % p] = True
            self.lams = [1, next(x for x in range(2, p) if not sq[x])]

    def ginv(self, e):
        q = self.q; nn = (e[0] * e[0] + e[1] * e[1]) % q; inv = pow(nn, -1, q)
        return ((e[0] * inv) % q, (-e[1] * inv) % q)

    def _in(self, z, k):   # p = 2, a single value
        q = self.q; return bool(self.S[k][(z[0] % q) + q * (z[1] % q)])

    # lemma 'sq', vectorised.  ring 'comp' (Z/p^N) or 'inert' (Z[i]/p^N, pairs)
    def sq_comp(self, x, N):
        p = self.p; res = np.zeros(x.shape, bool); act = np.ones(x.shape, bool); cur = x.copy(); n = N
        while n > 0 and act.any():
            z = (cur % p ** n == 0) & act; res[z] = True; act &= ~z
            u = (cur % p != 0) & act; res[u] = self.sqtab[(cur[u] % p)]; act &= ~u
            if n >= 2:
                nb = (cur % (p * p) != 0) & act; act &= ~nb      # res stays False
            cur = cur // (p * p); n -= 2
        res[act] = True
        return res

    def sq_inert(self, a, b, N):
        p = self.p; res = np.zeros(a.shape, bool); act = np.ones(a.shape, bool); ca, cb = a.copy(), b.copy(); n = N
        while n > 0 and act.any():
            z = (ca % p ** n == 0) & (cb % p ** n == 0) & act; res[z] = True; act &= ~z
            u = ((ca % p != 0) | (cb % p != 0)) & act; res[u] = self.sqtab[(ca[u] % p) * p + cb[u] % p]; act &= ~u
            if n >= 2:
                nb = ((ca % (p * p) != 0) | (cb % (p * p) != 0)) & act; act &= ~nb
            ca, cb = ca // (p * p), cb // (p * p); n -= 2
        res[act] = True
        return res

    def passes(self, a, b):
        """a + b i known mod p^N (arrays): list over the local classes of the boolean 'passes the test'.
        split: returns two lists (one per component)."""
        p, q, N = self.p, self.q, self.N
        if self.kind == 'ram':
            out = []
            for k, e in self.reps:
                ei = self.ginv(e); xa = (a * ei[0] - b * ei[1]) % q; xb = (a * ei[1] + b * ei[0]) % q
                out.append(self.S[k][xa + q * xb])
            return [out]
        if self.kind == 'inert':
            out = []
            for k, e in self.reps:
                ei = self.ginv(e); xa = (a * ei[0] - b * ei[1]) % q; xb = (a * ei[1] + b * ei[0]) % q
                if k == 0: out.append(self.sq_inert(xa, xb, N))
                else: out.append((xa % p == 0) & (xb % p == 0) & self.sq_inert(xa // p, xb // p, N - 1))
            return [out]
        comps = [(a + self.iota * b) % q, (a - self.iota * b) % q]
        res = []
        for x in comps:
            out = []
            for k, e in self.reps:
                y = (x * pow(e, -1, q)) % q
                out.append(self.sq_comp(y, N) if k == 0 else ((y % p == 0) & self.sq_comp(y // p, N - 1)))
            res.append(out)
        return res

    def valuations(self, a, b):
        """odd p: the valuation (capped at N) of a + b i at each place above p (a list of arrays)."""
        p, q, N = self.p, self.q, self.N
        def vp(x):
            out = np.zeros(x.shape, np.int64)
            for j in range(1, N + 1): out += (x % p ** j == 0)
            return out
        if self.kind == 'inert': return [np.minimum(vp(a), vp(b))]
        return [vp((a + self.iota * b) % q), vp((a - self.iota * b) % q)]

    def codes(self, a, b):
        """class code per value: an int (one class), or -1 where the test passes every class of a component (wildcard);
        an assertion if a value passes several but not all (would mean N is too small)."""
        pr = self.passes(a, b); full = []
        for out in pr:
            M = np.stack(out); cnt = M.sum(0)
            assert (cnt >= 1).all(), 'a value with no class'
            bad = (cnt > 1) & (cnt < len(out))
            assert not bad.any(), 'a value with several but not all classes: exponent too small'
            c = M.argmax(0).astype(np.int64); c[cnt == len(out)] = -1
            full.append(c)
        if len(full) == 1: return full[0], len(self.reps)
        c0, c1 = full; c = c0 * 4 + c1; c[(c0 < 0) | (c1 < 0)] = -1
        return (c, c0, c1), 16

def exponent(p, F):
    if p == 2:
        w = max(vpi(gsub(gmul(A, gconj(B)), gmul(gconj(A), B))) - min(vpi(A), vpi(B)) for _, A, B in F)
        return max(4, -(-(w + 5) // 2))
    if p % 4 == 3:
        return max(vp_g(gsub(gmul(A, gconj(B)), gmul(gconj(A), B)), p) for _, A, B in F) + 1
    M = 40; q = p ** M
    r = next(x for x in range(2, p) if (x * x + 1) % p == 0)
    for _ in range(12): r = (r - (r * r + 1) * pow(2 * r, -1, q)) % q
    comp = []
    for _, A, B in F:
        for s in (1, -1):
            a = (A[0] + s * r * A[1]) % q; b = (B[0] + s * r * B[1]) % q
            assert min(vp_int(a, p), vp_int(b, p)) == 0, 'component form not primitive'
            comp.append((a, b))
    c = 0
    for (a1, b1), (a2, b2) in itertools.combinations(comp, 2):
        v = vp_int((a1 * b2 - a2 * b1) % q, p); assert v < M, 'two component forms with the same zero'
        c = max(c, v)
    return c + 1

def point_arrays(p, N):
    q = p ** N
    t = np.arange(q, dtype=np.int64); w = np.arange(0, q, p, dtype=np.int64)
    u = np.concatenate([t, np.ones(len(w), np.int64)]); v = np.concatenate([np.ones(q, np.int64), w])
    return u, v

LIMIT = 5 * 10 ** 7

def strat_points(L, F):
    """Odd p: representatives of a partition of P^1(Z/p^N) into discs (t mod p^k, or v mod p^k with v = 0 mod p, k <= N)
    on each of which every form has a constant class at every place: a disc of level k < N is kept whole only when every
    form at every place has valuation < k at its representative (then x = p^v w with v < k and w's residue fixed by the
    disc, so the class is fixed by lemma 'sq'); otherwise it is cut into its p sub-discs, down to level N, where a disc is
    a single point mod p^N.  So the set of class tuples over the representatives is the set over all points mod p^N."""
    p, q, N = L.p, L.q, L.N
    us, vs = [], []
    for chart in 'AB':
        r = np.arange(p, dtype=np.int64) if chart == 'A' else np.zeros(1, np.int64); k = 1
        while len(r):
            u, v = (r, np.ones_like(r)) if chart == 'A' else (np.ones_like(r), r)
            const = np.ones(len(r), bool)
            if k < N:
                for _, A, B in F:
                    a = (A[0] * u + B[0] * v) % q; b = (A[1] * u + B[1] * v) % q
                    for val in L.valuations(a, b): const &= val < k
            us.append(u[const]); vs.append(v[const]); r = r[~const]
            r = (r[:, None] + p ** k * np.arange(p, dtype=np.int64)[None, :]).ravel(); k += 1
    return np.concatenate(us), np.concatenate(vs)

def allowed_set(L, F, literal=False, scale=True, strat=None):
    """the set of class-code tuples of primitive points mod p^N (wildcards expanded)."""
    p, q = L.p, L.q
    if literal:
        uu, vv = np.meshgrid(np.arange(q, dtype=np.int64), np.arange(q, dtype=np.int64), indexing='ij')
        uu, vv = uu.ravel(), vv.ravel(); prim = (uu % p != 0) | (vv % p != 0); uu, vv = uu[prim], vv[prim]
        lams = [1]
    else:
        if strat is None: strat = L.kind != 'ram' and q > LIMIT
        uu, vv = strat_points(L, F) if strat else point_arrays(p, N=L.N); lams = L.lams if scale else [1]
    allowed = set()
    for lam in lams:
        cols = []; base = None
        for _, A, B in F:
            a = (A[0] * uu + B[0] * vv) % q * lam % q; b = (A[1] * uu + B[1] * vv) % q * lam % q
            c, base = L.codes(a, b)
            cols.append(c)
        allowed |= expand(cols, base)
    return allowed, base

def expand(cols, base):
    split = isinstance(cols[0], tuple)
    main = [c[0] if split else c for c in cols]
    M = np.stack(main); wild = (M < 0).any(0)
    code = np.zeros(M.shape[1], np.int64)
    for j in range(M.shape[0]): code = code * base + M[j]
    out = set(np.unique(code[~wild]).tolist())
    for idx in np.nonzero(wild)[0]:
        opts = []
        for c in cols:
            if not split: opts.append([int(c[idx])] if c[idx] >= 0 else list(range(base)))
            else:
                c0 = [int(c[1][idx])] if c[1][idx] >= 0 else range(4); c1 = [int(c[2][idx])] if c[2][idx] >= 0 else range(4)
                opts.append([x * 4 + y for x in c0 for y in c1])
        for combo in itertools.product(*opts):
            k = 0
            for x in combo: k = k * base + x
            out.add(k)
    return out

def descent(m, n, mode, pmax=200, scale=True, bad=True):
    F = forms(m, n, mode); D = dsets(m, n, mode)
    assert all(len(d) == len(set(d)) for d in D)
    shape = tuple(len(d) for d in D); alive = np.ones(shape, bool)
    deg = degenerate_points(m, n)
    degt = [tuple(global_class(ev(A, B, u, v), Dj) for (_, A, B), Dj in zip(F, D)) for u, v in deg]
    primes = sorted(set(primerange(2, pmax + 1)) | (set(bad_primes(m, n)) if bad else set()))
    hist = []; last = None
    for p in primes:
        N = exponent(p, F); assert p ** N <= LIMIT or (p > 2 and p ** (2 * N) < 2 ** 62), 'p^N = %d^%d too large' % (p, N); L = Local(p, N)
        allowed, base = allowed_set(L, F, scale=scale)
        dc = []
        for Dj in D:
            a = np.array([d[0] for d in Dj], np.int64) % L.q; b = np.array([d[1] for d in Dj], np.int64) % L.q
            c, _ = L.codes(a, b); c = c[0] if isinstance(c, tuple) else c
            assert (c >= 0).all(), 'a global class without a local class'
            dc.append(c)
        grid = np.zeros(shape, np.int64)
        for j, c in enumerate(dc):
            sh = [1] * len(shape); sh[j] = len(c); grid = grid * base + c.reshape(sh)
        before = int(alive.sum())
        alive &= np.isin(grid, np.fromiter(allowed, np.int64))
        after = int(alive.sum())
        if after < before: last = p
        hist.append((p, N, after))
        if scale: assert all(alive[t] for t in degt), 'a degenerate tuple was removed at %d: unsound' % p
    surv = [tuple(int(x) for x in idx) for idx in zip(*np.nonzero(alive))]
    return dict(D=D, shape=shape, hist=hist, last=last, surv=surv, degt=degt, F=F)

def fmt_g(z):
    a, b = z
    if b == 0: return str(a)
    if a == 0: return {1: 'i', -1: '-i'}.get(b, '%di' % b)
    return '%d%+di' % (a, b) if abs(b) != 1 else '%d%si' % (a, '+' if b > 0 else '-')

def report(m, n, mode, r):
    D = r['D']; total = math.prod(r['shape'])
    s = ['(%d,%d) %s: |D_j| = %s, %d tuples; exponents %s' % (m, n, mode, list(r['shape']), total,
         ' '.join('%d^%d' % (p, N) for p, N, _ in r['hist'] if p > 200 or N > 1))]
    ch = []; prev = total
    for p, N, a in r['hist']:
        if a != prev: ch.append('%d:%d' % (p, a)); prev = a
    s.append('  left after each prime where the count changed: %s; last change at %s' % (' '.join(ch), r['last']))
    sv = ['(%s)' % ', '.join(fmt_g(D[j][k]) for j, k in enumerate(t)) for t in r['surv']]
    s.append('  survivors (%d): %s' % (len(r['surv']), '; '.join(sv)))
    s.append('  the degenerate tuples: %s; survivors == degenerate tuples: %s' % (
        '; '.join('(%s)' % ', '.join(fmt_g(D[j][k]) for j, k in enumerate(t)) for t in r['degt']),
        sorted(r['surv']) == sorted(set(r['degt'])) and len(set(r['degt'])) == 2))
    return s

def selftest():
    out = ['local_bf.py --selftest: lemma sq against the full list of squares, and the P^1 x (Z_p*/Z_p*^2) enumeration against'
           ' a literal enumeration of every primitive pair mod p^N. Written by an AI model; not read by a person.']
    for p, N in [(3, 1), (3, 2), (3, 3), (5, 2), (5, 3), (7, 2), (11, 2), (13, 2), (7, 3), (19, 2)]:
        L = Local(p, N); q = p ** N
        if L.kind == 'split':
            x = np.arange(q, dtype=np.int64); full = np.zeros(q, bool); full[(x * x) % q] = True
            ok = (L.sq_comp(x, N) == full).all()
        else:
            a = np.arange(q * q, dtype=np.int64); xa, xb = a // q, a % q
            full = np.zeros(q * q, bool); full[((xa * xa - xb * xb) % q) * q + (2 * xa * xb) % q] = True
            ok = (L.sq_inert(xa, xb, N) == full).all()
        out.append('  lemma sq at %d^%d (%s): %s' % (p, N, L.kind, 'agrees with the list' if ok else 'DISAGREES'))
        assert ok
    tested = 0
    for (m, n) in [(195, 28), (609, 200), (861, 620), (991, 263), (820, 799)]:
        for mode in ('four', 'five'):
            F = forms(m, n, mode)
            for p in [2, 3, 5, 7, 11, 13, 17, 29]:
                N = exponent(p, F)
                if p ** (2 * N) > 3_000_000: continue
                L = Local(p, N)
                a1, _ = allowed_set(L, F); a2, _ = allowed_set(L, F, literal=True)
                tested += 1
                out.append('  (%d,%d) %s p = %d, N = %d: %d class tuples from P^1 x units, %d from every primitive pair: %s'
                           % (m, n, mode, p, N, len(a1), len(a2), 'same' if a1 == a2 else 'DIFFERENT'))
                assert a1 == a2
    # the disc partition (used where p^N > LIMIT) against the full list of points mod p^N, where both are feasible
    for (m, n) in [(195, 28), (440, 279), (861, 620)]:
        for mode in ('four', 'five'):
            F = forms(m, n, mode); ps = sorted(set(primerange(3, 201)) | set(bad_primes(m, n)) - {2}); same = 0
            for p in ps:
                N = exponent(p, F)
                if p ** N > LIMIT: continue
                L = Local(p, N); a1, _ = allowed_set(L, F, strat=True); a2, _ = allowed_set(L, F, strat=False)
                assert a1 == a2, 'disc partition differs at %d' % p; same += 1
            out.append('  (%d,%d) %s: disc partition and full list of points mod p^N give the same class tuples at all %d odd '
                       'primes tried (p <= 200 and the bad primes with p^N <= %d)' % (m, n, mode, same, LIMIT))
    # the published table of GAUSS_DESCENT.md section 3 (five forms), prime by prime
    exp = {(820, 799): [(2, 4096), (3, 1024), (5, 128), (7, 128), (11, 128), (13, 0)],
           (889, 320): [(2, 4096), (3, 1024), (5, 512), (7, 384), (11, 384), (13, 128), (17, 0)]}
    for (m, n), e in exp.items():
        r = descent(m, n, 'five', pmax=17, bad=False)   # the table's columns: the primes 2 to 17 in order, nothing else
        got = [(p, a) for p, N, a in r['hist'] if p <= e[-1][0]]
        out.append('  (%d,%d) five forms, left after 2, 3, 5, ...: %s (GAUSS_DESCENT.md section 3: %s): %s'
                   % (m, n, ' '.join(str(a) for p, a in got), ' '.join(str(a) for p, a in e), 'same' if got == e else 'DIFFERENT'))
    return out

def mutation():
    out = ['local_bf.py --mutation: the same descent WITHOUT the scaling by units of Z_p (only lam = 1). A degenerate tuple'
           ' removed means the unscaled test is unsound. Written by an AI model; not read by a person.']
    for (m, n) in NINE:
        for mode in ('four', 'five'):
            r = descent(m, n, mode, scale=False)
            lost = [t for t in set(r['degt']) if t not in r['surv']]
            out.append('  (%d,%d) %s without scaling: %d survivors; degenerate tuples removed: %d of 2'
                       % (m, n, mode, len(r['surv']), len(lost)))
    out.append('  so on these nine ratios the end result does not show the scaling: the degenerate points (1, 1), (-1, 1), '
               '(0, 1), (1, 0) need no unit. Where it does show, one prime at a time (the selftest\'s ratios and primes):')
    small = 0; tried = 0
    for (m, n) in [(195, 28), (609, 200), (861, 620), (991, 263), (820, 799)]:
        for mode in ('four', 'five'):
            F = forms(m, n, mode); lost = []
            for p in [2, 3, 5, 7, 11, 13, 17, 29]:
                N = exponent(p, F)
                if p ** (2 * N) > 3_000_000: continue
                L = Local(p, N); a1, _ = allowed_set(L, F, scale=False); a2, _ = allowed_set(L, F, literal=True)
                assert a1 <= a2; tried += 1
                if a1 != a2: lost.append('%d: %d of %d' % (p, len(a2) - len(a1), len(a2))); small += 1
            out.append('    (%d,%d) %s: class tuples of every primitive pair missing without scaling: %s'
                       % (m, n, mode, '; '.join(lost) or 'none'))
    out.append('  the unscaled allowed set is smaller than the true one at %d of %d (ratio, system, prime) tried' % (small, tried))
    return out

if __name__ == '__main__':
    import time
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    pmax = int(next((a.split('=')[1] for a in sys.argv if a.startswith('--pmax=')), 200))
    if '--selftest' in sys.argv: lines, f = selftest(), 'local_bf_selftest.txt'
    elif '--mutation' in sys.argv: lines, f = mutation(), 'local_bf_mutation.txt'
    else:
        mode = args[0]; rs = [tuple(map(int, a.split(','))) for a in args[1:]] or NINE
        lines = ['local_bf.py %s: the local step of the second descent by exhaustion of primitive pairs modulo p^N, primes up '
                 'to %d and the bad primes (of 2mn(m^2-n^2)(m^2+n^2)). Written by an AI model; not read by a person. '
                 'Experiment, not counted; tier D.' % (mode, pmax)]
        allok = True
        for m, n in rs:
            r = descent(m, n, mode, pmax); lines += report(m, n, mode, r)
            allok &= sorted(r['surv']) == sorted(set(r['degt'])) and len(set(r['degt'])) == 2
        lines.append('all ratios: exactly the two degenerate tuples survive: %s' % allok)
        f = 'local_bf_%s.txt' % mode
    s = '\n'.join(lines) + '\n'; path = os.path.join(HERE, f)
    if '--write' in sys.argv: open(path, 'w').write(s)
    else:
        sys.stdout.write(s)
        if os.path.exists(path): print('# matches' if open(path).read() == s else '# DIFFERS')
