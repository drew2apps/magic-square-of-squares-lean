#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

Fisher's Theta_4 on the two curves of the last pair whose rank is 0 or 2:
    E(14, d) and E(23, -d) of (627,364)  (= E(14, -d) and E(23, -d) of (991,263)),  d = 521266.
Experiment, not counted.  Status of every value printed: computed (exact arithmetic of the repository's modules),
conditional on Fisher's statements as those modules implement them and on written arguments read by no person
(the same status as experiments/research-pairing/theta4_440_279/, review z18: "holds with gaps").

    python3 -I experiments/research-pairing/last_pair_ranks/lp_theta4.py [--write]        (from the repository root)

For each class: F = the curve of the isogeny class with full 2-torsion, y^2 = (x - r1)(x - r2)(x - r3).
 (A) complete 2-descent on F and the Cassels-Tate pairing on Sel^2(F) (rank_second.full_selmer2, DFull): exact.
     Printed: dim Sel^2, rank of the pairing, the bound, and the kernel of the pairing modulo the 2-torsion.
 (B) for the 2-isogeny phi: F -> F' with kernel (r3, 0) (the one with |S_1| = 2): S_1 = S^phi(F) = {1, d},
     S'_1 = S^phihat(F'); from (A): the class d is the image of a kernel element (so d is in S_3 = S_4), and S'_4 is
     spanned by the three torsion classes and one more class y (the x - r3 class of the other kernel generator).
     Then Theta_4(d, y) by the functions of theta4_440_279/theta4_E1.py (imported, not modified), with ONE change,
     made here in run2 (a copy of its run): theta4_E1.run asserts that the level-2 lift D_lam pairs trivially with
     every class of S'_1, which holds for every lift only when S'_1 = S'_2 (as at (440,279)).  Here S'_1 has order
     128 and S'_2 is smaller, so the lifts are searched for those orthogonal to a basis of S'_1 (the others have no
     level-3 lift); for the classes of S'_4 used (y and the torsion) the value must be +1 on EVERY lift examined
     (checked: a necessary condition for y in S'_3).
 (C) controls with the same function run2: isogeny A of (440,279) (expected: non-zero, as in theta4_E1.txt) and the
     rank-2 curve y^2 = x(x+17)(x-9) of theta4_controls.py (expected: 0 on the classes of its points).
Deduction if Theta_4(d, y) != 0:  S_5 = {1}, S'_5 = the torsion classes, rank F(Q) <= 0 + 2 - 2 = 0 (Fisher Sect. 2).
The conic points over Q(sqrt D) are hints found by PARI at run time, cached in theta4_E1_hints.json IN THIS FOLDER
(the module's HERE is redirected), and re-checked exactly by rank_fisher5.analyse.
Last line: # matches when the controls are as expected and both curves end as recorded in lp_theta4.txt
(Theta_4(d, y) = 0 on both, the same on two level-2 lifts each).  Conic points are cached in theta4_E1_hints.json;
a missing one is found again by the finder (seconds).
THE FINDER over Q(sqrt 521266): the norm-equation finder of rank_fisher_theta4_norm.py with four changes made here
(short_vectors_hp, emb_rows_hp, descend_wide, the rnfisnorm threshold RNF_MAX); see their docstrings.  The decisive
one is emb_rows_hp: with the embeddings of the integral basis known to 15 digits only, the lattice step returns
vectors that are not short, and rnfisnorm is then left with conics on which it does not finish (fourth round).
"""
import sys, os, json, time, random
AV = list(sys.argv)
sys.set_int_max_str_digits(0)      # the repository's checks print the sizes of integers of several thousand digits
from pathlib import Path
from fractions import Fraction as Fr
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'scripts' / 'g1_full'))
sys.path.insert(0, str(ROOT / 'experiments' / 'research-pairing' / 'theta4_440_279'))
import theta4_E1 as TE
TE.HERE = HERE                      # hints are read and written in this folder only
from theta4_E1 import RI, R2, RF, R5, T, TG, say, detail

import rank_fisher_theta4_find as FD
class QF3(FD.QF):
    """rank_fisher_theta4_find.QF with bnfisprincipal called with flag 3 (generators forced; PARI raises its precision
    as needed) in the last step of sqred: over Q(sqrt 521266) the default call gives no generator.  A finder only."""
    def sqred(self, z):
        pari = TE.pari; bnf = self.bnf
        zl = z.lift()
        den = pari.denominator(pari.content(zl))
        zz = pari('Mod(%s, y^2 - (%d))' % (zl * den * den, self.D0)); s = pari('Mod(1, y^2 - (%d))' % self.D0) / den
        n = abs(int(pari.norm(zz)))
        fa = pari.factor(n)
        I = pari.idealhnf(bnf, 1)
        for i in range(len(fa[0])):
            p = int(fa[0][i])
            for Pr in pari.idealprimedec(bnf, p):
                ex = int(pari.idealval(bnf, zz.lift(), Pr))
                if ex >= 2: I = pari.idealmul(bnf, I, pari.idealpow(bnf, Pr, ex // 2))
        ip = pari.bnfisprincipal(bnf, I, 0)
        if any(int(c_) for c_ in ip):
            J = None
            for q_ in range(2, 2000):
                if not pari.isprime(q_) or n % q_ == 0: continue
                for Pq in pari.idealprimedec(bnf, q_):
                    if pari.bnfisprincipal(bnf, Pq, 0) == ip: J = Pq; break
                if J is not None: break
            if J is not None: I = pari.idealdiv(bnf, I, J)
        ip = pari.bnfisprincipal(bnf, I, 3)
        al = pari.nfbasistoalg(bnf, ip[1])
        zz = zz / al ** 2; s = s * al
        assert zz * s ** 2 == z
        return zz, s
FD.QF = QF3

def short_vectors_hp(K, Lat, rows, nvec, Rmul=4):
    """rank_fisher_theta4_norm.short_vectors with more working precision (2000 digits for 150, scale 10^600 for
    10^40): over Q(sqrt 521266) (regulator 446, unit of 194 digits) the Gram determinant is 0 at 150 digits.
    Part of a finder; nothing rests on it."""
    import mpmath, rank_fisher_theta4_norm as NM
    pari = NM.pari
    n = int(pari.matsize(Lat)[0]); k = int(pari.matsize(Lat)[1])
    with mpmath.workdps(HP_DIGITS):
        rows = [[mpmath.mpf(x) for x in r] for r in rows]
        Lm = [[int(Lat[i, j]) for j in range(k)] for i in range(n)]
        ML = [[sum(rows[r][a] * Lm[a][j] for a in range(n)) for j in range(k)] for r in range(len(rows))]
        G0 = [[sum(ML[r][i] * ML[r][j] for r in range(len(rows))) for j in range(k)] for i in range(k)]
        sc = mpmath.mpf(10) ** 600 / abs(mpmath.det(mpmath.matrix(G0))) ** (mpmath.mpf(1) / (2 * k))
        Mi = pari.matrix(len(rows), k, [int(mpmath.nint(ML[r][j] * sc)) for r in range(len(rows)) for j in range(k)])
        U = pari.qflll(Mi)
        Uu = [[int(U[i, j]) for j in range(k)] for i in range(k)]
        MU = [[sum(ML[r][a] * Uu[a][j] for a in range(k)) for j in range(k)] for r in range(len(rows))]
        G = [[sum(MU[r][i] * MU[r][j] for r in range(len(rows))) for j in range(k)] for i in range(k)]
        m0 = G[0][0]
        G2 = pari.matrix(k, k, [int(mpmath.nint(G[i][j] / m0 * 10 ** 15)) for i in range(k) for j in range(k)])
    vs = pari.qfminim(G2, int(G2[0, 0]) * Rmul, nvec, 2)[2]
    LU = Lat * U
    out = []
    for j in range(int(pari.matsize(vs)[1])):
        x = LU * pari.matrix(k, 1, [vs[i, j] for i in range(k)])
        out.append([int(x[i, 0]) for i in range(n)])
    return out
HP_DIGITS = 2000
RNF_MAX = 10 ** 12        # rnfisnorm is tried when the smaller of N(J_A), N(J_B) is at most this
RNF_SECONDS = 240
ROUNDS = 120
NSEEDS, NVEC, TRIALS = 6, 1500, 12      # descent of the norm finder (the repository's defaults: 11, 1500, 6)

def emb_rows_hp(K, wts, nblk):
    """rank_fisher_theta4_norm.emb_rows for a real quadratic field with the embeddings of the integral basis to
    HP_DIGITS digits (there: about 15 to 50), needed when the short vectors have coordinates of hundreds of digits
    (multiples of a unit of 194 digits).  Part of a finder; nothing rests on it."""
    import mpmath
    assert K.real
    wl = TE.pari.lift(K.w)
    a0 = Fr(str(TE.pari.polcoef(wl, 0, 'y'))); a1 = Fr(str(TE.pari.polcoef(wl, 1, 'y')))
    with mpmath.workdps(HP_DIGITS):
        s = mpmath.sqrt(K.D0)
        f = lambda q: mpmath.mpf(q.numerator) / q.denominator
        ww = [f(a0) + f(a1) * s, f(a0) - f(a1) * s]
        rows = []
        for s_ in range(2):
            for blk in range(nblk):
                sw = mpmath.sqrt(mpmath.mpf(wts[blk][s_]))
                r = [mpmath.mpf(0)] * (2 * nblk); r[2 * blk] = sw; r[2 * blk + 1] = sw * ww[s_]; rows.append(r)
    return rows

def descend_wide(K, A, B, rounds=40, nvec=1500, target=10 ** 11, known=(), seed=1, trials=6):
    """rank_fisher_theta4_norm.descend with ONE change: the relative weight mu of the two real embeddings is drawn
    from exp(uniform(-MU_LOG, MU_LOG)) with MU_LOG = 900 (about twice the regulator 446 of Q(sqrt 521266)) for
    exp(uniform(-4, 4)).  With the narrow range the descent stalls on this field (elements cannot be balanced
    better than a factor of the fundamental unit, 194 digits).  Part of a finder; nothing rests on it."""
    import mpmath, rank_fisher_theta4_norm as NM
    pari = NM.pari
    rng = random.Random(seed)
    A, sA, JA, nA = NM.sqred(K, A, known); B, sB, JB, nB = NM.sqred(K, B, known)
    steps = [dict(side='init', sA=sA, sB=sB)]
    best = (nA * nB, 1, A, B, nA, nB)
    for rd in range(rounds):
        if nA * nB <= target: break
        opts = []
        for side in ('A', 'B'):
            X, JX, nX, Y = (A, JA, nA, B) if side == 'A' else (B, JB, nB, A)
            Lat = NM.lattice_for(K, JX, Y)
            eY = [abs(x) for x in K.emb(Y)]
            cands = []
            for trial in range(trials):
                mu = [mpmath.mpf(1), mpmath.exp(rng.uniform(-MU_LOG, MU_LOG))] if K.real else [mpmath.mpf(1)]
                tB = mpmath.exp(rng.uniform(-2, 2)) if trial else mpmath.mpf(1)
                rows = emb_rows_hp(K, [[mu[s_] for s_ in range(len(mu))], [mu[s_] * tB * eY[s_] for s_ in range(len(mu))]], 2)
                for vec in NM.short_vectors(K, Lat, rows, nvec):
                    u = K.from_coords(vec[0:2]); v = K.from_coords(vec[2:4])
                    n = u * u - Y * v * v
                    if n == 0: continue
                    Nn = abs(int(pari.norm(n)))
                    sc = Nn // nX if Nn % nX == 0 else Nn
                    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47):
                        while sc % (p * p) == 0: sc //= p * p
                    cands.append((sc, rng.random(), u, v, n))
            cands.sort(key=lambda c_: (c_[0], c_[1]))
            for sc, _, u, v, n in cands[:3]:
                if len(str(sc)) > 70: continue          # a cofactor too large to factor quickly
                Xn, s, Jn, nn = NM.sqred(K, n * X, known)
                opts.append((nn * (nB if side == 'A' else nA), side, u, v, n, Xn, s, Jn, nn))
        if not opts: break
        opts.sort(key=lambda o: o[0])
        o = opts[0]
        if o[0] >= nA * nB and rng.random() < 0.5 and len(opts) > 1: o = opts[rng.randrange(min(4, len(opts)))]
        prod, side, u, v, n, Xn, s, Jn, nn = o
        steps.append(dict(side=side, u=u, v=v, n=n, s=s, A=A, B=B))
        if side == 'A': A, JA, nA = Xn, Jn, nn
        else: B, JB, nB = Xn, Jn, nn
        if nA * nB < best[0]: best = (nA * nB, len(steps), A, B, nA, nB)
    _, ln, A, B, nA, nB = best
    return A, B, steps[:ln], nA, nB
MU_LOG = 900
NORM_MIN = 10 ** 4          # cone fields Q(sqrt D) with |D| above this go to the norm-equation finder

def find_hint_norm(R, PAIR, log, target=10 ** 11):
    """A point of the U (or V) cone conic of C3' over Q(sqrt D0) by the norm-equation finder of
    scripts/g1_full/rank_fisher_theta4_norm.py (its find_hint with the conic taken from R; functions imported, not
    modified): class-group reduction of A, B, Legendre-type descent, rnfisnorm (GRH inside PARI), quaternion
    reduction of the point.  A FINDER: the point returned is re-checked exactly here and by rank_fisher5.analyse."""
    import sympy as sp
    import rank_fisher_theta4_norm as NM
    from cysignals.alarm import alarm, AlarmInterrupt, cancel_alarm
    pari = NM.pari; t = FD.t
    NM.short_vectors = short_vectors_hp
    if PAIR == 'U': h0, Bq, v1, v2, dd = R['h0'], R['Bq'], R5.e, R5.g, R['dU']
    else: h0, Bq, v1, v2, dd = R['coneV'][3], R['coneV'][4], R5.c, R5.d, R['dV']
    D0, m = NM.sqfree_split(int(dd))
    K = NM.Fld(D0)
    def topari(expr):
        P_ = sp.Poly(sp.expand(expr), t)
        return pari('Mod((%s) + (%s)*%d*y, y^2 - (%d))' % (P_.coeff_monomial(1), P_.coeff_monomial(t), m, D0))
    P = sp.Poly(Bq, v1, v2)
    b20, b11, b02 = [topari(P.coeff_monomial(mm)) for mm in (v1 ** 2, v1 * v2, v2 ** 2)]
    h0p = topari(h0)
    A1 = -4 * b20 * h0p; B1 = b11 ** 2 - 4 * b20 * b02
    known = set()
    for z in (A1, B1):
        zl = pari.lift(z); den = pari.denominator(pari.content(zl))
        known |= set(NM.factor_int(pari.norm(pari.Mod(zl * den * den, K.pol))))
    known = tuple(sorted(known))
    log('      norm finder, %s conic over Q(sqrt %d): primes of N(A1) N(B1): %s' % (PAIR, D0, list(known)))
    sol = None
    for seed in range(1, NSEEDS + 1):
        A, B, steps, nA, nB = descend_wide(K, A1, B1, rounds=ROUNDS, target=target, known=known, seed=seed, nvec=NVEC, trials=TRIALS)
        log('      %s, descent seed %d: N(J_A), N(J_B) of %d, %d digits after %d steps' % (PAIR, seed, len(str(nA)), len(str(nB)), len(steps) - 1))
        if min(nA, nB) > RNF_MAX: continue        # (the repository's finder asks nA nB <= 1e11; here the descent stalls
        swap = nB < nA                            #  above that, so the smaller side alone decides the field L(sqrt al))
        al, be = (B, A) if swap else (A, B)
        rt = pari.nfroots(K.nf, pari('x^2') - pari.lift(al))     # al a square in K: the conic has an obvious point
        if len(rt):
            r0 = K.el(rt[0]); assert r0 * r0 == al
            sol = (r0, K.el(0), K.el(1)) if swap else (r0, K.el(1), K.el(0))
            log('      %s: the reduced coefficient is a square in K: point without a norm equation' % PAIR); break
        alarm(RNF_SECONDS)
        try:
            t_r = time.time()
            Tn = pari.rnfisnorminit(K.pol, pari('x^2') - pari.lift(al), 1)      # L/K is quadratic, hence Galois (flag 1)
            log('      %s: rnfisnorminit done in %.0f s' % (PAIR, time.time() - t_r))
            r = pari.rnfisnorm(Tn, pari.lift(be), 0)
            log('      %s: rnfisnorm done in %.0f s' % (PAIR, time.time() - t_r))
        except AlarmInterrupt:
            log('      %s: rnfisnorm over %d s, next seed' % (PAIR, RNF_SECONDS)); continue
        finally:
            cancel_alarm()
        if r[1] != 1: log('      %s: rnfisnorm returns no solution for this seed' % PAIR); continue
        a = pari.lift(r[0])
        a0 = K.el(pari.polcoef(a, 0, 'x')); a1 = K.el(pari.polcoef(a, 1, 'x'))
        P0 = (a0, K.el(1), a1) if swap else (a0, a1, K.el(1))
        if NM.digits(P0) > 20000: continue
        sol = P0; break
    assert sol is not None, 'no solution of the norm equation found'
    assert sol[0] ** 2 - A * sol[1] ** 2 - B * sol[2] ** 2 == 0
    X, Y, Z = NM.unwind(K, steps[1:], NM.small_points(K, A, B, sol)[0])
    sA, sB = steps[0]['sA'], steps[0]['sB']
    X, Y, Z = NM.small_points(K, A1 / sA ** 2, B1 / sB ** 2, (X, Y, Z))[0]
    X, Y, Z = NM.reduce_point(K, (X, Y / sA, Z / sB))
    assert X ** 2 - A1 * Y ** 2 - B1 * Z ** 2 == 0
    ee = (X - b11 * Z) / (2 * b20)
    assert h0p * Y ** 2 + b20 * ee ** 2 + b11 * ee * Z + b02 * Z ** 2 == 0
    out = lambda z: [str(pari.polcoef(pari.lift(z), 0, 'y')), str(pari.polcoef(pari.lift(z), 1, 'y'))]
    log('      %s: point found, %d digits' % (PAIR, NM.digits((X, Y, Z))))
    if PAIR == 'U': return dict(D0=D0, m=m, Z=out(Y), e=out(ee), g=out(Z))
    return dict(D0=D0, m=m, Z=out(Y), c=out(ee), d=out(Z))

CURVES = {'E(14,+d)[627,364]': (-199774115933228932, 71538173569198332, 128235942364030596),
          'E(23,-d)[627,364]': (-281076185895814404, -261967375367361668, 543043561263176068)}
D0 = 521266
MAXLIFTS = 128
FINDER_DIGITS = 400      # PARI precision while the conic points over Q(sqrt 521266) are searched (bnf generators)

def f2rank(rows):
    return len(R2.f2_span(list(rows)))

def stepA(name, es):
    bad, loc, sel, kum, enc, places = R2.full_selmer2(es, random.Random(1))
    Ds = [R2.DFull(es, a) for a in sel]
    M = [[Ds[i].pairing(b)[0] for b in sel] for i in range(len(sel))]
    n = len(sel)
    assert all(M[i][j] == M[j][i] for i in range(n) for j in range(n)) and all(M[i][i] == 1 for i in range(n))
    rows = [sum((0 if v == 1 else 1) << j for j, v in enumerate(rw)) for rw in M]
    rho = f2rank(rows)
    sq = lambda c: RI.sqfree_part(Fr(c).numerator * Fr(c).denominator)
    tors = {(sq(kum(e)[0]), sq(kum(e)[1])) for e in es} | {(1, 1)}
    ker = set()
    for mask in range(1 << n):
        if all(bin(mask & r).count('1') % 2 == 0 for r in rows):
            d1 = d2 = 1
            for i in range(n):
                if mask >> i & 1: d1 *= sel[i][0]; d2 *= sel[i][1]
            ker.add((RI.sqfree_part(d1), RI.sqfree_part(d2)))
    assert tors <= ker, 'the 2-torsion is not in the kernel of the pairing'
    say('%s: full 2-torsion curve of its class: y^2 = (x - r1)(x - r2)(x - r3), (r1, r2, r3) = %s' % (name, es))
    say('  (A) complete 2-descent: bad primes %s; dim Sel^2 = %d; Cassels-Tate pairing symmetric, alternating, of rank %d;'
        ' rank <= %d - 2 - %d = %d' % (bad, n, rho, n, rho, n - 2 - rho))
    say('      kernel of the pairing: order %d, containing the 2-torsion (order 4)' % len(ker))
    return ker, tors, n - 2 - rho

def run2(name, a, b, lifted, y, tors_y, lam_pick=0, seed=1):
    """theta4_E1.run with the level-2 lifts searched (see the docstring, (B))."""
    t0 = time.time()
    ap, bp = -2 * a, a * a - 4 * b
    R1 = TE.first_descent(a, b)
    for p in R1['bad']:
        assert R1['locS'][p][0] == R1['locS'][p][1] and R1['locSp'][p][0] == R1['locSp'][p][1], 'a local image is not certified'
    key = lambda z: (abs(z), -z)
    say('  (1) first descent (every local image certified): |S_1| = %d, |S\'_1| = %d; 2-isogeny bound %d'
        % (len(R1['Sp']), len(R1['S']), RF.log2(len(R1['S'])) + RF.log2(len(R1['Sp'])) - 2))
    assert lifted in R1['Sp'] and y in R1['S'] and all(z in R1['S'] for z in tors_y)
    basis = []; sp_ = {1}
    for z in [y] + list(tors_y) + sorted(R1['S'], key=key):
        if z not in sp_: basis.append(z); sp_ |= {T.sqfree(z * w) for w in sp_}
    P0 = RI.find_conic_point(lifted, ap, bp // lifted)
    surv, info = RI.second_descent(lifted, ap, bp, P0, stop_at_first=False)
    U, V = info['U'], info['V']
    R2.check_conic_forms(lifted, ap, bp // lifted, U, V, P0[2])
    need = [y] + [z for z in tors_y if z != 1]
    rows = []; seen = 0; bad_need = 0
    for lam in sorted(surv, key=key)[:MAXLIFTS]:
        D = R2.DLam(lam, U, V, bad=info['primes']); seen += 1
        vals = {z: D.pairing(z)[0] for z in need}
        if any(v != 1 for v in vals.values()): bad_need += 1
        if not all(D.pairing(z)[0] == 1 for z in basis if z not in vals): continue
        if any(v != 1 for v in vals.values()): continue
        res = RF.selmer_set_level3(D, R1, "E'")
        ok = res['nonempty'] is True and RF.certify_C3(res)
        detail('      lam = %d: orthogonal to S\'_1; level-3 Selmer set %s' % (lam, 'non-empty, C3 certified' if ok else 'not certified'))
        if ok: rows.append((lam, D, res, ok))
        if len(rows) > lam_pick: break
    say('  (2) level 2, class %d: %d lifts D_lam survive the local tests; %d examined; lifts on which Theta_2(%d, z) != +1 for a'
        ' class z among y and the torsion classes: %d (must be 0)' % (lifted, len(surv), seen, lifted, bad_need))
    assert bad_need == 0, 'Theta_2 is not trivial on the classes used: y is not in S\'_3'
    assert len(rows) > lam_pick, 'no lift orthogonal to S\'_1 with a certified level-3 lift among those examined'
    lam, D2, res, ok = rows[lam_pick]
    r3 = res
    C = dict(lam=str(D2.lam), U=[str(c_) for c_ in D2.U], V=[str(c_) for c_ in D2.V],
             l_X=[str(c_) for c_ in r3['D'].X['l']], l_Y=[str(c_) for c_ in r3['D'].Y['l']],
             p_X=[str(c_) for c_ in r3['D'].X['P']], p_Y=[str(c_) for c_ in r3['D'].Y['P']], xi=str(r3['xi']),
             local_points={str(v): [str(x_) for x_ in P] for v, P in r3['cert'].items()})
    dU = int(C['U'][1]) ** 2 - 4 * int(C['U'][0]) * int(C['U'][2]); dV = int(C['V'][1]) ** 2 - 4 * int(C['V'][0]) * int(C['V'][2])
    orig = R5.issq
    R5.issq = lambda n: False if n == dU * dV else orig(n)
    try:
        assert not orig(dU) and not orig(dV)
        say('  (3) a lift orthogonal to a basis of S\'_1 with a level-3 curve C3 checked locally soluble; cone fields of C3\':'
            ' Q(sqrt %d), Q(sqrt %d)' % (T.sqfree(dU), T.sqfree(dV)))
        hkey = '%s|%s' % (name, "E'")
        HF = HERE / 'theta4_E1_hints.json'
        H = json.load(open(HF)) if HF.exists() else {}
        hk = '%s|lam=%s|xi=%s|seed=%d' % (hkey, C['lam'], C['xi'], seed)
        if hk not in H:
            R5.HINTS.pop(hkey, None); R5.HINTS.pop(hkey + '|V', None)
            Rn = R5.analyse(name, "E'", C, dd=lifted)
            if abs(T.sqfree(dU)) > NORM_MIN:     # large cone field: the norm-equation finder
                H[hk] = dict(U=find_hint_norm(Rn, 'U', detail), V=find_hint_norm(Rn, 'V', detail))
            else:
                H[hk] = dict(U=TE.find_hint(Rn, 'U', seed), V=TE.find_hint(Rn, 'V', seed + 1))
            H['_note'] = 'Written by an AI model, not read by a person.  Conic points found by PARI (inputs, re-checked exactly by rank_fisher5.analyse); cache of lp_theta4.py.'
            json.dump(H, open(HF, 'w'), indent=1, sort_keys=True)
        R5.HINTS[hkey] = H[hk]['U']; R5.HINTS[hkey + '|V'] = H[hk]['V']
        R = R5.analyse(name, "E'", C, dd=lifted)
        assert R['pushout'] is not None and R['pushout3'] is not None and R['comp'] is not None, 'steps (6)-(8) not completed'
        Dd = TE.setup(R)
        nd, ps = TG.pencil_primes(Dd, known=sorted(set([2] + R1['bad'])))
        B0 = sorted(set([2] + R1['bad'] + ps))
        M = T.Model(Dd['QA'], Dd['QB'])
        fb = TG.f0_degenerate_primes(Dd)
        places = sorted(set([2, 3, 5, 7, 11, 13] + B0 + fb))
        sols, K, Rs = TG.choose_Xi_lin(M, Dd, C, places, say=detail)
        assert sols, 'no level-4 twist found'
        resv, S, dat = TG.theta4_value(M, Dd, C, sols[0], need, B0, say=detail)
        for z in tors_y:
            if z != 1: assert resv[z] == 1, 'CONTROL (K2) FAILED'
        th = resv[y]
        nk3 = 0
        for Xi2 in sols[1:3]:
            r2, _, _ = TG.theta4_value(M, Dd, C, Xi2, need, B0, label='(K3) ', say=detail)
            assert all(r2[z] == 1 for z in tors_y if z != 1) and r2[y] == th, 'CONTROL (K2/K3) FAILED'
            nk3 += 1
        r5, _, _ = TG.theta4_value(M, Dd, C, sols[0], need, B0, label='(K5) ', kmul=True, say=detail)
        assert r5[y] == th, 'CONTROL (K5) FAILED'
        assert set(R1['bad']) <= set(S)
        say('  (4) C4 with a point found at R and at every prime of S; exact checks (I1)-(I4) pass; K2 (the %d classes of rational'
            ' points pair to 0), K3 (%d further level-4 twists, same value), K5 (other k_1, k_3, same value)' % (len(need) - 1, nk3))
        say('RESULT %s: Theta_4(%d, %d) = %s (product of the local symbols %+d)' % (name, lifted, y, '1/2 (non-zero)' if th == -1 else '0', th))
    finally:
        R5.issq = orig
    return th, time.time() - t0

def stepB(name, es, ker, tors):
    r1, r2, r3 = es
    e1, e2 = sorted((r1 - r3, r2 - r3))
    a, b = -(e1 + e2), e1 * e2
    torsE, torsEp = TE.torsion_classes(e1, e2)
    d3 = lambda c: RI.sqfree_part(c[0] * c[1])
    assert (D0, D0) in ker, 'the class d of S_1 is not the image of a kernel element'
    tor3 = {d3(c) for c in tors}; assert tor3 == set(torsE), (tor3, torsE)
    S4p = {d3(c) for c in ker}
    ys = sorted(S4p - tor3, key=lambda z: (abs(z), -z))
    assert len(S4p) == 8 and len(tor3) == 4
    y = ys[0]
    say('  (B) isogeny with kernel (r3, 0): S_1 = {1, %d}; from (A), %d lies in S_3 = S_4, and S\'_4 has order 8: the 4 torsion classes'
        ' and the coset of y = %d' % (D0, D0, y))
    last = None; vals = []
    for pick in (0, 1, 2, 3):                      # two level-2 lifts: the value must not depend on the lift
        try:
            th, dt = run2(name, a, b, D0, y, sorted(torsE - {1}, key=abs), lam_pick=pick, seed=1)
            vals.append(th)
            if len(vals) == 2: break
        except AssertionError as ex:
            if 'CONTROL' in str(ex) or 'not trivial on the classes used' in str(ex): raise
            last = str(ex)[:200]
            say('  choice (lift %d) refused by an exact check (%s)' % (pick, last))
    if not vals:
        say('  Theta_4 NOT COMPUTED (%s)' % last)
        return None
    assert len(set(vals)) == 1, 'two lifts give different values of Theta_4'
    say('  Theta_4(%d, %d) computed on %d level-2 lifts: the same value' % (D0, y, len(vals)))
    return vals[0]

if __name__ == '__main__':
    t0 = time.time()
    say('Written by an AI model, not read by a person.  Output of lp_theta4.py.')
    out = {}
    if '--nocontrols' not in AV:
        TE.run = run2
        r1_, r2_, r3_ = -161 ** 2, 0, 719 ** 2
        thc, I = TE.full('control 440,279 E1 (isogeny A)', r1_, r3_)
        say('  control (440,279) isogeny A: Theta_4 %s (expected: non-zero)' % ('non-zero' if thc == -1 else 'zero or not computed'))
        thr, I2 = TE.full('control (-17,9), rank 2', -17, 9, [(-16, 20), (-9, 36)], tries=tuple((i, sd) for sd in (1, 5) for i in range(4)))
        say('  control y^2 = x(x+17)(x-9), rank 2: Theta_4 %s (expected: zero)' % ('zero' if thr == 1 else 'non-zero or not computed'))
        out['controls'] = (thc == -1 and thr == 1)
    for name, es in CURVES.items():
        ker, tors, bound = stepA(name, es)
        th = stepB(name, es, ker, tors)
        out[name] = th
        if th == -1:
            say('  => S_5 = {1}, S\'_5 = the torsion classes: rank <= 0 + 2 - 2 = 0 for every curve of this isogeny class'
                ' (on the written arguments and Fisher\'s statements named in the docstring)')
        elif th == 1:
            say('  => Theta_4(d, y) = 0: the bound stays %d; not decided' % bound)
    lab = lambda k, v: ('as expected' if v else 'NOT as expected') if k == 'controls' else {-1: 'Theta_4 = 1/2 (non-zero): rank 0', 1: 'Theta_4 = 0: no information, rank 0 or 2', None: 'Theta_4 not computed'}[v]
    say('summary: ' + '; '.join('%s: %s' % (k, lab(k, v)) for k, v in out.items()))
    if '--write' in AV:
        open(HERE / 'lp_theta4_detail.txt', 'w').write('Written by an AI model, not read by a person.\n' + '\n'.join(TE.DETAIL) + '\n')
    # recorded outcome (lp_theta4.txt): Theta_4(d, y) = 0 (product +1) on both curves, on two lifts each
    ok = out.get('controls', True) and all(out[k] == 1 for k in CURVES)
    print('# matches' if ok else '# DIFFERS')
