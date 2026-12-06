#!/usr/bin/env python3
"""Round 12, priority C: the Demjanenko-Manin closure of (18313,120) and its partner (18433,18193) on E+ (= dm_pari's
Sig+), with the generator saturated at every prime up to an exact index bound and the heights in rational arithmetic.
EXPERIMENT, written by an AI model (Claude); not read by a person.  Experiment, not counted; nothing here changes the
census.

    python3 -I close_18313_exact.py            prints, and compares with close_18313_exact.txt ('# matches' / '# DIFFERS')
    python3 -I close_18313_exact.py --write    writes close_18313_exact.txt
    python3 -I close_18313_exact.py --negative [--write]   forged generators that must be refused (close_18313_exact_negative.txt)

WHAT IS EXACT HERE (the repository's own routines, unchanged):
  (1) E+ is sigma_exact.model(18313, 120, +2) (y^2 = X^3 + a2 X^2 + a4 X + a6); the minimal model Em (a hint from PARI's
      ellminimalmodel, the model of t11_theta_Sigp_18313_120.txt) is checked to be E+ after x = u^2 x' + r, y = u^3 y'.
  (2) every point of infinite order of Em(Q) has hhat >= LAM (PARI normalisation): g4k_exact.lower_height (minimality at
      every bad prime, Q = m P in E0 everywhere with m = lcm(12, n_p), the Cremona-Prickett-Siksek bound for such Q,
      and an exhaustive search of x = a/e^2 below the resulting height; the factorisation of the discriminant is a PARI
      hint checked by rank_indep.factor_int: product and Pocklington certificates).
  (3) sigma_exact.check with lam = LAM, unchanged: G on E+, torsion Z/2, the enclosure lo <= hhat(G) <= hi (Silverman's
      bounds, exact duplication), the index bound K >= sqrt(hi / LAM) (so G = k G1 + T with k <= K), saturation of G at
      every prime p <= K (a functional E(Q) -> Z/p separating G), and the Demjanenko-Manin listing aG + T, a <= amax,
      with the quadratic for |a| = |a'|; every t is tested in F0, F8, GL, GU.
QUOTED (not recomputed here): rank E+(Q) = 1.  Upper bound 1: Fisher's Theta'_3 (t11_theta.py "Sig+(18313,120)",
  round 12: Theta'_3(2, 4300728497) = -1 by two lifts, so rank <= 2 + 1 - 2 = 1 by Lemma 2.2 of arXiv:1509.03234, with
  the gaps that panel P1 recorded for t11: Fisher's paper read through summaries).  Lower bound 1: G has infinite order
  (its canonical height is enclosed away from 0 in (3)).
So: IF Fisher's Lemma 2.2 and Theta'_3 hold as t11 implements them, G generates E+(Q) modulo torsion and every t with
F0, F8, GL, GU square is degenerate, for (18313,120); the partner (18433,18193) is closed with it (I8's pairing of a
ratio and its partner).  PARI is used only for hints (the minimal model, the point G, factorisations), each checked.
"""
import os, sys, io, contextlib
from fractions import Fraction as Fr
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.environ.get('MSS_REPO', os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'experiments', 'census_extended', 'census_3000_11000', 'g4k'))
with contextlib.redirect_stdout(io.StringIO()):
    import g4k_exact as GK
SE, RI = GK.SE, GK.RI
WRITE = '--write' in sys.argv
OUT = []
def say(s=''): print(s, flush=True); OUT.append(s)

M_, N_ = 18313, 120
EM = [0, -1, 0, -1895761370730983506460574387541246233568141703591041,
      31846140275004847614883871590963150466042278447501134821807413660726156543105]     # hint: PARI ellminimalmodel
G_MIN = (Fr(26146446641273385766451713), Fr(12384931011085265042093496634223655360))  # hint: PARI (dm_pari's point)
LAM = Fr(1, 50)

def iso(M, Em):
    """u, r with E+ = Em after x = u^2 x' + r, y = u^3 y' (both with a1 = a3 = 0), found from c4 and a2, checked."""
    C = GK.GenEll([0, M['a2'], 0, M['a4'], M['a6']]); E = GK.GenEll(Em)
    q = Fr(C.c4, E.c4); u = None
    for cand in range(1, 10 ** 6):
        if cand ** 4 == q: u = cand; break
        if cand ** 4 > q: break
    assert u is not None and Fr(C.c6, E.c6) == u ** 6, 'c4, c6 not related by u^4, u^6'
    r = Fr(u * u * Em[1] - M['a2'], 3)
    back = GK.change([0, M['a2'], 0, M['a4'], M['a6']], u, r, 0, 0)
    assert back == [Fr(v) for v in Em], 'not the minimal model after the change'
    return u, r

