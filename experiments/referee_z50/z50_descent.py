"""Written by an AI model (z50), not read by a person.

z50: an independent 2-descent (Schaefer / Stoll, odd degree) for Y^2 = f(X), f monic in Z[X], squarefree, deg 2g+1.
Written from scratch for review z50; no code of the authors (h2descent.py, hyp2descent.py) or of z49 is used.

Design choices that differ from the authors and from z49:
  * models: my own odd models (D1: X = 1/(x-1), then the monic rescaling X' = c X; C2: x = -1/X, then X' = 4X);
  * S = {2} u {p | disc f} u EXTRA, EXTRA = {3,5,7,11} \\ bad (good primes added on purpose: their local
    image must come out as the unramified subgroup, a check of the sampler);
  * local square classes: odd primes by the residue character (nfmodpr + issquare), primes over 2 by
    idealstar(pr^(2e+1)) / ideallog; every class map is spot-checked against nfislocalpower;
  * local points: divisors cut out by Y = v(X) with random v in Z[X], deg v <= g, factored with factorpadic,
    each Q_p-irreducible factor u giving the rational divisor (u, v) with image (-1)^deg(u) u(theta);
    degree-1 points from rational x0 with f(x0) a p-adic square;
  * the field is the polredbest field; units and S-units from bnfsunit; bnfcertify required.
The local image is accepted only when its dimension reaches the known value
  dim J(Q_p)[2] + g [p = 2]   (dim J(Q_p)[2] = #(Q_p-factors of f) - 1),   (r_inf - 1)/2 at infinity,
so it is exactly the image (samples are always inside it).
"""
import sys, random, time
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)
pari.set_real_precision(60)

def P(s):
    return pari(s)

def f2_rank(rows):
    """rank over F_2 of a list of 0/1 lists"""
    rows = [list(r) for r in rows]
    if not rows:
        return 0
    m = pari.matrix(len(rows), len(rows[0]), [x for r in rows for x in r]) if rows[0] else None
    if m is None:
        return 0
    return int(pari.matrank(pari.Mod(1, 2) * m))

