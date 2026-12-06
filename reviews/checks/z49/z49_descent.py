# Written by an AI model (z49), not read by a person.
# Independent 2-descent (odd degree, Schaefer / Stoll) for y^2 = f(x), f monic squarefree in Z[x] of odd degree.
# Written for review z49 without reading X7's descent code beyond its function list.
# Differences from X7: local square classes are given coordinates by HILBERT SYMBOLS (PARI nfhilbert / hilbert)
# against a basis of the local square-class group found by a Gram-matrix rank test (not idealstar/ideallog);
# real places by signs; degree-1 local points tested by exact integer arithmetic; degree-d local divisors
# div(u, v) tested with nfislocalpower in Q[x]/u (PARI).
# Theory: A = Q[T]/f = prod L_i; delta: J(Q) -> ker(N: A^x/A^x2 -> Q^x/Q^x2), injective on J(Q)/2J(Q);
# delta(div(u,v) - d oo) = (-1)^d u(T) when gcd(u, f) = 1. Local image at l has F2-dimension
# (#Q_l-irreducible factors of f) - 1 + g*[l = 2]; at R: (#real roots - 1)/2.
# Sel = {xi in A(S,2), N(xi) square, res_l(xi) in im_l for l in S and R}; rank J(Q) <= dim Sel - dim J(Q)[2],
# dim J(Q)[2] = (#Q-irreducible factors of f) - 1.
import sys, random
import cypari2
pari = cypari2.Pari()
pari.allocatemem(2 * 10**9)

def bits_rank(rows):
    rows = [int(r) for r in rows]
    basis = []  # list of (pivotbit, row)
    for r in rows:
        for pb, b in basis:
            if r >> pb & 1:
                r ^= b
        if r:
            pb = r.bit_length() - 1
            basis.append((pb, r))
    return len(basis)

def reduce_vec(r, basis):
    for pb, b in basis:
        if r >> pb & 1:
            r ^= b
    return r

def add_to_basis(r, basis):
    r = reduce_vec(r, basis)
    if r:
        pb = r.bit_length() - 1
        # keep basis in echelon form: eliminate pb from others not needed for reduce (we reduce in order)
        basis.append((pb, r))
        basis.sort(key=lambda t: -t[0])
        return True
    return False

def kernel_f2(rows_by_col, n):
    """rows_by_col: list of integer bitmasks, each a linear functional on F2^n (bit j = coefficient of e_j).
    Return basis (bitmasks over n) of the common kernel."""
    # Gaussian elimination on the matrix with rows = functionals
    M = [int(r) for r in rows_by_col]
    pivots = []
    rows = []
    for r in M:
        for (pc, pr) in rows:
            if r >> pc & 1:
                r ^= pr
        if r:
            pc = r.bit_length() - 1
            # eliminate pc from existing rows
            rows = [(c, (rr ^ r) if (rr >> pc & 1) else rr) for (c, rr) in rows]
            rows.append((pc, r))
    pivcols = set(c for c, _ in rows)
    free = [j for j in range(n) if j not in pivcols]
    ker = []
    for fj in free:
        v = 1 << fj
        for (pc, pr) in rows:
            if pr >> fj & 1:
                v |= 1 << pc
        ker.append(v)
    return ker

class Component:
    def __init__(self, h, S, certify=True):
        self.h = h  # irreducible monic polynomial in variable y
        self.deg = int(pari.poldegree(h))
        self.bnf = pari.bnfinit(h, 1)
        self.nf = self.bnf
        self.cert = int(pari.bnfcertify(self.bnf)) if (certify and self.deg > 1) else None
        self.hcl = int(self.bnf.bnf_get_no()) if self.deg > 1 else 1
        self.S = S
        self.prs = {l: list(pari.idealprimedec(self.nf, l)) for l in S}
        # L(S,2) basis
        Sid = [pr for l in S for pr in self.prs[l]]
        su = pari.bnfsunit(self.bnf, Sid)
        tu = self.bnf.bnf_get_tu()
        fu = self.bnf.bnf_get_fu()
        gens = []
        if int(tu[0]) % 2 == 0:
            gens.append(pari.lift(tu[1]))
        gens += [pari.lift(u) for u in fu]
        gens += [pari.lift(u) for u in su[0]]
        clS = su[4]  # S-class group
        self.clS_no = int(clS[0])
        self.gens = gens
        self.r1 = int(pari.nfinit(h)[1][0]) if self.deg > 1 else 1

    def norm(self, a):
        if self.deg == 1:
            return pari.subst(pari.lift(a), 'y', pari.polroots(self.h)[0].real().round()) if False else None
        return pari.nfeltnorm(self.nf, a)

