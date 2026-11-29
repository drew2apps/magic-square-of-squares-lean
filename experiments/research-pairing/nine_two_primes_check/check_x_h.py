"""Written by an AI model, not read by a person.
Review of NINE_TWO_PRIMES_ALL.md: Lemma X and Lemma H, on every case of N9's enumeration (support, 24 role assignments,
8 sign choices) with k, l <= KC, and as polynomial identities on random data that are NOT solutions (k, l <= KI).

What is checked (all exact):
 (X)  for every case and both triples {X1, X2, S1}, {X1, X2, S2}, with the deviations x = s_x Im(G_x^2) of N9:
        2i * (sum c_x x) = pi^{4k} T - pibar^{4k} Tbar,      2i * (sum c_x x) = sigmabar^{4l} U - sigma^{4l} Ubar,
      and T != 0, U != 0, for random Gaussian primes.
 (H1) where Lemma H is applicable (at pi: the configuration; at sigma: the mirrored configuration), the coefficients
      e1, e2, c1, c2, c3, kappa0, kappa1, m computed from the definitions satisfy the claims of the note.
 (H2) identities modulo pi^{4k-2g} with explicit cofactors (rT, rU = the integer values of the two relations):
        pibar^{4k-2g} sig1bar^{2(2l-m)} * M  ==  pibar^{4k} Tbar - c1 R_U,
        pibar^{4k-2g} sig1^{2m} * M2         ==  pibar^{4k-2g} (e1 pibar^{2g} + e2 pi^{2g}) Tbar + c2 R_U,
        pibar^{4k} Tbar == -2i rT (mod pi^{4k}),   R_U = +-2i rU   (exactly),
      so M and M2 are, modulo pi^{4k-2g} and up to a unit at pi, combinations of rT and rU.
 (H3) non-vanishing of M and M2 for every coefficient triple (kappa0, kappa1, e1 e2) that actually occurs.
 (P)  the patterns AA, BB, mixed-pi, mixed-sigma exhaust the 24 role assignments; which relation sits on which triple;
      the formal content of sections 5 and 6 (binomials, the values +-2 / +-1/2, the exponents j, n').
Run from the repository root:  python3 -I experiments/research-pairing/nine_two_primes_check/check_x_h.py   (about 2 min)
"""
import sys, pathlib, random
from fractions import Fraction as Fr
from math import gcd, isqrt
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import h_common as H
from h_common import gmul, gpow, gadd, gsc, gsub, conj, divides, val, I2

KC, KI = 6, 4
ok = True
rnd = random.Random(20261128)
stat = {}
def bump(key, n=1): stat[key] = stat.get(key, 0) + n

def rprimes():
    a, b = rnd.sample(H.GPRIMES, 2)
    if rnd.random() < .5: a = conj(a)
    if rnd.random() < .5: b = conj(b)
    return a, b

def is_sq(fr): return fr >= 0 and isqrt(fr.numerator)**2 == fr.numerator and isqrt(fr.denominator)**2 == fr.denominator
def circle_point(R):
    """Is there t in Q(i), |t| = 1, Re t = R, t not a root of unity?"""
    return abs(R) <= 1 and is_sq(1 - R*R) and R not in (0, 1, -1)
def M_vanish(k0, k1):
    """Can |k0 + k1 t| = 1 hold for t = (pi/pibar)^{2g}?  Returns 'no' or a description."""
    if k0 == 0 or k1 == 0: return 'no' if (abs(k0) + abs(k1)) != 1 else 'identically'
    R = Fr(1 - k0*k0 - k1*k1, 2*k0*k1)
    return 'R=%s' % R if circle_point(R) else 'no'
def M2_vanish(k0, k1, n):
    """Can |k0 + k1 t| = |1 + n t| hold?  'no', 'factor' (k0 + k1 t = +-(1 + n t) identically) or a description."""
    a = 2*k0*k1 - 2*n; b = 2 - k0*k0 - k1*k1
    if a == 0:
        if b != 0: return 'no'
        assert abs(k0) == 1 and k1 == k0*n
        return 'factor'
    return 'R=%s' % Fr(b, a) if circle_point(Fr(b, a)) else 'no'

coef_sets = {}          # (side, pattern) -> set of (e1, e2, c1, c2, c3, k0, k1)
triples = set()         # (pattern, k0, k1, e1e2) occurring
perm_pat = {}
minslack = {'I1': None, 'I2': None}
ctl_fail = 0; ctl_tot = 0
Mdiv = 0; Mtot = 0

