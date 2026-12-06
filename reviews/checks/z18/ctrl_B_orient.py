#!/usr/bin/env python3
"""Written by an AI model (z18), not read by a person.  Reviewer's control, not part of the repository.

Control for computation (B)'s ORIENTATION: the level-4 curve C4 a torsor under a curve E with full rational
2-torsion (the working curve E_T has b a square), built with exactly B's code path (t11_lib.level3_lift,
analyse3, find_conic; rank_fisher_theta4_gen.prepare, choose_Xi_lin_images, theta4_value), on
    E: y^2 = x(x + 17)(x - 9)   (rank 2: points (-16, 20), (-9, 36); A's control (-17, 9)),
with T = (0, 0) (or another root, argument 1).  Every class of both 2-isogeny Selmer groups is the image of a rational
point (bound 2 = rank), so Theta_4(x, z) MUST be 0 (+1) for every lifted x and every z.  Finder mode (PARI qfsolve and
t11_lib.find_conic) -- the conic points are inputs re-checked exactly by rank_fisher5, as in B.  Hints go to
z18/ctrl_hints.json (never into the repository).

    python3 -I ctrl_B_orient.py [root_index]     root_index 0: T = (-17,0), 1: T = (0,0), 2: T = (9,0)
"""
import sys, os, json, time
from fractions import Fraction as Fr
from math import isqrt
_H = os.path.dirname(os.path.abspath(__file__))
REPO = (os.path.abspath(os.path.join(_H, '..', '..', '..')) if os.path.isdir(os.path.join(_H, '..', '..', '..', 'scripts', 'census', 'g1_full'))
        else os.path.join(os.environ.get('MSS_WORKSPACE', '<workspace>'), 'z18', 'repo'))     # in the repository: reviews/checks/z18/; here: the reviewer's copy
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(REPO, 'experiments', 'census_extended', 'fisher_pairings_rank_one_rows'))
sys.path.insert(0, os.path.join(REPO, 'experiments', 'census', 'theta4_719_161'))
k = int(sys.argv[1]) if len(sys.argv) > 1 else 1
CURVE = sys.argv[2] if len(sys.argv) > 2 else '17_9'
sys.argv = sys.argv[:1]
import explore_common as X          # finder: rank_indep's conic points by qfsolve (and a second point where N = 0)
L = X.L; RI = L.RI; R2 = L.R2
quiet = lambda s='': None
if CURVE == '17_9':  ROOTS, PTS_E = [-17, 0, 9], [(-16, 20), (-9, 36)]          # rank 2: Theta_4 must be 0
elif CURVE == '202_9': ROOTS, PTS_E = [0, 202, 9], []                            # A's control (C): BSD predicts != 0
elif CURVE == 'm13_199': ROOTS, PTS_E = [0, -13, 199], []                        # A's control (C): BSD predicts != 0
HINTS = os.path.join(HERE, 'ctrl_hints_%s.json' % CURVE)
_DL = R2.DLam
class DLamSkip(_DL):
    # z18: a level-2 lift with a rational point over p_X or p_Y (special_rational, refused by t11_lib.level3_lift:159
    # with an assertion) is skipped like a lift without conic point, so that the next lam is tried.  Nothing else changes.
    def __init__(self, *a, **kw):
        super().__init__(*a, **kw)
        if self.special_rational: raise AssertionError('no conic point (z18: special rational fibre, skipped)')
R2.DLam = DLamSkip

def curve(k):
    e = ROOTS[k]; o = [r for r in ROOTS if r != e]
    a0, b0 = 2 * e - o[0] - o[1], (e - o[0]) * (e - o[1])
    a, b = -2 * a0, a0 * a0 - 4 * b0
    ap, bp = -2 * a, a * a - 4 * b
    assert (ap, bp) == (4 * a0, 16 * b0)
    pts, ptsp = [], []
    # points of E_T: images of E's points are not needed; take x = +-sqrt b when on the curve, else search small x
    for x0 in range(-200, 201):
        if x0 == 0: continue
        y2 = x0 * (x0 * x0 + a * x0 + b)
        if y2 > 0 and isqrt(y2) ** 2 == y2: pts.append((Fr(x0), Fr(isqrt(y2))))
    # points of E' = E (x -> 4x): 4 * (x - e) for the points of E, and the 2-torsion
    for (x, y) in PTS_E + [(o[0], 0), (o[1], 0)]:
        X_, Y_ = 4 * (x - e), 8 * y
        assert Y_ * Y_ == X_ * (X_ * X_ + ap * X_ + bp)
        ptsp.append((Fr(X_), Fr(Y_)))
    # z18: theta4_gen_module needs some (x, y) with x != 0 only for its printed image list (prepare's 'imgs', unused here)
    if not pts: pts = [(Fr(1), Fr(0))]
    return dict(lab='CTRL%sphi%d' % (CURVE, k + 1), a=a, b=b, ap=ap, bp=bp, pts=pts[:4], ptsp=ptsp, mi=[0, a, 0, b, 0], T=e)

