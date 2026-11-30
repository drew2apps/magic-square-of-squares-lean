# Written by an AI model, not read by a person.
"""L12 (round 20): a second implementation of the five-class local step (step 3 of SECOND_DESCENT_CHAIN.md) for the
three twice-square ratios of NR_LEMMA.md F1, written from the prose of NR_LEMMA.md, SECOND_DESCENT.md section 2,
SECOND_DESCENT_CHAIN.md steps 2-4' and GAUSS_DESCENT.md sections 1-2 only, before reading any program of the
repository.  Experiment (tier D), not counted.  No PARI; sympy 1.14.0 only for primes and factoring.

For a ratio (m, n) with m^2 + n^2 = 2k^2 it
  1. builds the sets D_0, D_8, D_4, D_L, D_U of GAUSS_DESCENT.md section 1 (S twice a square: D_4 = {1, i});
  2. for every prime p <= PMAX and every prime of 2 m n (m^2 - n^2) k, computes the set W_p of local class patterns
     of the five forms at all places above p, over all primitive (u, v) in Z_p^2 (projective discs refined until
     every class is read off safely, then every unit scaling lambda in Z_p*/Z_p*^2); a class that is not determined
     at the depth limit is a wildcard, so W_p can only be too large;
  3. keeps the tuples of D_0 x ... x D_U whose labels match W_p at every prime, printing the count after each prime;
  4. prints the survivors, the tuples of t = 0 and t = infinity, and for each mirror quartic of NR_LEMMA.md F1 the
     class of Q at each survivor (product of the factor classes, L1 = a0, L2 = conj a0, L3 = conj a8, L4 = a8,
     L5 = i conj g4, L6 = -i g4, q+ = -gL conj gU, q- = -conj gL gU) against Q(0) and lc(Q).
usage:  python3 -I -B l12_step3.py [PMAX]          (default 200)
        python3 -I -B l12_step3.py selftest        (real-point and mutation controls)"""
import sys
import random
from itertools import product
from fractions import Fraction
from math import isqrt, gcd
from sympy import primerange, factorint

RATIOS = {(719, 161): [('q+L3L5', 0), ('q+L2L5', 'inf')],
          (991, 263): [('L1L2L3L5', 0), ('L1L3L4L6', 'inf')],
          (809, 409): [('L1L3L4L5', 0), ('L1L2L3L6', 'inf')]}


# ---- Gaussian integers as (x, y) = x + iy -------------------------------------------------------------------------
def gm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def gc(a): return (a[0], -a[1])
I = (0, 1)
ONE = (1, 0)
PI2 = (1, 1)   # 1 + i


def gpow(a, e):
    r = ONE
    for _ in range(e): r = gm(r, a)
    return r


def is_gsquare(z):
    """z = x + iy is a square in Z[i] (exact)."""
    x, y = z
    if z == (0, 0): return True
    N = x * x + y * y
    r = isqrt(N)
    if r * r != N: return False
    if (x + r) % 2: return False
    a2 = (x + r) // 2
    a = isqrt(a2)
    if a * a != a2: return False
    for s in (1, -1):
        A = s * a
        if A == 0:
            b2 = -x
            if b2 < 0: continue
            b = isqrt(b2)
            if b * b == b2 and 2 * A * b == y: return True
        elif y % (2 * A) == 0:
            b = y // (2 * A)
            if A * A - b * b == x: return True
    return False


def same_class(z, w):
    """z, w in Z[i] \\ 0 have the same class in K*/K*^2: z * conj(w) * w * w... use z*w square (w^2 a square)."""
    return is_gsquare(gm(z, w))


# ---- the five forms -----------------------------------------------------------------------------------------------
def forms(m, n, u, v):
    a0 = (m * v, n * u)                       # m v + i n u
    a8 = (n * v, m * u)                       # n v + i m u
    g4 = (u, v)                               # u + i v
    A = (m, n)                                # m + i n
    B = gm(I, (m, -n))                        # i (m - i n)
    gL = (A[0] * u - B[0] * v, A[1] * u - B[1] * v)
    gU = (A[0] * u + B[0] * v, A[1] * u + B[1] * v)
    return [a0, a8, g4, gL, gU]