def side_check(cf, side, pat, pi, si, do_id):
    """Lemma H at one place.  For side 'sigma', cf is the mirrored configuration and (pi, si) are already swapped."""
    global ok, ctl_fail, ctl_tot, Mdiv, Mtot
    k, l = cf['k'], cf['l']
    data = H.lemma_h_data(cf)
    expect = (pat in ('BB', 'mixed-pi')) if side == 'pi' else (pat in ('BB', 'mixed-sigma'))
    if bool(data) != expect: ok = False; bump('applicability mismatch')
    if not data: return None
    al = cf['vec']['S2'][0]
    assert len(data) == (2 if al == 0 else 1)
    for d in data:
        bump('H cases (%s)' % side)
        e1, e2, c1, c2, c3, m, k0, k1, g, h = (d[x] for x in ('e1', 'e2', 'c1', 'c2', 'c3', 'm', 'k0', 'k1', 'g', 'h'))
        good = abs(e1) == 1 and abs(e2) == 1 and abs(c3) == 1 and abs(c1) in (1, 2) and abs(c2) in (1, 2)
        good &= min(m, 2*l - m) == h and 1 <= m <= 2*l - 1 and 1 <= g <= k and 1 <= h <= l and 2*l - h >= l
        if pat == 'BB':
            good &= abs(c1) == 1 and abs(c2) == 1 and abs(k0) == 2 and abs(k1) == 1
            good &= {d['relU'], d['relT']} == {'R1', 'R2'}
        else:
            good &= {abs(c1), abs(c2)} == {1, 2} and k0 in (1, -1, 3, -3) and abs(k1) in (1, 2)
            good &= d['relU'] in ('R1', 'R2') and d['relT'] in ('R3', 'R4')
        good &= abs(k0) + abs(k1) <= 5 and max(1 + abs(k0) + abs(k1), 2 + abs(k0) + abs(k1)) <= 7
        coef_sets.setdefault((side, pat), set()).add((e1, e2, c1, c2, c3, k0, k1))
        triples.add((pat, k0, k1, e1*e2))
        v1 = M_vanish(k0, k1); v2 = M2_vanish(k0, k1, e1*e2)
        good &= v1 == 'no' and v2 in ('no', 'factor')
        if not good: ok = False; bump('H coefficient claim fails')
        if not do_id: continue
        # ---- identities on non-solutions
        x = H.deviations(cf, pi, si); pb = conj(pi)
        rT = H.rel_value(cf, d['ct'], x); rU = H.rel_value(cf, d['cu'], x)
        N = H.lemma_h_numbers(cf, d, pi, si)
        s1, s1b, Tb, RU, M, M2, Vn = (N[y] for y in ('s1', 's1b', 'Tb', 'RU', 'M', 'M2', 'Vn'))
        j = 2*l - m; P = gpow(pi, 4*k - 2*g); sgn = 1 if d['orient'] == 'U' else -1
        t = True
        t &= Tb == gadd(gsc(c1, gpow(s1, 4*l)), gsc(c2, gpow(s1b, 4*l)), gsc(c3, gmul(gpow(s1, 2*m), gpow(s1b, 2*j))))
        t &= RU == gsc(sgn * d['B'] * rU, I2)
        t &= divides(P, gsub(Vn, gpow(pb, 4*k)))                                             # V' == pibar^{4k}
        t &= divides(gpow(pi, 4*k), gsub(conj(Vn), gmul(gpow(pb, 4*k - 2*g), gadd(gsc(e1, gpow(pb, 2*g)), gsc(e2, gpow(pi, 2*g))))))
        t &= divides(gpow(pi, 4*k), gadd(gmul(gpow(pb, 4*k), Tb), gsc(rT, I2)))             # pibar^{4k} Tbar == -2i rT
        lhs1 = gmul(gmul(gpow(pb, 4*k - 2*g), gpow(s1b, 2*j)), M)
        rhs1 = gsub(gmul(gpow(pb, 4*k), Tb), gsc(c1, RU))
        lhs2 = gmul(gmul(gpow(pb, 4*k - 2*g), gpow(s1, 2*m)), M2)
        rhs2 = gadd(gmul(gmul(gpow(pb, 4*k - 2*g), gadd(gsc(e1, gpow(pb, 2*g)), gsc(e2, gpow(pi, 2*g)))), Tb), gsc(c2, RU))
        d1 = gsub(lhs1, rhs1); d2 = gsub(lhs2, rhs2)
        t &= divides(P, d1) and divides(P, d2)
        # final form: combination of the two integer relation values
        f1 = gadd(lhs1, gsc(rT, I2), gsc(c1 * sgn * d['B'] * rU, I2))
        t &= divides(P, f1)
        f2 = gsub(gmul(gpow(pb, 4*k), lhs2),
                  gadd(gmul(gmul(gpow(pb, 4*k - 2*g), gadd(gsc(e1, gpow(pb, 2*g)), gsc(e2, gpow(pi, 2*g)))), gsc(-rT, I2)),
                       gmul(gpow(pb, 4*k), gsc(c2 * sgn * d['B'] * rU, I2))))
        t &= divides(P, f2)
        if not t: ok = False; bump('H identity fails')
        bump('H identity tests (%s)' % side)
        for nm, dd in (('I1', d1), ('I2', d2)):
            if dd != (0, 0):
                sl = val(dd, pi) - (4*k - 2*g)
                if minslack[nm] is None or sl < minslack[nm]: minslack[nm] = sl
        # the data are not solutions: M itself is usually NOT divisible by pi^{4k-2g}
        Mtot += 1; Mdiv += divides(P, M)
        t &= M != (0, 0) and M2 != (0, 0)
        # control with teeth: the same identity with kappa1 of the wrong sign must fail when 4k - 2g > 2g
        if g < k:
            Mw = gsub(M, gsc(2 * k1, gmul(gpow(s1b, 2*m), gpow(pi, 2*g))))
            ctl_tot += 1
            ctl_fail += not divides(P, gsub(gmul(gmul(gpow(pb, 4*k - 2*g), gpow(s1b, 2*j)), Mw), rhs1))
    return data

