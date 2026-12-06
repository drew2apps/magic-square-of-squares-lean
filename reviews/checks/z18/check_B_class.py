#!/usr/bin/env python3
"""Written by an AI model (z18), not read by a person.  Reviewer's check, not part of the repository.

Question: in computation (B) (experiments/census/theta4_719_161/e_theta.py) the level-4 curve C4 is a torsor under
E1: y^2 = x(x + 161^2)(x - 719^2), which has FULL rational 2-torsion.  The pushout g0 on C4 has div g0 = 2B with
[B] a non-zero point of E1(Q)[2] (the repository's written argument plus (I4)); the repository then says
"[B] = T'" because "E'(Q)[2] = {0, T'} (b is not a square)" -- false here (b of the working curve E_T is a square).
Which of the three points T_1 = (-25921,0), T_2 = (0,0), T_3 = (516961,0) is [B]?

Test (exact given the p-adic classes): if [B] = T_j then g0(C4(Q_p)) is a coset of the image of the Kummer map of
the dual isogeny psi_j: E1/<T_j> -> E1, whose exact annihilator under the Hilbert symbol is the image of
delta_{phi_j,p}: E_j'(Q_p) -> Q_p*/Q_p*^2 (X-coordinate on E_j' = E1/<T_j>).  So a ratio r of two g0-classes and a
class z = X(Q) of a point Q of E_j'(Q_p) with (r, z)_p = -1 proves [B] != T_j.  Points Q are found by my own
sampling with rational X (y^2 checked to be a p-adic square exactly); Hilbert symbols by my own code.

Run from anywhere: python3 -I check_B_class.py [phi1|phi2]   (imports the COPY z18/repo, never int13)
"""
import sys, os, random
from fractions import Fraction as Fr
_H = os.path.dirname(os.path.abspath(__file__))
REPO = (os.path.abspath(os.path.join(_H, '..', '..', '..')) if os.path.isdir(os.path.join(_H, '..', '..', '..', 'scripts', 'census', 'g1_full'))
        else os.path.join(os.environ.get('MSS_WORKSPACE', '<workspace>'), 'z18', 'repo'))     # in the repository: reviews/checks/z18/; here: the reviewer's copy
which = (sys.argv[1] if len(sys.argv) > 1 else 'phi2')
sys.path.insert(0, os.path.join(REPO, 'experiments', 'census', 'theta4_719_161'))
sys.argv = ['e_theta.py']
import e_theta as ET
L, RI, R2 = ET.L, ET.RI, ET.R2
import rank_fisher_theta4 as T

CAP = {}
_orig_lt = T.local_terms
def _lt(M, D, C, Nz, Xi, places, ys, **kw):
    terms, classes = _orig_lt(M, D, C, Nz, Xi, places, ys, **kw)
    CAP.setdefault('runs', []).append(dict(Xi=Xi, terms=terms, classes=classes, ys=list(ys)))
    return terms, classes
T.local_terms = _lt

sys.path.insert(0, _H)
from z18_qp import vp, cls_of, is_sq, hilb, mul, ROOTS, isog_target     # own classes and symbols

def image_sample(a, b, p, n=4000, seed=1):
    """classes of X for points (X, Y) of Y^2 = X(X^2 + a X + b) over Q_p with X rational (each certified)."""
    rng = random.Random(seed); out = set()
    out.add(cls_of(b, p))                                 # the 2-torsion point (0, 0) maps to b
    for _ in range(n):
        k = rng.randint(-4, 4); num = rng.randint(1, 10 ** 6) * rng.choice([-1, 1])
        X = Fr(num) * Fr(p) ** k
        if X == 0: continue
        f = X * (X * X + a * X + b)
        if f != 0 and is_sq(f, p): out.add(cls_of(X, p))
    return out

def main():
    k = {'phi1': 0, 'phi2': 1}[which]
    C = ET.curve(k); Rd = RI.first_descent(C['a'], C['b'])
    if which == 'phi2': x, mult, ys, Xi_used = 719, None, [521, 1042, 2], 14
    else: x, mult, ys, Xi_used = 521, None, [-719, 719, -1], -2
    C3 = ET.level3(C, Rd, x, mult)
    name = '%s#%s' % (C['lab'], str(x))
    G = L.theta4_gen_module(C, name, "E'", 'E', x, ys[0], C3, (2, 2), ET.HINTS)
    G.choose_Xi_lin = L.choose_Xi_lin_images(G, Rd)
    P = G.prepare(name, quiet=True)
    D, C3x, RD = P['D'], P['C'], P['RD']
    nd, ps = G.pencil_primes(D, known=sorted(set([2] + RD['bad'])))
    B0 = sorted(set([2] + RD['bad'] + ps))
    M = G.T.Model(D['QA'], D['QB'])
    r, S, dat = G.theta4_value(M, D, C3x, Xi_used, ys, B0, say=lambda s='': None)
    run = CAP['runs'][-1]
    print('Written by an AI model (z18), not read by a person.  check_B_class.py %s' % which)
    print('%s: working curve E_T: y^2 = x(x^2 + %d x + %d) (b a square: %s); C4 = double cover of the level-3 lift of %d, '
          'Xi = %d; S has %d primes' % (which, C['a'], C['b'], int(C['b'] ** 0.5 + 0.5) ** 2 == C['b'] or
          __import__('math').isqrt(C['b']) ** 2 == C['b'], x, Xi_used, len(S)))
    # my recomputation of the global sum from the captured classes
    for y in ys:
        prod = 1
        for p in S:
            vals = {hilb(kk, cls_of(y, p), p) for kk in run['classes'][p]}
            assert len(vals) == 1
            prod *= vals.pop()
        print('  my product over the primes of S of (g0(P_p), %d)_p: %+d; the pipeline (with R): %+d' % (y, prod, r[y]))
    verdict = {}
    for j in range(3):
        a, b = isog_target(j)
        excl = []
        for p in [2, 7, 23, 521, 719]:
            cl = run['classes'][p]
            k0 = cl[0]
            H = image_sample(a, b, p)
            for kk in cl[1:]:
                rr = mul(kk, k0, p)
                for z in H:
                    if hilb(rr, z, p) == -1: excl.append((p, rr, z))
        verdict[j] = excl
        print('  T_%d = (%d, 0): %s' % (j + 1, ROOTS[j], ('EXCLUDED at p = %s (first witness: ratio class %s, z class %s)'
              % (sorted(set(e_[0] for e_ in excl)), excl[0][1], excl[0][2])) if excl else
              'not excluded (every ratio of g0-classes pairs to +1 with every sampled class of the dual image)'))
    for p in [2, 7, 23, 521, 719]:
        print('    p = %d: classes of g0 on C4(Q_p): %s' % (p, run['classes'][p]))
    right = {'phi2': 1, 'phi1': 0}[which]; wrong = {'phi2': 0, 'phi1': 1}[which]
    ok = not verdict[right] and bool(verdict[wrong])
    for y in ys:
        prod = 1
        for p in S:
            prod *= {hilb(kk, cls_of(y, p), p) for kk in run['classes'][p]}.pop()
        ok = ok and (y < 0 or prod == r[y])
    print('# matches' if ok else '# DIFFERS')

if __name__ == '__main__':
    main()
