#!/usr/bin/env python3
"""Round 12b, priority E: Fisher's higher descents (Theta_2, Theta_3, Theta_4; T. Fisher, arXiv:1509.03234, Sects. 2,
3, 7) on the three 2-isogenies of the curve of (440,279) and (719,161),
    E: y^2 = x (x + 161^2) (x - 719^2)        (roots -25921, 0, 516961; scripts/census/second_descent/rank0_ct.txt),
with conductor-t11's pipeline (experiments/census_extended/fisher_pairings_rank_one_rows: t11_lib, t11_theta), unchanged and imported.

    python3 -I e_theta.py              the checked computation; prints and compares with e_theta.txt ('# matches' / '# DIFFERS')
    python3 -I e_theta.py --write      writes e_theta.txt
    python3 -I e_theta.py --negative [--write]   forged inputs that must be refused (e_theta_negative.txt)
    finders (PARI, not certifying; they wrote e_ri_hints.json and e_hints.json): explore_common.py, explore/ (NOTES_R12E.md)

Written by an AI model (Claude, long-running session); not read by a person.  Experiment, not counted; tier D.
Nothing here changes the census.  Status: conditional on Fisher's Thm 2.1, Thm 3.1 and Lemma 2.2 (and the
pushout construction, Lemma 7.1) as t11 / rank_fisher_theta4_gen implement them.

THE CURVES.  For each 2-torsion point T = (e, 0) of E, shift T to 0: E: y^2 = x (x^2 + a0 x + b0) with
a0 = 2e - e' - e'', b0 = (e - e')(e - e'').  The 2-isogenous curve E_T = E / <T> is y^2 = x (x^2 + a x + b),
a = -2 a0, b = a0^2 - 4 b0 (rank_indep's input curve, whose "E side" holds the classes d | b); its "E' side",
y^2 = x (x^2 - 2a x + a^2 - 4b) = x (x^2 + 4 a0 x + 16 b0), is E again (x -> 4x, y -> 8y), checked below.  rank_indep
cannot take E itself (a^2 - 4b is a square there), so every computation is on E_T; E and the three E_T have one rank.
The torsion of E gives known classes on both sides (rank_indep finds no point of infinite order on these curves): the
points P with 2P = (0, 0) on E_T (x = +-sqrt b when b is a square) and the two other 2-torsion points of E.

ALL PARI IN THIS SCRIPT IS A FINDER.  rank_indep's conic points come from e_ri_hints.json (checked by its callers);
a missing one stops the run (no qfsolve here).  The pushout conic points come from e_hints.json and are re-checked by
rank_fisher5 (steps (6)-(8)).  The p-adic arithmetic of rank_fisher_theta4 (precision asserted) is used as in t11.
"""
import os, sys, json, time
from fractions import Fraction as Fr
from math import isqrt
HERE = os.path.dirname(os.path.abspath(__file__))
T11 = os.path.join(HERE, '..', '..', 'census_extended', 'fisher_pairings_rank_one_rows')
sys.path.insert(0, T11); sys.path.insert(0, HERE)
import t11_lib as L
import t11_theta as TT
RI, R2 = L.RI, L.R2

WRITE = '--write' in sys.argv
OUT = []
def say(s=''):
    OUT.append(s)
quiet = lambda s='': None

RI_HINTS_FILE = os.path.join(HERE, 'e_ri_hints.json')
FIND = os.environ.get('E_THETA_FIND') == '1'      # finder mode (gen_ri_hints.py): PARI's qfsolve allowed
if FIND:
    import explore_common                        # its find_conic_point: qfsolve, and a second point where N = 0
else:
    RI.HINTS.setdefault('conic', {}).update(json.load(open(RI_HINTS_FILE))['conic'])
    _orig_find = RI.find_conic_point
    def _hint_only(d, a, c):
        key = 'conic %d %d %d' % (d, a, c)
        assert key in RI.HINTS.get('conic', {}), 'missing conic hint %s (run the finders)' % key
        return _orig_find(d, a, c)
    RI.find_conic_point = _hint_only
HINTS = os.path.join(HERE, 'e_hints.json')
TT.HINTS = HINTS

ROOTS = [-25921, 0, 516961]
E0 = [0, ROOTS[0] + ROOTS[1] + ROOTS[2], 0, 0, 0]        # placeholder, replaced in base()