for k in range(1, KC + 1):
    for l in range(1, KC + 1):
        do_id = k <= KI and l <= KI
        for S1, S2, perm, signs in H.cases(k, l):
            cf = H.config(k, l, S1, S2, perm, signs); pat = H.pattern(cf); bump('cases')
            role = cf['role']; vec = cf['vec']
            perm_pat.setdefault((role['X1'], role['X2'], role['S1'], role['S2']), set()).add(pat)
            pi, si = rprimes()
            # ---------------- (X)
            if do_id:
                x = H.deviations(cf, pi, si)
                assert all(v != 0 for v in x.values())
                RT, ct = H.rel_on(cf, ('X1', 'X2', 'S1')); RU, cu = H.rel_on(cf, ('X1', 'X2', 'S2'))
                T = H.T_value(cf, ct, si); U = H.U_value(cf, cu, pi)
                rT = H.rel_value(cf, ct, x); rU = H.rel_value(cf, cu, x)
                a = gsc(rT, I2) == gsub(gmul(gpow(pi, 4*k), T), gmul(gpow(conj(pi), 4*k), conj(T)))
                b = gsc(rU, I2) == gsub(gmul(gpow(conj(si), 4*l), U), gmul(gpow(si, 4*l), conj(U)))
                c = T != (0, 0) and U != (0, 0)
                # the mirror is the same configuration: same deviations
                mc = H.mirror(cf); xm = H.deviations(mc, si, pi)
                mm = xm == {'X1': x['X1'], 'X2': x['X2'], 'S1': x['S2'], 'S2': x['S1']}
                if not (a and b and c and mm): ok = False; bump('X identity fails')
                bump('X identity tests'); bump('non-solutions (rT != 0 or rU != 0)', int(rT != 0 or rU != 0))
            else:
                mc = H.mirror(cf)
            # ---------------- (P) patterns and the relations on the triples
            RT, ct = H.rel_on(cf, ('X1', 'X2', 'S1')); RU, cu = H.rel_on(cf, ('X1', 'X2', 'S2'))
            al, be2 = vec['S2']; eps = 1 if be2 == l else -1; g = k - al; be = vec['S1'][1]; h = l - abs(be)
            m9 = l - be; mp = k - eps * al
            p_ok = True
            if pat == 'BB':
                p_ok &= {role['X1'], role['X2']} == {'a', 'b'} and {RT, RU} == {'R1', 'R2'}
                p_ok &= RT == ('R1' if role['S1'] == 'c' else 'R2')
            elif pat == 'mixed-pi':
                p_ok &= RU == ('R2' if role['S1'] == 'c' else 'R1') and RT == ('R3' if role['S2'] == 'b' else 'R4')
                xab = [n for n in ('X1', 'X2') if role[n] in 'ab'][0]; xcd = [n for n in ('X1', 'X2') if role[n] in 'cd'][0]
                p_ok &= abs(ct['S1']) == 1 and abs(ct[xcd]) == 1 and abs(ct[xab]) == 2
                # section 5 at sigma: the unit-coefficient relation that involves S1
                Rb = 'R1' if role['S1'] == 'c' else 'R2'
                inv = {role[n]: n for n in H.NAMES}
                cb = {inv[r]: c for r, c in H.REL[Rb].items()}
                p_ok &= set(cb) == {'S1', xab, 'S2'}
                f = {'X1': 0, 'X2': 2*k, 'S2': mp}
                j = abs(f['S2'] - f[xab]); p_ok &= 1 <= j <= 2*k - 1 and j in (mp, 2*k - mp)
                # unit terms at sigma, as coefficients of zeta^f (zeta = z0): X1: -c s, X2: +c s, S2: -eps c s
                ut = lambda co, n: (-1 if n == 'X1' else 1 if n == 'X2' else -eps) * co[n] * cf['s'][n]
                bX, bS = ut(cb, xab), ut(cb, 'S2')
                u = {n: ut(cu, n) for n in ('X1', 'X2', 'S2')}
                # zeta^{m'} == -(bX/bS) zeta^{f(xab)};  u1 + u2 zeta^{2k} + u3 zeta^{m'} == 0
                r = -bX * bS * u['S2']                 # coefficient added to the term of xab
                tot = {0: u['X1'], 2*k: u['X2']}; tot[f[xab]] += r
                p_ok &= sorted(abs(v) for v in tot.values()) == [1, 2]       # zeta^{2k} == +-2 or +-1/2, never 0
                bump('mixed-pi: sigma-side value formally +-2 or +-1/2')
            elif pat == 'AA':
                inv = {role[n]: n for n in H.NAMES}
                p_ok &= {inv[r] for r in H.REL['R1']} == {'S1', 'S2', inv['c']} and inv['c'] in ('X1', 'X2')
                p_ok &= {inv[r] for r in H.REL['R2']} == {'S1', 'S2', inv['d']}
                p_ok &= gcd(m9, 2*l) <= h and gcd(mp, 2*k) <= g
            if not p_ok: ok = False; bump('pattern claim fails')
            # ---------------- (H)
            side_check(cf, 'pi', pat, pi, si, do_id)
            side_check(mc, 'sigma', pat, si, pi, do_id)

