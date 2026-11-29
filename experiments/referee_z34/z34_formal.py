"""Written by an AI model (z34), not read by a person.
Review z34, check (c), formal part: for every configuration with k, l <= KMAX (N9's support, 24 role assignments,
signs with s_a = 1), recompute from the definitions -- my own derivation, not the author's or checker's code --
 * the pattern (AA / BB / mixed-pi / mixed-sigma) and which relation sits on which triple;
 * whether Lemma H's hypotheses hold at pi (and, on the mirrored configuration, at sigma);
 * Lemma H's data e1, e2, c1, c2, c3, m, kappa0, kappa1 for every admissible orientation of U, and the claims:
   |kappa0| = 2 (BB), 1 (mixed); |kappa0| + |kappa1| <= 5 (claimed) and the true maximum; min(m, 2l-m) = h;
   M = 0 and M2 = 0 impossible (Re t forced to a value with no non-torsion point of Q(i) on the circle);
 * the sign consistency of Lemma H mod pi^{2g} with the binomials that R1, R2 give mod pi^{2g} (independent route);
 * section 4: n = 2l/gcd(m, 2l) <= 2l and the sign delta with p^{2g} | 2^n - delta;
 * section 5 at sigma: the binomial (S1's unit relation) and the merged trinomial: zeta^{2k} = +-2 or +-1/2, never 0;
   1 <= j <= 2k-1, n' = j/gcd(j, 2k) <= 2k-1;
 * section 6: binomials at both places, gcd(m, 2l) <= h, gcd(m', 2k) <= g.
Run: nice -n 10 python3 -I -B z34_formal.py KMAX"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import gcd, isqrt
from fractions import Fraction as Fr
from z34_gauss import configs, pattern, relation_on, mirror, NAMES, REL

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 6
bad = {}
cnt = {}
def B(key):
    bad[key] = bad.get(key, 0) + 1
def C(key, n=1):
    cnt[key] = cnt.get(key, 0) + n

def circle_nontorsion(R):
    """Is there t in Q(i) with |t| = 1, Re t = R, t not in {+-1, +-i}?"""
    if abs(R) > 1: return False
    s = 1 - R*R
    if s < 0: return False
    a, b = s.numerator, s.denominator
    return isqrt(a)**2 == a and isqrt(b)**2 == b and R not in (0, 1, -1)

def Mzero_possible(k0, k1):
    # |k0 + k1 t|^2 = k0^2 + k1^2 + 2 k0 k1 Re t = 1
    if k0 * k1 == 0: return (k0*k0 + k1*k1 == 1)
    return circle_nontorsion(Fr(1 - k0*k0 - k1*k1, 2*k0*k1))
def M2zero_possible(k0, k1, n):
    # |k0 + k1 t|^2 = |1 + n t|^2 :  (2 k0 k1 - 2n) Re t = 2 - k0^2 - k1^2
    a, b = 2*k0*k1 - 2*n, 2 - k0*k0 - k1*k1
    if a == 0: return 'identical' if b == 0 else False
    return circle_nontorsion(Fr(b, a))

def hdata(cf):
    """Lemma H data at pi, from my own derivation; [] if the hypotheses fail."""
    k, l, vec, s = cf['k'], cf['l'], cf['vec'], cf['s']
    RU, cu = relation_on(cf, ('X1', 'X2', 'S2')); RT, ct = relation_on(cf, ('X1', 'X2', 'S1'))
    if any(abs(c) != 1 for c in cu.values()) or abs(ct['S1']) != 1: return []
    al, be2 = vec['S2']; g = k - al; be = vec['S1'][1]; h = l - abs(be)
    # monomials of U: name -> ((a, b), coef) for coef * pi^a pibar^b
    mono = {}
    for n in ('X1', 'X2', 'S2'):
        a_, b_ = vec[n]; c = cu[n] * s[n]
        mono[n] = (((2*(k + a_), 2*(k - a_)), c) if b_ == -l else ((2*(k - a_), 2*(k + a_)), -c))
    assert mono['X1'][0] == (0, 4*k) and mono['X2'][0] == (4*k, 0)
    out = []
    for orient in ('U', 'Ubar'):
        M = {n: ((ab if orient == 'U' else (ab[1], ab[0])), c) for n, (ab, c) in mono.items()}
        if M['S2'][0][0] != 4*k - 2*g: continue           # third monomial must have pi-valuation 4k - 2g
        assert M['S2'][0] == (4*k - 2*g, 2*g)
        Bn = [c for n, (ab, c) in M.items() if ab == (0, 4*k)][0]
        e1 = Bn * [c for n, (ab, c) in M.items() if ab == (4*k, 0)][0]
        e2 = Bn * M['S2'][1]
        sig1 = 'sigmabar' if orient == 'U' else 'sigma'
        ex = {n: (l - vec[n][1] if sig1 == 'sigma' else l + vec[n][1]) for n in ('X1', 'X2', 'S1')}
        tc = {n: ct[n] * s[n] for n in ct}
        c1 = [tc[n] for n in ('X1', 'X2') if ex[n] == 2*l][0]
        c2 = [tc[n] for n in ('X1', 'X2') if ex[n] == 0][0]
        c3 = tc['S1']; m = ex['S1']
        out.append(dict(orient=orient, sig1=sig1, B=Bn, e1=e1, e2=e2, c1=c1, c2=c2, c3=c3, m=m, ex=ex,
                        k0=c1*e1 + c2, k1=c1*e2, g=g, h=h, RU=RU, RT=RT, cu=cu, ct=ct))
    return out

def binomial_mod_pi2g(cf, R, sig1):
    """Relation R (contains S2) mod pi^{2g}: sum over names with alpha = k of c s omega^{e} = 0 (sigma-orientation sig1).
    Returns (exponent difference e(n1) - e(n2), sign) meaning omega^{diff} = sign."""
    k, l, vec, s, role = cf['k'], cf['l'], cf['vec'], cf['s'], cf['role']
    terms = []
    for n in NAMES:
        if role[n] in REL[R] and vec[n][0] == k:
            e = l - vec[n][1] if sig1 == 'sigma' else l + vec[n][1]
            terms.append((e, REL[R][role[n]] * s[n]))
    assert len(terms) == 2
    (ea, ca), (eb, cb) = terms
    return ea - eb, -cb * ca          # ca w^ea + cb w^eb = 0  ->  w^(ea-eb) = -cb/ca (= -cb*ca, units +-1)

def sign_of_power(congs, target, two_l):
    """Given congruences omega^{d_i} = s_i (signs), find the sign of omega^target if target is in the span (Z-combos)."""
    # brute force small combos: we only need target = m from d1, d2 with gcd structure; use extended gcd chain
    (d1, s1), (d2, s2) = congs
    # solve target = x d1 + y d2
    def egcd(a, b):
        if b == 0: return (a, 1, 0)
        g_, x, y = egcd(b, a % b); return (g_, y, x - (a // b) * y)
    g_, x, y = egcd(d1, d2)
    if target % g_: return None
    x *= target // g_; y *= target // g_
    return (s1 ** (x % 2)) * (s2 ** (y % 2))

ROLECOUNT = {}
for k in range(1, KMAX + 1):
    for l in range(1, KMAX + 1):
        for cf in configs(k, l):
            C('configs')
            pat = pattern(cf); role = cf['role']; vec = cf['vec']
            ROLECOUNT.setdefault(tuple(role[n] for n in NAMES), set()).add(pat)
            al, be2 = vec['S2']; eps = 1 if be2 == l else -1; g = k - al; be = vec['S1'][1]; h = l - abs(be)
            RU, cu = relation_on(cf, ('X1', 'X2', 'S2')); RT, ct = relation_on(cf, ('X1', 'X2', 'S1'))
            # ---- Lemma H at pi
            H = hdata(cf)
            if bool(H) != (pat in ('BB', 'mixed-pi')): B('applicability at pi')
            if H and len(H) != (2 if al == 0 else 1): B('orientation count')
            for d in H:
                C('H at pi')
                k0, k1, m, e1, e2, c1, c2, c3 = (d[x] for x in ('k0', 'k1', 'm', 'e1', 'e2', 'c1', 'c2', 'c3'))
                if min(m, 2*l - m) != h or not (1 <= m <= 2*l - 1): B('m/h')
                if abs(k0) + abs(k1) > 5: B('|k0|+|k1| > 5')
                C('max |k0|+|k1| = %d' % max(abs(k0) + abs(k1), 0))
                if Mzero_possible(k0, k1): B('M could vanish')
                z2 = M2zero_possible(k0, k1, e1*e2)
                if z2 is True: B('M2 could vanish')
                if z2 == 'identical': C('M2 identically-factored case occurs')
                if pat == 'BB':
                    if not (abs(c1) == abs(c2) == 1 and abs(k0) == 2 and abs(k1) == 1): B('BB coefficients')
                    if {RU, RT} != {'R1', 'R2'}: B('BB relations')
                    # (a): omega^{2l} = e1, c3 omega^m = -k0 (mod pi^{2g}); derive delta with 2^n = delta
                    dd = gcd(m, 2*l); n_ = 2*l // dd
                    # (-c3 k0)^{2l/d} = e1^{m/d}  ->  (-c3 k0/2 * 2)^{n} ...
                    sgn = (-c3 * (k0 // 2)) ** n_ * e1 ** (m // dd)     # 2^n * sgn = 1  ->  2^n = sgn
                    if not (1 <= n_ <= 2*l): B('BB n range')
                    C('BB delta=%+d' % sgn)
                    # independent route: R_U mod pi^{2g} is a binomial in X1, X2 -> omega^{2l} sign must equal e1
                    dif, sg = binomial_mod_pi2g(cf, RU, d['sig1'])
                    sg2l = sg if dif == 2*l else (sg if dif == -2*l else None)
                    if sg2l != e1: B('BB e1 vs binomial')
                else:
                    if not ({abs(c1), abs(c2)} == {1, 2} and abs(k0) == 1 and abs(k1) in (1, 2)): B('mixed coefficients')
                    if RU not in ('R1', 'R2') or RT not in ('R3', 'R4'): B('mixed relations')
                    if RU != ('R2' if role['S1'] == 'c' else 'R1'): B('mixed RU label')
                    if RT != ('R3' if role['S2'] == 'b' else 'R4'): B('mixed RT label')
                    # independent route for kappa0 = +-1 *with its sign*: R1 and R2 mod pi^{2g} are binomials
                    cg = [binomial_mod_pi2g(cf, R, d['sig1']) for R in ('R1', 'R2')]
                    (d1, s1_), (d2, s2_) = cg
                    g0 = gcd(d1, d2); a1, a2 = d1 // g0, d2 // g0
                    consistent = (s1_ ** (abs(a2) % 2)) == (s2_ ** (abs(a1) % 2))
                    C('mixed at pi: binomial system consistent=%s' % consistent)
                    # R_U alone: binomial in X1, X2 -> omega^{2l} = sign; must be e1 (always, no consistency needed)
                    difU, sgU = binomial_mod_pi2g(cf, RU, d['sig1'])
                    if abs(difU) != 2*l or sgU != e1: B('mixed: R_U binomial sign != e1')
                    if consistent:
                        sm = sign_of_power(cg, m, 2*l)
                        if sm is None: B('omega^m not determined by the binomials')
                        elif c3 * sm != -k0: B('mixed: c3*sign(omega^m) != -kappa0')
                        if sign_of_power(cg, 2*l, 2*l) != e1: B('mixed: sign(omega^2l) != e1')
                    dd = gcd(m, 2*l)
                    if dd > h: B('d > h')
            # ---- Lemma H at sigma (mirror)
            mc = mirror(cf)
            Hs = hdata(mc)
            if bool(Hs) != (pat in ('BB', 'mixed-sigma')): B('applicability at sigma')
            for d in Hs:
                C('H at sigma')
                if Mzero_possible(d['k0'], d['k1']) or M2zero_possible(d['k0'], d['k1'], d['e1']*d['e2']) is True:
                    B('sigma: M/M2 could vanish')
                if pat == 'BB' and abs(d['k0']) != 2: B('sigma BB k0')
                if pat != 'BB' and abs(d['k0']) != 1: B('sigma mixed k0')
                if min(d['m'], 2*mc['l'] - d['m']) != mc['l'] - abs(mc['vec']['S1'][1]): B('sigma m/h')
                if mc['k'] - mc['vec']['S2'][0] != h: B('mirror g != h')
            # ---- section 5 at sigma (mixed-pi), my derivation: unit parts mod sigma^{2h}
            if pat == 'mixed-pi':
                C('mixed-pi configs')
                xab = [n for n in ('X1', 'X2') if role[n] in 'ab'][0]; xcd = [n for n in ('X1', 'X2') if role[n] in 'cd'][0]
                f = {'X1': 0, 'X2': 2*k, 'S2': (k - al if eps == 1 else k + al)}
                u = {'X1': -cf['s']['X1'], 'X2': cf['s']['X2'], 'S2': (-cf['s']['S2'] if eps == 1 else cf['s']['S2'])}
                Rb = 'R1' if role['S1'] == 'c' else 'R2'
                namesb = [n for n in NAMES if role[n] in REL[Rb]]
                if set(namesb) != {'S1', xab, 'S2'}: B('sec5 binomial triple')
                cb = {n: REL[Rb][role[n]] for n in namesb}
                # c_ab u_ab z^f(ab) + c_S2 u_S2 z^f(S2) = 0  ->  z^{f(S2)} = sg * z^{f(ab)},  sg = -(c_ab u_ab)/(c_S2 u_S2)
                sg = -(cb[xab] * u[xab]) * (cb['S2'] * u['S2'])
                j = abs(f['S2'] - f[xab])
                if not (1 <= j <= 2*k - 1) or j not in (f['S2'], 2*k - f['S2']): B('sec5 j')
                cuu = {n: cu[n] * u[n] for n in ('X1', 'X2', 'S2')}
                merged = {f[xab]: cuu[xab] + cuu['S2'] * sg, f[xcd]: cuu[xcd]}
                if sorted(abs(v) for v in merged.values()) != [1, 2]: B('sec5 merged value not +-2/+-1/2')
                np_ = j // gcd(j, 2*k)
                if not (1 <= np_ <= 2*k - 1): B("sec5 n' range")
                if k == 1 and np_ != 1: B("sec5 k=1 n' != 1")
            # ---- section 6
            if pat == 'AA':
                inv = {role[n]: n for n in NAMES}
                if {inv[r] for r in REL['R1']} != {'S1', 'S2', inv['c']} or {inv[r] for r in REL['R2']} != {'S1', 'S2', inv['d']}:
                    B('AA triples')
                m9 = l - be; mp = k - eps * al
                if gcd(m9, 2*l) > h or gcd(mp, 2*k) > g: B('AA gcd bounds')
                # binomials at pi: R1, R2 restricted to alpha = k names are binomials (S1 and a corner)
                for R in ('R1', 'R2'):
                    dif, sg = binomial_mod_pi2g(cf, R, 'sigma')
                    if abs(dif) not in (m9, 2*l - m9): B('AA binomial exponent')

pc = {}
for kk, v in ROLECOUNT.items():
    if len(v) != 1: B('role assignment in two patterns')
    p_ = next(iter(v)); pc[p_] = pc.get(p_, 0) + 1
print('k, l <= %d' % KMAX)
print('role assignments per pattern:', sorted(pc.items()), ' total', sum(pc.values()))
if pc != {'AA': 4, 'BB': 4, 'mixed-pi': 8, 'mixed-sigma': 8}: B('pattern counts')
for key in sorted(cnt): print('  %s: %d' % (key, cnt[key]))
print('failures:', bad if bad else 'none')
print('# z34 formal: OK' if not bad else '# z34 formal: FAIL')
sys.exit(0 if not bad else 1)
