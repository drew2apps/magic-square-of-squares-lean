#!/usr/bin/env python3
"""Written by an AI model, not read by a person.

NR_routes.py: the plain-2-descent routes of round 14 for the twice-square members (223,167), (719,161), (809,409),
(991,263), re-derived independently from the summary in the task (the conductor's files were not available).

For each route it prints: the quartic Q of case 0 (tuple of t = 0) and its mirror Q* of case infinity (NR-1), the
classes, the Weierstrass model and the check of the map, that the two Jacobians are isomorphic; the rank evidence
by two methods (PARI ellrank [upper bound, s] on every curve of the 2-isogeny class and the number of ell2cover
quartics: [PARI, trusted]; and this folder's exact descents: 2-isogeny Selmer groups, complete 2-descent over Q^3
or over Q x Q(sqrt 2)); the independent brute force for the local exclusions (Hensel-lifted search); the torsion;
the last step.  It writes NR_sheets.json (the data sheet of task 4) next to itself.
Nothing printed depends on PARI's choice of points or of basis.  Needs cypari2 (for the PARI column only) and sympy.
usage (from the repository root):  python3 -I experiments/research-pairing/nine_ratios_routes/NR_routes.py
"""
import sys, pathlib, json, itertools
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from fractions import Fraction as Fr
from math import isqrt, log2
import cypari2
from NR_lib import *
print("Written by an AI model, not read by a person.")

pari = cypari2.Pari(); pari.allocatemem(10 ** 9, silent=True)
ROUTES = [((991, 263), '1235', -1), ((719, 161), '+35', -1), ((809, 409), '1345', -1), ((223, 167), '1346', -1)]
BRUTE_MAX_P = 200000
ok = True
def chk(c, line):
    global ok
    if not c: print('CHECK FAILED at line', line); ok = False

def c4c6(ai):
    a2, a4, a6 = ai[1], ai[3], ai[4]
    b2, b4, b6 = 4 * a2, 2 * a4, 4 * a6
    return b2 * b2 - 24 * b4, -b2 ** 3 + 36 * b2 * b4 - 216 * b6

def isomorphic(ai, bi):
    c4, c6 = c4c6(ai); d4, d6 = c4c6(bi)
    if c4 == 0 or c6 == 0 or d4 == 0 or d6 == 0: return False
    u2 = (d6 / c6) / (d4 / c4)
    return (d4 / c4) == u2 * u2 and u2 > 0 and isqrt(u2.numerator) ** 2 == u2.numerator and isqrt(u2.denominator) ** 2 == u2.denominator

def pari_class(ai):
    E = pari.ellinit([pari(str(c)) for c in ai]); E = pari.ellinit(pari.ellminimalmodel(E))
    rows = []
    for F in pari.ellisomat(E, 2, 1)[0]:
        F = pari.ellinit(pari.ellminimalmodel(pari.ellinit(F))); rk = pari.ellrank(F)
        rows.append({'minimal_model': [int(c) for c in F[:5]], 'torsion_order': int(pari.elltors(F)[0]), 'upper_bound': int(rk[1]), 's': int(rk[2]),
                     'ell2cover_quartics': len(pari.ell2cover(F))})
    rows.sort(key=lambda r: r['minimal_model'])
    return rows

def roots_of_model(m, n, key, Q, r, d):
    """The cubic of the model: rational roots x_j = A/(r_j - r) from the linear factors, and the quadratic left."""
    ai, A = weier(Q, r, d); lin, quad = factors(m, n)
    rts = [A / (lin[c][1] - r) for c in key if c in lin and lin[c][1] != r]
    cub = [ai[4], ai[3], ai[1], Fr(1)]
    for x in rts:
        assert poleval(cub, x) == 0
    rest = cub
    for x in rts: rest = pdivmod(rest, [-x, Fr(1)])[0]
    return ai, A, rts, ptrim(rest)

