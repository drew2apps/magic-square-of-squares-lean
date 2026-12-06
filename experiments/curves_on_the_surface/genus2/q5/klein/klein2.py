"""Written by an AI model (g2), not read by a person.
Rational plane curves Gamma of degree d = 4e MISSING the triple points with two grid lines g1, g2 of totally even
cells (Lemma C'): for each grid line g = (P, M, Q) (M the middle cell), l_P o phi = X(tau)^2, l_Q o phi = Y(tau)^2,
l_M o phi = Z(tau)^2 with tau = (tau0, tau1) binary forms of degree e without common zero and
X = tau0^2 - 2 tau0 tau1 - tau1^2, Y = tau0^2 + 2 tau0 tau1 - tau1^2, Z = tau0^2 + tau1^2 (X^2 + Y^2 = 2 Z^2; the
constant of the conic absorbed into tau over Qbar).  phi is fixed by P1, Q1 and one cell of g2 outside g1; the other
cells of g1 u g2 give equations.  Normalisation (e = 2): source PGL_2 and the scaling of tau1: tau1_0 = st (distinct
roots) or s^2 (double root), tau1_1 with a root at t = 1 (cases).  Non-degeneracy: tau1, tau2 have no common zero of
their components (Rabinowitsch on the resultant), else Gamma passes through T.  Prints the dimension and the
minimal associated primes (small) or UNIT.  usage: klein2.py e "g1 cells" "g2 cells"  (cells i,j;i,j;i,j, middle second)"""
import sys, itertools
from sage.all__sagemath_singular import PolynomialRing, QQ, matrix
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2] / 'q1'))
from g2lib import LINE, CELLS
e = int(sys.argv[1])
g1 = [tuple(int(v) for v in p.split(',')) for p in sys.argv[2].split(';')]
g2 = [tuple(int(v) for v in p.split(',')) for p in sys.argv[3].split(';')]
names = ['a%d' % i for i in range(e + 1)] + ['b%d' % i for i in range(e + 1)] + ['c%d' % i for i in range(e + 1)] + \
        ['d%d' % i for i in range(e + 1)] + ['z1', 'z2', 's', 't']
R = PolynomialRing(QQ, names, order='degrevlex'); G = R.gens_dict(); s, t = G['s'], G['t']
def form(p): return sum(G['%s%d' % (p, i)] * s ** (e - i) * t ** i for i in range(e + 1))
def XYZ(t0, t1): return (t0 ** 2 - 2 * t0 * t1 - t1 ** 2, t0 ** 2 + 2 * t0 * t1 - t1 ** 2, t0 ** 2 + t1 ** 2)
tau1 = (form('a'), form('b')); tau2 = (form('c'), form('d'))
X1, Y1, Z1 = XYZ(*tau1); X2, Y2, Z2 = XYZ(*tau2)
val = {}
P1, M1, Q1 = g1; P2, M2, Q2 = g2
val[P1] = X1 ** 2; val[Q1] = Y1 ** 2; val[M1] = Z1 ** 2
v2 = {P2: X2 ** 2, Q2: Y2 ** 2, M2: Z2 ** 2}
c3 = next(c for c in (P2, Q2, M2) if c not in g1)
B = [P1, Q1, c3]
Mi = matrix(QQ, [list(LINE[c]) for c in B]).inverse()
vals = [val[P1], val[Q1], v2[c3]]
phi = [sum(Mi[i, k] * vals[k] for k in range(3)) for i in range(3)]
def coeffs(F): return [F.coefficient({s: 4 * e - j, t: j}) for j in range(4 * e + 1)]
eqs = []
for c, target in list(val.items()) + list(v2.items()):
    if c in B: continue
    F = sum(LINE[c][i] * phi[i] for i in range(3)) - target
    eqs += [x for x in coeffs(F) if x != 0]
def res(f, g):
    # resultant of two binary forms of degree e (dehomogenised at s = 1, homogeneous Sylvester via sage)
    from sage.all__sagemath_singular import PolynomialRing as PR
    S = PR(R, 'T'); T = S.gen()
    fa = sum(f.coefficient({s: e - i, t: i}) * T ** i for i in range(e + 1)) if False else None
    return None
# Sylvester resultant of tau = (f, g) as binary forms of degree e
def sylv(f, g):
    fc = [f.coefficient({s: e - i, t: i}) for i in range(e + 1)]
    gc = [g.coefficient({s: e - i, t: i}) for i in range(e + 1)]
    n = 2 * e; rows = []
    for k in range(e): rows.append([0] * k + fc + [0] * (e - 1 - k))
    for k in range(e): rows.append([0] * k + gc + [0] * (e - 1 - k))
    return matrix(R, rows).det()
r1 = sylv(*tau1); r2 = sylv(*tau2)
eqs += [G['z1'] * r1 - 1, G['z2'] * r2 - 1, s, t]
a = [G['a%d' % i] for i in range(e + 1)]; b = [G['b%d' % i] for i in range(e + 1)]
cases = {}
if e == 2:
    cases['tau1_0 = st, tau1_1(1) = 0'] = [a[0], a[1] - 1, a[2], b[0] + b[1] + b[2]]
    cases['tau1_0 = st, tau1_1 = t^2 (roots of tau1_1 in {0, inf})'] = [a[0], a[1] - 1, a[2], b[0], b[1], b[2] - 1]
    cases['tau1_0 = st, tau1_1 = s^2'] = [a[0], a[1] - 1, a[2], b[0] - 1, b[1], b[2]]
    cases['tau1_0 = s^2, tau1_1 = t^2 + beta s^2 (t -> t + nu s kills the st term)'] = [a[0] - 1, a[1], a[2], b[1], b[2] - 1]
    cases['tau1_0 = s^2, tau1_1 = st (b2 = 0)'] = [a[0] - 1, a[1], a[2], b[2], b[1] - 1, b[0]]
for name, nc in cases.items():
    I = R.ideal(eqs + nc)
    if I.is_one():
        print('  case %s: UNIT' % name)
    else:
        print('  case %s: NOT unit, dim %d' % (name, I.dimension()))
        for Pm in I.minimal_associated_primes():
            print('     prime dim %d: %s' % (Pm.dimension(), [str(x) for x in Pm.gens()][:14]))
    sys.stdout.flush()
