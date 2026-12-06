"""Written by an AI model (g2), not read by a person.
Rational plane sextics with a prescribed set X of totally even cell lines (|X| >= 6): l_x o phi = q_x^2, q_x binary
cubic forms (constants absorbed over Qbar), subject to the linear relations among the forms l_x (x in X):
   sum_x a_x l_x = 0   =>   sum_x a_x q_x^2 = 0  (7 coefficient equations per relation).
(For |X| = 6 these are the twisted cubics on the K3 surface V_X.)  GL_2 x scalars normalisation of q_1 (the first
cell of X): q_1 in {s t (t - s), s^2 t (+ torus: second normalisation by case split), s^3 (+ affine: case split)}.
Non-degeneracy: phi of rank 3 (image not a line): Rabinowitsch on each 3x3 minor of the 3 x 7 coefficient matrix of
(q_x1^2, q_x2^2, q_x3^2) for a non-concurrent basis triple x1, x2, x3 in X (if all minors vanish on a component,
the image lies on a line).  Over Q (Singular via passagemath).  Prints, per normalisation case, whether the ideal
with each minor-Rabinowitsch is the unit ideal; non-unit cases are printed with their dimension for inspection.
usage: twisted.py "cells of X as i,j;i,j;..." """
import sys, itertools
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'q1'))
from g2lib import CELLS, LINE, GRID

def run(X, verbose=True):
    n = len(X)
    # relations among the l_x
    L = matrix(QQ, [list(LINE[c]) for c in X])        # n x 3
    rel = L.left_kernel().basis()                     # vectors a with a*L = 0
    names = ['q%d_%d' % (x, i) for x in range(1, n) for i in range(4)] + ['w', 'u1', 'u2']
    R = PolynomialRing(QQ, names + ['s', 't'], order='degrevlex')
    G = R.gens_dict(); s, t = G['s'], G['t']
    basis = next(tr for tr in itertools.combinations(range(n), 3) if frozenset(X[k] for k in tr) not in GRID)
    results = []
    for case in ('st(t-s)', 's^2t', 's^3'):
        if case == 'st(t-s)': q1 = s * t * (t - s); extra = []
        elif case == 's^2t':  q1 = s * s * t; extra = ['torus']
        else:                 q1 = s ** 3; extra = ['affine']
        qs = [q1] + [sum(G['q%d_%d' % (x, i)] * s ** (3 - i) * t ** i for i in range(4)) for x in range(1, n)]
        sq = [q * q for q in qs]
        eqs = []
        for a in rel:
            F = sum(a[k] * sq[k] for k in range(n))
            eqs += [F.coefficient({s: 6 - j, t: j}) for j in range(7)]
            eqs = [e for e in eqs if e != 0]
        # residual normalisation: s^2 t: torus t -> mu t acts on q_2 coefficients; fix first non-zero coefficient of
        # q_2 among (t^3, s t^2, ...) to 1 by case split; s^3: affine t -> mu t + nu: fix q_2 via two coefficients
        subcases = [[]]
        q2c = [G['q1_%d' % i] for i in range(4)]
        if case == 's^2t':
            subcases = [[q2c[3] - 1], [q2c[3], q2c[2] - 1], [q2c[3], q2c[2], q2c[1] - 1], [q2c[3], q2c[2], q2c[1]]]
        if case == 's^3':
            # t -> mu t + nu: can kill the s t^2 coefficient of q_2 when its t^3 coefficient is nonzero, and scale it
            subcases = [[q2c[3] - 1, q2c[2]], [q2c[3], q2c[2] - 1, q2c[1]], [q2c[3], q2c[2], q2c[1] - 1],
                        [q2c[3], q2c[2], q2c[1]]]
        A = matrix(R, [[sq[k].coefficient({s: 6 - j, t: j}) for j in range(7)] for k in basis])
        minors = [A.matrix_from_columns(list(cc)).det() for cc in itertools.combinations(range(7), 3)]
        minors = [mm for mm in minors if mm != 0]
        for sc in subcases:
            nonunit = []
            for mi, mm in enumerate(minors):
                I = R.ideal(eqs + sc + [G['w'] * mm - 1, s, t])
                if not I.is_one():
                    nonunit.append((mi, I.dimension()))
                    break
            results.append((case, len(sc), 'UNIT' if not nonunit else 'NONUNIT %s' % nonunit))
            if verbose: print('  ', case, sc[:1], results[-1][2]); sys.stdout.flush()
    return results

if __name__ == '__main__':
    X = [tuple(int(v) for v in p.split(',')) for p in sys.argv[1].split(';')]
    print('Written by an AI model (g2), not read by a person. twisted.py X =', X)
    run(X)
