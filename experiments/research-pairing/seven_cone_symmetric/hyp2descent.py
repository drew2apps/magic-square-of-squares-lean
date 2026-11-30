"""Written by an AI model, not read by a person.

7H-S tool: 2-descent on the Jacobian J of a hyperelliptic curve  C: y^2 = f(x),  f in Z[x] monic, squarefree, of ODD
degree 2g+1 (one rational Weierstrass point at infinity).  Method: Schaefer (J. Number Theory 51 (1995)) / Stoll
(Acta Arith. 98 (2001)): for odd degree the map  J(Q)/2J(Q) -> L^*/L^*2,  L = Q[T]/(f),
[sum (P_i) - d*infinity] -> prod (x(P_i) - T),  is injective, and the 2-Selmer group is

    Sel = { a in L(S,2) : res_v(a) in image of J(Q_v) for v in S and v = infinity },

S = {2} and the primes dividing disc(f);  L(S,2) = classes with even valuation outside S.  (In odd degree the
"fake" Selmer group is the Selmer group; no quotient by Q^* is needed.)

What the code does (PARI through cypari2; no Sage):
  * L = product of number fields L_j (irreducible factors of f); bnfinit for each (GRH unless `certify=True`
    succeeds: bnfcertify);
  * S' = primes above S plus the prime factors of the class group generators; then the S'-class group is trivial
    and L(S,2) = { u in U_S'/U_S'^2 : even valuation at S' minus S };
  * local class of an element at a prime P: (v_P mod 2, discrete log of the unit part modulo P^(2e+1) [p = 2] or P
    [p odd], modulo squares); at infinity: the signs at the real places;
  * local image at v: spanned by classes of Q_v-rational effective divisors of degree d <= g given by a monic
    a(x) in Z[x] irreducible over Q_v with f a square in Q_v[x]/(a): class (-1)^d a(T).  The exact dimension is
    known beforehand:  dim J(Q_v)/2J(Q_v) = (#factors of f over Q_v) - 1 + g*[v = 2] (finite v), (r1 - 1)/2 (real v).
    The search stops when it is reached; exceeding it raises an error (a self-check).  If it is NOT reached, the
    local condition at v is DROPPED (the result is then still an upper bound) and this is reported.
  * rank J(Q) <= dim Sel - dim J(Q)[2],  dim J(Q)[2] = #(irreducible factors of f over Q) - 1.
Deterministic (fixed seed).  Trust: PARI for bnfinit/bnfsunit/ideallog; the implementation is validated only by the
controls in 7H-S_controls.py.
"""
import random
import cypari2

pari = cypari2.Pari()
pari.allocatemem(1500 * 10**6, silent=True)
pari.default("parisizemax", 3 * 10**9)

for _line in [
    r'''hs_mkpr(nf,pr) = my(m=if(pr.p==2,1+2*(pr.e),1)); [pr, idealstar(nf,idealpow(nf,pr,m),2)]''',
    r'''hs_locclass(nf,prd,a) = { my(y, v=nfeltval(nf,a,prd[1],&y), cyc=prd[2].cyc, l, r=List([v%2])); l=ideallog(nf,y,prd[2]); for(i=1,#cyc, if(cyc[i]%2==0, listput(r,l[i]%2))); Vec(r) }''',
    r'''hs_tu(b) = b.tu[2]''',
    r'''hs_fu(b) = b.fu''',
    r'''hs_clgp(b) = [b.no, b.cyc]''',
    r'''hs_genprimes(b) = { my(L=List()); for(i=1,#b.gen, my(F=idealfactor(b,b.gen[i])); for(j=1,#F~, listput(L,F[j,1]))); Vec(L) }''',
    r'''hs_prp(pr) = [pr.p, pr.e, pr.f]''',
    r'''hs_signs(nf,a) = if(nf.r1==0, [], my(s=nfeltsign(nf,a)); if(type(s)=="t_INT",[s],s))''',
    r'''hs_r1(nf) = nf.r1''',
    r'''hs_sameprime(nf,P,Q) = (idealhnf(nf,P)==idealhnf(nf,Q))''',
]:
    pari(_line)