def base():
    """E: y^2 = (x - e1)(x - e2)(x - e3) = x^3 + A x^2 + B x + C."""
    e1, e2, e3 = ROOTS
    A, B, Cc = -(e1 + e2 + e3), e1 * e2 + e1 * e3 + e2 * e3, -e1 * e2 * e3
    assert (A, B, Cc) == (-(516961 - 25921), -25921 * 516961, 0) and 161 ** 2 == 25921 and 719 ** 2 == 516961
    return A, B, Cc

def curve(k, b_shift=0):
    """E_T for T = (ROOTS[k], 0), with the checks described in the docstring."""
    A, B, Cc = base()
    e = ROOTS[k]; o = [r for r in ROOTS if r != e]
    a0, b0 = 2 * e - o[0] - o[1], (e - o[0]) * (e - o[1])
    # x -> x + e takes x^3 + A x^2 + B x + C to x (x^2 + a0 x + b0)
    assert (3 * e + A, 3 * e * e + 2 * A * e + B, e ** 3 + A * e * e + B * e + Cc) == (a0, b0, 0)
    a, b = -2 * a0, a0 * a0 - 4 * b0 + b_shift
    ap, bp = -2 * a, a * a - 4 * b
    assert (ap, bp) == (4 * a0, 16 * b0), "the E' side of E_T is not E (x -> 4x)"
    pts, ptsp = [], []
    if b > 0 and isqrt(b) ** 2 == b:
        for x0 in (isqrt(b), -isqrt(b)):
            y2 = x0 * (x0 * x0 + a * x0 + b)
            if y2 >= 0 and isqrt(y2) ** 2 == y2: pts.append((Fr(x0), Fr(isqrt(y2))))
    dsc = ap * ap - 4 * bp; r_ = isqrt(dsc); assert r_ * r_ == dsc
    for x0 in ((-ap + r_) // 2, (-ap - r_) // 2): ptsp.append((Fr(x0), Fr(0)))
    for P in pts: assert RI.on_curve([0, a, 0, b, 0], P) and not L.infinite_order(a, b, P)
    for P in ptsp: assert RI.on_curve([0, ap, 0, bp, 0], P) and not L.infinite_order(ap, bp, P)
    return dict(lab='E440phi%d' % (k + 1), a=a, b=b, ap=ap, bp=bp, pts=pts, ptsp=ptsp, mi=[0, a, 0, b, 0], T=e)

def selmer(C):
    r, rec = RI.rank_bound(C['a'], C['b'], C['pts'], C['ptsp'], say=quiet)
    kE, kEp = rec['E']['log2'], rec["E'"]['log2']
    say('  (1) rank_indep (exact first and second descent): dim S\'_2 <= %d (E side, d | b), dim S_2 <= %d (E\' side); '
        'known (torsion) classes: E side %s, E\' side %s; open cosets: E side %s, E\' side %s; bound %d + %d - 2 = %d'
        % (kE, kEp, sorted(rec['E']['known'], key=abs), sorted(rec["E'"]['known'], key=abs),
           [c[0] for c in rec['E']['open']], [c[0] for c in rec["E'"]['open']], kE, kEp, r))
    return r, rec

def level3(C, Rd, y, mult=None):
    C3, pv = L.level3_lift(C, Rd, "E'", y, say=quiet)
    if mult is not None: C3 = L.recertify_xi(C3, Rd, "E'", mult, say=quiet)
    return C3

def theta4_lifts(C, Rd, lifts, ys):
    """Theta_4(x, .) on ys for each (tag, x, mult): the level-3 lift C3 of x (E' side; xi twisted by mult), the
    pushout data (rank_fisher5 (1)-(8), rank_fisher_theta4_gen.prepare), the level-4 twists Xi of the sampler, and for
    each Xi whose C4 has a found point at every place of S and at R: the value (and K5: another g0).  Returns the list
    of (tag, Xi, values)."""
    vals = []
    for tag, x, mult in lifts:
        C3 = level3(C, Rd, x, mult)
        name = '%s#%s' % (C['lab'], tag)
        G = L.theta4_gen_module(C, name, "E'", 'E', x, ys[0], C3, (2, 2), HINTS)
        G.choose_Xi_lin = L.choose_Xi_lin_images(G, Rd)
        P = G.prepare(name, quiet=True)
        D, C3x, RD = P['D'], P['C'], P['RD']
        for z in ys:
            for p in RD['bad']:
                assert R2.certified(z, P['aw'], P['bw'], p, RD['locS']), '%d is not in the local image at %s' % (z, p)
            assert RI.real_ok(z, P['aw'], P['bw'])
        nd, ps = G.pencil_primes(D, known=sorted(set([2] + RD['bad'])))
        B0 = sorted(set([2] + RD['bad'] + ps))
        M = G.T.Model(D['QA'], D['QB'])
        places = sorted(set([2, 3, 5, 7, 11, 13] + B0))
        sols, K, Rs = G.choose_Xi_lin(M, D, C3x, places, say=quiet)
        say('  (4) lift of %d (E\' side): C3 with lam = %s, xi = %s (rank_fisher5 (1)-(8) checked; L = Q(sqrt %d), '
            'L\' = Q(sqrt %d)); pencil primes %s; level-4 twists of the sampler: %s'
            % (x, C3['lam'], C3['xi'], D['D1'], D['D3'], ps, sols))
        for Xi in sols:
            try:
                r, S, _ = G.theta4_value(M, D, C3x, Xi, ys, B0, say=quiet)
            except AssertionError as ex:
                if 'no usable point' not in str(ex): raise
                say('      Xi = %d: not used (%s by the sampler)' % (Xi, str(ex)))
                continue
            r5, _, _ = G.theta4_value(M, D, C3x, Xi, ys, B0, say=quiet, kmul=True)
            assert r5 == r, 'CONTROL (K5) FAILED: another g0 gives another value'
            say('      Xi = %d: C4 has a found point at R and at every prime of S (%d primes, largest %d); '
                'Theta_4(%d, z) for z = %s: %s; (K5) the same with another g0'
                % (Xi, len(S), max(S), x, ys, ' '.join('%+d' % r[z] for z in ys)))
            vals.append((tag, Xi, r))
    return vals

def run_type_b(k, lifts, y, known_other):
    """phi1, phi2: one open class on each side (type B)."""
    C = curve(k); Rd = RI.first_descent(C['a'], C['b'])
    say('phi%d: T = (%d, 0); E_T: y^2 = x(x^2 + %d x + %d), E\' side y^2 = x(x^2 + %d x + %d) = E (checked)'
        % (k + 1, C['T'], C['a'], C['b'], C['ap'], C['bp']))
    r, rec = selmer(C)
    oE = [c[0] for c in rec['E']['open']]; oEp = [c[0] for c in rec["E'"]['open']]
    kE = [z for z in rec['E']['known'] if z != 1]; kEp = [z for z in rec["E'"]['known'] if z != 1]
    assert r == 2 and len(oE) == 1 and len(oEp) == 1 and oE[0] == y
    M = TT.theta2(C, Rd, 'E', oE, oEp + kEp, say=quiet)
    Mt = TT.theta2(C, Rd, "E'", oEp, oE + kE, say=quiet)
    assert all(v == 1 for row in M.values() for v in row.values()) and all(v == 1 for row in Mt.values() for v in row.values())
    say('  (2) Theta_2 = 0: Theta_2(%d, z) = +1 for z in %s (E side lifts), Theta_2(%d, z) = +1 for z in %s (E\' side '
        'lifts); two checked level-2 lifts each, the same values' % (oE[0], oEp + kEp, oEp[0], oE + kE))
    say('  (3) Theta_3, Theta\'_3 alternating, the known classes in the kernel, one open class on each side: 0 '
        '(Fisher Thm 2.1); S_4 = S_2, S\'_4 = S\'_2 (dim 2 each)')
    ys = [y, RI.sqfree_part(y * known_other)] + kE
    vals = theta4_lifts(C, Rd, lifts, ys)
    assert len(vals) >= 2, 'fewer than two level-4 lifts with found local points'
    v0 = vals[0][2]
    assert all(v[2] == v0 for v in vals), 'the level-4 lifts disagree'
    for z in kE: assert v0[z] == 1, 'CONTROL (K2) FAILED: the class %d of a rational point pairs non-trivially' % z
    assert v0[ys[1]] == v0[y], 'Theta_4(x, y known) != Theta_4(x, y)'
    xs = sorted(set(v[0] for v in vals))
    say('  (K2) the known class(es) %s pair to 0; %d level-4 lifts (C3 lifts %s) give the same values' % (kE, len(vals), xs))
    if v0[y] == -1:
        res = ('Theta_4(%s, %d) != 0: S_5 = S\'_5 = the known classes (dim 1 each); Lemma 2.2: rank <= 1 + 1 - 2 = 0'
               % (lifts[0][1], y))
    else:
        res = 'Theta_4(%s, %d) = 0: the bound stays 2' % (lifts[0][1], y)
    say('  RESULT phi%d: %s' % (k + 1, res))
    return v0[y]

def run_phi3():
    k = 2
    C = curve(k); Rd = RI.first_descent(C['a'], C['b'])
    say('phi3: T = (%d, 0); E_T: y^2 = x(x^2 + %d x + %d), E\' side y^2 = x(x^2 + %d x + %d) = E (checked)'
        % (C['T'], C['a'], C['b'], C['ap'], C['bp']))
    r, rec = selmer(C)
    assert r == 2 and not rec['E']['open'] and sorted(rec['E']['known']) == [1] and len(rec["E'"]['open']) == 3
    say('  type A\': the E side is trivial (dim 0), so Theta_2 = 0 and Theta_4 = 0 (they pair with it); the E\' side has '
        'the open part <521, 719> over the known <-1, 2>; Theta_3 is alternating on S_3 = S_2 with the known classes in '
        'its kernel, so it is fixed by Theta_3(521, 719)')
    zs = [521, 719, 374599, -1, 2, -521]
    rows = {}
    for y, pair in [(521, 'U'), (521, 'V'), (719, 'U'), (719, 'V')]:
        rows[(y, pair)] = TT.theta3_row(C, Rd, "E'", y, pair, zs, '%s#%d' % (C['lab'], y), say=quiet)
        say('  (3) Theta_3(%d, z) through the %s pushout on its level-3 lift, z = %s: %s'
            % (y, pair, zs, ' '.join('%+d' % rows[(y, pair)][z] for z in zs)))
    for y in (521, 719):
        assert rows[(y, 'U')] == rows[(y, 'V')], 'the two pushouts disagree'
        assert rows[(y, 'U')][y] == 1 and all(rows[(y, 'U')][z] == 1 for z in (-1, 2)), 'CONTROL FAILED'
    assert rows[(521, 'U')][719] == rows[(719, 'U')][521], 'Theta_3 is not symmetric'
    th = rows[(521, 'U')][719]
    say('  controls: Theta_3(y, y) = 0, the known classes -1, 2 pair to 0, the U and V pushouts agree, '
        'Theta_3(521, 719) = Theta_3(719, 521)')
    if th == -1: res = 'Theta_3(521, 719) != 0: S_4 = known (dim 2), rank <= 2 + 0 - 2 = 0'
    else: res = ('Theta_3(521, 719) = 0: Theta_3 = 0 on S_3; S_4 = S_3 (dim 4), Theta_4 = 0 (the other side is trivial); '
                 'the bound stays 2 through level 4')
    say('  RESULT phi3: %s' % res)
    return th

def main():
    say('e_theta.py: Fisher\'s higher descents on the three 2-isogenies of y^2 = x(x + 161^2)(x - 719^2) (the curve of '
        '(440,279), (719,161)), with conductor-t11\'s pipeline.  Written by an AI model, not read by a person.  Experiment, '
        'not counted.  Conditional on Fisher\'s Thm 2.1, Thm 3.1, Lemma 2.2 as t11 implements them.')
    t1 = run_type_b(0, [('521', 521, None), ('1042', 1042, None)], -719, -1)
    t2 = run_type_b(1, [('719', 719, None), ('719x-1', 719, -1)], 521, 2)
    t3 = run_phi3()
    say('')
    say('SUMMARY (per 2-isogeny; every bound is for rank E):')
    say('  phi1 (T = (-25921, 0)): 2 after the descents (rank_indep); 2 after Theta_2, Theta_3; %s after Theta_4'
        % (0 if t1 == -1 else 2))
    say('  phi2 (T = (0, 0)): 2 after the descents; 2 after Theta_2, Theta_3; %s after Theta_4' % (0 if t2 == -1 else 2))
    say('  phi3 (T = (516961, 0)): 2 after the descents; %s after Theta_3; Theta_2, Theta_4 are 0 (the E side is '
        'trivial)' % (0 if t3 == -1 else 2))

def negative():
    """forged inputs that must be refused."""
    say('e_theta.py --negative: forged inputs that must be refused.  Written by an AI model, not read by a person.')
    n = ok = 0
    def refuse(label, fn):
        nonlocal n, ok
        n += 1
        try: fn()
        except AssertionError as ex:
            msg = str(ex.args[0] if ex.args else type(ex).__name__)
            ok += 1; say('  refused: %s (%s)' % (label, msg[:100])); return
        say('  NOT REFUSED: %s' % label)
    refuse('E_T with b + 1 (not the isogenous curve)', lambda: curve(0, b_shift=1))
    C = curve(0); Rd = RI.first_descent(C['a'], C['b'])
    refuse('a level-3 lift of 3 (not in the E\' side\'s Selmer group)', lambda: level3(C, Rd, 3))
    def wrong_paired():
        theta4_lifts(C, Rd, [('521', 521, None)], [3, -1])
    refuse('Theta_4 paired with 3 (not in the E side\'s Selmer group)', wrong_paired)
    def moved_hint():
        H = json.load(open(HINTS)); k = 'E440phi1#521|E\''
        h = dict(H[k]); h['Z'] = [str(Fr(h['Z'][0]) + 1), h['Z'][1]]
        C3 = level3(C, Rd, 521)
        L.analyse3('E440phi1#521', "E'", C3, 521, hints={k: h, k + '|V': H[k + '|V']})
        import rank_fisher5 as R5
        R = R5.analyse('E440phi1#521', "E'", C3, dd=521)
        assert R['pushout'] is not None, 'the moved conic point is rejected (no pushout form)'
    refuse('a pushout conic point moved off its cone (Z -> Z + 1)', moved_hint)
    def forged_twist():
        C3 = level3(C, Rd, 521); name = 'E440phi1#521'
        G = L.theta4_gen_module(C, name, "E'", 'E', 521, -719, C3, (2, 2), HINTS)
        P = G.prepare(name, quiet=True); D = P['D']
        M = G.T.Model(D['QA'], D['QB'])
        nd, ps = G.pencil_primes(D, known=sorted(set([2] + P['RD']['bad'])))
        B0 = sorted(set([2] + P['RD']['bad'] + ps))
        G.theta4_value(M, D, P['C'], -2 * 3, [-719, -1], B0, say=quiet)      # -2 * 3: 3 is not in any twisting group
    refuse('a forged level-4 twist Xi = -6 (outside the coset of level-4 twists)', forged_twist)
    def wrong_t3():
        C3 = curve(2); Rd3 = RI.first_descent(C3['a'], C3['b'])
        TT.theta3_row(C3, Rd3, "E'", 521, 'U', [3], 'E440phi3#521', say=quiet)
    refuse('Theta_3(521, 3) on phi3 (3 not in the Selmer group)', wrong_t3)
    def missing_hint():
        RI.find_conic_point(7, 11, 13)
    refuse('a conic point with no hint (no finder in the checked run)', missing_hint)
    say('negative tests: %d of %d refused' % (ok, n))
    return ok == n

if __name__ == '__main__':
    t0 = time.time()
    if '--negative' in sys.argv:
        good = negative(); f = os.path.join(HERE, 'e_theta_negative.txt')
    else:
        main(); good = True; f = os.path.join(HERE, 'e_theta.txt')
    s = '\n'.join(OUT) + '\n'
    if FIND:
        json.dump({'conic': RI.HINTS.get('conic', {})}, open(RI_HINTS_FILE, 'w'), indent=0, sort_keys=True)
        print('# wrote %s (%d conic points)' % (RI_HINTS_FILE, len(RI.HINTS.get('conic', {})))); sys.exit(0)
    sys.stdout.write(s)
    if WRITE: open(f, 'w').write(s)
    same = open(f).read() == s if os.path.exists(f) else False
    print('# matches' if good and same else '# DIFFERS')
    print('# %.0f s' % (time.time() - t0), file=sys.stderr)
