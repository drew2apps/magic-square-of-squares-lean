"""Written by an AI model (g2), not read by a person.
d = 8: rational octics with the cells of K0 totally even, by a network of Klein lines (Lemma C (b): on a totally even
grid line T the square roots are h_T (X, Z, Y)(tau_T), (deg h, deg tau) in {(2, 1), (0, 2)}), agreement on shared
cells, generic quartics for cells on no chosen line, and every linear relation of K0 not implied by the chosen lines.
Normalisation (all redundancies removed, so genuine solutions are isolated): the first line: tau = (t, s) and h with
first non-zero coefficient 1, or h = 1 and tau = (A t^2 + B s^2, C t^2 + D s^2) with the first non-zero of (A, C) and
of (B, D) equal to 1; other lines: tau Moebius with first non-zero coefficient 1, or h = 1.  Positive-dimensional
primes are composite (rigidity); for each 0-dimensional prime the points over GF(p^e) give the whole curve (all nine
forms follow from three independent ones) and its (b, r, genus).  Lines parallel to the first are allowed (their
relation is among the imposed ones).  EVIDENCE (mod p).  usage: knet8.py "K0" p"""
import sys, itertools, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, GRID
from sage.all__sagemath_singular import PolynomialRing, GF, QQ, matrix, vector
K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[1].split(';')]
p = int(sys.argv[2]); F0 = GF(p)
d = 8
def mid(T):
    for m in T:
        o = sorted(c for c in T if c != m)
        if (o[0][0] + o[1][0], o[0][1] + o[1][1]) == (2 * m[0], 2 * m[1]): return o[0], m, o[1]
def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
lines = [T for T in GRID if T <= set(K0)]
# order: connected first (sharing cells), then the rest
chosen = []
if lines:
    chosen.append(lines[0])
    rest = lines[1:]
    while rest:
        nxt = next((T for T in rest if any(T & C for C in chosen)), rest[0])
        chosen.append(nxt); rest.remove(nxt)
covered = set().union(*chosen) if chosen else set()
gen = [c for c in K0 if c not in covered]
Mk = matrix(QQ, [[1, c[0], c[1]] for c in K0]).transpose()
kern = [{K0[i]: v[i] for i in range(len(K0)) if v[i] != 0} for v in Mk.right_kernel().basis()]
def kvec(T):
    o1, m, o2 = mid(T); return {o1: 1, o2: 1, m: -2}
def rk(vs): return matrix(QQ, [[v.get(c, 0) for c in K0] for v in vs]).rank() if vs else 0
klein_rels = [kvec(T) for T in chosen]
extra = []
for v in kern:
    if rk(klein_rels + extra + [v]) > rk(klein_rels + extra): extra.append(v)
