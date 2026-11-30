"""Written by an AI model, not read by a person.

7H-D helper: 2-descent on the Jacobian of an ODD-degree hyperelliptic curve y^2 = f(x) over Q (after
Schaefer 1995 / Stoll 2001, "Implementing 2-descent for Jacobians of hyperelliptic curves", Acta Arith. 98,
odd-degree case only: there the map "x - T": J(Q)/2J(Q) -> L^*/L^*2, L = Q[T]/(f), is injective and the
2-Selmer group is the set of classes of norm a square, unramified outside S, lying in the local image at each p
in S and at infinity).  Uses PARI through cypari2 (bnfinit, bnfsunit, idealstar, ideallog, factorpadic).
No Sage.  Library file: it is imported by the 7H-D-*.py scripts (which add this folder to sys.path).

What the function returns is a COMPUTED dimension of Sel^2(J/Q); it is a theorem only as far as this code and PARI
are right (see the controls in 7H-D-controls.py).  Assumptions that are used and not proved here:
 (a) Stoll 2001, Lemma 4.5 / Cor. 4.7 as I remember it (the paper was not re-read; the code can also be run with
     all primes dividing the discriminant, `all_bad=True`): for odd p with p^2 not dividing disc(f) (f monic
     integral) the local image is the unramified subgroup, so S = {2} + {p : p^2 | disc f};
 (b) dim J(Q_p)/2J(Q_p) = dim J(Q_p)[2] + g*[p = 2], and dim J(R)/2J(R) = dim J(R)[2] - g; the local image is
     accepted as complete when the sampled points reach this dimension (so it is never too large; the code
     raises an error if the dimension is not reached or is exceeded);
 (c) bnfinit results are certified by bnfcertify when `certify=True` (otherwise GRH).
"""
import itertools
import random
from fractions import Fraction

import cypari2

pari = cypari2.Pari(size=256 * 10**6, sizemax=3000 * 10**6)


# ---------------- GF(2) linear algebra on Python ints (bit vectors) ----------------
def gf2_rank(rows):
    rows = list(rows)
    r = 0
    basis = []
    for v in rows:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            r += 1
    return r


def gf2_reduce(basis_ech, v):
    for b in basis_ech:
        v = min(v, v ^ b)
    return v


def gf2_echelon(rows):
    basis = []
    for v in rows:
        v = gf2_reduce(basis, v)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return basis


def gf2_kernel(vectors, nbits):
    """vectors: list of ints (images of basis elements e_0..e_{n-1}); returns basis (as ints over n bits) of the
    kernel of the map e_j -> vectors[j]."""
    n = len(vectors)
    aug = [(vectors[j] << n) | (1 << j) for j in range(n)]
    # eliminate on the high part
    basis = []
    ker = []
    for v in aug:
        for b in basis:
            if (v ^ b) >> n < v >> n:
                v ^= b
        if v >> n:
            # keep basis reduced w.r.t. leading bits
            basis.append(v)
            basis.sort(reverse=True)
        else:
            ker.append(v & ((1 << n) - 1))
    return ker


