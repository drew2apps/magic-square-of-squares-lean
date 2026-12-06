"""Written by an AI model, not read by a person.

G2B_demo.py: the route G2B-V run in full at single pairs, in exact arithmetic, with the routines of
experiments/census/ea_dm/ea_dm.py (imported unchanged; that program is the repository's Demjanenko-Manin run on E_a,
reviewed by AI agents only).  Run from the repository root:

    python3 -I experiments/research-pairing/round17_rank_one_routes/G2B_demo.py [r,s ...] > .../G2B_demo.txt

For the square-type ratio (m, n) of the pair, V: Y^2 = X (X + 2 m^2)(X + 2 n^2), G = (2 n^2, 4 n^2 k):
 (2) torsion = V[2] exactly (gcd of #V(F_q) over good primes 17 <= q < 1000 is 4)                [ea_dm.torsion]
 (3) rank V(Q) = 1: complete 2-descent and Cassels-Tate pairing (rank <= dim Sel^2 - 2 - rank of the pairing), and
     the Kummer image of G outside that of V[2]                                                    [ea_dm.rank_exact]
 (4) an enclosure lo <= hhat(G) <= hi and the bounds B, U on this model                           [ea_dm.enclose]
 (5) every point of infinite order has hhat >= hi/100^2, on a minimal model                       [exact_last_pair.lam_exact]
 (6) G saturated at 2 (Kummer image) and at every odd prime <= 97                                 [ea_dm.saturation_odd]
     => V(Q) = <G> + V[2]: hypothesis (H1) of G2B-1
 (7) K = (B + U + 2 log max(m, n))/lo, in exact rational arithmetic (upper bounds of the logarithms): K < 16 is
     hypothesis (H2) of G2B-1.  Conclusion of G2B-1: every rational t with F0, F8, F4 squares at (m, n) is t = +-1.
     As a check that does not use the theorem, the points a G and a G + (0,0), |a| <= 5, are listed and every t with
     2 n^2 t^2 = X(a G) (map phi_1) is tested in the five forms.
PARI is used as a finder only (the minimal model, checked by lam_exact's own test of integrality and minimality).
Default pairs: the pairs without a route after round 16 at which V has PARI rank bound 1:
(25,24), (73,40), (104,33), (104,61), (113,48), (119,8), (120,71) of the 11 with r <= 120, and (321,64), (329,16) of
the four with r <= 500; and (56,5) as a control (closed in round 16 by E_a).
Needs cypari2 and the repository's scripts.  ea_dm.rank_exact uses the fixed seeds 1 and 2; of PARI's ellrank
(used only where the exact descent refuses) only the upper bound is printed.
About 20 to 90 s per pair.
"""
print('Written by an AI model, not read by a person.')
import sys, io, contextlib
from pathlib import Path
from fractions import Fraction as Fr
from math import isqrt
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(REPO / 'experiments' / 'census' / 'ea_dm'))
sys.set_int_max_str_digits(0)
with contextlib.redirect_stdout(io.StringIO()):
    import ea_dm as EA
import G2B_lib as G  # noqa: E402
X = EA.X; SE = EA.SE
ok = True