print('K0', K0, 'Klein lines', [sorted(T) for T in chosen], 'generic', gen, 'extra relations', len(extra)); sys.stdout.flush()
def build(deltas, sub):
    names = []
    for k, T in enumerate(chosen):
        names += ['h%d_%d' % (k, j) for j in range(3)] + ['u%d_%d' % (k, j) for j in range(6)]
    for n, c in enumerate(gen): names += ['g%d_%d' % (n, j) for j in range(5)]
    names += ['z', 't', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    eqs = []; rab = R(1); S = {}
    for k, T in enumerate(chosen):
        hv = [G['h%d_%d' % (k, j)] for j in range(3)]; uv = [G['u%d_%d' % (k, j)] for j in range(6)]
        if deltas[k] == 1:
            h = hv[0] * t ** 2 + hv[1] * t * s + hv[2] * s ** 2
            if k == 0:
                tau = (t, s); eqs += uv
                eqs += hv[:sub[k]] + [hv[sub[k]] - 1]
            else:
                tau = (uv[0] * t + uv[1] * s, uv[2] * t + uv[3] * s); eqs += [uv[4], uv[5]]
                eqs += uv[:sub[k]] + [uv[sub[k]] - 1]; rab *= (uv[0] * uv[3] - uv[1] * uv[2])
        else:
            h = R(1); eqs += hv
            if k == 0:
                tau = (uv[0] * t ** 2 + uv[2] * s ** 2, uv[3] * t ** 2 + uv[5] * s ** 2); eqs += [uv[1], uv[4]]
                a, c_ = sub[k] // 2, sub[k] % 2
                eqs += [uv[0] - 1] if a == 0 else [uv[0], uv[3] - 1]
                eqs += [uv[2] - 1] if c_ == 0 else [uv[2], uv[5] - 1]
                rab *= (uv[0] * uv[5] - uv[2] * uv[3])
            else:
                tau = (uv[0] * t ** 2 + uv[1] * t * s + uv[2] * s ** 2, uv[3] * t ** 2 + uv[4] * t * s + uv[5] * s ** 2)
                M = matrix(R, [[uv[0], uv[1], uv[2], 0], [0, uv[0], uv[1], uv[2]], [uv[3], uv[4], uv[5], 0], [0, uv[3], uv[4], uv[5]]])
                rab *= M.det()
        o1, m, o2 = mid(T); X, Y, Z = XYZ(*tau)
        for c, q in ((o1, X), (m, Z), (o2, Y)):
            v = h * q
            if c in S:
                diff = S[c] - v; eqs += [diff.coefficient({t: 4 - j, s: j}) for j in range(5)]
            else: S[c] = v
    for n, c in enumerate(gen): S[c] = sum(G['g%d_%d' % (n, j)] * t ** (4 - j) * s ** j for j in range(5))
    for v in extra:
        e = sum(F0(coef) * S[c] ** 2 for c, coef in v.items())
        eqs += [e.coefficient({t: 8 - j, s: j}) for j in range(9)]
    eqs.append(G['z'] * rab - 1)
    return R, R.ideal([e for e in eqs if e != 0]), S
def genus_of(forms9, Fq):
    Rq = PolynomialRing(Fq, 'T'); T = Rq.gen()
    us = []; labels = {}
    for f in forms9:
        if f == 0: return 'zero form'
        u = set(); degt = max(e[0] for e in f.exponents())
        if (8 - degt) % 2: u.add('inf'); labels['inf'] = 1
        g = Rq(sum(cf * T ** e[0] for cf, e in zip(f.coefficients(), f.exponents())))
        for fac, e in g.factor():
            if e % 2: u.add(str(fac)); labels[str(fac)] = fac.degree()
        us.append(frozenset(u))
    b = sum(labels.values()); lab = sorted(labels)
    Mx = [[1 if l in u else 0 for l in lab] for u in us]
    rows = [[(x - y) % 2 for x, y in zip(rw, Mx[0])] for rw in Mx[1:]]
    r = matrix(GF(2), rows).rank() if lab else 0
    return (b, r, 1 + 2 ** r * (b - 4) / 4)
def subcases(deltas):
    out = []
    rng = []
    for k, dl in enumerate(deltas):
        if k == 0: rng.append(range(3) if dl == 1 else range(4))
        else: rng.append(range(4) if dl == 1 else range(1))
    return itertools.product(*rng)
t0 = time.time(); genera = {}; ncand = 0; npos = 0
basis = next(tr for tr in itertools.combinations(K0, 3) if matrix(QQ, [[1, c[0], c[1]] for c in tr]).rank() == 3)
Mb = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose()
for deltas in itertools.product((1, 2), repeat=len(chosen)):
    for sub in subcases(deltas):
        R, I, S = build(deltas, sub)
        if I.is_one(): continue
        for Pr in I.minimal_associated_primes():
            if Pr.dimension() - 2 > 0: npos += 1; continue
            names = [str(v) for v in R.gens()][:-2]
            pts = None
            for e in (1, 2, 3, 4, 6, 8, 12):
                Fq = GF(p ** e, 'w'); Rq = PolynomialRing(Fq, names)
                try: V = Rq.ideal([Rq(str(g)) for g in Pr.gens()]).variety()
                except Exception: V = []
                if V: pts = (V[0], Fq, Rq); break
            if pts is None: genera['no point e<=12'] = genera.get('no point e<=12', 0) + 1; continue
            V0, Fq, Rq = pts
            R2 = PolynomialRing(Fq, 't,s'); tq, sq_ = R2.gens()
            subs_ = {R.gens_dict()[n]: V0[Rq.gens_dict()[n]] for n in names}
            Sq = {c: R2(str(S[c].subs(subs_))) for c in basis}
            forms9 = []
            for c in CELLS:
                lam = Mb.solve_right(vector(QQ, [1, c[0], c[1]]))
                forms9.append(sum(Fq(lam[i]) * Sq[basis[i]] ** 2 for i in range(3)))
            g = genus_of(forms9, Fq)
            genera[g] = genera.get(g, 0) + 1
            if isinstance(g, tuple) and g[2] <= 4: ncand += 1
        print('  deltas', deltas, 'sub', sub, 'genera so far', genera, 'positive-dim primes', npos, '(%.0f s)' % (time.time() - t0)); sys.stdout.flush()
print('RESULT K0 %s: genera of the non-degenerate 0-dim solutions %s; genus <= 4: %d' % (sys.argv[1], genera, ncand))