def run(Gmin, say=say, label=''):
    M = SE.model(M_, N_, 2)
    u, r = iso(M, EM)
    say('(1) E+ of (%d,%d) = sigma_exact.model(m, n, +2): y^2 = X^3 + a2 X^2 + a4 X + a6 with a2 = %d (a4, a6: %d and %d '
        'digits); x = u^2 x\' + r with u = %d, r = %s gives the minimal model %s (checked)'
        % (M_, N_, M['a2'], len(str(abs(M['a4']))), len(str(abs(M['a6']))), u, r, EM))
    Em = GK.GenEll(EM)
    assert Em.b2 ** 2 * 0 == 0
    G = (Gmin[0] * u * u + r, Gmin[1] * u ** 3)
    lh = GK.lower_height(Em, LAM)
    say('(2) every point of infinite order has hhat >= %s (PARI normalisation): minimal at the %d bad primes %s; '
        'm = lcm(12, n_p) = %d; search of x = a/e^2 with |a|, e^2 <= %d (CPS bound %s < %.4f): no point'
        % (LAM, len(lh['bad']), lh['bad'], lh['m'], lh['X0'], 'Binf', float(lh['Binf'])))
    # the index bound: smallest K with (K + 1)^2 LAM > hi (sigma_exact.check then checks K >= its own Kmin)
    chk = None
    K = 1
    for _ in range(3):
        try:
            chk = SE.check(M_, N_, 'E+', G[0], G[1], K, LAM); break
        except AssertionError as ex:
            if 'index bound' not in str(ex): raise
            K = ex.args[0][2]
    assert chk is not None
    say('(3) sigma_exact.check (unchanged): torsion Z/2 (%d good primes); %s <= hhat(G) <= %s (2^%d G, B = %.3f, U = %.3f); '
        'index bound K = %d (sqrt(hi/LAM) <= K); G saturated at every prime <= %d; amax = %d, %d candidate X; '
        'four-corner t: %s; non-degenerate: %s'
        % (chk['tors_q'], '%.6f' % float(chk['lo']), '%.6f' % float(chk['hi']), chk['k'], float(chk['B']), float(chk['U']),
           K, K, chk['amax'], chk['ncand'], chk['four'], chk['bad'] or 'none'))
    assert not chk['bad'], 'a non-degenerate solution: STOP'
    return K, chk

def negative():
    say('close_18313_exact.py --negative: forged generators that must be refused (2G, 3G, 5G, a point off the curve). '
        'Written by an AI model; not read by a person.')
    Em = GK.GenEll(EM)
    def mulmin(k, P):
        R = None
        E = GK.X.Ell(Em.b2 // 4, Em.b4 // 2, Em.b6 // 4)
        return E.mul(k, P)
    alts = [('2G', mulmin(2, G_MIN)), ('3G', mulmin(3, G_MIN)), ('5G', mulmin(5, G_MIN)), ('G + (0, 1)', (G_MIN[0], G_MIN[1] + 1))]
    ok = True
    for name, P in alts:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                run(P, say=lambda s: None)
            say('  %s: ACCEPTED (bad)' % name); ok = False
        except AssertionError as ex:
            say('  %s: refused (%s)' % (name, str(ex).split(',')[0][:90]))
    say('all refused: %s' % ok)
    return ok

if __name__ == '__main__':
    if '--negative' in sys.argv:
        negative(); f = os.path.join(HERE, 'close_18313_exact_negative.txt')
    else:
        say('close_18313_exact.py: Demjanenko-Manin on E+ of (18313,120) in exact arithmetic, given rank 1 (Fisher\'s '
            'Theta\'_3, t11_theta_Sigp_18313_120.txt). Written by an AI model; not read by a person. Experiment, not counted.')
        K, chk = run(G_MIN)
        say('RESULT: if rank E+(Q) = 1, G generates E+(Q) modulo torsion and every t with F0, F8, GL, GU square is degenerate: '
            '(18313,120) and its partner (18433,18193) are closed (conditional on Fisher\'s Lemma 2.2 / Theta\'_3 as t11 '
            'implements them)')
        f = os.path.join(HERE, 'close_18313_exact.txt')
    s = '\n'.join(OUT) + '\n'
    if WRITE: open(f, 'w').write(s)
    elif os.path.exists(f): print('# matches' if open(f).read() == s else '# DIFFERS')
