"""Written by an AI model (g2), not read by a person.
d = 8 (e = 4): rational octics with the cells of K0 totally even, K0 containing a grid line.  Lemma C (b): on each
totally even grid line T the square roots are h_T (X, Z, Y)(tau_T), deg h + 2 deg tau = 4, deg tau >= 1, so
(deg h, deg tau) = (2, 1) or (0, 2).  T1: delta1 = 1: tau1 = (t, s), h1 quadratic with first non-zero coefficient 1
(3 cases); delta1 = 2: h1 = 1, tau1 = (a t^2 + b s^2, c t^2 + d s^2) (source normalised: branch points 0, oo), a = 1
or (a, c) = (0, 1).  T2 (a grid line meeting T1, if K0 has one): delta2 = 1: tau2 Moebius (first non-zero coefficient
1, 4 cases), h2 quadratic, det tau2 != 0; delta2 = 2: h2 = 1, tau2 a pair of quadratic forms with non-zero resultant.
Agreement on the shared cell; other K0 cells generic quartics; every linear relation among the forms of K0 imposed on
the squares.  Base points need no exclusion (they would give a curve of degree <= 6 with the same totally even
cells: excluded by Lemma CB / C (c) / sec. 10.5).  Emits Magma code; also runs locally over GF(p) if asked.
usage: k8.py magma-prefix "K0" | k8.py local p "K0" """
import sys, itertools, time
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1] / 'q1'))
from g2lib import CELLS, GRID
from sage.all__sagemath_singular import PolynomialRing, QQ, GF, matrix, vector

def mid(T):
    for m in T:
        o = [c for c in T if c != m]
        if (o[0][0] + o[1][0], o[0][1] + o[1][1]) == (2 * m[0], 2 * m[1]): return o[0], m, o[1]

def XYZ(u, v): return (u ** 2 - 2 * u * v - v ** 2, u ** 2 + 2 * u * v - v ** 2, u ** 2 + v ** 2)

def cases(K0):
    klein = [T for T in GRID if T <= set(K0)]
    T1 = klein[0]; T2 = next((T for T in klein[1:] if T & T1), None)
    out = []
    for d1 in (1, 2):
        c1 = range(3) if d1 == 1 else range(2)
        for n1 in c1:
            if T2 is None: out.append((d1, n1, None, None)); continue
            for d2 in (1, 2):
                c2 = range(4) if d2 == 1 else range(1)
                for n2 in c2: out.append((d1, n1, d2, n2))
    return T1, T2, out

