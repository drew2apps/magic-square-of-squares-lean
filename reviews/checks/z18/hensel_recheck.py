#!/usr/bin/env python3
"""Written by an AI model (z18), not read by a person.  Reviewer's check, not part of the repository.

Re-derives the local terms of the four main Theta_4 computations ((A) isogenies A and B, theta4_E1.py; (B) phi2 and
phi1, e_theta.py) from Hensel-certified points of C4(Z_p), with my own square classes and Hilbert symbols
(check_B_class.py), PARI's p-adic points used only as starting values: a point x (integers, primitive, a unit
coordinate fixed) with v(F_i(x)) >= 2 v(J) + 1 for the three equations F = (QA, QB, Xi W^2 - f0) and some 3x3 minor J
of their Jacobian in the other four coordinates lifts to x* in C4(Z_p) with x* = x mod p^(k - v(J)), k = min v(F_i(x))
(multivariate Hensel); the classes of R3^0(x*) and W N1^0(x*) equal those at x when their valuations leave room (+3
at p = 2, +1 at odd p).  The place set S and g0 are the pipeline's (captured); the real term is the pipeline's
(all main y are positive except in phi1, where it is reported).

    python3 -I hensel_recheck.py A|B|phi2|phi1
"""
import sys, os, itertools
which = sys.argv[1]
EXTRA = int(sys.argv[2]) if len(sys.argv) > 2 else 0
sys.argv = sys.argv[:1]
_H = os.path.dirname(os.path.abspath(__file__))
REPO = (os.path.abspath(os.path.join(_H, '..', '..', '..')) if os.path.isdir(os.path.join(_H, '..', '..', '..', 'scripts', 'census', 'g1_full'))
        else os.path.join(os.environ.get('MSS_WORKSPACE', '<workspace>'), 'z18', 'repo'))     # in the repository: reviews/checks/z18/; here: the reviewer's copy
sys.path.insert(0, _H)
from z18_qp import cls_of, hilb                   # own classes and symbols
import check_B_class as CB
import sympy as sp
import rank_fisher_theta4 as T
import rank_fisher_theta4_gen as TG
from rank_fisher_theta4 import pari, c, d, e, g, W

CAPT = []
_orig = TG.theta4_value
def _cap(M, D, C, Xi, ys, B0, label='', say=None, kmul=False, kap=None):
    out = _orig(M, D, C, Xi, ys, B0, label=label, say=(say or (lambda s='': None)), kmul=kmul, kap=kap)
    if not kmul and not label: CAPT.append(dict(M=M, D=D, C=C, Xi=Xi, ys=list(ys), out=out[0], S=out[1], dat=out[2]))
    return out
TG.theta4_value = _cap

def vp(n, p):
    n = int(n)
    if n == 0: return 10 ** 9
    k = 0
    while n % p == 0: n //= p; k += 1
    return k
def ev(P_, x):
    tot = 0
    for mon, co in P_.terms():
        t_ = sp.Rational(co)
        for xi, ei in zip(x, mon): t_ *= xi ** ei
        tot += t_
    return tot