# ---------------- helpers ----------------
def is_padic_square(r, p):
    """r a nonzero Fraction/int; is r a square in Q_p ?"""
    r = Fraction(r)
    if r == 0:
        return False
    n, d = r.numerator, r.denominator
    v = 0
    m = n * d  # same square class as n/d
    while m % p == 0:
        m //= p
        v += 1
    if v % 2:
        return False
    if p == 2:
        return m % 8 == 1
    return pow(m % p, (p - 1) // 2, p) == 1


class Component:
    """One factor field L_i = Q[x]/(g), g = polredbest of a factor of f; theta = image of x."""

    def __init__(self, fi, certify):
        self.fi = fi
        res = pari.polredbest(fi, 1)
        self.g = res[0]
        self.theta = res[1]  # Mod(.., g): a root of fi
        self.deg = int(pari.poldegree(fi))
        self.bnf = pari.bnfinit(self.g, 1)
        self.certified = False
        if certify:
            self.certified = (int(pari.bnfcertify(self.bnf)) == 1)
        self.nf = self.bnf.bnf_get_nf() if hasattr(self.bnf, 'bnf_get_nf') else pari('(b)->b.nf')(self.bnf)
        self.cyc = [int(c) for c in pari('(b)->b.cyc')(self.bnf)]
        self.disc = pari('(b)->b.disc')(self.bnf)
        self.sign = [int(c) for c in pari('(b)->b.sign')(self.bnf)]

    def elt_of_poly(self, a):
        """a: PARI polynomial in x (rational coefficients); returns a(theta) as polmod mod g."""
        return pari.subst(a, 'x', self.theta)


class LocalPlace:
    """A prime ideal P of a component above p, with the map L_P^*/L_P^*2 -> F_2^n."""

    def __init__(self, comp, P, others, p):
        self.comp, self.P, self.p = comp, P, p
        nf = comp.nf
        self.e = int(pari('(P)->P.e')(P))
        self.f = int(pari('(P)->P.f')(P))
        m = 2 * self.e + 1 if p == 2 else 1
        self.bid = pari.idealstar(nf, pari.idealpow(nf, P, m), 1)
        self.cyc = [int(c) for c in pari('(b)->b.cyc')(self.bid)]
        self.even = [j for j, c in enumerate(self.cyc) if c % 2 == 0]
        expected = (2 + self.e * self.f) if p == 2 else 2
        self.dim = 1 + len(self.even)
        if self.dim != expected:
            raise RuntimeError("local square-class dimension %d != expected %d" % (self.dim, expected))
        # uniformizer at P, unit at P vanishing at the other primes above p
        fa_rows = [[P, 1]] + [[Q, 1] for Q in others]
        fa = pari.matrix(len(fa_rows), 2, [z for row in fa_rows for z in row])
        self.rho = pari.idealchinese(nf, fa, [1] + [0] * len(others))
        fa2_rows = [[P, 2]] + [[Q, 1] for Q in others]
        fa2 = pari.matrix(len(fa2_rows), 2, [z for row in fa2_rows for z in row])
        unif = pari('(P)->P.gen[2]')(P)
        if int(pari.nfeltval(nf, unif, P)) != 1:
            unif = pari.nfeltadd(nf, unif, p)
        if int(pari.nfeltval(nf, unif, P)) != 1:
            raise RuntimeError("no uniformizer")
        self.unif = unif
        self.others = others

    def image(self, z):
        """z: nonzero element of the field (polmod). Returns list of bits (length self.dim)."""
        nf = self.comp.nf
        v = int(pari.nfeltval(nf, z, self.P))
        zz = pari.nfeltmul(nf, z, pari.nfeltpow(nf, self.unif, -v)) if v else pari.nfalgtobasis(nf, z)
        # make integral at the other primes above p
        N = 0
        for Q in self.others:
            w = int(pari.nfeltval(nf, zz, Q))
            if w < 0:
                N = max(N, (-w + 1) // 2)
        if N:
            zz = pari.nfeltmul(nf, zz, pari.nfeltpow(nf, self.rho, 2 * N))
        d = pari.denominator(pari.content(zz))
        # d is prime to p now; multiply by d^2 (a square)
        if int(d) % self.p == 0:
            raise RuntimeError("denominator not prime to p")
        zz = pari.nfeltmul(nf, zz, d * d)
        lg = pari.ideallog(nf, zz, self.bid)
        return [v % 2] + [int(lg[j]) % 2 for j in self.even]


class Descent:
    def __init__(self, f, certify=True, all_bad=False, verbose=True, seed=1, extra_S=()):
        """f: PARI polynomial in x, odd degree, squarefree, integer coefficients."""
        self.log = []
        self.verbose = verbose
        f = pari(f)
        n = int(pari.poldegree(f))
        assert n % 2 == 1
        c = pari.polcoef(f, n)
        self.xsign = 1
        if c < 0:  # x -> -x makes the leading coefficient positive
            f = pari.subst(f, 'x', -pari('x'))
            c = pari.polcoef(f, n)
            self.xsign = -1
        # monic integral model: f1(x) = c^(n-1) f(x/c)
        # smallest c1 | c such that lam^2 f(x/c1) is monic integral for some rational lam
        f1 = None
        for c1 in [int(d) for d in pari.divisors(c)]:
            lead = c / pari(c1) ** n
            if not pari.issquare(lead):
                continue
            cand = pari.subst(f, 'x', pari('x') / c1) / lead
            if int(pari.denominator(pari.content(cand))) == 1:
                f1, c = cand, pari(c1)
                break
        assert f1 is not None
        assert int(pari.polcoef(f1, n)) == 1 and int(pari.denominator(pari.content(f1))) == 1
        self.f, self.f1, self.c, self.n, self.g = f, f1, c, n, (n - 1) // 2
        disc = pari.poldisc(f1)
        assert disc != 0
        fa = pari.factor(disc)
        self.disc_fact = [(int(fa[i, 0]), int(fa[i, 1])) for i in range(fa.nrows())]
        S = {2}
        for p, e in self.disc_fact:
            if p > 0 and p != 2 and (e >= 2 or all_bad):
                S.add(p)
        S |= set(extra_S)
        self.S = sorted(S)
        facs = pari.factor(f1)
        self.comps = [Component(facs[i, 0], certify) for i in range(facs.nrows())]
        self.say("model y^2 = %s" % f1)
        self.say("disc = %s ; S = %s" % (self.disc_fact, self.S))
        for C in self.comps:
            self.say("field: %s  sign %s  disc %s  class group %s  certified %s" % (
                C.g, C.sign, pari.factor(C.disc), C.cyc, C.certified))
        self.rng = random.Random(seed)
        self._global()
        self._local()
        self._selmer()

    def say(self, s):
        self.log.append(s)
        if self.verbose:
            print(s, flush=True)

    # ---- global generators of L(T,2) ----
    def _global(self):
        self.gens = []  # list of (component index, element)
        self.T = []  # per component: list of primes
        self.extra = []  # per component: primes not above S
        for ci, C in enumerate(self.comps):
            nf = C.nf
            T = []
            for p in self.S:
                T += list(pari.idealprimedec(nf, p))
            extra = []
            q = 2
            while True:
                sun = pari.bnfsunit(C.bnf, T + extra)
                scyc = [int(z) for z in sun[4][1]]
                if all(z % 2 for z in scyc):
                    break
                # add primes above the next rational prime not in S
                q = int(pari.nextprime(q + 1))
                while q in self.S:
                    q = int(pari.nextprime(q + 1))
                extra += list(pari.idealprimedec(nf, q))
            self.T.append(T)
            self.extra.append(extra)
            tu = pari('(b)->b.tu[2]')(C.bnf)
            fu = list(pari('(b)->b.fu')(C.bnf))
            su = list(sun[0])
            for z in [tu] + fu + su:
                self.gens.append((ci, pari.nfbasistoalg(nf, z)))
            self.say("  component %d: %d units+torsion, %d S-unit generators, %d primes above S, %d extra primes" % (
                ci, 1 + len(fu), len(su), len(T), len(extra)))
        self.ngen = len(self.gens)
        # conditions: even valuation at extra primes; norm a square
        conds = [0] * self.ngen
        nb = 0
        for ci, C in enumerate(self.comps):
            for Q in self.extra[ci]:
                for j, (cj, z) in enumerate(self.gens):
                    if cj == ci and int(pari.nfeltval(C.nf, z, Q)) % 2:
                        conds[j] |= 1 << nb
                nb += 1
        norms = [Fraction(int(pari.numerator(pari.norm(z))), int(pari.denominator(pari.norm(z))))
                 for (cj, z) in self.gens]
        primes = set()
        for r in norms:
            for part in (abs(r.numerator), r.denominator):
                fa = pari.factor(part)
                for i in range(fa.nrows()):
                    primes.add(int(fa[i, 0]))
        for j, r in enumerate(norms):
            if r < 0:
                conds[j] |= 1 << nb
        nb += 1
        for p in sorted(primes):
            for j, r in enumerate(norms):
                v = 0
                m = abs(r.numerator) * r.denominator
                while m % p == 0:
                    m //= p
                    v += 1
                if v % 2:
                    conds[j] |= 1 << nb
            nb += 1
        self.H = gf2_kernel(conds, nb)  # basis of {norm square, unramified outside S} as bit vectors on gens
        self.say("  dim L(S,2) candidates: %d generators; kernel of norm and of extra valuations: dim %d" % (
            self.ngen, len(self.H)))

    def elt_tuple_image(self, places, elts):
        """elts: list (per component) of field elements; places: list of LocalPlace; returns int bit vector."""
        bits = []
        for pl in places:
            ci = self.comps.index(pl.comp)
            bits += pl.image(elts[ci])
        v = 0
        for i, b in enumerate(bits):
            if b:
                v |= 1 << i
        return v

    def x_minus_T(self, a):
        """a: monic PARI polynomial in x (the x-coordinates of an effective divisor of degree d, coprime to f1);
        returns the tuple ((-1)^d a(theta_i))_i."""
        d = int(pari.poldegree(a))
        return [((-1) ** d) * C.elt_of_poly(a) for C in self.comps]

    def two_torsion_images(self):
        out = []
        if len(self.comps) < 2:
            return out
        for i, C in enumerate(self.comps):
            fi = C.fi
            h = self.f1 / fi
            di, dh = int(pari.poldegree(fi)), int(pari.poldegree(h))
            a = ((-1) ** di) * fi + ((-1) ** dh) * h
            out.append([D.elt_of_poly(a) for D in self.comps])
        return out

    # ---- local images ----
    def _local(self):
        self.places = {}
        self.local_image = {}
        self.local_info = {}
        f1 = self.f1
        coeffs = [int(pari.polcoef(f1, i)) for i in range(self.n + 1)]

        def fval(x0):
            x0 = Fraction(x0)
            s = Fraction(0)
            for cc in reversed(coeffs):
                s = s * x0 + cc
            return s

        self.fval = fval
        tt = self.two_torsion_images()
        for p in self.S:
            pls = []
            for C in self.comps:
                prs = list(pari.idealprimedec(C.nf, p))
                for P in prs:
                    pls.append(LocalPlace(C, P, [Q for Q in prs if Q != P], p))
            self.places[p] = pls
            rp = len(pls)
            expected = rp - 1 + (self.g if p == 2 else 0)
            imgs = [self.elt_tuple_image(pls, t) for t in tt]
            basis = gf2_echelon(imgs)
            # local 2-torsion: f1 = fa * h over Q_p; class of (roots of fa) - deg(fa)*infinity is
            # (-1)^deg(fa) fa(T) + (-1)^deg(h) h(T).  The p-adic factors are truncated at two precisions and
            # the two images must agree (the square class is locally constant).
            nloc = 0
            loc_imgs = []
            for prec in (200, 300):
                fp = pari.factorpadic(f1, p, prec)
                cur = []
                if fp.nrows() > 1:
                    lifted = [pari.lift(fp[i, 0]) for i in range(fp.nrows())]
                    for i in range(fp.nrows()):
                        fa = lifted[i]
                        hh = pari(1)
                        for j2 in range(fp.nrows()):
                            if j2 != i:
                                hh = hh * lifted[j2]
                        da, dh = int(pari.poldegree(fa)), int(pari.poldegree(hh))
                        a = ((-1) ** da) * fa + ((-1) ** dh) * hh
                        cur.append(self.elt_tuple_image(pls, [D.elt_of_poly(a) for D in self.comps]))
                loc_imgs.append(cur)
            if sorted(loc_imgs[0]) != sorted(loc_imgs[1]):
                raise RuntimeError("local 2-torsion images unstable at %d" % p)
            for v in loc_imgs[0]:
                if gf2_reduce(basis, v):
                    basis = gf2_echelon(basis + [v])
                    nloc += 1
            nrat = ndeg = 0
            # rational points x0 = n / p^j
            cands = []
            for j in range(-14, 9):
                for nn in range(-60, 61):
                    if nn % p == 0 and not (j == 0 and nn == 0):
                        continue
                    cands.append(Fraction(nn) * Fraction(p) ** (-j))
            for x0 in cands:
                if len(basis) >= expected:
                    break
                y2 = fval(x0)
                if y2 != 0 and is_padic_square(y2, p):
                    a = pari('x') - pari(str(x0))
                    v = self.elt_tuple_image(pls, self.x_minus_T(a))
                    if gf2_reduce(basis, v):
                        basis = gf2_echelon(basis + [v])
                        nrat += 1
            # higher degree divisors, first systematically: theta in a fixed extension K_v of Q_p of degree 2 or
            # 3 (given as a number field with one prime above p), f1(theta) a square in K_v
            for (m, K) in self._local_fields(p):
                if len(basis) >= expected:
                    break
                d = int(pari.poldegree(m))
                if d > self.g:
                    continue
                count = 0
                z = pari.Mod(pari('x'), m)
                while len(basis) < expected and count < 400:
                    count += 1
                    j = self.rng.randint(-12, 8)
                    th = sum(self.rng.randint(-9, 9) * z ** i for i in range(d)) * pari(p) ** j
                    a = pari.charpoly(th, 'x')
                    if pari.poldegree(pari.gcd(a, pari.deriv(a))) > 0 or pari.poldegree(pari.gcd(a, f1)) > 0:
                        continue
                    val = pari.subst(pari.lift(f1), 'x', th)
                    if any(K.image(val)):
                        continue
                    v = self.elt_tuple_image(pls, self.x_minus_T(a))
                    if gf2_reduce(basis, v):
                        basis = gf2_echelon(basis + [v])
                        ndeg += 1
            # then random polynomials (fallback)
            tries = 0
            d = 2
            while len(basis) < expected and tries < 6000:
                tries += 1
                d = 2 + (tries % max(1, self.g - 1)) if self.g >= 2 else 2
                # roots of p-adic valuation about lam (lam in (1/2)Z or (1/3)Z, both signs)
                den = self.rng.choice([1, 1, 2, 3])
                lam = Fraction(self.rng.randint(-14 * den, 8 * den), den)
                cs = []
                for i in range(d):
                    ex = lam * (d - i)
                    ex = -((-ex.numerator) // ex.denominator)  # ceiling
                    cs.append(Fraction(self.rng.randint(-40, 40)) * Fraction(p) ** ex)
                a = pari('x') ** d
                for i, cc in enumerate(cs):
                    a = a + pari(str(cc)) * pari('x') ** i
                if not self._divisor_ok(a, p):
                    continue
                v = self.elt_tuple_image(pls, self.x_minus_T(a))
                if gf2_reduce(basis, v):
                    basis = gf2_echelon(basis + [v])
                    ndeg += 1
            if len(basis) != expected:
                raise RuntimeError("local image at %d has dimension %d, expected %d" % (p, len(basis), expected))
            self.local_image[p] = basis
            self.local_info[p] = (rp, sum(pl.dim for pl in pls), expected, nloc, nrat, ndeg)
            self.say("  p = %d: %d places, dim of prod L_v^*/L_v^*2 = %d, local image dim %d "
                     "(independent classes: from Q_p-rational 2-torsion %d, from Q_p-points %d, from "
                     "higher-degree divisors %d)" % (
                         p, rp, sum(pl.dim for pl in pls), expected, nloc, nrat, ndeg))
        # real place
        self.real_roots = []
        for C in self.comps:
            self.real_roots.append(int(C.sign[0]))
        r1 = sum(self.real_roots)
        expected = (r1 - 1) // 2
        rr = sorted(float(z) for z in pari.polrootsreal(f1))
        assert len(rr) == r1
        basis = []
        pts = []
        for i in range(0, r1 - 1, 2):
            mid = Fraction((rr[i] + rr[i + 1]) / 2).limit_denominator(10**6)
            assert rr[i] < mid < rr[i + 1] and fval(mid) > 0
            pts.append(mid)
        for x0 in pts:
            v = self.real_image(self.x_minus_T(pari('x') - pari(str(x0))))
            basis = gf2_echelon(basis + [v])
        if len(basis) != expected:
            raise RuntimeError("real image dim %d expected %d" % (len(basis), expected))
        self.local_image['inf'] = basis
        self.say("  infinity: %d real roots, local image dim %d" % (r1, expected))

    def _local_fields(self, p):
        """Number fields with exactly one prime above p, covering the extensions of Q_p of degree 2 (all of
        them) and of degree 3 (unramified and x^3 - p; for p = 2 and p = 2 mod 3 these are all cubic extensions,
        otherwise the random fallback is relied on)."""
        out = []
        if p == 2:
            quad = [-1, 2, -2, 3, 5, 6, -6]
        else:
            u = 2
            while pow(u, (p - 1) // 2, p) == 1:
                u += 1
            quad = [u, p, p * u]
        polys = ['x^2 - (%d)' % dd for dd in quad]
        for c in range(1, 4 * p):
            cand = 'x^3 - x - %d' % c
            if pari.polisirreducible(pari.Mod(1, p) * pari(cand)):
                polys.append(cand)
                break
        polys.append('x^3 - %d' % p)

        class _C:
            pass
        for ps in polys:
            m = pari(ps)
            C = _C()
            C.nf = pari.nfinit(m)
            prs = list(pari.idealprimedec(C.nf, p))
            if len(prs) != 1:
                continue
            out.append((m, LocalPlace(C, prs[0], [], p)))
        return out

    def real_image(self, elts):
        bits = []
        for ci, C in enumerate(self.comps):
            if C.sign[0]:
                sg = pari.nfeltsign(C.nf, elts[ci])
                bits += [1 if int(s) < 0 else 0 for s in sg]
        v = 0
        for i, b in enumerate(bits):
            if b:
                v |= 1 << i
        return v

    def _divisor_ok(self, a, p):
        """a monic in Q[x] of degree d: irreducible over Q_p, coprime to f1, and f1(root) a square in Q_p[x]/(a)."""
        d = int(pari.poldegree(a))
        if pari.poldegree(pari.gcd(a, self.f1)) > 0:
            return False
        prec = 300
        try:
            den = pari.denominator(pari.content(a))
            fa = pari.factorpadic(a * den, p, prec)
            if fa.nrows() != 1 or int(fa[0, 1]) != 1:
                return False
            R = pari.polresultant(a, pari('y^2') - self.f1, 'x')
            R = R * pari.denominator(pari.content(R))
            if pari.poldisc(R) == 0:
                return False
            if int(pari.valuation(pari.poldisc(R), p)) > prec // 2:
                return False
            fr = pari.factorpadic(R, p, prec)
        except cypari2.PariError:
            return False
        degs = sorted(int(pari.poldegree(fr[i, 0])) * int(fr[i, 1]) for i in range(fr.nrows()))
        return degs == [d, d]

    # ---- Selmer group ----
    def _selmer(self):
        H = self.H
        # image of each basis vector h of H at each place
        keys = list(self.S) + ['inf']
        cur = list(H)
        for key in keys:
            imgs = []
            for h in cur:
                elts = self.vector_to_elements(h)
                if key == 'inf':
                    v = self.real_image(elts)
                else:
                    v = self.elt_tuple_image(self.places[key], elts)
                imgs.append(gf2_reduce(self.local_image[key], v))
            # kernel of cur -> M_p / I_p
            nb = max([v.bit_length() for v in imgs] + [1])
            ker = gf2_kernel(imgs, nb)
            new = []
            for kv in ker:
                acc = 0
                for j in range(len(cur)):
                    if (kv >> j) & 1:
                        acc ^= cur[j]
                new.append(acc)
            self.say("  after local condition at %s: dim %d" % (key, len(new)))
            cur = new
        self.selmer = cur
        self.dim_sel = len(cur)
        self.dim_2tors = len(self.comps) - 1
        self.rank_bound = self.dim_sel - self.dim_2tors
        self.say("dim Sel^2 = %d, dim J(Q)[2] = %d, rank bound = %d" % (self.dim_sel, self.dim_2tors, self.rank_bound))

    def vector_to_elements(self, h):
        elts = [pari.Mod(1, C.g) for C in self.comps]
        for j, (cj, z) in enumerate(self.gens):
            if (h >> j) & 1:
                elts[cj] = elts[cj] * z
        return elts

    # ---- images of global points: independence in J(Q)/2J(Q) ----
    def global_point_class(self, a):
        """a: monic polynomial with rational coefficients describing a Q-rational effective divisor (coprime to
        f1) on the monic model.  Returns a tuple of invariants (bit vector over all places in S and infinity)."""
        return self.tuple_class(self.x_minus_T(a))

    def tuple_class(self, elts):
        """elts: one nonzero element per component; its image in prod over S and infinity, as a bit vector."""
        v = 0
        sh = 0
        for key in list(self.S) + ['inf']:
            if key == 'inf':
                w = self.real_image(elts)
                width = sum(self.real_roots)
            else:
                w = self.elt_tuple_image(self.places[key], elts)
                width = sum(pl.dim for pl in self.places[key])
            v |= w << sh
            sh += width
        return v

    def selmer_classes(self):
        """bit vectors (as in tuple_class) of a basis of the computed Selmer group"""
        return [self.tuple_class(self.vector_to_elements(hv)) for hv in self.selmer]

    def x_to_monic(self, x0):
        """x-coordinate on the original model -> x-coordinate on the monic model."""
        return Fraction(x0) * Fraction(int(self.c)) * self.xsign