def main():
    t0 = time.time()
    C = curve(k); Rd = RI.first_descent(C['a'], C['b'])
    print('Written by an AI model (z18), not read by a person.  ctrl_B_orient.py, T = (%d, 0)' % ROOTS[k])
    print('E_T: y^2 = x(x^2 + %d x + %d) (b a square: %s); E\' side = E: a\' = %d, b\' = %d'
          % (C['a'], C['b'], C['b'] > 0 and isqrt(C['b']) ** 2 == C['b'], C['ap'], C['bp']))
    print('  first descent: E side (d | b) %s; E\' side (d\' | b\') %s' % (sorted(Rd['S'], key=abs), sorted(Rd['Sp'], key=abs)))
    imgEp = sorted({RI.sqfree_part(int(P[0].numerator * P[0].denominator)) for P in C['ptsp'] if P[0] != 0} | {RI.sqfree_part(C['bp'])}, key=abs)
    print('  classes of rational points of E (X-classes on the E\' side): %s' % imgEp)
    lifts = [z for z in sorted(Rd['Sp'], key=lambda z: (abs(z), -z)) if z != 1]
    ys = [z for z in sorted(Rd['S'], key=lambda z: (abs(z), -z)) if z != 1]
    H = json.load(open(HINTS)) if os.path.exists(HINTS) else {}
    results = []
    for x in lifts:
        try:
            C3, pv = L.level3_lift(C, Rd, "E'", x, say=quiet)
        except AssertionError as ex:
            import traceback; tb = traceback.extract_tb(ex.__traceback__)[-1]; print('  lift %d: no level-3 lift (%s at %s:%d)' % (x, str(ex)[:80], os.path.basename(tb.filename), tb.lineno)); continue
        name = '%s#%d' % (C['lab'], x)
        try:
            R = L.analyse3(name, "E'", C3, x)
        except AssertionError as ex:
            import traceback; tb = traceback.extract_tb(ex.__traceback__)[-1]; print('  lift %d: rank_fisher5 refuses C3 (%s at %s:%d)' % (x, str(ex)[:90], os.path.basename(tb.filename), tb.lineno)); continue
        print('  lift %d: C3 lam = %s, xi = %s; cone fields Q(sqrt %d), Q(sqrt %d)' % (x, C3['lam'], C3['xi'],
              RI.sqfree_part(int(R['dU'])), RI.sqfree_part(int(R['dV']))))
        for PAIR in ('U', 'V'):
            key = '%s|E\'' % name + ('|V' if PAIR == 'V' else '')
            if key not in H:
                h = L.find_conic(R, PAIR, key, verbose=False)
                assert h, 'no conic point found for %s' % key
                H[key] = h; json.dump(H, open(HINTS, 'w'), indent=1, sort_keys=True)
        G = L.theta4_gen_module(C, name, "E'", 'E', x, ys[0], C3, (2, 2), HINTS)
        G.choose_Xi_lin = L.choose_Xi_lin_images(G, Rd)
        P = G.prepare(name, quiet=True)
        D, C3x, RD = P['D'], P['C'], P['RD']
        nd, ps = G.pencil_primes(D, known=sorted(set([2] + RD['bad'])))
        B0 = sorted(set([2] + RD['bad'] + ps))
        M = G.T.Model(D['QA'], D['QB'])
        places = sorted(set([2, 3, 5, 7, 11, 13] + B0))
        sols, K, Rs = G.choose_Xi_lin(M, D, C3x, places, say=quiet)
        print('    level-4 twists: %s' % sols)
        for Xi in sols[:4]:
            try:
                r, S, _ = G.theta4_value(M, D, C3x, Xi, ys, B0, say=quiet)
            except AssertionError as ex:
                print('    Xi = %d: not used (%s)' % (Xi, str(ex)[:80])); continue
            r5, _, _ = G.theta4_value(M, D, C3x, Xi, ys, B0, say=quiet, kmul=True)
            assert r5 == r
            print('    Xi = %d: Theta_4(%d, z) for z = %s: %s  (K5 agrees; |S| = %d)' % (Xi, x, ys, ' '.join('%+d' % r[z] for z in ys), len(S)))
            results.append((x, Xi, r))
    bad = [(x, Xi, r) for (x, Xi, r) in results if any(v == -1 for v in r.values())]
    print('SUMMARY: %d level-4 computations, %d with a non-zero value (expected: %s); %.0f s'
          % (len(results), len(bad), 'all 0 (rank 2)' if CURVE == '17_9' else 'non-zero against the non-torsion class (BSD prediction)', time.time() - t0))
    ok = bool(results) and ((not bad) if CURVE == '17_9' else bool(bad))
    print('# matches' if ok else '# DIFFERS')

if __name__ == '__main__':
    main()