def shift_to_ab(e0, others_cubic):
    """y^2 = (x - e0) * q(x), q = x^2 + q1 x + q0 (rational) -> integers (a, b) of y^2 = X (X^2 + a X + b)."""
    q0, q1 = others_cubic[0], others_cubic[1]
    a = 2 * e0 + q1; b = e0 * e0 + q1 * e0 + q0
    den = 1
    for c in (a, b):
        den = den * Fr(c).denominator // gcd(den, Fr(c).denominator)
    a, b = int(a * den * den), int(b * den ** 4)          # x -> den^2 x: an isomorphism (not a twist)
    for p, e in factor(gcd(a, b) if b else 1).items():
        while a % (p * p) == 0 and b % p ** 4 == 0: a //= p * p; b //= p ** 4
    return a, b

def brute_two_isogeny(res, label):
    """Re-check by the Hensel-lifted search every (class, first excluding place) of both Selmer groups."""
    global ok
    out = {'checked': 0, 'skipped_large_prime': 0, 'disagree': 0, 'by_place': {}}
    a, b = res['a'], res['b']
    for idx, (aa, bb, sel) in enumerate(((a, b, res['selmer_E']), (-2 * a, a * a - 4 * b, res['selmer_Eprime']))):
        ps = [-1] + sorted(factor(bb)); excl = []
        for c in itertools.product((0, 1), repeat=len(ps)):
            d = 1
            for ci, g in zip(c, ps):
                if ci: d *= g
            if d in sel: continue
            place = next(p for p in [-1] + res['primes'] if qp_class(d, p) not in res['images'][p][idx])
            if place > BRUTE_MAX_P: out['skipped_large_prime'] += 1
            else:
                out['checked'] += 1
                if tree_quartic_soluble(d, aa, bb // d, place): out['disagree'] += 1; ok = False
            key = 'real' if place == -1 else str(place); out['by_place'][key] = out['by_place'].get(key, 0) + 1
            excl.append([d, key])
        out['excluded_E' if idx == 0 else 'excluded_Eprime'] = excl
        # the Selmer elements must be soluble at every place below the cap (a consistency check, not needed for rank 0)
        for d in sel:
            for p in [-1] + [q for q in res['primes'] if q <= BRUTE_MAX_P]:
                if not tree_quartic_soluble(d, aa, bb // d, p): out['disagree'] += 1; ok = False
    return out

def brute_full_Q3(es, res):
    global ok
    e1, e2, e3 = es; out = {}
    f = lambda x: (x - e1) * (x - e2) * (x - e3)
    for p in res['primes']:
        if p > BRUTE_MAX_P: out[str(p)] = 'skipped (prime above %d)' % BRUTE_MAX_P; continue
        vmax = max(val(e1 - e2, p), val(e1 - e3, p), val(e2 - e3, p))
        shift = 2 if p == 2 else 0
        cl = lambda x, p=p: qp_class(x - e1, p) + qp_class(x - e2, p)
        dl = 3 if p == 2 else 1
        dec = lambda x, prec, p=p, dl=dl: all(x != e and val(x - e, p) + dl <= prec for e in es)
        img, nodes = tree_image(cl, f, dec, [Fr(e) for e in es], p, shift, 2 * vmax + 3 * shift + 8)
        same = img == set(res['places'][p]['image'])
        out[str(p)] = {'image_order': len(img), 'equal_to_sampled_image': same, 'discs': nodes}
        if not same: ok = False
    return out

def brute_full_Qsqrt2(e, a, b, res):
    global ok
    out = {}; w = isqrt((a * a - 4 * b) // 2); theta = (Fr(-a, 2), Fr(w, 2))
    f = lambda x: (x - e) * (x * x + a * x + b)
    Dsc = (e * e + a * e + b) ** 2 * (a * a - 4 * b)
    for p in res['primes']:
        if p > BRUTE_MAX_P: out[str(p)] = 'skipped (prime above %d)' % BRUTE_MAX_P; continue
        shift = 2 if p == 2 else 0
        cl = lambda x, p=p: qp_class(Lnorm((Fr(x) - theta[0], -theta[1])), p) + L_class((Fr(x) - theta[0], -theta[1]), p, 80)
        dl = 3 if p == 2 else 1
        roots = [Fr(e)]; ths = []
        if p != 2 and legendre(2, p) == 1:
            K = 80; M = p ** K
            for rr in sqrt2_mod(p, K):
                ths.append((-a + w * rr) * pow(2, -1, M) % M); roots.append((ths[-1], K))
        def dec(x, prec, p=p, dl=dl, ths=ths):
            Nq = x * x + a * x + b
            if x == e or Nq == 0 or val(x - e, p) + dl > prec: return False
            if p == 2: return val(Nq, p) + 5 <= 2 * prec
            if not ths: return val(Nq, p) + 1 <= prec                  # inert: the class is read from the norm
            for th in ths:                                              # split: each factor x - theta_i separately
                z = (x.numerator - th * x.denominator) % p ** 80; v = 0
                if z == 0: return False
                while z % p == 0: z //= p; v += 1
                if v - val(Fr(x.denominator), p) + 1 > prec: return False
            return True
        img, nodes = tree_image(cl, f, dec, roots, p, shift, 2 * val(Dsc, p) + 3 * shift + 8)
        same = img == set(res['places'][p]['image'])
        out[str(p)] = {'image_order': len(img), 'equal_to_sampled_image': same, 'discs': nodes}
        if not same: ok = False
    return out

def jsonable(o):
    if isinstance(o, dict): return {str(k): jsonable(v) for k, v in o.items() if k != 'images'}
    if isinstance(o, (list, tuple, set)): return [jsonable(v) for v in (sorted(o) if isinstance(o, set) else o)]
    if isinstance(o, Fr): return str(o)
    return o

sheets = {}
for (m, n), key0, sign0 in ROUTES:
    S = m * m + n * n; k = isqrt(S // 2); assert 2 * k * k == S
    sh = {'ratio': [m, n], 'S': '2*%d^2' % k, 'partner': [(m + n) // 2, (m - n) // 2]}
    print('=' * 100); print('ratio (%d,%d), S = 2*%d^2, partner (%d,%d)' % (m, n, k, (m + n) // 2, (m - n) // 2))
    # ---- the two cases
    Q0, r0 = quartic(m, n, key0); d0 = sign0 * sqfree(Q0[0])
    keyi = in_family(m, n, mirror(key0)); Qi, ri = quartic(m, n, keyi)
    ai0, A0 = weier(Q0, r0, d0)
    cand = [sg * sqfree(Qi[4]) for sg in (1, -1) if isomorphic(ai0, weier(Qi, ri, sg * sqfree(Qi[4]))[0])]
    assert len(cand) == 1; di = cand[0]; aii, Ai = weier(Qi, ri, di)
    for nm, key, Q, r, d, cls_val in (('case 0 (tuple of t = 0)', key0, Q0, r0, d0, Q0[0]), ('case infinity (tuple of t = infinity)', keyi, Qi, ri, di, Qi[4])):
        assert sqfree(cls_val) == abs(d) and check_model(Q, r, d)
        other = sqfree(Q[4] if cls_val is Q[0] else Q[0])
        print('%s: quartic %s, Q(s) = %s (constant term first), root r = %s' % (nm, key, [str(c) for c in Q], r))
        print('   class of Q at this degenerate point: %d; at the other one: %d (%s); d = %d; map x = A/(s - r), y = A Y/(s - r)^2, A = %s: checked at 9 points' % (abs(d), other, 'different' if other != abs(d) else 'equal', d, weier(Q, r, d)[1]))
    print('the two Jacobians are isomorphic over Q: True (c4, c6 test)')
    a2, a4, a6, u = integral_model(ai0)
    print('E = Jac(Y^2 = %d Q_%s): y^2 = x^3 + (%d) x^2 + (%d) x + (%d)   (integral model, x scaled by %d^2)' % (d0, key0, a2, a4, a6, u))
    sh['case_0'] = {'quartic': key0, 'Q_coefficients_constant_first': [str(c) for c in Q0], 'root_r': str(r0), 'd': d0, 'A': str(A0), 'model_a2_a4_a6': [str(ai0[1]), str(ai0[3]), str(ai0[4])]}
    sh['case_infinity'] = {'quartic': keyi, 'Q_coefficients_constant_first': [str(c) for c in Qi], 'root_r': str(ri), 'd': di, 'A': str(Ai), 'model_a2_a4_a6': [str(aii[1]), str(aii[3]), str(aii[4])], 'isomorphic_to_case_0': True}
    sh['integral_model'] = {'a2': a2, 'a4': a4, 'a6': a6, 'x_scaled_by': u * u}
    # ---- PARI
    rows = pari_class(ai0); sh['pari_2_isogeny_class'] = rows
    print('[PARI, trusted] 2-isogeny class, per curve (minimal model; #torsion; ellrank upper bound; s; #ell2cover):')
    for rw in rows: print('   %s  tors %d  upper %d  s %d  covers %d' % (rw['minimal_model'], rw['torsion_order'], rw['upper_bound'], rw['s'], rw['ell2cover_quartics']))
    plain = any(rw['upper_bound'] == 0 and rw['s'] == 0 for rw in rows)
    print('   upper bound 0 with s = 0 on some curve of the class (no Cassels pairing needed): %s' % plain)
    chk(plain, 174)
    # ---- own descents
    ai, A, rts, rest = roots_of_model(m, n, key0, Q0, r0, d0)
    own = {}
    if len(rts) == 3:
        den = 1
        for x in rts: den = den * x.denominator // gcd(den, x.denominator)
        es = [int(x * den * den) for x in rts]          # roots of the model scaled by den^2
        g = 0
        for x in es: g = gcd(g, x)
        # remove common square factors
        for p, e in factor(g).items():
            while all(x % (p * p) == 0 for x in es): es = [x // (p * p) for x in es]
        es.sort()
        print('own descents [exact script]: E: y^2 = (x - (%d))(x - (%d))(x - (%d))' % tuple(es))
        full = full_Q3(*es); own['E_roots'] = es
        print('   complete 2-descent over Q^3: dim Sel^2 = %d; bad primes %s; torsion images %s' % (full['dim'], full['primes'], full['torsion_images']))
        own['full_Q3'] = full
        iso = []
        for i in range(3):
            e0 = es[i]; o = [x - e0 for x in es if x != e0]
            a_, b_ = -(o[0] + o[1]), o[0] * o[1]
            ti = two_isogeny(a_, b_); iso.append(ti)
            print('   2-isogeny with kernel (%d, 0): y^2 = x(x^2 + (%d)x + (%d)): |S| = %d, |S\'| = %d, bound %d' % (e0, a_, b_, len(ti['selmer_E']), len(ti['selmer_Eprime']), ti['bound']))
        own['two_isogenies'] = iso
        if full['dim'] == 2:
            print('   => dim Sel^2 = 2 = dim E(Q)[2]: rank 0 by the complete 2-descent alone')
            bf = brute_full_Q3(es, full); own['brute_force_local_images'] = bf
            print('   brute force (Hensel-lifted search), local image at each bad prime equal to the sampled one: %s' % {p: (v['equal_to_sampled_image'] if isinstance(v, dict) else v) for p, v in bf.items()})
            sel_ok = sorted(full['selmer']) == sorted(full['torsion_images']); chk(sel_ok, 203)
            print('   Selmer set equals the four torsion images: %s' % sel_ok)
            # Lean-style count: classes (d1, d2) with d1 | e2 e3, d2 | e2 (e2 - e3) after moving the smallest root to 0, first excluding place
            best = min(iso, key=lambda t: t['bound'])
            if best['bound'] == 0:
                bf2 = brute_two_isogeny(best, ''); own['brute_force_best_two_isogeny'] = bf2
                print('   a 2-isogeny bound is also 0; brute force on its excluded classes: %s' % {k_: v for k_, v in bf2.items() if not k_.startswith('excluded')})
        else:
            # the plain curve is 2-isogenous: the one whose 2-division algebra is Q x Q(sqrt 2)
            found = None
            for i in range(3):
                e0 = es[i]; o = [x - e0 for x in es if x != e0]
                a_, b_ = -(o[0] + o[1]), o[0] * o[1]            # F: y^2 = x(x^2 + a_ x + b_), kernel (0,0)
                ap, bp = -2 * a_, a_ * a_ - 4 * b_               # E': y^2 = x(x^2 + ap x + bp), disc = 16 b_
                if sqfree(b_) == 2 and b_ > 0: found = (e0, a_, b_, ap, bp)
            assert found; e0, a_, b_, ap, bp = found
            for p, e in factor(gcd(ap, bp)).items():
                while ap % (p * p) == 0 and bp % p ** 4 == 0: ap //= p * p; bp //= p ** 4      # x -> x/p^2: an isomorphism
            print('   the full-2-torsion curve has dim Sel^2 = %d > 2: a plain 2-descent on it does not give rank 0' % full['dim'])
            print('   2-isogenous curve E\' (kernel (%d,0)): y^2 = x(x^2 + (%d)x + (%d)), x^2 + ... has discriminant 2*%d^2: algebra Q x Q(sqrt 2)' % (e0, ap, bp, isqrt((ap * ap - 4 * bp) // 2)))
            assert 2 * isqrt((ap * ap - 4 * bp) // 2) ** 2 == ap * ap - 4 * bp
            hints = {}
            for p in factor(2 * bp * bp * (ap * ap - 4 * bp)):
                if p > 10 ** 6 and legendre(2, p) == 1:
                    sol = pari.qfbsolve(pari.Qfb(1, 0, -2), p)
                    hints[p] = (abs(int(sol[0])), abs(int(sol[1])))
            fs = full_Qsqrt2(0, ap, bp, hints); own['Eprime'] = {'e': 0, 'a': ap, 'b': bp}; own['full_Q_x_Qsqrt2'] = fs
            print('   complete 2-descent over Q x Q(sqrt 2) on E\': dim Sel^2 = %d; bad primes %s; basis of L(S,2): %d elements' % (fs['dim'], fs['primes'], len(fs['basis'])))
            print('   Selmer elements: %s; the class of the point (0,0) is not trivial at the place %s, so it is the non-trivial element' % (fs['selmer'], fs['torsion_class_nontrivial_at']))
            chk(fs['torsion_class_nontrivial_at'] is not None, 0)
            chk(fs['dim'] == 1, 232)
            print('   => dim Sel^2(E\') = 1 = dim E\'(Q)[2]: rank 0 by the complete 2-descent on E\' alone (rank is an isogeny invariant)')
            bf = brute_full_Qsqrt2(0, ap, bp, fs); own['brute_force_local_images'] = bf
            print('   brute force (Hensel-lifted search), local image at each bad prime equal to the sampled one: %s' % {p: (v['equal_to_sampled_image'] if isinstance(v, dict) else v) for p, v in bf.items()})
            ti = two_isogeny(ap, bp); own['two_isogeny_Eprime'] = ti
            print('   2-isogeny E\' -> F: |S| = %d, |S\'| = %d, bound %d (so the 2-isogeny descent alone does not give 0: %s)' % (len(ti['selmer_E']), len(ti['selmer_Eprime']), ti['bound'], ti['bound'] > 0))
    else:
        e0 = rts[0]; a_, b_ = shift_to_ab(e0, rest)
        print('own descents [exact script]: E ~ y^2 = x(x^2 + (%d)x + (%d)) (the rational 2-torsion point moved to 0), discriminant class %d' % (a_, b_, (1 if a_ * a_ - 4 * b_ > 0 else -1) * sqfree(a_ * a_ - 4 * b_)))
        ti = two_isogeny(a_, b_); own['E_ab'] = [a_, b_]; own['two_isogeny'] = ti
        print('   2-isogeny descent: bad primes %s' % ti['primes'])
        print('   S(E) = %s, S(E\') = %s, bound %d' % (ti['selmer_E'], ti['selmer_Eprime'], ti['bound']))
        tors_ok = set(ti['selmer_E']) == {1, (1 if b_ > 0 else -1) * sqfree(b_)} and set(ti['selmer_Eprime']) == {1, (1 if a_ * a_ - 4 * b_ > 0 else -1) * sqfree(a_ * a_ - 4 * b_)}
        print('   both Selmer sets are {1, image of (0,0)}: %s  => rank 0 by the descent via 2-isogeny alone' % tors_ok)
        chk(ti['bound'] == 0 and tors_ok, 246)
        bf = brute_two_isogeny(ti, ''); own['brute_force'] = bf
        print('   brute force (Hensel-lifted search) on the excluded classes: %s' % {k_: v for k_, v in bf.items() if not k_.startswith('excluded')})
    sh['own_descents'] = own
    # ---- torsion and the last step
    g, used = torsion_bound(a2, a4, a6)
    tx = [x for x in rts]
    # gcd of point counts is a power of 2 (no odd torsion); no point of order 4, because no point of order 2 is in
    # 2E(Q): its image under the descent map is not trivial (the three images are distinct and not (1,1); resp. b is
    # not a square, where b is the image of (0,0) under the 2-isogeny map, which kills 2E(Q)).
    if len(tx) == 3: no4 = len(set(map(tuple, own['full_Q3']['torsion_images']))) == 4
    else: no4 = not (own['E_ab'][1] > 0 and sqfree(own['E_ab'][1]) == 1)
    assert g & (g - 1) == 0 and no4
    print('torsion: gcd of #E(F_p), p in %s, is %d, a power of 2; no point of order 2 lies in 2E(Q) (descent images not trivial): #E(Q)_tors = %d' % (used, g, len(tx) + 1))
    sh['torsion'] = {'order': len(tx) + 1, 'gcd_of_point_counts': g, 'good_primes_used': used, 'x_of_points_of_order_2': [str(x) for x in tx], 'no_point_of_order_4': no4}
    last = {}
    for nm, key, Q, r, d in (('case_0', key0, Q0, r0, d0), ('case_infinity', keyi, Qi, ri, di)):
        _, A_, rts_, _ = roots_of_model(m, n, key, Q, r, d)
        st = step8(Q, r, d, rts_); last[nm] = st
        ts = sorted(set(t for row in st for t in row['rational_t']))
        tests = {t: ('degenerate' if t == 'infinity' else classify_t(m, n, Fr(t))) for t in ts}
        print('last step, %s: per torsion point T [degree of F_T, degree of gcd(Re, Im), rational t]: %s' % (nm, [(row['T'] if row['T'] == 'O' else 'order 2', row.get('degree_F'), row.get('gcd_degree'), row['rational_t']) for row in st]))
        print('   rational t returned: %s; five-form test: %s' % (ts, tests))
        chk(all(v != 'SOLUTION' for v in tests.values()) and set(ts) <= {'0', 'infinity'}, 269)
        last[nm + '_five_form_test'] = tests
    sh['last_step'] = last
    sheets['%d_%d' % (m, n)] = jsonable(sh)

(HERE / 'NR_sheets.json').write_text('{"_note": "Written by an AI model, not read by a person. Generated by NR_routes.py; see NOTES.md.",\n' + json.dumps(sheets, indent=1, sort_keys=True)[1:])
print('=' * 100)
print('# matches' if ok else '# DIFFERS')