def run(r, s):
    global ok
    m, n = G.ratio(r, s, 'sq'); S = m * m + n * n; k = isqrt(S); assert k * k == S
    es = (0, -2 * m * m, -2 * n * n)
    E = X.Ell(2 * S, 4 * m * m * n * n, 0)
    Gp = (Fr(2 * n * n), Fr(4 * n * n * k))
    assert E.on(Gp)
    M = dict(m=m, n=n, d=1, S=S, c=2 * n * n, es=es, E=E)
    print('pair (%d, %d): square-type ratio (%d, %d), k = %d;  V: Y^2 = X (X + %d)(X + %d),  G = (%d, %d)' % (r, s, m, n, k, 2 * m * m, 2 * n * n, Gp[0], Gp[1]))
    try:
        tors, nq = EA.torsion(M)
        print('  (2) torsion V[2] = Z/2 x Z/2 exactly (gcd of #V(F_q) = 4 over %d good primes 17 <= q < 1000)' % nq)
        given = ''
        try:
            R = EA.rank_exact(M, Gp)
            print('  (3) complete 2-descent: dim Sel^2 = %d; Cassels-Tate pairing of rank %d => rank <= %d; Kummer image of G outside that of V[2] => rank >= %d' % (R['dim'], R['rho'], R['up'], R['lo']))
            assert R['up'] == 1 and R['lo'] == 1 and R['G_outside_tors'], 'rank not shown to be 1'
        except AssertionError as e:
            if 'no local point found' not in str(e):
                raise
            Pp = G.pari
            Pp.setrand(1)
            rk = Pp.ellrank(G.minimal([0, E.a2, 0, E.a4, E.a6])[0], 1)
            print('  (3) the repository\'s exact descent REFUSES (%s: its search for a local point fails; a refusal, not a counterexample).' % (e,))
            print('      Replaced by PARI: ellrank upper bound %d (2-descent and Cassels pairing inside PARI, not checked here); rank >= 1 and 2-saturation of G: by hand (class (2, 2, 1), G2B-1 step 1)' % int(rk[1]))
            assert int(rk[1]) == 1
            given = ' GIVEN PARI\'s rank bound (the exact certificate was refused)'
        lo, hi, B, U, kd = EA.enclose(E, Gp)
        assert lo > 0
        print('  (4) %.5f <= hhat(G) <= %.5f (2^%d G exact; B <= %.3f, U <= %.3f on this model)' % (float(lo), float(hi), kd, float(B), float(U)))
        P = G.pari
        Ep = P.ellinit([0, E.a2, 0, E.a4, E.a6])
        mm_ = P('(E) -> my(v, M = ellminimalmodel(E, &v)); v')(Ep)
        u, rr, s_, t_ = (Fr(int(P.numerator(v)), int(P.denominator(v))) for v in mm_)
        assert s_ == 0 and t_ == 0
        am = EA.change(E, u, rr)
        assert all(v.denominator == 1 for v in am)
        Em = X.Ell(int(am[0]), int(am[1]), int(am[2]))
        need = hi / (EA.NXT - 1) ** 2
        with contextlib.redirect_stdout(io.StringIO()):
            Lm = X.lam_exact(Em, need)
        print('  (5) minimal model [0, %d, 0, %d, %d]; m = lcm(12, n_p) = %d; no x = a/e^2 with |a|, e^2 <= %d is a point => G = k G1 + T with k <= %d' % (Em.a2, Em.a4, Em.a6, Lm['m'], Lm['X0'], EA.NXT - 1))
        sat = EA.saturation_odd(E, Gp, EA.LMAX)
        print('  (6) G saturated at 2 and at every odd prime <= %d (auxiliary primes up to %d) => V(Q) = <G> + V[2]: (H1) holds' % (EA.LMAX, max(sat.values())))
        rel = 2 * SE.ln_bounds(max(m, n))[1]
        K = (B + U + rel) / lo
        print('  (7) K = (B + U + 2 log max(m, n))/hhat(G) <= %.3f  (threshold 16): (H2) %s' % (float(K), 'holds' if K < 16 else 'FAILS'))
        assert K < 16
        # independent listing: a G + T, |a| <= 5, phi_1: X = 2 n^2 t^2
        found = set()
        Pt = None
        for a in range(0, 6):
            for T in tors:
                Q = E.add(Pt, T)
                if Q is not None and Q[0] != 0:
                    w = Q[0] / (2 * n * n)
                    if EA.issq(w):
                        t0 = EA.sqrt_fr(w)
                        found.add((str(t0), EA.classify_t(m, n, t0)))
            Pt = E.add(Pt, Gp)
        print('      listing of a G + T, |a| <= 5: t with X = 2 n^2 t^2: %s' % sorted(found))
        if any(v == 'SOLUTION' for _, v in found):
            ok = False
        print('  => by G2B-1 every rational t with F0, F8, F4 squares at (%d, %d) is t = +-1 (degenerate); the partner %s is closed with it (Lean partner_forms)%s' % (m, n, G.partner(m, n), given))
    except AssertionError as e:
        ok = False
        print('  REFUSED: %s' % (e,))
    sys.stdout.flush()


args = [a for a in sys.argv[1:] if not a.startswith('--')]
plist = [tuple(int(v) for v in a.split(',')) for a in args] or [(56, 5), (25, 24), (73, 40), (104, 33), (104, 61), (113, 48), (119, 8), (120, 71), (321, 64), (329, 16)]
print('G2B_demo.py: route G2B-V in exact arithmetic (routines of ea_dm.py).')
for (r, s) in plist:
    run(r, s)
print('# matches' if ok else '# DIFFERS')