def det3(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

def recheck(cap):
    M, D, C, Xi, ys, S = cap['M'], cap['D'], cap['C'], cap['Xi'], cap['ys'], cap['S']
    Nz = cap['dat']['Nz']
    V5 = (c, d, e, g, W)
    Fs = [sp.Poly(D['QA'], *V5), sp.Poly(D['QB'], *V5), sp.Poly(sp.expand(Xi * W ** 2 - D['f0'].as_expr()), *V5)]
    J = [[sp.Poly(sp.diff(F.as_expr(), v_), *V5) for v_ in V5] for F in Fs]
    R30 = sp.Poly(Nz['R30'].as_expr(), *V5); WN1 = sp.Poly(sp.expand(W * Nz['N10'].as_expr()), *V5)
    prod = {z: 1 for z in ys}; tot = 0; lines = []
    for p in S:
        terms = {z: set() for z in ys}; n_ok = 0; npts = 0
        for rnd, sds in enumerate(((1, 2, 7, 8), tuple(range(9, 21)))):
            if rnd and n_ok >= 2: break
            pts = []
            for sd in sds: pts += T.c4_points(M, D, C, Xi, p, 40 if not rnd else 150, sd)
            npts += len(pts)
            for Pt in pts:
                vmin = min(int(pari.valuation(z_, p)) for z_ in Pt)
                N = min(int(pari.padicprec(z_, p)) for z_ in Pt) - vmin
                x = [int(pari.lift(z_ / pari('%d' % p) ** vmin + pari('O(%d^%d)' % (p, N)))) for z_ in Pt]
                Fv = [ev(F, x) for F in Fs]
                k = min(vp(f_, p) for f_ in Fv)
                j0 = next((j for j in range(5) if x[j] % p), None)
                if j0 is None: continue
                Jv = [[ev(J[i][j], x) for j in range(5)] for i in range(3)]
                best = None
                for cols in itertools.combinations([j for j in range(5) if j != j0], 3):
                    dt = det3([[Jv[i][cols[jj]] for jj in range(3)] for i in range(3)])
                    if dt != 0 and (best is None or vp(dt, p) < best): best = vp(dt, p)
                if best is None or k < 2 * best + 1: continue
                room = k - best
                num, den = ev(R30, x), ev(WN1, x)
                if num == 0 or den == 0: continue
                need = 3 if p == 2 else 1
                if vp(num, p) + need > room or vp(den, p) + need > room: continue
                from fractions import Fraction as Fr
                nq, dq = sp.Rational(num), sp.Rational(den)
                kk = cls_of(Fr(int(nq.p), int(nq.q)) * Fr(int(dq.p), int(dq.q)), p)
                for z in ys: terms[z].add(hilb(kk, cls_of(z, p), p))
                n_ok += 1
        assert n_ok > 0, 'no Hensel-certified point at p = %d' % p
        tp = {}
        for z in ys:
            assert len(terms[z]) == 1, 'the term at %d depends on the point' % p
            tp[z] = terms[z].pop(); prod[z] *= tp[z]
        tot += n_ok
        if any(v == -1 for v in tp.values()):
            lines.append('    p = %d: %d certified points; terms %s' % (p, n_ok, ' '.join('%d:%+d' % (z, tp[z]) for z in ys)))
    return prod, tot, lines

def main():
    if which in ('A', 'B'):
        CB.ET.RI.find_conic_point = CB.ET._orig_find   # undo e_theta's hint-only patch (A uses the repository's finder)
        import theta4_E1 as A_                    # from the copy (CB put r12e on the path; add A's folder)
    if which in ('phi2', 'phi1'):
        CB.which = which
        import io, contextlib
        with contextlib.redirect_stdout(io.StringIO()): CB.main()
    else:
        r1, r2, r3 = -161 ** 2, 0, 719 ** 2
        e3 = r2 if which == 'A' else r1
        e1, e2 = sorted(r - e3 for r in (r1, r2, r3) if r != e3)
        A_.QUIET[0] = True
        A_.full('440,279 E1 (kernel (%d,0)) z18' % e3, e1, e2)
    cap = CAPT[0]
    if EXTRA:
        # a test of the good-reduction argument (not a proof): the terms at primes outside S must all be +1
        cap2 = dict(cap); cap2['S'] = [p for p in range(47, EXTRA) if pari.isprime(p) and p not in cap['S']]
        prod2, tot2, lines2 = recheck(cap2)
        print('  outside S: %d primes 47 <= p < %d not in S, %d Hensel-certified points; a term -1 at: %s'
              % (len(cap2['S']), EXTRA, tot2, lines2 if lines2 else 'no prime'))
    prod, tot, lines = recheck(cap)
    print('Written by an AI model (z18), not read by a person.  hensel_recheck.py %s: Xi = %d, |S| = %d, y in %s'
          % (which, cap['Xi'], len(cap['S']), cap['ys']))
    for l in lines: print(l)
    for z in cap['ys']:
        print('  y = %d: product over the primes of S of Hensel-certified terms (own symbols) %+d; pipeline (with R) %+d'
              % (z, prod[z], cap['out'][z]))
    print('  %d Hensel-certified points in all' % tot)
    ok = all(prod[z] == cap['out'][z] for z in cap['ys'] if z > 0) and (not EXTRA or not lines2)
    print('# matches' if ok else '# DIFFERS')

if __name__ == '__main__':
    sys.path.insert(0, os.path.join(REPO, 'experiments', 'census', 'theta4_440_279'))
    main()