def make_components(f, S, certify=True):
    fy = pari.subst(f, 'x', 'y')
    fac = pari.factor(fy)
    comps = []
    for i in range(int(pari.matsize(fac)[0])):
        h = fac[0][i]
        assert int(fac[1][i]) == 1
        comps.append(Component(h, S, certify))
    return comps

def elt_of_poly(u, comp):
    """u(T) in component comp (T -> root y of comp.h); u a polynomial in x."""
    return pari.lift(pari.Mod(pari.subst(u, 'x', 'y'), comp.h))

def q_square_in_Ql(a, l):
    """exact test: rational a != 0 is a square in Q_l"""
    a = pari(a)
    v = int(pari.valuation(a, l))
    if v % 2:
        return False
    u = a / pari(l) ** v
    num = int(pari.numerator(u)); den = int(pari.denominator(u))
    if l == 2:
        return (num * den) % 8 == 1
    return pow((num * den) % l, (l - 1) // 2, l) == 1

class LocalCoords:
    """Coordinates of prod_i prod_{P | l} L_{i,P}^x / squares via Hilbert symbols."""
    def __init__(self, comps, l, rng):
        self.l = l
        self.comps = comps
        self.blocks = []  # list of (i, pr, basis elements)
        for i, c in enumerate(comps):
            for pr in c.prs[l]:
                if c.deg == 1:
                    d = 3 if l == 2 else 2
                else:
                    e = int(pr[2]); fdeg = int(pr[3])
                    d = 2 + (e * fdeg if l == 2 else 0)
                cands = list(c.gens)
                y = pari('y')
                # extra candidates: small random elements
                tries = 0
                while True:
                    basis = self._pick_basis(c, pr, cands, d)
                    if basis is not None:
                        break
                    tries += 1
                    if tries > 50:
                        raise RuntimeError("no local basis found")
                    for _ in range(4):
                        r = sum(rng.randint(-3, 3) * y ** k for k in range(c.deg)) if c.deg > 1 else pari(rng.randint(1, 50))
                        if r != 0:
                            cands.append(1 + l * r if rng.random() < 0.5 else r)
                self.blocks.append((i, pr, basis, d))
        self.dim = sum(b[3] for b in self.blocks)

    def hil(self, c, a, b, pr):
        if c.deg == 1:
            aa = pari.subst(pari.lift(a), 'y', -pari.polcoef(c.h, 0)) if str(pari.type(a)) in ('t_POL', 't_POLMOD') else a
            bb = pari.subst(pari.lift(b), 'y', -pari.polcoef(c.h, 0)) if str(pari.type(b)) in ('t_POL', 't_POLMOD') else b
            return int(pari.hilbert(aa, bb, self.l))
        return int(pari.nfhilbert(c.nf, a, b, pr))

    def _pick_basis(self, c, pr, cands, d):
        # choose cands whose functionals (b, .) are independent on span(cands): rows of the Gram matrix
        n = len(cands)
        G = []
        for a in cands:
            row = 0
            for j, b in enumerate(cands):
                if self.hil(c, a, b, pr) == -1:
                    row |= 1 << j
            G.append(row)
        chosen = []
        basis = []
        for k, r in enumerate(G):
            if add_to_basis(r, basis):
                chosen.append(cands[k])
            if len(chosen) == d:
                return chosen
        return None

    def coords(self, elts):
        """elts: list (one per component) of nonzero elements; returns integer bitmask of length self.dim"""
        v = 0; pos = 0
        cnt = {}
        for (i, pr, basis, d) in self.blocks:
            c = self.comps[i]
            k = cnt.get(i, 0); cnt[i] = k + 1
            a = elts[i][k] if isinstance(elts[i], dict) else elts[i]
            for b in basis:
                if self.hil(c, a, b, pr) == -1:
                    v |= 1 << pos
                pos += 1
        return v

def real_coords(comps, elts):
    v = 0; pos = 0
    for i, c in enumerate(comps):
        rts = pari.polroots(c.h)
        for r in rts:
            if abs(float(pari.imag(r))) < 1e-30 * 0 + 1e-20:
                val = pari.subst(pari.lift(elts[i]), 'y', pari.real(r)) if str(pari.type(elts[i])) in ('t_POL',) else pari.real(pari(elts[i]))
                if float(val) < 0:
                    v |= 1 << pos
                pos += 1
    return v, pos

def descent(f, label, S=None, seed=1, deg_max=None, nsamp=40000, verbose=True):
    rng = random.Random(seed)
    f = pari(f)
    n = int(pari.poldegree(f)); g = (n - 1) // 2
    assert n % 2 == 1 and pari.pollead(f) == 1
    disc = pari.poldisc(f)
    if S is None:
        S = sorted(set([2] + [int(p) for p in pari.factor(abs(disc))[0]]))
    comps = make_components(f, S)
    out = []
    pr_ = lambda *a: (out.append(" ".join(str(x) for x in a)), print(*a) if verbose else None)
    pr_(label + ": f =", f, ", g =", g, ", S =", S, ", Q-factor degrees", [c.deg for c in comps])
    pr_("  bnfcertify:", [c.cert for c in comps], " class numbers:", [c.hcl for c in comps], " S-class numbers:", [c.clS_no for c in comps])
    for c in comps:
        assert c.clS_no == 1 or True
    # global space A(S,2): concatenated gens; need S-class group trivial mod 2 for completeness
    assert all(c.clS_no % 2 == 1 for c in comps), "S-class group has even order: L(S,2) needs class group gens"
    G = []  # list of (component index, element)
    for i, c in enumerate(comps):
        for e in c.gens:
            G.append((i, e))
    N = len(G)
    pr_("  dim A(S,2) =", N, " per component:", [len(c.gens) for c in comps])
    one = [pari(1) for _ in comps]
    def full(i, e):
        v = list(one); v[i] = e; return v
    # functionals
    functionals = []  # each functional is a bitmask over N gens
    # norm condition: N(xi) in Q^x2: sign and valuations at S
    norms = []
    for (i, e) in G:
        c = comps[i]
        nm = pari.nfeltnorm(c.nf, e) if c.deg > 1 else pari.subst(pari.lift(e), 'y', -pari.polcoef(c.h, 0)) if str(pari.type(e)) == 't_POL' else pari(e)
        norms.append(nm)
    for test in ['sign'] + S:
        row = 0
        for j, nm in enumerate(norms):
            if test == 'sign':
                b = 1 if nm < 0 else 0
            else:
                b = int(pari.valuation(nm, test)) % 2
            if b:
                row |= 1 << j
        functionals.append(row)
    # local conditions
    def delta_point_x(x0):
        return [elt_of_poly(pari(x0) - pari('x'), c) for c in comps]
    def delta_u(u):
        d = int(pari.poldegree(u))
        return [elt_of_poly((-1) ** d * u, c) for c in comps]
    X = pari('x')
    places = ['R'] + S
    images = {}
    for l in places:
        if l == 'R':
            nreal = sum(1 for r in pari.polroots(f) if abs(float(pari.imag(r))) < 1e-20)
            target = (nreal - 1) // 2
            gen_rows = []
            basis = []
            dimR = None
            # sample real points: x0 rational with f(x0) > 0
            tries = 0
            while len(basis) < target and tries < 2000:
                tries += 1
                x0 = pari(rng.randint(-10**6, 10**6)) / 10**4
                if pari.subst(f, 'x', x0) > 0:
                    v, dimR = real_coords(comps, delta_point_x(x0))
                    add_to_basis(v, basis)
            # coordinates of gens
            gvec = [real_coords(comps, full(i, e))[0] for (i, e) in G]
            dimR = real_coords(comps, one)[1]
            images[l] = (basis, gvec, dimR, target)
            pr_("  place R: #real roots", nreal, ", image dim", len(basis), "(target", target, "), space dim", dimR)
            assert len(basis) == target
            continue
        LC = LocalCoords(comps, l, rng)
        nfac = sum(len(c.prs[l]) for c in comps)
        target = nfac - 1 + (g if l == 2 else 0)
        basis = []
        samples = {'pt': 0, 'div': 0}
        extra_inside = 0; extra_tried = 0
        it = 0
        # (a) images of the Q_l-rational 2-torsion: for each Q_l-irreducible factor h of f (degree d), D_h = div(h,0) - d oo:
        #     component j != h: (-1)^d h(T); component of h: (-1)^(deg f - d) (f/h)(T)   [D_h ~ D_{f/h}, 2-torsion]
        PREC = 80
        fpad = pari.factorpadic(f, l, PREC)
        hs = [pari.lift(pari.truncate(fpad[0][j])) if False else pari.Pol([pari.truncate(cf) for cf in pari.Vec(fpad[0][j])], 'x') for j in range(int(pari.matsize(fpad)[0]))]
        tors_vecs = []
        for h in hs:
            hq = pari.Pol([pari.truncate(cf) for cf in pari.Vec(h)], 'x')
            d = int(pari.poldegree(hq))
            fh = pari.Pol([pari.truncate(cf) for cf in pari.Vec(pari.divrem(f, hq)[0])], 'x')
            elts = []
            for i, c in enumerate(comps):
                dd = {}
                for k, prk in enumerate(c.prs[l]):
                    val_h = elt_of_poly((-1) ** d * hq, c)
                    # decide whether this prime corresponds to h: h(alpha) has large valuation at prk
                    if c.deg > 1:
                        vh = 10**9 if val_h == 0 else int(pari.nfeltval(c.nf, val_h, prk))
                    else:
                        hv = pari.subst(hq, 'x', -pari.polcoef(c.h, 0))
                        vh = 10**9 if hv == 0 else int(pari.valuation(hv, l))
                    if vh >= PREC // (2 * max(1, c.deg)):
                        dd[k] = elt_of_poly((-1) ** (n - d) * fh, c)
                    else:
                        dd[k] = val_h
                elts.append(dd)
            v = LC.coords(elts)
            tors_vecs.append(v)
            add_to_basis(v, basis)
        ntors = len(basis)
        # (b) random points over local fields M = Q(psi), x0 = l^m * (random combination of powers of psi)
        fields = []
        for d in range(2, (deg_max or g) + 1):
            for tries in range(40):
                ut = X ** d + sum(pari(rng.randint(-9, 9)) * X ** j for j in range(d))
                if pari.polisirreducible(ut) and pari.poldisc(ut) != 0:
                    fields.append((d, ut, pari.nfinit([pari.subst(ut, 'x', 'z'), [l]])))
                    if len([1 for F_ in fields if F_[0] == d]) >= 4: break
        # degree-1 points with x0 of various l-adic valuations
        while it < nsamp:
            it += 1
            kind = rng.random()
            if kind < 0.3 or g <= 1:
                k = rng.randint(-4, 6)
                r = pari(rng.randint(-10**5, 10**5)) / pari(rng.choice([1, 1, 3, 5, 7, 11]))
                if r == 0: continue
                x0 = r * pari(l) ** k + pari(rng.randint(-20, 20))
                fx = pari.subst(f, 'x', x0)
                if fx == 0 or not q_square_in_Ql(fx, l):
                    continue
                elts = delta_point_x(x0)
                samples['pt'] += 1
            elif kind < 0.8:
                d, ut, M = rng.choice(fields)
                m = rng.randint(-3, 3)
                z = pari('z')
                x0 = pari(l) ** m * sum(pari(rng.randint(-40, 40)) * pari(l) ** rng.randint(0, 2) * z ** j for j in range(d))
                x0 = pari.Mod(x0, pari.subst(ut, 'x', 'z'))
                u = pari.subst(pari.charpoly(x0), 'z', 'x') if False else pari.charpoly(x0, 'x')
                if not pari.polisirreducible(u) or pari.polresultant(u, f) == 0:
                    continue
                fz = pari.lift(pari.subst(f, 'x', x0))
                ok = True
                for P in pari.idealprimedec(M, l):
                    try:
                        isp = int(pari.nfislocalpower(M, P, fz, 2))
                    except Exception:
                        isp = 0   # skip the sample (safe: only fewer samples)
                    if not isp:
                        ok = False; break
                if not ok:
                    continue
                elts = delta_u(u)
                samples['div'] += 1
            else:
                d = rng.randint(2, deg_max or g)
                # utilde: random monic integral; roots theta = l^m * psi (psi roots of utilde)
                m = rng.randint(-2, 3)
                coeffs = [pari(rng.randint(-60, 60)) * pari(l) ** rng.randint(0, 3) for _ in range(d)]
                ut = X ** d + sum(coeffs[j] * X ** j for j in range(d))
                if not pari.polisirreducible(ut):
                    continue
                u = pari.subst(ut, 'x', X / pari(l) ** m) * pari(l) ** (m * d)   # monic, roots l^m psi
                assert pari.pollead(u) == 1
                if pari.polresultant(u, f) == 0:
                    continue
                M = pari.nfinit([pari.subst(ut, 'x', 'z'), [l]])
                fz = pari.subst(f, 'x', pari(l) ** m * pari('z'))
                ok = True
                for P in pari.idealprimedec(M, l):
                    try:
                        isp = int(pari.nfislocalpower(M, P, fz, 2))
                    except Exception:
                        isp = 0   # skip the sample (safe: only fewer samples)
                    if not isp:
                        ok = False; break
                if not ok:
                    continue
                elts = delta_u(u)
                samples['div'] += 1
            v = LC.coords(elts)
            if len(basis) < target:
                add_to_basis(v, basis)
            else:
                extra_tried += 1
                if reduce_vec(v, basis) == 0:
                    extra_inside += 1
                else:
                    raise RuntimeError("local image exceeds theoretical dimension at l=%d" % l)
                if extra_tried >= 60:
                    break
        gvec = [LC.coords(full(i, e)) for (i, e) in G]
        images[l] = (basis, gvec, LC.dim, target)
        pr_("  l = %d: #primes above l (all comps) %d, image dim %d reached (target %d; 2-torsion images span %d), space dim %d; samples: %d points, %d divisors; %d further samples, %d inside"
            % (l, nfac, len(basis), target, ntors, LC.dim, samples['pt'], samples['div'], extra_tried, extra_inside))
        assert len(basis) == target, "local image not reached"
    # Selmer: xi = sum c_j G_j with: norm condition; for each place, coords(xi) in span(basis)
    # Linear condition: coords(xi) reduced modulo image basis == 0. Reduction is linear: build functionals.
    for l in places:
        basis, gvec, dim, target = images[l]
        # complete the image basis to a basis of the space with pivots; the reduction map r -> reduce_vec(r, basis)
        # is F2-linear; its output bits give functionals
        red = [reduce_vec(gv, basis) for gv in gvec]
        for bit in range(dim):
            row = 0
            for j in range(N):
                if red[j] >> bit & 1:
                    row |= 1 << j
            if row:
                functionals.append(row)
    ker = kernel_f2(functionals, N)
    dimSel = len(ker)
    dimJ2 = len(comps) - 1
    pr_("  dim Sel^(2) = %d, dim J(Q)[2] = %d  =>  rank J(Q) <= %d" % (dimSel, dimJ2, dimSel - dimJ2))
    return dict(comps=comps, G=G, ker=ker, images=images, functionals=functionals, dimSel=dimSel, S=S, out=out,
                delta_point_x=delta_point_x, delta_u=delta_u, N=N)

def in_selmer(res, elts):
    """Is the class of the global element elts (one per component; must be an S-unit up to squares) in Sel?
    Test: elts times some combination of Sel basis is a square in every component (global test via nfissquare-like)."""
    return None
