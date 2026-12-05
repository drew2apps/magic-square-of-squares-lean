"""Written by an AI model (g2), not read by a person.
Two parallel totally even rows at d = 8, case deg tau_a = deg tau_b = 2 (h_a = h_b' = constants): the parallel
relation (Lemma PL) is D4(tau_a) = k^2 D4(tau_b).  Normalisation: tau_a = (A t^2 + B s^2, C t^2 + D s^2) (source
PGL_2: ramification at 0, oo), the overall scale and the torus t -> lam t fix the first non-zero of (A, C) and of
(B, D) to 1; h_b = k = 1 absorbs the (k, tau_b) redundancy... (k is then part of tau_b's scale).  Genuine solutions
are isolated.  Each 0-dimensional prime: points over GF(p^e) (e <= 4); for each point and each assignment of the two
rows (the third row by the column relations) the odd sets, r, b and the genus are computed (EVIDENCE, mod p).
usage: par22.py p"""
import sys, itertools, time
from sage.all__sagemath_singular import PolynomialRing, GF, matrix
p = int(sys.argv[1]); F0 = GF(p)
def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)
def D4(u, v): return u * v * (u ** 2 - v ** 2)
names = ['A', 'B', 'C', 'D', 'a0', 'a1', 'a2', 'a3', 'a4', 'a5', 'z', 't', 's']
R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
tau_a = (G['A'] * t ** 2 + G['B'] * s ** 2, G['C'] * t ** 2 + G['D'] * s ** 2)
tau_b = (G['a0'] * t ** 2 + G['a1'] * t * s + G['a2'] * s ** 2, G['a3'] * t ** 2 + G['a4'] * t * s + G['a5'] * s ** 2)
M = matrix(R, [[G['a0'], G['a1'], G['a2'], 0], [0, G['a0'], G['a1'], G['a2']], [G['a3'], G['a4'], G['a5'], 0], [0, G['a3'], G['a4'], G['a5']]])
rel = D4(*tau_a) - D4(*tau_b)
base = [rel.coefficient({t: 8 - j, s: j}) for j in range(9)] + [G['z'] * (G['A'] * G['D'] - G['B'] * G['C']) * M.det() - 1]
genera = {}; ncomp = {'composite': 0, 'other': 0}
def odd_sets_genus(forms, Fq):
    Rq = PolynomialRing(Fq, 'T'); T = Rq.gen()
    us = []; labels = {}
    for f in forms:
        if f == 0: return None
        u = set(); degt = max(e[0] for e in f.exponents())
        if (8 - degt) % 2: u.add('inf'); labels['inf'] = 1
        g = Rq(sum(cf * T ** e[0] for cf, e in zip(f.coefficients(), f.exponents())))
        for fac, e in g.factor():
            if e % 2: u.add(str(fac)); labels[str(fac)] = fac.degree()
        us.append(frozenset(u))
    b = sum(labels.values())
    # affine F2-rank over geometric points: factors over Fq are Galois orbits -- each irreducible factor counts as
    # one coordinate (same parity for its roots), which is enough for r
    lab = sorted(labels); Mx = [[1 if l in u else 0 for l in lab] for u in us]
    rows = [[(x - y) % 2 for x, y in zip(rw, Mx[0])] for rw in Mx[1:]]
    r = matrix(GF(2), rows).rank() if lab else 0
    return b, r, 1 + 2 ** r * (b - 4) / 4
t0 = time.time()
for cA in (0, 1):
    for cB in (0, 1):
        eqs = list(base)
        eqs += [G['A'] - 1] if cA == 0 else [G['A'], G['C'] - 1]
        eqs += [G['B'] - 1] if cB == 0 else [G['B'], G['D'] - 1]
        I = R.ideal(eqs)
        if I.is_one(): print('case', cA, cB, 'UNIT'); continue
        print('case', cA, cB, 'dim', I.dimension() - 2, '(%.0f s)' % (time.time() - t0)); sys.stdout.flush()
        # composite <=> tau_b has no t s terms (then tau_b = mu o (t^2, s^2) = mu' o tau_a): saturate that locus away
        I = I.saturation(R.ideal([G['a1'], G['a4']]))[0]
        print('   after removing the composite locus a1 = a4 = 0:', 'UNIT' if I.is_one() else 'dim %d' % (I.dimension() - 2), '(%.0f s)' % (time.time() - t0)); sys.stdout.flush()
        if I.is_one(): continue
        for Pr in I.minimal_associated_primes():
            if Pr.dimension() - 2 > 0: print('   positive-dim prime', Pr.dimension() - 2); continue
            pts = []
            for e in (1, 2, 3, 4, 6, 8):
                Fq = GF(p ** e, 'w')
                try:
                    V = Pr.change_ring(Fq).variety() if False else None
                except Exception: V = None
                Rq = PolynomialRing(Fq, names[:-2])
                Iq = Rq.ideal([Rq(str(g).replace('t', '0').replace('s', '0')) if False else Rq(str(g)) for g in Pr.gens()])
                try: V = Iq.variety()
                except Exception: V = []
                if V: pts = (V, Fq); break
            if not pts: print('   0-dim prime: no point over GF(p^e), e <= 8'); continue
            V, Fq = pts
            Rq2 = PolynomialRing(Fq, 't,s'); tq, sq = Rq2.gens()
            for pt in V[:2]:
                sub = {k: pt[Rq.gens_dict()[k]] for k in names[:-3]}
                ta = (sub['A'] * tq ** 2 + sub['B'] * sq ** 2, sub['C'] * tq ** 2 + sub['D'] * sq ** 2)
                tb = (sub['a0'] * tq ** 2 + sub['a1'] * tq * sq + sub['a2'] * sq ** 2, sub['a3'] * tq ** 2 + sub['a4'] * tq * sq + sub['a5'] * sq ** 2)
                # composite iff tau_b = mu o tau_a: the 2x2 coefficient matrices in (t^2, ts, s^2) span the same space
                Ma = matrix(Fq, [[sub['A'], 0, sub['B']], [sub['C'], 0, sub['D']]])
                Mb = matrix(Fq, [[sub['a0'], sub['a1'], sub['a2']], [sub['a3'], sub['a4'], sub['a5']]])
                if Ma.stack(Mb).rank() == 2: ncomp['composite'] += 1; continue
                ncomp['other'] += 1
                rowA = [q ** 2 for q in XYZ(*ta)]; rowA = [rowA[0], rowA[2], rowA[1]]
                rowB = [q ** 2 for q in XYZ(*tb)]; rowB = [rowB[0], rowB[2], rowB[1]]
                for ia, ib in ((-1, 0), (0, -1), (-1, 1), (1, -1), (0, 1), (1, 0)):
                    rows = {ia: rowA, ib: rowB}; ic = ({-1, 0, 1} - {ia, ib}).pop()
                    if ic == 1: rows[1] = [2 * rows[0][j] - rows[-1][j] for j in range(3)]
                    elif ic == -1: rows[-1] = [2 * rows[0][j] - rows[1][j] for j in range(3)]
                    else: rows[0] = [(rows[-1][j] + rows[1][j]) / 2 for j in range(3)]
                    res = odd_sets_genus([rows[i][j] for i in (-1, 0, 1) for j in range(3)], Fq)
                    genera[res] = genera.get(res, 0) + 1
        print('   so far: points', ncomp, 'genera', genera, '(%.0f s)' % (time.time() - t0)); sys.stdout.flush()
print('RESULT case (2,2): points', ncomp, '; (b, r, genus) of the non-composite ones over all row assignments:', genera)