_mkpr = pari("hs_mkpr"); _locclass = pari("hs_locclass"); _signs = pari("hs_signs")


class F2Span:
    """row space over F_2 of vectors given as Python ints (bit masks)"""
    def __init__(self):
        self.piv = {}
    def reduce(self, v):
        while v:
            h = v.bit_length() - 1
            if h in self.piv:
                v ^= self.piv[h]
            else:
                return v
        return 0
    def add(self, v):
        v = self.reduce(v)
        if v:
            self.piv[v.bit_length() - 1] = v
            return True
        return False
    @property
    def dim(self):
        return len(self.piv)
    def basis(self):
        return list(self.piv.values())


def bits(lst):
    v = 0
    for i, b in enumerate(lst):
        if int(b) & 1:
            v |= 1 << i
    return v


def kernel_f2(rows, ncols):
    """basis of {e in F_2^ncols : <row, e> = 0 for all rows}; rows are ints"""
    # Gaussian elimination on the rows
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in piv:
                r ^= piv[h]
            else:
                piv[h] = r
                break
    # reduce to reduced echelon form
    pcols = sorted(piv)
    for h in pcols:
        for h2 in pcols:
            if h2 != h and (piv[h2] >> h) & 1:
                piv[h2] ^= piv[h]
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for c in free:
        e = 1 << c
        for h in pcols:
            if (piv[h] >> c) & 1:
                e |= 1 << h
        basis.append(e)
    return basis