def sqfree_divisors(N):
    ps = sorted(p for p, e in factorint(N).items() if p != 2)
    out = [1]
    for p in ps: out += [d * p for d in out]
    return sorted(out)


def dsets(m, n):
    S = m * m + n * n
    assert S % 2 == 0 and isqrt(S // 2) ** 2 == S // 2, 'twice-square type only'
    odd = lambda x: x // (x & -x)
    U = [ONE, I]
    D0 = [gm(w, (d, 0)) for d in sqfree_divisors(odd(m * n)) for w in U]
    D8 = list(D0)
    D4 = [ONE, I]                                   # b = 0 (v_2(S) = 1), no split prime with odd exponent in 2S
    DL = [gm(gm(w, PI2), (d, 0)) for d in sqfree_divisors(odd(m * m - n * n)) for w in U]
    DU = list(DL)
    return [D0, D8, D4, DL, DU]


def tuple_of_point(m, n, u, v, Ds):
    out = []
    for j, z in enumerate(forms(m, n, u, v)):
        hit = [d for d in Ds[j] if same_class(z, d)]
        assert len(hit) == 1, (j, z, hit)
        out.append(hit[0])
    return tuple(out)


# ---- local labels -------------------------------------------------------------------------------------------------
def vp(x, p):
    if x == 0: return 10 ** 9
    e = 0
    while x % p == 0: x //= p; e += 1
    return e


def legendre(a, p):
    a %= p
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def sqrt_m1(p, K):
    """r with r^2 = -1 mod p^K, p = 1 mod 4."""
    for g in range(2, p):
        r = pow(g, (p - 1) // 4, p)
        if r * r % p == p - 1: break
    pk = p
    for _ in range(1, K):
        pk2 = pk * p
        # Newton: r <- r - (r^2 + 1)/(2r)
        r = (r - (r * r + 1) * pow(2 * r, -1, pk2)) % pk2
        pk = pk2
    assert (r * r + 1) % (p ** K) == 0
    return r


class Local:
    """the places above p and the class label of a Gaussian integer at each, with a precision rule."""

    def __init__(self, p, K):
        self.p, self.K = p, K
        if p == 2:
            self.kind = 'ram'
            # unit squares modulo pi^5 (computed from units modulo 8 = pi^6 up to a unit)
            self.sq = sorted({self.red5(gm(z, z)) for z in product(range(8), range(8)) if (z[0] + z[1]) % 2})
        elif p % 4 == 1:
            self.kind = 'split'
            self.r = sqrt_m1(p, K)
            self.pK = p ** K
        else:
            self.kind = 'inert'

    @staticmethod
    def red5(z):
        """canonical representative of z modulo pi^5 = (4 + 4i) Z[i]:  real part in [0, 4), imaginary in [0, 8)."""
        x, y = z
        t = (x - x % 4) // 4
        return (x % 4, (y - 4 * t) % 8)

    def nplaces(self): return 2 if self.kind == 'split' else 1

    def label(self, z, k):
        """labels of z at the places above p, z known modulo p^k (k = None: exact). None = not determined."""
        p = self.p
        if self.kind == 'split':
            out = []
            for r in (self.r, -self.r):
                w = (z[0] + r * z[1]) % self.pK
                e = vp(w, p)
                if k is not None and e >= k: out.append(None); continue
                assert e < self.K
                out.append((e % 2, legendre(w // p ** e, p)))
            return tuple(out)
        if self.kind == 'inert':
            e = min(vp(z[0], p), vp(z[1], p))
            if k is not None and e >= k: return (None,)
            x, y = z[0] // p ** e, z[1] // p ** e
            return ((e % 2, legendre(x * x + y * y, p)),)
        # p = 2, the place 1 + i
        N = z[0] ** 2 + z[1] ** 2
        e = vp(N, 2)                                   # v_pi(z) = v_2(N z)
        if k is not None and e + 5 > 2 * k: return (None,)
        w = z
        for _ in range(e): w = ((w[0] + w[1]) // 2, (w[1] - w[0]) // 2)   # divide by 1 + i
        lab = min(self.red5(gm(w, s)) for s in self.sq)
        return ((e % 2, lab),)

    def unit_scalings(self):
        p = self.p
        if p == 2: return [1, 3, 5, 7]
        g = next(a for a in range(2, p) if legendre(a, p) == -1)
        return [1, g]


def local_patterns(m, n, L, depth):
    """W_p: the set of label patterns (one tuple of per-place labels per form, None = wildcard)."""
    p = L.p
    pats = set()
    stack = [(j, 1, 'u', 1) for j in range(p)] + [(0, 1, 'v', 1)]  # (rep, fixed coord, which is free, level)
    nodes = 0
    while stack:
        rep, _, free, k = stack.pop()
        nodes += 1
        u, v = (rep, 1) if free == 'u' else (1, rep)
        vals = forms(m, n, u, v)
        labs = [L.label(z, k) for z in vals]
        undet = any(x is None for lab in labs for x in lab)
        if undet and k < depth:
            for j in range(p): stack.append((rep + j * p ** k, 1, free, k + 1))
            continue
        for lam in L.unit_scalings():
            lv = [L.label((lam * z[0], lam * z[1]), k) for z in vals]
            # a wildcard stays a wildcard (the place was undetermined before scaling, scaling by a unit keeps that)
            lv = [tuple(None if a is None else b for a, b in zip(l0, l1)) for l0, l1 in zip(labs, lv)]
            pats.add(tuple(lv))
    return pats, nodes


def step3(m, n, PMAX=200, verbose=True, tuples=None, Ds=None):
    S = m * m + n * n
    k2 = isqrt(S // 2)
    Ds = Ds or dsets(m, n)
    if tuples is None: tuples = list(product(*Ds))
    bad = sorted(set(factorint(2 * m * n * (m * m - n * n) * k2)))
    primes = sorted(set(primerange(2, PMAX + 1)) | set(bad))
    if verbose: print('ratio (%d,%d): S = 2*%d^2, |D_j| = %s, start %d tuples' % (m, n, k2, [len(D) for D in Ds], len(tuples)))
    trail = []
    last = None
    for p in primes:
        depth = 22 if p == 2 else (8 if p < 50 else 5)
        K = depth + 3
        L = Local(p, K)
        pats, nodes = local_patterns(m, n, L, depth)
        # expand wildcards per form over the labels that the D_j actually take
        labD = [{d: L.label(d, None) for d in D} for D in Ds]
        allowed = set()
        for pat in pats:
            choices = []
            for j in range(5):
                cj = sorted({labD[j][d] for d in Ds[j] if all(a is None or a == b for a, b in zip(pat[j], labD[j][d]))})
                choices.append(cj)
            for c in product(*choices): allowed.add(c)
        before = len(tuples)
        tuples = [t for t in tuples if tuple(labD[j][t[j]] for j in range(5)) in allowed]
        if len(tuples) != before: last = p
        trail.append((p, len(tuples), len(pats), nodes))
    if verbose:
        print('  after each prime where the count changed: ' +
              ', '.join('%d: %d' % (p, c) for i, (p, c, _, _) in enumerate(trail) if i == 0 or c != trail[i - 1][1]))
        print('  primes used: %d (all p <= %d and the bad primes %s); prime of last change %s; left %d'
              % (len(primes), PMAX, [q for q in bad if q > PMAX], last, len(tuples)))
    return tuples, last, trail


# ---- quartics -----------------------------------------------------------------------------------------------------
def factor_class(name, tup):
    """class of the homogeneous factor in terms of the tuple (d0, d8, d4, dL, dU): unit times form or conjugate."""
    d0, d8, d4, dL, dU = tup
    mI = (0, -1)
    return {'L1': d0, 'L2': gc(d0), 'L3': gc(d8), 'L4': d8,
            'L5': gm(I, gc(d4)), 'L6': gm(mI, d4),
            'q+': gm((-1, 0), gm(dL, gc(dU))), 'q-': gm((-1, 0), gm(gc(dL), dU))}[name]


def split_name(Q):
    out, i = [], 0
    while i < len(Q):
        if Q[i] == 'q': out.append(Q[i:i + 2]); i += 2
        else: out.append(Q[i:i + 2]); i += 2
    return out


def lin_poly(m, n, name):
    """coefficients (c0, c1, c2) in s, lowest first, of the factor (SECOND_DESCENT.md section 2)."""
    S, D = m * m + n * n, m * m - n * n
    return {'L1': (m, -n, 0), 'L2': (m, n, 0), 'L3': (n, m, 0), 'L4': (n, -m, 0), 'L5': (1, -1, 0),
            'L6': (1, 1, 0), 'q+': (S, -2 * D, S), 'q-': (S, 2 * D, S)}[name]


def sqfree_rat(x):
    """the squarefree integer d with x in d * Q*^2 (x a non-zero rational)."""
    x = Fraction(x)
    N = x.numerator * x.denominator
    s = -1 if N < 0 else 1
    d = 1
    for p, e in factorint(abs(N)).items():
        if e % 2: d *= p
    return s * d


def quartic_report(m, n, Q, tup):
    fs = split_name(Q)
    cl = ONE
    for f in fs: cl = gm(cl, factor_class(f, tup))
    c0 = 1; lc = 1
    for f in fs:
        P = lin_poly(m, n, f)
        c0 *= P[0]
        lc *= P[2] if f.startswith('q') else P[1]
    return cl, c0, lc


def report(m, n, PMAX):
    Ds = dsets(m, n)
    surv, last, trail = step3(m, n, PMAX, Ds=Ds)
    t0 = tuple_of_point(m, n, 0, 1, Ds)
    tinf = tuple_of_point(m, n, 1, 0, Ds)
    show = lambda t: '(' + ', '.join('%d%+di' % z for z in t) + ')'
    print('  tau0   (t = 0)   = %s  %s' % (show(t0), 'survives' if t0 in surv else 'REMOVED'))
    print('  tauinf (t = inf) = %s  %s' % (show(tinf), 'survives' if tinf in surv else 'REMOVED'))
    others = [t for t in surv if t not in (t0, tinf)]
    print('  survivors other than tau0, tauinf: %d' % len(others))
    for t in others: print('    ' + show(t))
    for Q, case in RATIOS[(m, n)]:
        for name, tt in (('tau0', t0), ('tauinf', tinf)):
            cl, c0, lc = quartic_report(m, n, Q, tt)
            ok0 = same_class(cl, (c0, 0)); okinf = same_class(cl, (lc, 0))
            assert cl[1] == 0, 'class of Q not rational'
            print('  %-9s at %-6s: class of Q = %d (squarefree); Q(0) = %d (same: %s), lc(Q) = %d (same: %s)'
                  % (Q, name, sqfree_rat(cl[0]), c0, ok0, lc, okinf))
        cval = c0 if case == 0 else lc
        print('  %-9s case %-3s: d * Q(%s) in +-Q*^2 for d = +-%d' % (Q, case, case, abs(sqfree_rat(cval))))
    ok = sorted(surv) == sorted({t0, tinf}) and t0 != tinf
    print('  RESULT (%d,%d): %s' % (m, n, 'only the two degenerate tuples survive' if ok else 'DIFFERENCE'))
    return ok


def selftest():
    """(a) W_p contains the pattern of every primitive integer point tested (exact labels, with unit scaling);
    (b) a planted real point (u0, v0) is never removed: its own tuple, with the sets D_j widened to contain it;
    (c) mutations of a degenerate tuple (one class changed to another member of D_j) are removed."""
    rnd = random.Random(20261130)
    bad = 0
    for (m, n) in RATIOS:
        for p in (2, 3, 5, 7, 13, 17, 37, 41):
            depth = 22 if p == 2 else 8
            L = Local(p, depth + 3)
            pats, _ = local_patterns(m, n, L, depth)
            for _ in range(300):
                while True:
                    u, v = rnd.randrange(-10 ** 6, 10 ** 6), rnd.randrange(-10 ** 6, 10 ** 6)
                    if rnd.random() < 0.3: u *= p ** rnd.randrange(1, 6)
                    if gcd(u, v) == 1: break
                lab = tuple(L.label(z, None) for z in forms(m, n, u, v))
                if not any(all(all(a is None or a == b for a, b in zip(pj, lj)) for pj, lj in zip(pat, lab))
                           for pat in pats):
                    bad += 1; print('MISSING pattern', m, n, p, u, v)
    print('selftest (a): 3 ratios x 8 primes x 300 primitive integer points: %d missing' % bad)
    # (c) mutations
    removed = 0; mtried = 0
    for (m, n) in RATIOS:
        Ds = dsets(m, n)
        t0 = tuple_of_point(m, n, 0, 1, Ds)
        muts = []
        for j in range(5):
            for d in Ds[j]:
                if d != t0[j]:
                    muts.append(t0[:j] + (d,) + t0[j + 1:])
        rnd.shuffle(muts)
        for mt in muts[:6]:
            mtried += 1
            surv, _, _ = step3(m, n, 200, verbose=False, tuples=[mt], Ds=Ds)
            removed += not surv
    print('selftest (c): %d mutated degenerate tuples, %d removed' % (mtried, removed))
    # (b) planted real points: twisted systems with a solution
    kept = 0; tried = 0
    for _ in range(4):
        m0, n0 = rnd.choice(list(RATIOS))
        while True:
            u0, v0 = rnd.randrange(2, 400), rnd.randrange(2, 400)
            if gcd(u0, v0) == 1: break
        tried += 1
        # the tuple of (u0, v0), with each D_j widened by that class (a set that contains the planted class)
        Ds = dsets(m0, n0)
        vals = forms(m0, n0, u0, v0)
        tup = tuple(squarefree_gauss(z) for z in vals)
        surv, _, _ = step3(m0, n0, 200, verbose=False, tuples=[tup], Ds=[D + [tup[j]] for j, D in enumerate(Ds)])
        kept += len(surv) == 1
    print('selftest (b): %d planted points, %d kept' % (tried, kept))
    return bad == 0 and kept == tried and removed == mtried


def squarefree_gauss(z):
    """a squarefree representative of the class of z: z divided by the square of its largest square divisor."""
    from sympy import factorint as fi
    # factor N(z) and peel Gaussian primes
    w = z; sq = ONE
    N = z[0] ** 2 + z[1] ** 2
    for p, e in fi(N).items():
        if p == 2: pis = [PI2]
        elif p % 4 == 3: pis = [(p, 0)]
        else:
            a = next(a for a in range(1, isqrt(p) + 1) if isqrt(p - a * a) ** 2 == p - a * a)
            b = isqrt(p - a * a); pis = [(a, b), (a, -b)]
        for q in pis:
            Nq = q[0] ** 2 + q[1] ** 2
            q2 = gm(q, q); Nq2 = Nq * Nq
            while True:
                t = gm(w, gc(q2))
                if t[0] % Nq2 or t[1] % Nq2: break
                w = (t[0] // Nq2, t[1] // Nq2)
    return w


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'selftest':
        sys.exit(0 if selftest() else 1)
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    allok = True
    for (m, n) in RATIOS: allok &= report(m, n, PMAX)
    sys.exit(0 if allok else 1)