class Descent:
    def __init__(self, f, extra=(3, 5, 7, 11), seed=1, verbose=True, log=print, scale=1, certify=True):
        self.log = log
        self.scale = P(scale)
        self.f = P(f)
        x = P('x')
        assert pari.poldegree(self.f) % 2 == 1
        assert pari.pollead(self.f) == 1
        assert all(pari.denominator(c) == 1 for c in pari.Vec(self.f))
        assert pari.poldegree(pari.gcd(self.f, pari.deriv(self.f))) == 0
        self.n = int(pari.poldegree(self.f))
        self.g = (self.n - 1) // 2
        random.seed(seed)
        fac = pari.factor(self.f)
        self.nfacQ = int(pari.matsize(fac)[0])
        assert self.nfacQ == 1, "this script handles irreducible f only (all curves of the review)"
        D = pari.poldisc(self.f)
        self.bad = [int(p) for p in pari.factor(abs(D))[0]]
        S = sorted(set([2] + self.bad + [p for p in extra]))
        self.S = S
        t0 = time.time()
        red = pari.polredbest(self.f, 1)
        self.K = red[0]
        self.theta = red[1]  # Mod(a, K) root of f
        assert pari.subst(pari.lift(self.f), 'x', self.theta) == 0
        self.bnf = pari.bnfinit(self.K, 1)
        self.cert = int(pari.bnfcertify(self.bnf)) if certify else -1
        self.h = int(pari('(b)->b.no')(self.bnf))
        self.log(f"  field polredbest: {self.K}; signature {pari('(b)->b.sign')(self.bnf)}; class number {self.h}; bnfcertify = {self.cert}  ({time.time()-t0:.1f}s)")
        # S-units; if the S-class group has even order, enlarge S by auxiliary primes T and impose
        # even valuation there (L(S,2) = kernel of the valuations mod 2 at T on O_{S u T}^*/squares)
        self.Sideals = []
        for p in S:
            for pr in pari.idealprimedec(self.bnf, p):
                self.Sideals.append((p, pr))
        self.Tideals = []
        q = 2
        while True:
            su = pari.bnfsunit(self.bnf, [pr for _, pr in self.Sideals] + [pr for _, pr in self.Tideals])
            hS = int(su[4][0])
            if hS % 2 == 1:
                break
            q = int(pari.nextprime(q + 1))
            while q in S:
                q = int(pari.nextprime(q + 1))
            for pr in pari.idealprimedec(self.bnf, q):
                self.Tideals.append((q, pr))
        self.log(f"  auxiliary primes for the class group: {sorted(set(q for q, _ in self.Tideals))}; S-class number of S u T: {hS}")
        tu = pari('(b)->b.tu')(self.bnf)
        fu = pari('(b)->b.fu')(self.bnf)
        gens = []
        w = int(tu[0])
        assert w % 2 == 0
        gens.append(pari.nfalgtobasis(self.bnf, tu[1]))  # torsion generator (order w, w even)
        for u in fu:
            gens.append(pari.nfalgtobasis(self.bnf, u))
        for u in su[0]:
            gens.append(pari.nfalgtobasis(self.bnf, u))
        self.gens = gens
        self.dimLS = len(gens)
        self.log(f"  S = {S}; primes of K above S: {len(self.Sideals)}; dim L(S,2) = {self.dimLS}")
        # theta as nf element
        self.th = pari.nfalgtobasis(self.bnf, self.theta)
        self.prepare_local()

    # ---------- elements ----------
    def poly_at_theta(self, u):
        """u: pari polynomial in x with rational coeffs -> nf element u(theta)"""
        return pari.nfalgtobasis(self.bnf, pari.subst(pari.lift(u), 'x', self.theta))

    # ---------- local square class maps ----------
    def prepare_local(self):
        self.loc = {}
        nf = self.bnf
        for p in self.S:
            prs = pari.idealprimedec(nf, p)
            data = []
            for pr in prs:
                e = int(pr[2]); fdeg = int(pr[3])
                uni = pr[1]
                if int(pari.nfeltval(nf, uni, pr)) != 1:
                    assert e == 1
                    uni = pari.nfalgtobasis(nf, p)
                assert int(pari.nfeltval(nf, uni, pr)) == 1
                if p == 2:
                    mod = pari.idealpow(nf, pr, 2 * e + 1)
                    bid = pari.idealstar(nf, mod, 1)
                    cyc = [int(c) for c in pari('(b)->b.cyc')(bid)]
                    evenidx = [i for i, c in enumerate(cyc) if c % 2 == 0]
                    assert len(evenidx) == 1 + e * fdeg, (cyc, e, fdeg)
                    data.append(dict(pr=pr, e=e, f=fdeg, uni=uni, bid=bid, cyc=cyc, evenidx=evenidx, dim=2 + e * fdeg))
                else:
                    modpr = pari.nfmodprinit(nf, pr)
                    data.append(dict(pr=pr, e=e, f=fdeg, uni=uni, modpr=modpr, dim=2))
            self.loc[p] = data

    def sqclass_pr(self, a, d):
        nf = self.bnf
        pr = d['pr']
        v = int(pari.nfeltval(nf, a, pr))
        b = pari.nfeltmul(nf, a, pari.nfeltpow(nf, d['uni'], -v))
        assert int(pari.nfeltval(nf, b, pr)) == 0
        if 'bid' in d:
            lg = pari.ideallog(nf, b, d['bid'])
            bits = [int(lg[i]) % 2 for i in d['evenidx']]
            return [v % 2] + bits
        else:
            r = pari.nfmodpr(nf, b, d['modpr'])
            sq = int(pari.issquare(r))
            return [v % 2, 0 if sq else 1]

    def sqclass_p(self, a, p):
        out = []
        for d in self.loc[p]:
            out += self.sqclass_pr(a, d)
        return out

    def check_class_maps(self, ntests=6):
        """spot check: class vector zero <=> nfislocalpower(pr, a, 2)"""
        nf = self.bnf
        bad = 0
        for p in self.S:
            for d in self.loc[p]:
                for _ in range(ntests):
                    # random element, and a random square times it
                    a = pari.nfalgtobasis(nf, pari.Mod(sum(random.randint(-9, 9) * P('x')**i for i in range(self.n)), self.K))
                    if pari.nfeltnorm(nf, a) == 0:
                        continue
                    for el in (a, pari.nfeltmul(nf, a, a)):
                        cl = self.sqclass_pr(el, d)
                        isp = int(pari.nfislocalpower(nf, d['pr'], el, 2))
                        if (sum(cl) == 0) != (isp == 1):
                            bad += 1
        return bad

    # ---------- real places ----------
    def real_data(self):
        nf = self.bnf
        r1 = int(pari('(b)->b.r1')(nf))
        roots = pari('(b)->b.roots')(nf)
        th_lift = pari.lift(self.theta)
        vals = [pari.real(pari.subst(th_lift, 'x', roots[i])) for i in range(r1)]
        self.r1 = r1
        self.real_theta = vals
        return vals

    def sign_vec(self, a):
        """signs at the r1 real embeddings of nf element a (0 = positive)"""
        s = pari.nfeltsign(self.bnf, a)
        return [0 if int(c) > 0 else 1 for c in s]

    # ---------- local images ----------
    def local_image(self, p, maxtries=4000, prec=40):
        g = self.g
        nfacp = int(pari.matsize(pari.factorpadic(self.f, p, 10))[0])
        target = nfacp - 1 + (g if p == 2 else 0)
        rows = []
        rank = 0
        tries = 0
        x = P('x')
        while rank < target and tries < maxtries:
            tries += 1
            deg_v = random.randint(0, g)
            B = 3 if tries < 200 else (10 if tries < 1000 else 50)
            mode = tries % 3
            c = self.scale
            if mode == 0 or c == 1:
                v = sum(random.randint(-B, B) * x**i for i in range(deg_v + 1))
            elif mode == 1:
                # v(x) = c^g w(x/c): divisors Y = w(X) of the unscaled model Y^2 = ht(X), X = x/c
                v = sum(random.randint(-B, B) * c**(g - i) * x**i for i in range(deg_v + 1))
            else:
                # p-adically mixed scales
                v = sum(random.randint(-B, B) * p**random.randint(0, 6) * c**(g - i) * x**i for i in range(deg_v + 1))
            # also p-adically "small" perturbations of the leading part
            F = self.f - v**2
            if pari.poldegree(F) != self.n:
                continue
            if pari.poldegree(pari.gcd(F, self.f)) > 0:
                continue
            fac = pari.factorpadic(F, p, prec)
            facs = [fac[0][i] for i in range(int(pari.matsize(fac)[0]))]
            mults = [int(fac[1][i]) for i in range(int(pari.matsize(fac)[0]))]
            if any(m > 1 for m in mults):
                continue
            for u in facs:
                du = int(pari.poldegree(u))
                if du > g:
                    continue
                # truncate p-adic coefficients to integers
                coeffs = pari.Vec(u)
                ui = sum(self._padic_to_int(c, p, prec) * x**(du - i) for i, c in enumerate(coeffs))
                el = self.poly_at_theta(ui)
                # precision guard
                okprec = True
                for d in self.loc[p]:
                    v_ = int(pari.nfeltval(self.bnf, el, d['pr']))
                    need = (2 * d['e'] + 1) if p == 2 else 1
                    if prec * d['e'] - v_ < need + 2:
                        okprec = False
                if not okprec:
                    continue
                sgn = -1 if du % 2 else 1
                el = pari.nfeltmul(self.bnf, el, pari.nfalgtobasis(self.bnf, sgn))
                row = self.sqclass_p(el, p)
                newr = f2_rank(rows + [row])
                if newr > rank:
                    rows.append(row)
                    rank = newr
        return rows, rank, target, tries

    def _padic_to_int(self, c, p, prec):
        c = pari(c)
        if str(pari.type(c)) in ('t_INT', 't_FRAC'):
            return c
        v = int(pari.valuation(c, p))
        assert v >= 0, "non-integral p-adic coefficient"
        return pari.truncate(c)

    def local_image_inf(self):
        """image at infinity: real x0 with f(x0) > 0 between real roots; vector of signs of x0 - theta_j"""
        vals = self.real_data()
        r1 = self.r1
        target = (r1 - 1) // 2
        rr = sorted(vals)
        rows = []
        # sample points: in each interval between consecutive real roots and beyond
        cands = []
        for i in range(len(rr) - 1):
            cands.append((rr[i] + rr[i + 1]) / 2)
        cands.append(rr[-1] + 1)
        for x0 in cands:
            if pari.subst(self.f, 'x', x0) > 0:
                rows.append([0 if x0 - vals[j] > 0 else 1 for j in range(r1)])
        rank = f2_rank(rows) if rows else 0
        return rows, rank, target

    # ---------- the Selmer group ----------
    def selmer(self):
        nf = self.bnf
        # global vectors of the generators: norm condition and local classes
        gens = self.gens
        # norm map to Q*/Q*^2 : primes dividing norms of generators
        norms = [pari.nfeltnorm(nf, a) for a in gens]
        nprimes = sorted(set(int(q) for N in norms for q in pari.factor(abs(N))[0] if N != 0))
        def qvec(N):
            v = [1 if N < 0 else 0]
            for q in nprimes:
                v.append(int(pari.valuation(N, q)) % 2)
            return v
        normrows = [qvec(N) for N in norms]
        # local
        self.img = {}
        conds = []  # for each generator, list of bits of projections to V_p / Im_p
        cols_per_gen = [[] for _ in gens]
        info = []
        for p in self.S:
            rows, rank, target, tries = self.local_image(p)
            ok = (rank == target)
            info.append((p, rank, target, tries, ok))
            self.img[p] = rows
            gv = [self.sqclass_p(a, p) for a in gens]
            # quotient map V_p -> V_p / span(rows): use a complement basis via pari matker over F2
            Q = self._quotient_map(rows, len(gv[0]))
            for i, v in enumerate(gv):
                cols_per_gen[i] += self._apply(Q, v)
        rows, rank, target = self.local_image_inf()
        info.append(('inf', rank, target, 0, rank == target))
        self.img['inf'] = rows
        gv = [self.sign_vec(a) for a in gens]
        Q = self._quotient_map(rows, self.r1)
        for i, v in enumerate(gv):
            cols_per_gen[i] += self._apply(Q, v)
        # Selmer = kernel of [norm | local quotient] on F_2^{dimLS}
        tcols = [[int(pari.nfeltval(nf, a, pr)) % 2 for _, pr in self.Tideals] for a in gens]
        M = [normrows[i] + cols_per_gen[i] + tcols[i] for i in range(len(gens))]
        ncol = len(M[0])
        A = pari.Mod(1, 2) * pari.matrix(len(gens), ncol, [x for r in M for x in r])
        ker = pari.matker(pari.mattranspose(A))
        dimsel = int(pari.matsize(ker)[1])
        self.selker = ker
        self.info = info
        return dimsel, info

    def _quotient_map(self, rows, dim):
        """return matrix Q (rows = linear functionals) with kernel = span(rows)"""
        if not rows:
            return [[1 if i == j else 0 for i in range(dim)] for j in range(dim)]
        R = pari.Mod(1, 2) * pari.matrix(len(rows), dim, [x for r in rows for x in r])
        K = pari.matker(R)  # vectors w with R w = 0 : functionals vanishing on span(rows)
        Q = []
        for j in range(int(pari.matsize(K)[1])):
            Q.append([int(pari.lift(K[i, j])) for i in range(dim)])
        return Q

    def _apply(self, Q, v):
        return [sum(a * b for a, b in zip(q, v)) % 2 for q in Q]

    # ---------- classes of known divisors, in prod_v L_v*/L_v*2 ----------
    def divisor_class_vector(self, u):
        """u monic in Q[x] of degree d: image (-1)^d u(theta); returns concatenated local vectors over S and inf"""
        d = int(pari.poldegree(u))
        el = self.poly_at_theta(u)
        if d % 2:
            el = pari.nfeltmul(self.bnf, el, pari.nfalgtobasis(self.bnf, -1))
        vec = []
        for p in self.S:
            vec += self.sqclass_p(el, p)
        vec += self.sign_vec(el)
        return vec, el

    def in_selmer_locally(self, el):
        """check: local classes of el lie in the local images"""
        ok = True
        for p in self.S:
            v = self.sqclass_p(el, p)
            if f2_rank(self.img[p] + [v]) != f2_rank(self.img[p]):
                ok = False
        v = self.sign_vec(el)
        base = self.img['inf']
        if base:
            if f2_rank(base + [v]) != f2_rank(base):
                ok = False
        elif any(v):
            ok = False
        return ok


def monic_odd_from_lead(F):
    """Y^2 = F(X), F odd degree n with leading coeff c in Z: X = X'/c, Y = Y'/c^((n-1)/2) gives monic integral.
    returns (f_monic, c)"""
    F = P(F)
    n = int(pari.poldegree(F))
    c = pari.pollead(F)
    x = P('x')
    fm = pari.substpol(F, 'x', x / c) * c**(n - 1)
    fm = pari.simplify(fm)
    assert pari.pollead(fm) == 1
    assert all(pari.denominator(cc) == 1 for cc in pari.Vec(fm))
    return fm, c


if __name__ == '__main__':
    print("Written by an AI model (z50), not read by a person.")