print('cases enumerated (k, l <= %d): %d' % (KC, stat.pop('cases')))
cnt = {}
for kk, v in perm_pat.items():
    assert len(v) == 1
    cnt[next(iter(v))] = cnt.get(next(iter(v)), 0) + 1
print('role assignments by pattern (24 in all):', sorted(cnt.items())); ok &= sum(cnt.values()) == 24
ok &= cnt == {'AA': 4, 'BB': 4, 'mixed-pi': 8, 'mixed-sigma': 8}
for key in sorted(stat): print('%s: %d' % (key, stat[key]))
for key in sorted(coef_sets):
    S = coef_sets[key]
    print('Lemma H at %s, pattern %s: %d distinct (e1,e2,c1,c2,c3,k0,k1); k0 in %s; (|c1|,|c2|) in %s; max |k0|+|k1| = %d'
          % (key[0], key[1], len(S), sorted({s[5] for s in S}), sorted({(abs(s[2]), abs(s[3])) for s in S}),
             max(abs(s[5]) + abs(s[6]) for s in S)))
print('distinct (pattern, k0, k1, e1*e2):', len(triples))
for t in sorted(triples):
    print('   %-11s k0=%2d k1=%2d e1e2=%2d   M=0: %s   M2=0: %s' % (t[0], t[1], t[2], t[3], M_vanish(t[1], t[2]), M2_vanish(t[1], t[2], t[3])))
print('identities (k, l <= %d): minimal [pi-valuation of (lhs - rhs)] - (4k - 2g), over non-zero differences: I1 %s, I2 %s'
      % (KI, minslack['I1'], minslack['I2']))
print('on these non-solutions pi^{4k-2g} | M in %d of %d tests (the divisibility is not automatic)' % (Mdiv, Mtot))
print('control (kappa1 with the wrong sign, g < k): identity fails in %d of %d' % (ctl_fail, ctl_tot))
ok &= ctl_tot > 0 and ctl_fail == ctl_tot
bad = [key for key in stat if 'fails' in key or 'mismatch' in key]
ok &= not bad
print('# matches' if ok else '# DIFFERS')
