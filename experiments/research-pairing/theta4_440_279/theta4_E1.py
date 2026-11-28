#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Fisher's pairing Theta_4 (T. Fisher, arXiv:1509.03234, Sects. 2, 3, 7) for the 2-isogeny
    phi: E -> E',   E = E1: y^2 = x(x + 161^2)(x - 719^2)  (T = (0,0)),
                    E' = E_A: Y^2 = X(X^2 + 982080 X + 542882^2)   (torsion Z/4; b' is a square),
computed with the repository's modules (scripts/g1_full/rank_indep, rank_second, rank_fisher, rank_fisher5,
rank_fisher_theta4, rank_fisher_theta4_gen, rank_fisher_theta4_find), imported by path and NOT modified.
and the same for the second isogeny of E1 with a Z/4 neighbour (T = (-161^2, 0), E' = E_B).  The non-torsion class
of S_1 = S^(phi)(E/Q) is lifted on the E' side, so C3 is a torsor under E = E1 and C4 a torsor under E', whose
rational 2-torsion is {0, T'} only.

    python3 -I experiments/research-pairing/theta4_440_279/theta4_E1.py            (about 25 s; output theta4_E1.txt)
    python3 -I experiments/research-pairing/theta4_440_279/theta4_E1.py --write    also writes theta4_E1_detail.txt
The standard output holds only facts that do not depend on the conic points or on PARI's choices; the full log
(level-2 lifts, twists, k_1, k_3, every local term) is the detail file, which does depend on the hints file.

WHAT DIFFERS FROM THE FIVE CURVES OF rank_fisher*.py (and how it is handled here):
 (a) a^2 - 4b is a positive square (E has full 2-torsion): rank_indep.first_descent and rank_fisher.analyse refuse
     it by assertion; their bodies are re-done here without those assertions (same functions underneath).
 (b) both cone pairs of C3' lie over the SAME field L = L' = Q(sqrt 521) (disc U disc V is a square), which
     rank_fisher5.analyse step (4) and rank_fisher_theta4_gen.setup_gen (D1 != D3) refuse.  Step (4) there is used
     to identify the partition {roots of U | roots of V} with the point T; here that identification is by the
     written argument in NOTES.md (the involution (e, g) -> -(e, g) of C3' is the translation by T and its fixed
     lines carry the vertices of the two pairs).  The assertion is bypassed for exactly the value dU dV.
 (c) the conic points over L are found by the repository's finder (PARI, lattice reduction) at run time and are
     re-checked exactly by rank_fisher5.analyse; they are cached in theta4_E1_hints.json next to this script.
Printed facts do not depend on PARI's choices except the hints (inputs, re-checked).  Last line: # matches / # DIFFERS.
"""
import sys, os, json, time, random
from pathlib import Path
from math import isqrt
from fractions import Fraction as Fr
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'scripts' / 'g1_full'))
ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
FLAGS = [a for a in sys.argv[1:] if a.startswith('--')]
sys.argv = sys.argv[:1]
import sympy as sp
_fd = os.dup(1); _nul = os.open(os.devnull, os.O_WRONLY); sys.stdout.flush(); os.dup2(_nul, 1)   # PARI's stack messages
try:
    import rank_indep as RI, rank_second as R2, rank_fisher as RF, rank_fisher5 as R5
    import rank_fisher_theta4 as T, rank_fisher_theta4_gen as TG, rank_fisher_theta4_find as FD
    from rank_fisher_theta4 import pari
    import conic_lattice_find as CL
finally:
    sys.stdout.flush(); os.dup2(_fd, 1); os.close(_fd); os.close(_nul)

OUT = []; DETAIL = []; QUIET = [False]
def say(s=''):
    if not QUIET[0]: print(s, flush=True)
    OUT.append(s); DETAIL.append(s)
def detail(s=''):
    DETAIL.append(s)
TG.say = detail

def span(vals):
    out = {1}
    for v in vals:
        out |= {T.sqfree(v * w) for w in out}
    return out

def torsion_classes(e1, e2):
    """x-classes of the rational torsion on E: y^2 = x(x - e1)(x - e2) (in S'_1) and on E' (in S_1): on E' the
    points with X = +-(e1 - e2) (of order 4 when on the curve) and T' (class b' = a square)."""
    a, b = -(e1 + e2), e1 * e2
    ap, bp = -2 * a, a * a - 4 * b
    c = abs(e1 - e2)
    return span([e1, e2]), span([x for x in (c, -c) if T.is_rat_square(Fr(x) * (Fr(x) ** 2 + ap * x + bp))])

def first_descent(a, b):
    ap, bp = -2 * a, a * a - 4 * b
    bad = sorted(set([2]) | set(RI.factor_int(abs(b))) | set(RI.factor_int(abs(bp))))
    S, locS = RI.selmer(a, b, bad); Sp, locSp = RI.selmer(ap, bp, bad)
    return dict(a=a, b=b, ap=ap, bp=bp, bad=bad, S=S, Sp=Sp, locS=locS, locSp=locSp)

def find_hint(R, PAIR, seed=1):
    """body of rank_fisher_theta4_find.find, for an analysed curve R (a finder; the result is re-checked)."""
    t = FD.t
    if PAIR == 'U': h0, Bq, v1, v2, dd = R['h0'], R['Bq'], R5.e, R5.g, R['dU']
    else: h0, Bq, v1, v2, dd = R['coneV'][3], R['coneV'][4], R5.c, R5.d, R['dV']
    D0, m = FD.sqfree_split(dd)
    K = FD.QF(D0)
    def topari(expr):
        P_ = sp.Poly(sp.expand(expr), t)
        return K.el(P_.coeff_monomial(1), '(%s)*%d' % (P_.coeff_monomial(t), m))
    P = sp.Poly(Bq, v1, v2)
    b20, b11, b02 = [topari(P.coeff_monomial(mm)) for mm in (v1 ** 2, v1 * v2, v2 ** 2)]
    h0p = topari(h0)
    A1 = -4 * b20 * h0p; B1 = b11 ** 2 - 4 * b20 * b02
    A2, sa = K.sqred(A1); B2, sb = K.sqred(B1)
    pt = CL.find_point(D0, A2, B2, tries=20, nvec=3000, Rmul=8, npair=400, verbose=False, seed=seed)
    assert pt is not None, 'the lattice finder found no point'
    E_, Zr, gr = pt
    E_ = pari.Mod(pari.lift(E_), K.pol); Zr = pari.Mod(pari.lift(Zr), K.pol); gr = pari.Mod(pari.lift(gr), K.pol)
    Z = Zr / sa; gg = gr / sb
    ee = (E_ - b11 * gg) / (2 * b20)
    assert h0p * Z ** 2 + b20 * ee ** 2 + b11 * ee * gg + b02 * gg ** 2 == 0
    def out(z):
        z = z.lift(); return [str(pari.polcoef(z, 0, 'y')), str(pari.polcoef(z, 1, 'y'))]
    if PAIR == 'U': return dict(D0=D0, m=m, Z=out(Z), e=out(ee), g=out(gg))
    return dict(D0=D0, m=m, Z=out(Z), c=out(ee), d=out(gg))

def setup(R):
    """rank_fisher_theta4_gen.setup_gen without the assertion D1 != D3."""
    c, d, e, g = T.VS
    QA, QB = sp.expand(R['QA']), sp.expand(R['QB'])
    for Q_ in (QA, QB):
        assert all(sp.Rational(k).q == 1 for k in sp.Poly(Q_, *T.VS).coeffs())
    dU, dV = int(R['dU']), int(R['dV'])
    D1, D3 = T.sqfree(dU), T.sqfree(dV)
    m1, m3 = isqrt(dU // D1), isqrt(dV // D3)
    assert m1 * m1 * D1 == dU and m3 * m3 * D3 == dV
    al1, B1 = T.split_t(R['pushout']['l1'], D1, sp.Rational(1, m1))
    al3, B3 = T.split_t(R['pushout3']['l3'], D3, sp.Rational(1, m3))
    B1 = sp.expand(B1 * m1 * m1); B3 = sp.expand(B3 * m3 * m3)
    f = sp.expand(R['pushout']['f']); fd = sp.expand(R['pushout3']['f'])
    assert sp.expand(al1 ** 2 - D1 * B1 ** 2 - f) == 0, 'f != N(l_1)'
    assert sp.expand(al3 ** 2 - D3 * B3 ** 2 - fd) == 0, 'f_dag != N(l_3)'
    q = sp.expand(R['comp']['q']); cc = Fr(str(R['comp']['c']))
    assert T.in_ideal_C3(sp.expand(f * fd - sp.Rational(cc.numerator, cc.denominator) * q * q), QA, QB)
    s0, f0 = T.poly_int(f, T.VS)
    return dict(QA=QA, QB=QB, D1=D1, D3=D3, al1=al1, B1=B1, al3=al3, B3=B3, f=f, fd=fd, q=q, c=cc,
                s0=Fr(int(s0.p), int(s0.q)), f0=f0)

def run(name, a, b, lifted, y, tors_y, lam_pick=0, seed=1):
    """E: y^2 = x(x^2 + a x + b); lifted: class of S_1 (d' | b'), lifted on the E' side; y: class of S'_1 (d | b);
    tors_y: classes of S'_1 that are images of rational points of E (they must pair to 0: control K2)."""
    t0 = time.time()
    ap, bp = -2 * a, a * a - 4 * b
    R1 = first_descent(a, b)
    say('%s: E: y^2 = x(x^2 + a x + b), a = %d, b = %d;  E\': a\' = %d, b\' = %d' % (name, a, b, ap, bp))
    for p in R1['bad']:
        assert R1['locS'][p][0] == R1['locS'][p][1] and R1['locSp'][p][0] == R1['locSp'][p][1], 'a local image is not certified'
    say('  (1) first descent, bad primes %s, every local image certified (possible = certified at each prime):' % R1['bad'])
    say('      S\'_1 = S^(phihat)(E\'/Q) (classes d | b): %s;  S_1 = S^(phi)(E/Q) (classes d\' | b\'): %s'
        % (sorted(R1['S'], key=lambda z: (abs(z), -z)), sorted(R1['Sp'], key=lambda z: (abs(z), -z))))
    say('      2-isogeny descent bound: %d + %d - 2 = %d' % (RF.log2(len(R1['S'])), RF.log2(len(R1['Sp'])),
                                                              RF.log2(len(R1['S'])) + RF.log2(len(R1['Sp'])) - 2))
    assert lifted in R1['Sp'] and y in R1['S']
    P0 = RI.find_conic_point(lifted, ap, bp // lifted)
    surv, info = RI.second_descent(lifted, ap, bp, P0, stop_at_first=False)
    U, V = info['U'], info['V']
    R2.check_conic_forms(lifted, ap, bp // lifted, U, V, P0[2])
    say('  (2) level 2, class %d of S_1: %d lifts D_lam survive the local tests' % (lifted, len(surv)))
    detail('      lam in %s' % sorted(surv, key=lambda z: (abs(z), -z)))
    rows = []
    for lam in sorted(surv, key=lambda z: (abs(z), -z)):
        D = R2.DLam(lam, U, V, bad=info['primes'])
        th2 = {z: D.pairing(z)[0] for z in sorted(R1['S'], key=lambda z: (abs(z), -z))}
        if D.special_rational:
            # a rational point of D_lam on the fibre over p_X or p_Y (possible when the class comes from a rational
            # point: controls of rank 2); noted, the lift is used
            detail('      lam = %d: D_lam has a rational point over p_X or p_Y (a zero of l_X l_Y; only the flag differs)' % lam)
        res = RF.selmer_set_level3(D, R1, "E'")
        ok = res['nonempty'] is True and RF.certify_C3(res)
        rows.append((lam, D, res, ok))
        detail('      lam = %d: Theta_2(%d, z) for z in S\'_1: %s; level-3 Selmer set %s'
            % (lam, lifted, ' '.join('%d:%+d' % kv for kv in th2.items()),
               ('non-empty, C3 with xi = %d checked locally soluble at R and %d primes' % (res['xi'], len(res['places']) - 1)) if ok else 'not certified'))
        assert all(v == 1 for v in th2.values()), 'Theta_2 is not trivial'
    say('      on each of them Theta_2(%d, z) = +1 for every z in S\'_1 (local points at every bad place of D_lam and at R), and '
        'the level-3 Selmer set is non-empty with a C3 checked locally soluble: %s' % (lifted, all(r[3] for r in rows)))
    lam, D2, res, ok = [r for r in rows if r[3]][lam_pick]
    r3 = res
    C = dict(lam=str(D2.lam), U=[str(c_) for c_ in D2.U], V=[str(c_) for c_ in D2.V],
             l_X=[str(c_) for c_ in r3['D'].X['l']], l_Y=[str(c_) for c_ in r3['D'].Y['l']],
             p_X=[str(c_) for c_ in r3['D'].X['P']], p_Y=[str(c_) for c_ in r3['D'].Y['P']], xi=str(r3['xi']),
             local_points={str(v): [str(x_) for x_ in P] for v, P in r3['cert'].items()})
    detail('  (3) level-3 curve used: lam = %s, xi = %s' % (C['lam'], C['xi']))
    dU = int(C['U'][1]) ** 2 - 4 * int(C['U'][0]) * int(C['U'][2]); dV = int(C['V'][1]) ** 2 - 4 * int(C['V'][0]) * int(C['V'][2])
    orig = R5.issq
    R5.issq = lambda n: False if n == dU * dV else orig(n)        # (b) of the docstring
    assert not orig(dU) and not orig(dV)
    say('  (3) cone fields of C3\': Q(sqrt %d) for the U-pair, Q(sqrt %d) for the V-pair; the same field: %s'
        % (T.sqfree(dU), T.sqfree(dV), T.sqfree(dU) == T.sqfree(dV)))
    key = '%s|%s' % (name, "E'")
    HF = HERE / 'theta4_E1_hints.json'
    H = json.load(open(HF)) if HF.exists() else {}
    hk = '%s|lam=%s|xi=%s|seed=%d' % (key, C['lam'], C['xi'], seed)
    if hk not in H:
        R5.HINTS.pop(key, None); R5.HINTS.pop(key + '|V', None)
        Rn = R5.analyse(name, "E'", C, dd=lifted)
        H[hk] = dict(U=find_hint(Rn, 'U', seed), V=find_hint(Rn, 'V', seed + 1))
        H['_note'] = 'Written by an AI model, not read by a person.  Conic points found by PARI (inputs, re-checked exactly by rank_fisher5.analyse); cache of theta4_E1.py and theta4_controls.py.'
        json.dump(H, open(HF, 'w'), indent=1, sort_keys=True)
    R5.HINTS[key] = H[hk]['U']; R5.HINTS[key + '|V'] = H[hk]['V']
    R = R5.analyse(name, "E'", C, dd=lifted)
    assert R['pushout'] is not None and R['pushout3'] is not None and R['comp'] is not None, 'steps (6)-(8) not completed'
    Dd = setup(R)
    detail('  (4) C3\' in P^3, conic points over Q(sqrt %d) re-checked exactly (rank_fisher5 steps (1)-(8)); f f_dag = c q^2 mod I(C3\')' % Dd['D1'])
    nd, ps = TG.pencil_primes(Dd, known=sorted(set([2] + R1['bad'])))
    B0 = sorted(set([2] + R1['bad'] + ps))
    detail('      pencil discriminant (%d digits): primes %s' % (nd, ps))
    M = T.Model(Dd['QA'], Dd['QB'])
    fb = TG.f0_degenerate_primes(Dd)
    places = sorted(set([2, 3, 5, 7, 11, 13] + B0 + fb))      # + the primes where f0 mod p is in span(QA, QB)
    detail('      primes where f0 mod p lies in span(QA, QB): %s (added to the places of the twist)' % fb)
    sols, K, Rs = TG.choose_Xi_lin(M, Dd, C, places, say=detail)
    detail('      level-4 twists Xi over R and %s: %d: %s' % (places, len(sols), sols[:16]))
    assert sols, 'no level-4 twist found'
    ys = [y] + [z for z in tors_y if z != 1]
    resv, S, dat = TG.theta4_value(M, Dd, C, sols[0], ys, B0, say=detail)
    for z in tors_y:
        if z != 1: assert resv[z] == 1, 'CONTROL (K2) FAILED'
    th = resv[y]
    for Xi2 in sols[1:3]:
        r2, _, _ = TG.theta4_value(M, Dd, C, Xi2, ys, B0, label='(K3) ', say=detail)
        assert all(r2[z] == 1 for z in tors_y if z != 1) and r2[y] == th, 'CONTROL (K2/K3) FAILED'
    r5, _, _ = TG.theta4_value(M, Dd, C, sols[0], ys, B0, label='(K5) ', kmul=True, say=detail)
    assert r5[y] == th, 'CONTROL (K5) FAILED'
    detail('      S = {R} u %s' % S)
    assert set(R1['bad']) <= set(S)
    say('  (4) C4 = {C3\', Xi W^2 = f0} with a point found at R and at every prime of S (S contains %s, every prime < 47, '
        'the primes of the pencil discriminant, of Xi, of y and the degenerate primes); the exact checks (I1)-(I4) pass'
        % (R1['bad'],))
    say('RESULT %s: Theta_4(%d, %d) = %s (product of local symbols %+d); K2 (the classes %s of rational points pair to 0), '
        'K3 (the same value on the other level-4 twists tried: at least one), K5 (other k_1, k_3) agree'
        % (name, lifted, y, '1/2 (non-zero)' if th == -1 else '0', th, [z for z in tors_y if z != 1]))
    assert len(sols) >= 2
    R5.issq = orig
    return th, time.time() - t0

def full(name, e1, e2, pts=(), tries=((0, 1),)):
    """E: y^2 = x(x - e1)(x - e2), phi with kernel (0,0).  The lifted class: the first class of S_1 outside the
    torsion classes; y: the first class of S'_1 outside the classes of the torsion (any class if there is none);
    K2 on the classes of the torsion and of the given points pts of E (checked on the curve)."""
    a, b = -(e1 + e2), e1 * e2
    for (x, y_) in pts: assert Fr(y_) ** 2 == Fr(x) * (Fr(x) - e1) * (Fr(x) - e2), 'point not on the curve'
    R1 = first_descent(a, b)
    torsE, torsEp = torsion_classes(e1, e2)
    ptsE = span([e1, e2] + [T.sqfree(Fr(x)) for (x, y_) in pts])
    key = lambda z: (abs(z), -z)
    cl = sorted([z for z in R1['Sp'] if z not in torsEp], key=key)
    if not cl: return None, dict(R1=R1, torsE=torsE, torsEp=torsEp, why='S_1 has no class outside the torsion')
    lifted = cl[0]
    cand = sorted([z for z in R1['S'] if z not in torsE], key=key)
    y = cand[0] if cand else sorted([z for z in R1['S'] if z != 1], key=key)[0]
    k2 = sorted(ptsE - {1}, key=key)
    info = dict(R1=R1, torsE=torsE, torsEp=torsEp, lifted=lifted, y=y)
    for pick, seed in tries:
        try:
            th, dt = run(name, a, b, lifted, y, k2, lam_pick=pick, seed=seed)
            return th, info
        except AssertionError as ex:
            # a degenerate lift or degenerate conic points, refused by an exact check: next choice.  A failed
            # control K2, K3 or K5 is not caught.
            if 'CONTROL' in str(ex): raise
            say('  choice (lift %d, seed %d) refused by an exact check (%s)' % (pick, seed, str(ex)[:90]))
        except IndexError:
            continue
    info['why'] = 'every choice tried was refused'
    return None, info

if __name__ == '__main__':
    t0 = time.time()
    r1, r2, r3 = -161 ** 2, 0, 719 ** 2
    say('Written by an AI model, not read by a person.  Output of theta4_E1.py.')
    say('theta4_E1.py: E1: y^2 = x(x + 161^2)(x - 719^2), Fisher\'s Theta_4 for its two 2-isogenies to curves with torsion Z/4')
    good = True
    for lab, e3 in (('A', r2), ('B', r1)):
        e1, e2 = sorted(r - e3 for r in (r1, r2, r3) if r != e3)
        th, I = full('440,279 E1 (kernel of phi: (%d, 0); isogeny %s)' % (e3, lab), e1, e2)
        R1 = I['R1']
        ok = (th == -1 and len(R1['S']) == 4 and len(R1['Sp']) == 4 and len(I['torsE']) == 2 and len(I['torsEp']) == 2)
        say('  isogeny %s: |S_1| = %d, |S\'_1| = %d; classes of the rational torsion: %s in S_1, %s in S\'_1; Theta_4(%d, %d) %s'
            % (lab, len(R1['Sp']), len(R1['S']), sorted(I['torsEp'], key=abs), sorted(I['torsE'], key=abs), I['lifted'], I['y'],
               '!= 0' if th == -1 else '= 0 or not computed'))
        if ok:
            say('  => S_4 = S_1 and S\'_4 = S\'_1 (Theta_1, Theta\'_1, Theta_3, Theta\'_3 alternating with the torsion class in the kernel, '
                'on groups of order 4; Theta_2 = 0 computed), Theta_4 != 0, so S_5 and S\'_5 are the torsion classes: '
                'rank E1(Q) <= 1 + 1 - 2 = 0 (Fisher Sect. 2; on the written arguments listed in NOTES.md)')
        good = good and ok
    if '--write' in FLAGS:
        open(HERE / 'theta4_E1_detail.txt', 'w').write('\n'.join(DETAIL) + '\n')
    print('# matches' if good else '# DIFFERS')