def build(K0, case, F):
    d1, n1, d2, n2 = case
    T1, T2, _ = cases(K0)
    names = ['h0', 'h1', 'h2', 'a', 'b', 'c', 'd', 'k0', 'k1', 'k2', 'A0', 'A1', 'A2', 'A3', 'A4', 'A5']
    gen_cells = [c for c in K0 if c not in T1 and (T2 is None or c not in T2)]
    for n, c in enumerate(gen_cells): names += ['g%d_%d' % (n, k) for k in range(5)]
    names += ['z', 't', 's']
    R = PolynomialRing(F, names, order='degrevlex'); G = R.gens_dict(); t, s = G['t'], G['s']
    eqs = []; S = {}
    if d1 == 1:
        h1 = G['h0'] * t ** 2 + G['h1'] * t * s + G['h2'] * s ** 2
        hv = [G['h0'], G['h1'], G['h2']]
        eqs += hv[:n1] + [hv[n1] - 1]
        tau1 = (t, s)
        eqs += [G['a'], G['b'], G['c'], G['d']]
    else:
        h1 = R(1); eqs += [G['h0'], G['h1'], G['h2']]
        tau1 = (G['a'] * t ** 2 + G['b'] * s ** 2, G['c'] * t ** 2 + G['d'] * s ** 2)
        eqs += [G['a'] - 1] if n1 == 0 else [G['a'], G['c'] - 1]
    o1, m1, o2 = mid(T1); X, Y, Z = XYZ(*tau1)
    S[o1], S[m1], S[o2] = h1 * X, h1 * Z, h1 * Y
    rab = R(1)
    if d1 == 2: rab *= (G['a'] * G['d'] - G['b'] * G['c'])
    if T2 is not None:
        if d2 == 1:
            tv = [G['A0'], G['A1'], G['A2'], G['A3']]
            tau2 = (G['A0'] * t + G['A1'] * s, G['A2'] * t + G['A3'] * s)
            h2 = G['k0'] * t ** 2 + G['k1'] * t * s + G['k2'] * s ** 2
            eqs += tv[:n2] + [tv[n2] - 1, G['A4'], G['A5']]
            rab *= (G['A0'] * G['A3'] - G['A1'] * G['A2'])
        else:
            tau2 = (G['A0'] * t ** 2 + G['A1'] * t * s + G['A2'] * s ** 2, G['A3'] * t ** 2 + G['A4'] * t * s + G['A5'] * s ** 2)
            h2 = R(1); eqs += [G['k0'], G['k1'], G['k2']]
            # resultant of the two quadratic forms (Sylvester)
            M = matrix(R, [[G['A0'], G['A1'], G['A2'], 0], [0, G['A0'], G['A1'], G['A2']],
                           [G['A3'], G['A4'], G['A5'], 0], [0, G['A3'], G['A4'], G['A5']]])
            rab *= M.det()
        p1, m2, p2 = mid(T2); X2, Y2, Z2 = XYZ(*tau2)
        val2 = {p1: h2 * X2, m2: h2 * Z2, p2: h2 * Y2}
        sh = next(iter(T1 & T2))
        diff = S[sh] - val2[sh]
        eqs += [diff.coefficient({t: 4 - k, s: k}) for k in range(5)]
        for cc, v in val2.items():
            if cc != sh: S[cc] = v
    else:
        eqs += [G['A%d' % k] for k in range(6)] + [G['k0'], G['k1'], G['k2']]
    for n, c in enumerate(gen_cells):
        S[c] = sum(G['g%d_%d' % (n, k)] * t ** (4 - k) * s ** k for k in range(5))
    par = [c for c in K0 if c not in gen_cells]
    basis = next(tr for tr in itertools.combinations(par + gen_cells, 3)
                 if matrix(QQ, [[1, c[0], c[1]] for c in tr]).rank() == 3)
    M = matrix(QQ, [[1, c[0], c[1]] for c in basis]).transpose()
    for c in K0:
        if c in basis: continue
        lam = M.solve_right(vector(QQ, [1, c[0], c[1]]))
        diff = sum(F(lam[i]) * S[basis[i]] ** 2 for i in range(3)) - S[c] ** 2
        if diff != 0: eqs += [diff.coefficient({t: 8 - k, s: k}) for k in range(9)]
    if rab != 1: eqs.append(G['z'] * rab - 1)
    else: eqs.append(G['z'])
    return R, [e for e in eqs if e != 0]

def magma_block(K0, case, tag):
    R, eqs = build(K0, case, QQ)
    order = [str(v) for v in R.gens()]
    used = sorted(set(str(v) for q in eqs for v in q.variables()), key=order.index)
    txt = 'R<%s> := PolynomialRing(Rationals(), %d, "grevlex");\n' % (','.join(used), len(used))
    txt += 'I := ideal<R | %s>;\n' % ', '.join(str(q).replace(' ', '') for q in eqs)
    txt += 'tt := Cputime(); gb := GroebnerBasis(I); printf "%s: unit=%%o dim=%%o time %%o\\n", gb eq [R!1], (gb eq [R!1]) select -1 else Dimension(I), Cputime(tt);\n' % tag
    return txt

if __name__ == '__main__':
    if sys.argv[1] == 'local':
        p = int(sys.argv[2]); K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[3].split(';')]
        T1, T2, cs = cases(K0)
        print('K0', K0, 'T1', sorted(T1), 'T2', sorted(T2) if T2 else None, len(cs), 'cases'); sys.stdout.flush()
        for cs1 in cs:
            R, eqs = build(K0, cs1, GF(p)); t0 = time.time(); I = R.ideal(eqs)
            one = I.is_one(); print('  case', cs1, 'UNIT' if one else 'dim %d' % (I.dimension() - 2), round(time.time() - t0, 1)); sys.stdout.flush()
    else:
        pre = sys.argv[1]; K0 = [tuple(int(v) for v in x.split(',')) for x in sys.argv[2].split(';')]
        T1, T2, cs = cases(K0)
        head = '// Written by an AI model (g2), not read by a person. Generated by k8.py; K0 = %s\n' % sys.argv[2]
        files = []; cur = head
        for cs1 in cs:
            blk = magma_block(K0, cs1, '%s %s' % (sys.argv[2], cs1))
            if len(cur) + len(blk) > 45000: files.append(cur); cur = head
            cur += blk
        files.append(cur)
        for i, f in enumerate(files): open('%s_%02d.m' % (pre, i), 'w').write(f)
        print(len(cs), 'cases,', len(files), 'files', [len(f) for f in files])
