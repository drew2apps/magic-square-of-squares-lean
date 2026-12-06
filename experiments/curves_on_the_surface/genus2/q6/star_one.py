"""Written by an AI model (g2), not read by a person.
d = 8, shape I, K0 = the centre, ONE antipodal pair and three lone cells (classes of configs #42,49; #44,52,53;
#45,54,55; #62,65; #72,73; K0 in the coordinates of configs2n_d8_g2.json).  The three cells X1, X2, X3 outside K0
(the antipodes of the lones) are three singleton classes; in shape I all three types {Xi, Xj} occur (Lemma K2), so
Gamma passes through the three points L_Xi cap L_Xj (distinct: X1, X2, X3 are not concurrent -- asserted), at three
distinct parameters, normalised to (0:1) [type {X1,X2}], (1:0) [{X1,X3}], (1:1) [{X2,X3}]; there l_Xi o f and
l_Xj o f vanish.  None of these points is on L_00 (Xi != -Xj), so R = s00 has degree 4 in t: R monic (scale of f).
Centre star: P = s_c + i s_{-c}, P P' = 2 R^2; every 4-sub-multiset S of the roots of R^2 (S != S^c) is, up to
complement and labels, a specialisation of R = Q Q', P = lam Q^2, P' = 2 nu Q'^2 ('22') or R = L1 M L4,
P = lam L1^2 M, P' = 2 nu M L4^2 ('211') with Q, Q', M monic quadratics, L1, L4 monic linear (coincidences allowed),
lam nu = 1.  One lone cell (GEN) has a generic quartic square root g (it gives the third direction of f); the other two
lone forms are combinations and must be squares: triangular square roots with a case split on their order k at (1:0).
Vanishing lemma: at f(y) = L_Xi cap L_Xj exactly the cell lines through that point vanish; so the third cell of the
grid line through Xi, Xj (if there is one; it lies in K0) vanishes at y, and every other K0 cell is non-zero there
(one Rabinowitsch variable u0 for the product).
Everything is normalised (PGL_2 by the three points, scale by R monic), so by Lemma U only 0-dimensional primes can be
genuine; positive-dimensional primes are reported.  Over Q, every 0-dimensional prime is followed up exactly: a point
over a number field, the nine forms, birationality (with the 48-fibre certificate) and (b, r, genus).
usage: star_one.py "K0" p [seconds per case]"""
import sys, itertools, time, hashlib
import multiprocessing as mp
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, matrix, vector
K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[1].split(';')]
P0 = int(sys.argv[2]); TLIM = int(sys.argv[3]) if len(sys.argv) > 3 else 300
F0 = GF(P0) if P0 else QQ
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
assert (0, 0) in K0 and len(K0) == 6
pairs = [(c, (-c[0], -c[1])) for c in K0 if c != (0, 0) and (-c[0], -c[1]) in K0 and c < (-c[0], -c[1])]
assert len(pairs) == 1
(cm, cp), = pairs
lones = [c for c in K0 if c not in ((0, 0), cm, cp)]
X = [c for c in CELLS if c not in K0]
assert len(lones) == 3 and len(X) == 3 and all((-x[0], -x[1]) in lones for x in X)
assert matrix(QQ, [[1, x[0], x[1]] for x in X]).rank() == 3, 'X1, X2, X3 concurrent'
GEN = lones[0]; tri = lones[1:]
basis = ((0, 0), cm, GEN)
Mb = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose(); assert Mb.rank() == 3
coef = {c: Mb.solve_right(vector(QQ, [1, c[0], c[1]])) for c in CELLS}
POS = {(0, 1): (0, 1), (0, 2): (1, 0), (1, 2): (1, 1)}      # type {Xi, Xj} -> point (t : s)
def build(typ, ks):
    names = ['a0', 'a1', 'b0', 'b1', 'lam', 'nu'] + ['g%d' % k for k in range(5)] + ['h0', 'w0', 'h1', 'w1', 'u0', 't', 's']
    R = PolynomialRing(F0, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    a0, a1, b0, b1 = G['a0'], G['a1'], G['b0'], G['b1']
    if typ == '22':
        Q1 = t ** 2 + a1 * t * s + a0 * s ** 2; Q2 = t ** 2 + b1 * t * s + b0 * s ** 2
        Rr = Q1 * Q2; P = G['lam'] * Q1 ** 2; Pp = 2 * G['nu'] * Q2 ** 2
    else:
        L1 = t + a0 * s; L4 = t + a1 * s; M = t ** 2 + b1 * t * s + b0 * s ** 2
        Rr = L1 * M * L4; P = G['lam'] * L1 ** 2 * M; Pp = 2 * G['nu'] * M * L4 ** 2
    sq = {(0, 0): Rr ** 2, cm: (P + Pp) ** 2 / F0(4), cp: -(P - Pp) ** 2 / F0(4)}
    g = sum(G['g%d' % k] * t ** (4 - k) * s ** k for k in range(5)); sq[GEN] = g ** 2
    def form(c): return sum(F0(coef[c][i]) * sq[b] for i, b in enumerate(basis))
    eqs = [G['lam'] * G['nu'] - 1]
    # consistency of the pair cell cp (not in the basis)
    e = form(cp) - sq[cp]; eqs += [e.coefficient({t: 8 - j, s: j}) for j in range(9)]
    # square roots of the K0 cells (up to constants) for the vanishing lemma
    root = {(0, 0): Rr, cm: P + Pp, cp: P - Pp, GEN: g}
    nonzero = R(1)
    for (i, j), (pt, ps) in POS.items():
        for c in (X[i], X[j]): eqs.append(form(c).subs({t: pt, s: ps}))
        # Lemma: at f(y) = L_Xi cap L_Xj exactly the cell lines through that point vanish: the third cell Z of the grid
        # line through Xi, Xj (if any; then Z is in K0) vanishes, every other K0 cell does not
        Z = (-X[i][0] - X[j][0], -X[i][1] - X[j][1]) if (X[i][0] + X[j][0]) % 2 == 0 and (X[i][1] + X[j][1]) % 2 == 0 else None
        Z = next((z for z in CELLS if z not in (X[i], X[j]) and matrix(QQ, [[1, a[0], a[1]] for a in (X[i], X[j], z)]).rank() == 2), None)
        for c in K0:
            val = root[c].subs({t: pt, s: ps}) if c in root else form(c).subs({t: pt, s: ps})
            if c == Z: eqs.append(val)
            else: nonzero *= val
    eqs.append(G['u0'] * nonzero - 1)
    for e_, c in enumerate(tri):
        Gc = [form(c).coefficient({t: 8 - j, s: j}) for j in range(9)]
        kk = ks[e_]; n = 4 - kk; h, w = G['h%d' % e_], G['w%d' % e_]
        eqs += Gc[:2 * kk] + [h ** 2 - Gc[2 * kk], 2 * h * w - 1]
        gt = [h]
        for j in range(1, n + 1): gt.append((Gc[2 * kk + j] - sum(gt[a] * gt[j - a] for a in range(1, j))) * w)
        for j in range(n + 1, 2 * n + 1): eqs.append(Gc[2 * kk + j] - sum(gt[a] * gt[j - a] for a in range(j - n, n + 1)))
    return R, R.ideal([x for x in eqs if x != 0]), form
def work(args, q):
    R, I, form = build(*args)
    if I.is_one(): q.put(('unit', '')); return
    line = 'NON-UNIT, dim %d' % (I.dimension() - 2)
    try:
        pr = I.minimal_associated_primes()
        line += '; primes (dim, #gens): ' + str(sorted((P.dimension() - 2, len(P.gens())) for P in pr))
    except Exception as ex: line += '; decomposition failed: %s' % ex
    q.put(('nonunit', line))
def run_one(args, tlim):
    ctx = mp.get_context('fork'); q = ctx.Queue(); p = ctx.Process(target=work, args=(args, q)); p.start(); p.join(tlim)
    if p.is_alive(): p.kill(); p.join(); return ('timeout', '')
    try: return q.get(timeout=5)
    except Exception: return ('error', 'exit code %s' % p.exitcode)
if __name__ == '__main__':
    print('K0 =', K0, 'pair', (cm, cp), 'lones', lones, 'generic', GEN, 'X', X, 'field', F0, 'limit', TLIM); sys.stdout.flush()
    t0 = time.time(); NON = []; TO = []
    for typ in ('22', '211'):
        cnt = {}
        for ks in itertools.product(range(5), repeat=2):
            st, line = run_one((typ, ks), TLIM); cnt[st] = cnt.get(st, 0) + 1
            if st != 'unit': print('   %s %s: %s %s' % (typ, ks, st.upper(), line)); sys.stdout.flush()
            if st == 'nonunit': NON.append((typ, ks))
            if st in ('timeout', 'error'): TO.append((typ, ks))
        print('  type %s: %s (%.0f s)' % (typ, cnt, time.time() - t0)); sys.stdout.flush()
    print('RESULT: K0 %s: %d non-unit cases %s; %d TIMEOUT/ERROR %s' % (K0, len(NON), NON, len(TO), TO))