def is_local_square_Q(v, p):
    """v nonzero rational (PARI), p prime: is v a square in Q_p"""
    val = int(pari.valuation(v, p))
    if val % 2:
        return False
    u = v / pari(p) ** val
    num, den = int(pari.numerator(u)), int(pari.denominator(u))
    w = num * den
    if p == 2:
        return w % 8 == 1
    return pow(w % p, (p - 1) // 2, p) == 1


class Descent:
    def __init__(self, f, seed=1, certify=False, verbose=True, maxtries=4000, log=print):
        self.log = log if verbose else (lambda *a, **k: None)
        self.f = pari(f)
        x = pari("x")
        deg = int(pari.poldegree(self.f))
        assert deg % 2 == 1 and int(pari.pollead(self.f)) == 1
        assert int(pari.poldegree(pari.gcd(self.f, pari.deriv(self.f)))) == 0
        self.g = (deg - 1) // 2
        self.rng = random.Random(seed)
        self.maxtries = maxtries
        fac = pari.factor(self.f)
        self.comps = [fac[0][i] for i in range(len(fac[0]))]
        disc = pari.poldisc(self.f)
        self.S = sorted(set([2] + [int(q) for q in pari.factor(disc)[0] if int(q) > 0]))
        self.disc = disc
        self.certified = True if certify else False
        self.bnfs = []
        self.gens = []          # (component index, element)
        self.info = []
        for j, fj in enumerate(self.comps):
            bnf = pari.bnfinit(fj, 1)
            if certify:
                ok = int(pari.bnfcertify(bnf))
                assert ok == 1
            self.bnfs.append(bnf)
        # primes
        self.prS = {}           # p -> list of (j, prd)
        self.extra = []         # (j, prime) in S' minus S
        for j, bnf in enumerate(self.bnfs):
            fj = self.comps[j]
            Sprimes = []
            for p in self.S:
                for P in pari.idealprimedec(bnf, p):
                    Sprimes.append(P)
                    self.prS.setdefault(p, []).append((j, _mkpr(bnf, P), P))
            extra = []
            for P in pari("hs_genprimes")(bnf):
                if int(pari("hs_prp")(P)[0]) in self.S:
                    continue
                if any(int(pari("hs_sameprime")(bnf, P, Q)) for Q in extra):
                    continue
                extra.append(P)
            allpr = Sprimes + extra
            su = pari.bnfsunit(bnf, allpr)[0]
            gens = [pari("hs_tu")(bnf)] + list(pari("hs_fu")(bnf)) + list(su)
            r1 = int(pari("hs_r1")(bnf)); dj = int(pari.poldegree(fj)); r2 = (dj - r1) // 2
            assert len(gens) == r1 + r2 + len(allpr), (len(gens), r1, r2, len(allpr))
            for e in gens:
                self.gens.append((j, e))
            for P in extra:
                self.extra.append((j, P))
            cl = pari("hs_clgp")(bnf)
            self.info.append(dict(pol=str(fj), r1=r1, r2=r2, disc=str(pari.factor(pari("(b)->b.disc")(bnf))).replace(" ", ""),
                                  clno=int(cl[0]), clcyc=str(cl[1]), nS=len(Sprimes), nextra=len(extra)))
        self.m = len(self.gens)

    # ---------- local classes
    def cls_fin(self, p, a):
        """class at p of the element a(T) of L (a: polynomial in x) as a bit list"""
        out = []
        for (j, prd, P) in self.prS[p]:
            out += [int(c) for c in _locclass(self.bnfs[j], prd, pari.Mod(a, self.comps[j]))]
        return out

    def cls_fin_gen(self, p, idx):
        jg, e = self.gens[idx]
        out = []
        for (j, prd, P) in self.prS[p]:
            if j == jg:
                out += [int(c) for c in _locclass(self.bnfs[j], prd, e)]
            else:
                out += [0] * len(_locclass(self.bnfs[j], prd, 1))
        return out

    def cls_inf(self, a):
        out = []
        for j, bnf in enumerate(self.bnfs):
            out += [0 if int(s) > 0 else 1 for s in _signs(bnf, pari.Mod(a, self.comps[j]))]
        return out

    def cls_inf_gen(self, idx):
        jg, e = self.gens[idx]
        out = []
        for j, bnf in enumerate(self.bnfs):
            s = _signs(bnf, e if j == jg else 1)
            out += [0 if int(t) > 0 else 1 for t in s]
        return out

    # ---------- local images
    def image_inf(self):
        x = pari("x")
        r1 = sum(i["r1"] for i in self.info)
        target = (r1 - 1) // 2
        roots = sorted(float(r) for r in pari.polrootsreal(self.f))
        span = F2Span()
        for i in range(len(roots) - 1):
            mid = pari((roots[i] + roots[i + 1]) / 2).bestappr(10**6)
            if pari.subst(self.f, x, mid) > 0:
                span.add(bits(self.cls_inf(mid - x)))
        assert span.dim <= target, "real image too large: bug"
        return span, target, span.dim == target

    def local_fields(self, p):
        """number fields K = Q[t]/(kpol) with exactly one prime above p (so K_p is a field), degrees 1, 2, 3 (4)"""
        t = pari("t")
        pols = [t]
        if p == 2:
            pols += [t**2 - d for d in (5, -1, -5, 2, -2, 10, -10)]
            pols += [t**3 + t + 1, t**3 - 2, t**4 + t + 1, t**4 - 2, t**4 + 2*t + 2, t**5 + t**2 + 1]
        else:
            u = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
            pols += [t**2 - u, t**2 - p, t**2 - u * p]
            # unramified cubic
            for b0 in range(1, 200):
                c = t**3 + (b0 % 7) * t + b0
                if len(pari.factormod(c, p)[0]) == 1 and int(pari.factormod(c, p)[1][0]) == 1:
                    pols.append(c); break
            pols += [t**3 - p, t**3 - 2 * p, t**3 - 3 * p, t**3 - p * t - p, t**3 + p * t**2 + p]
            for b0 in range(1, 200):
                c = t**4 + (b0 % 5) * t**2 + t + b0
                if len(pari.factormod(c, p)[0]) == 1 and int(pari.factormod(c, p)[1][0]) == 1:
                    pols.append(c); break
            pols += [t**4 - p]
        out = []
        for kp in pols:
            if not pari.polisirreducible(kp):
                continue
            K = pari.nfinit(kp)
            Ps = pari.idealprimedec(K, p)
            if len(Ps) != 1:
                continue
            out.append((int(pari.poldegree(kp)), kp, K, _mkpr(K, Ps[0])))
        return out

    def image_fin(self, p):
        """span of the classes of Q_p-rational divisors sum_sigma (sigma(x_K), sigma(y)), x_K in a field K with one
        prime above p and f(x_K) a square in K_p: class = N_{K/Q}(x_K - T) = (-1)^d charpoly(x_K)(T)."""
        x = pari("x"); t = pari("t")
        f = self.f
        rng = self.rng
        target = len(self.prS[p]) - 1 + (self.g if p == 2 else 0)
        span = F2Span()
        used = {}
        def check():
            assert span.dim <= target, "local image at %d too large: bug" % p
            return span.dim == target
        if check():
            return span, target, True, used
        centers = [pari(0)]
        try:
            for r in pari.polrootspadic(f, p, 24):
                centers.append(pari.truncate(r))
        except Exception:
            pass
        centers += [pari(c) for c in range(-6, 7) if c != 0]
        fields = self.local_fields(p)
        nround = max(1, self.maxtries // 400)
        for rnd in range(nround):
            for (d, kp, K, prd) in fields:
                if d > max(self.g, 1) + 1:
                    continue
                for c in centers:
                    for e in range(-4, 13):
                        for rep in range(2 if d > 1 else 3):
                            B = rng.choice((1, 2, 3, 6))
                            z = sum(pari(rng.randrange(-p**B, p**B + 1)) * t**i for i in range(d))
                            xk = pari.Mod(c + pari(p)**e * z, kp)
                            v = pari.subst(f, x, xk)
                            if v == 0:
                                continue
                            cl = _locclass(K, prd, v)
                            if any(int(q) for q in cl):
                                continue
                            a = pari.charpoly(xk, x)
                            if int(pari.poldegree(pari.gcd(a, f))) > 0:
                                continue
                            if span.add(bits(self.cls_fin(p, (-1)**d * a))):
                                used[d] = used.get(d, 0) + 1
                                if check():
                                    return span, target, True, used
        return span, target, False, used

    # ---------- Selmer
    def run(self):
        m = self.m
        rows = []
        # even valuation at the extra primes
        for (j, P) in self.extra:
            r = 0
            for i, (jg, e) in enumerate(self.gens):
                if jg == j and int(pari.nfeltval(self.bnfs[j], e, P)) % 2:
                    r |= 1 << i
            rows.append(r)
        K1 = kernel_f2(rows, m)
        self.dimLS2 = len(K1)
        self.local = {}
        conds = list(rows)
        places = [("inf", None)] + [(str(p), p) for p in self.S]
        for name, p in places:
            if p is None:
                span, target, ok = self.image_inf()
                used = {}
                lam = [self.cls_inf_gen(i) for i in range(m)]
            else:
                span, target, ok, used = self.image_fin(p)
                lam = [self.cls_fin_gen(p, i) for i in range(m)]
            hdim = len(lam[0]) if lam else 0
            self.local[name] = dict(dimH=hdim, target=target, found=span.dim, complete=ok, used=dict(used))
            self.log("  place %s: dim H_v = %d, dim image = %d (expected %d)%s  degrees used %s" % (
                name, hdim, span.dim, target, "" if ok else "  INCOMPLETE: condition dropped", dict(used)))
            if not ok:
                continue
            # annihilator of the image in H_v (dual): w with <w, im> = 0
            ann = kernel_f2(span.basis(), hdim)
            for w in ann:
                r = 0
                for i in range(m):
                    if bin(bits(lam[i]) & w).count("1") % 2:
                        r |= 1 << i
                rows_append = r
                conds.append(rows_append)
        sel = kernel_f2(conds, m)
        self.sel = sel
        self.dimSel = len(sel)
        self.dimJ2 = len(self.comps) - 1
        self.bound = self.dimSel - self.dimJ2
        return self.bound

    def report(self):
        out = []
        out.append("f = %s" % self.f)
        out.append("genus %d; disc f = %s; S = %s" % (self.g, str(pari.factor(self.disc)).replace(" ", ""), self.S))
        for i in self.info:
            out.append("  field Q[x]/(%s): signature (%d,%d), disc %s, class number %d %s, primes above S: %d, extra primes: %d"
                       % (i["pol"], i["r1"], i["r2"], i["disc"], i["clno"], i["clcyc"], i["nS"], i["nextra"]))
        out.append("  units/class groups: %s" % ("certified (bnfcertify = 1)" if self.certified else "GRH (bnfinit, not certified)"))
        out.append("  dim L(S,2) = %d" % self.dimLS2)
        for name, d in self.local.items():
            out.append("  place %s: dim H_v = %d, dim local image = %d of expected %d%s" % (
                name, d["dimH"], d["found"], d["target"], "" if d["complete"] else " (INCOMPLETE, condition dropped)"))
        out.append("  dim Sel^2 = %d, dim J(Q)[2] = %d, rank bound = %d" % (self.dimSel, self.dimJ2, self.bound))
        return "\n".join(out)


def torsion_bound(f, primes=(3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)):
    """gcd of #J(F_p) over good odd primes p (J(Q)_tors injects into J(F_p) for odd p of good reduction)"""
    f = pari(f)
    disc = pari.poldisc(f)
    g = 0
    used = []
    for p in primes:
        if int(disc % p) == 0:
            continue
        cp = pari.hyperellcharpoly(pari.Mod(f, p))
        n = int(pari.subst(cp, pari("x"), 1))
        used.append((p, n))
        import math
        g = math.gcd(g, n)
    return g, used


def odd_model(h, r):
    """C: y^2 = h(x), h in Z[x] squarefree of even degree 2g+2 with the rational root r (integer).  Returns the monic
    integral F of degree 2g+1 with C ~ y^2 = F(z), where x = r + c/z, c = h'(r) (x = r goes to infinity),
    and c."""
    x = pari("x")
    h = pari(h)
    n = int(pari.poldegree(h))
    assert n % 2 == 0 and pari.subst(h, x, r) == 0
    # h(r + 1/u) u^n = G(u), degree n-1, leading coefficient c = h'(r)
    hs = pari.subst(h, x, x + r)                 # hs(x) = h(x + r), hs(0) = 0
    G = pari.Pol([pari.polcoef(hs, i) for i in range(1, n + 1)], x)
    # G(u) = sum_{i>=1} hs_i u^(n-i): coefficient list from highest degree: hs_1, hs_2, ..., hs_n
    c = pari.polcoef(hs, 1)
    # monic: F(z) = c^(n-2) G(z/c)
    F = pari.subst(G, x, x / c) * c ** (n - 2)
    assert pari.denominator(pari.content(F)) == 1 and pari.pollead(F) == 1 and int(pari.poldegree(F)) == n - 1
    return F, c


def lower_bound_from_points(f, xs, nprimes=60):
    """xs: x-coordinates of affine rational points of y^2 = f(x) with y != 0.  Returns the F_2-rank of the classes
    of x_i - T in L^*/L^*2, as detected by quadratic characters at degree-one primes of L (roots rho of f modulo
    primes l not dividing disc f: Legendre symbol of x_i - rho).  The detected rank is a lower bound for
    dim <[P_i - infinity]> in J(Q)/2J(Q) (the map to L^*/L^*2 is an injective homomorphism), hence
    rank J(Q) >= (this rank) - dim J(Q)[2]."""
    f = pari(f)
    disc = pari.poldisc(f)
    xs = [pari(v) for v in xs]
    span = F2Span()
    cols = []
    l = 2
    cnt = 0
    while cnt < nprimes:
        l = int(pari.nextprime(l + 1))
        if int(disc % l) == 0 or any(int(pari.denominator(v)) % l == 0 for v in xs):
            continue
        roots = pari.polrootsmod(f, l)
        for rho in roots:
            rho = int(pari.lift(rho))
            vals = [int(pari.lift(pari.Mod(v, l))) - rho for v in xs]
            if any(v % l == 0 for v in vals):
                continue
            cols.append([0 if pow(v % l, (l - 1) // 2, l) == 1 else 1 for v in vals])
            cnt += 1
    # rank of the matrix (points x characters)
    rows = [bits([c[i] for c in cols]) for i in range(len(xs))]
    for r in rows:
        span.add(r)
    return span.dim
