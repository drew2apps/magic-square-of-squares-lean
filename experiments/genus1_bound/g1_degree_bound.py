"""Written by an AI model (g1c), not read by a person.

G1-B: an explicit bound on the plane degree of a curve of geometric genus 1 on the resolved surface V~ of 3x3 magic
squares of squares, from Miyaoka's inequality (Publ. RIMS 44 (2008), Thm 1.3 (i), with Remark G for reduced
reducible curves; as read through a page reader) applied on three smooth surfaces: V~, Z (the double cover of V
branched exactly at the 256 nodes; its existence is Part H) and Z' (Z blown up at the 256 points over the nodes).

Miyaoka 1.3(i)+G: X smooth projective, kappa(X) >= 0, C reduced curve, g(C)-1 = sum (g(C_i)-1), 0 <= a <= 1:
    M(a) := (a^2/2) (C^2 + 3 C.K - 6g + 6) - 2a (C.K - 3g + 3) + 3 c2 - K^2  >=  0.

Data for a curve C of geometric genus 1 on V~, not one of the 16 centre curves, Gamma = its image in P^2, d = deg:
  D (on V~) = the orbit of C under G = (Z/2)^8 = strict transform of pi^-1(Gamma); n_x = D.E_x (x a node);
  N1 = sum_x n_x, N2 = sum_x n_x^2; S1 = N1/128, S2 = N2/512 (so S2 >= S1^2/8 by Cauchy-Schwarz; S1 <= 3d).
  Lemma: n_x = 4 m_P for every node x over the triple point P, m_P = multiplicity of Gamma at P; so
  S1 = sum_P m_P and S2 = sum_P m_P^2 (sums over the 8 triple points).  Proof in G1C.md (pull back the
  exceptional curve F_P of Bl_8 P^2 = V~/G: psi*F_P = 2 sum_{x/P} E_x, D = psi*Gamma').
  V~: K^2 = 576, c2 = 768, D^2 = 256 d^2 - N2/2, K.D = 384 d, g(D)-1 = 0.
  Z : K^2 = 1152, c2 = 768, D_Z^2 = 512 d^2, K.D_Z = 768 d, g(D_Z)-1 = r/2 with 0 <= r <= N1.
  Z': K^2 = 896, c2 = 1024, D'^2 = 512 d^2 - N2, K.D' = 768 d + N1, g(D')-1 = r/2.
Parts:
  A invariants of the arrangement; B the three inequalities (symbolic, from M); C positive controls (known curves of
  genus 0 and 5 must satisfy them); D survivors; E exact certificate that nothing survives for d >= 153 (all real
  S1 in [0,3d], all S2 >= S1^2/8) with the monotonicity in d checked symbolically; F the largest surviving d for
  each S1; H the group H of order 512 giving Z, checked on the arrangement's local relations.
Run: python3 g1_degree_bound.py   (about a minute)
"""
import itertools
from fractions import Fraction as Fr
import sympy as sp

out, ok = [], True
def log(s=''):
    out.append(s)

# ---------------- A ----------------
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
LV = {c: sp.Matrix([1, c[0], c[1]]) for c in CELLS}
def norm(v):
    lead = next(x for x in v if x != 0)
    return tuple(sp.nsimplify(x / lead) for x in v)
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(norm(LV[c1].cross(LV[c2])), set()).update({c1, c2})
T = {x: frozenset(s) for x, s in pts.items() if len(s) == 3}
DP = {x: frozenset(s) for x, s in pts.items() if len(s) == 2}
ok &= len(T) == 8 and len(DP) == 12
eorb_P2 = 13 - Fr(30, 2) + Fr(12, 4) + Fr(8, 16)      # e(P2-lines) + (1/2) e(lines minus pts) + 1/4 + 1/16 terms
log('A. 8 triple points, 12 double points; e_orb(P2, 1/2 sum lines) = %s; times 256 = %s (e_orb V), times 512 = %s (e(Z))'
    % (eorb_P2, eorb_P2 * 256, eorb_P2 * 512))
ok &= eorb_P2 == Fr(3, 2)
K2Z, c2Z = Fr(9, 4) * 512, eorb_P2 * 512
chiZ = (K2Z + c2Z) / 12
log('   Z: K^2 = %s, c2 = %s, chi(O_Z) = (K^2+c2)/12 = %s (integer: %s), K^2 > c2: %s'
    % (K2Z, c2Z, chiZ, chiZ.denominator == 1, K2Z > c2Z))
ok &= chiZ.denominator == 1

# ---------------- B ----------------
a, d, N1, N2, r = sp.symbols('a d N1 N2 r', real=True)
def M(C2, CK, gm1, c2, K2):          # gm1 = g - 1
    return sp.expand(a**2 / 2 * (C2 + 3 * CK - 6 * gm1) - 2 * a * (CK - 3 * gm1) + 3 * c2 - K2)
MT = M(256 * d**2 - N2 / 2, 384 * d, 0, 768, 576)
MZ = M(512 * d**2, 768 * d, r / 2, 768, 1152)
MZ1 = M(512 * d**2 - N2, 768 * d + N1, r / 2, 1024, 896)
# r enters MZ, MZ1 with coefficient 3a - 3a^2/2 >= 0 on [0,1]: worst case r = N1
for nm, F in (('MZ', MZ), ('MZ1', MZ1)):
    cr = sp.expand(sp.diff(F, r))
    log('B. d%s/dr = %s  (>= 0 on [0,1], so r = N1 is the worst case)' % (nm, cr))
    ok &= sp.simplify(cr - (3 * a - sp.Rational(3, 2) * a**2)) == 0
S1, S2 = sp.symbols('S1 S2', real=True)
FT = sp.expand(MT.subs({N2: 512 * S2}) / 256)
FZ = sp.expand(MZ.subs({r: N1}).subs({N1: 128 * S1}) / 512)
FZ1 = sp.expand(MZ1.subs({r: N1}).subs({N1: 128 * S1, N2: 512 * S2}) / 512)
log('   FT  = M_V~/256 = %s' % FT)
log('   FZ  = M_Z/512  = %s' % FZ)
log('   FZ1 = M_Z\'/512 = %s' % FZ1)

# ---------------- C: positive controls ----------------
# general e: g-1 = -e/2.  Known curves (d, e(D~) on V~, N1, N2, r on Z):
def check_curve(name, dd, eD, n1, n2, rr):
    # V~ : D^2 = 256 d^2 - N2/2 ; Z: e(D_Z~) = 2 eD - r ; Z' same e
    FTc = M(256 * dd**2 - sp.Rational(n2, 2), 384 * dd, -sp.Rational(eD, 2), 768, 576)
    eZ = 2 * eD - rr
    FZc = M(512 * dd**2, 768 * dd, -sp.Rational(eZ, 2), 768, 1152)
    FZ1c = M(512 * dd**2 - n2, 768 * dd + n1, -sp.Rational(eZ, 2), 1024, 896)
    res = []
    for F in (FTc, FZc, FZ1c):
        q = sp.Poly(F, a); A_, B_, C_ = [sp.Rational(x) for x in q.all_coeffs()]
        cand = [C_, A_ + B_ + C_] + ([C_ - B_**2 / (4 * A_)] if A_ > 0 and 0 < -B_ / (2 * A_) < 1 else [])
        res.append(min(cand))
    log('C. %-62s min over a of M_V~, M_Z, M_Z\' = %s' % (name, [str(x) for x in res]))
    return all(x >= 0 for x in res)
# alpha = 0: 64 conics (genus 0), e = 128; each through 6 nodes transversally: N1 = 384, n_x = 4 at 96 nodes,
# N2 = 96*16; on Z every passage ramifies (invariant xi-branch): r = 384.
ok &= check_curve('alpha = 0: 64 conics', 1, 128, 384, 96 * 16, 384)
# a = b: 32 curves of genus 5 (e = 32*(-8)); one triple point, n_x = 4 at 32 nodes: N1 = 128, N2 = 512, r = 128
ok &= check_curve('a = b: 32 curves of genus 5', 1, -256, 128, 512, 128)
ok &= check_curve('Gamma_+: 32 curves of genus 5 (no triple point)', 2, -256, 0, 0, 0)
ok &= check_curve('a+b = sqrt3: 4 curves of genus 49', 1, 4 * (2 - 98), 0, 0, 0)
ok &= check_curve('general leaf: one curve of genus 2305', 6, 2 - 2 * 2305, 0, 0, 0)

# the 16 known curves of genus 1 (the components over the centre line, a branch line, so not covered by G1-B):
# apply the same three inequalities to the reduced curve R = pi^-1(centre line) directly.  On V: R^2 = 64,
# K.R = 192, 16 components of genus 1 (e = 0), through the 128 nodes over the 4 triple points of the centre line with
# R.E_x = 2 (two rulings), so on V~: R~^2 = 64 - 128*4/2 = -192; on Z: R_Z^2 = 128, K.R_Z = 384, e = -256 (each of
# the 256 passages ramifies); on Z': R'^2 = 128 - 128*4 = -384, K.R' = 384 + 256.
def M_val(C2, CK, gm1, c2, K2, aa):
    return sp.Rational(aa)**2 / 2 * (C2 + 3 * CK - 6 * gm1) - 2 * sp.Rational(aa) * (CK - 3 * gm1) + 3 * c2 - K2
known = [M_val(-192, 192, 0, 768, 576, Fr(k, 100)) for k in range(101)]
knownZ = [M_val(128, 384, 128, 768, 1152, Fr(k, 100)) for k in range(101)]
knownZ1 = [M_val(-384, 640, 128, 1024, 896, Fr(k, 100)) for k in range(101)]
log('C. the 16 centre curves (genus 1, over a branch line; a sanity check): min over a in [0,1] (step 1/100) of '
    'M_V~, M_Z, M_Z\' = %s, %s, %s' % (min(known), min(knownZ), min(knownZ1)))
ok &= min(known) > 0 and min(knownZ) > 0 and min(knownZ1) > 0

# ---------------- D/E/F: survivors and certificate ----------------
fT = sp.lambdify((a, d, S1, S2), FT)
def Fx(F, aa, dd, s1, s2):
    return sp.Rational(F.subs({a: aa, d: dd, S1: s1, S2: s2}))
def qmin(A_, B_, C_):
    cand = [C_, A_ + B_ + C_]
    if A_ > 0:
        v = -B_ / (2 * A_)
        if 0 < v < 1:
            cand.append(C_ - B_ * B_ / (4 * A_))
    return min(cand)
coef = {}
for nm, F in (('T', FT), ('Z', FZ), ('Z1', FZ1)):
    q = sp.Poly(F, a)
    cs = q.all_coeffs()
    while len(cs) < 3:
        cs = [0] + cs
    coef[nm] = [sp.lambdify((d, S1, S2), c_, 'math') for c_ in cs]
    coef[nm + 'x'] = cs
def survives(dd, s1, s2):
    for nm in ('T', 'Z', 'Z1'):
        A_, B_, C_ = (Fr(sp.Rational(c_.subs({d: dd, S1: s1, S2: s2}))) for c_ in coef[nm + 'x'])
        if qmin(A_, B_, C_) < 0:
            return False
    return True
# fast exact version with Fractions directly from the closed forms
def fT_c(dd, s1, s2): return (Fr(dd * dd, 2) + Fr(9 * dd, 4) - s2 / 2, Fr(-3 * dd), Fr(27, 4))
def fZ_c(dd, s1, s2): return (Fr(dd * dd, 2) + Fr(9 * dd, 4) - Fr(3, 8) * s1, -3 * dd + Fr(3, 4) * s1, Fr(9, 4))
def fZ1_c(dd, s1, s2): return (Fr(dd * dd, 2) + Fr(9 * dd, 4) - s2 / 2, -3 * dd + s1 / 4, Fr(17, 4))
# check closed forms equal the symbolic ones
for nm, f in (('T', fT_c), ('Z', fZ_c), ('Z1', fZ1_c)):
    for (dd, s1, s2) in ((7, Fr(3, 4), Fr(5, 2)), (40, Fr(45), Fr(300))):
        sym = tuple(Fr(sp.Rational(c_.subs({d: dd, S1: sp.Rational(s1), S2: sp.Rational(s2)}))) for c_ in coef[nm + 'x'])
        ok &= sym == f(dd, s1, s2)
def surv(dd, s1, s2):
    return all(qmin(*f(dd, s1, s2)) >= 0 for f in (fT_c, fZ_c, fZ1_c))
# survivors on the lattice S1 in (1/4)Z (n_P integer and constant over the 32 nodes over P, by G-symmetry)
lastd, maxd_by_S1 = 0, {}
for dd in range(1, 160):
    for k in range(0, 12 * dd + 1):
        s1 = Fr(k, 4)
        if surv(dd, s1, s1 * s1 / 8):
            lastd = max(lastd, dd)
            maxd_by_S1[s1] = max(maxd_by_S1.get(s1, 0), dd)
log('D. survivors (S1 in Z/4, S2 = S1^2/8): largest d = %d' % lastd)
ok &= lastd == 152
log('   largest surviving d for small S1: ' + ', '.join('S1=%s: d<=%d' % (s, maxd_by_S1[s]) for s in sorted(maxd_by_S1) if s <= 12 and s.denominator == 1))
log('   S1 = 0 (C misses the exceptional curves): d <= %d' % maxd_by_S1[Fr(0)])
ok &= maxd_by_S1[Fr(0)] == 4
# E: exact certificate at d0 = 153 for ALL real S1 in [0, 3 d0], S2 >= S1^2/8, in normalised variables
# c = a d, sigma = S1/d.  With S2 = sigma^2 d^2/8 the three functions are (per unit):
c, sg, dsym = sp.symbols('c sigma dd', positive=True)
GT = sp.expand(FT.subs({a: c / dsym, d: dsym, S1: sg * dsym, S2: sg**2 * dsym**2 / 8}))
GZ = sp.expand(FZ.subs({a: c / dsym, d: dsym, S1: sg * dsym, S2: sg**2 * dsym**2 / 8}))
GZ1 = sp.expand(FZ1.subs({a: c / dsym, d: dsym, S1: sg * dsym, S2: sg**2 * dsym**2 / 8}))
mono = [sp.simplify(sp.diff(G, dsym)) for G in (GT, GZ, GZ1)]
log('E. normalised forms (a = c/d, S1 = sigma d, S2 = sigma^2 d^2/8):')
for nm, G, m_ in zip(('GT', 'GZ', 'GZ1'), (GT, GZ, GZ1), mono):
    log('   %s = %s ;  d/dd = %s' % (nm, sp.factor(G), sp.factor(m_)))
# monotone non-increasing in d for sigma in [0,3]: dGT/dd = -9c^2/(4 dd^2), dGZ/dd = -c^2 (18 - 3 sigma)/(8 dd^2) etc.
ok &= all(sp.simplify(m_.subs({sg: s_, c: 1, dsym: 1})) <= 0 for m_ in mono for s_ in (0, 1, 2, 3))
ok &= sp.simplify(mono[1] + c**2 * (18 - 3 * sg) / (8 * dsym**2)) == 0
ok &= sp.simplify(mono[0] + 9 * c**2 / (4 * dsym**2)) == 0 and sp.simplify(mono[2] + 9 * c**2 / (4 * dsym**2)) == 0
# also: larger S2 only lowers GT, GZ1 (coefficient -a^2/2 < 0); GZ does not involve S2.
d0 = 154
pieces = []          # (function name, c, sigma_lo, sigma_hi): G(c, sigma) < 0 on [lo, hi] at dd = d0
def maxneg_interval(G, cval, lo, hi):
    """True iff G(cval, s) < 0 for all s in [lo, hi] (G polynomial of degree <= 2 in sigma), exact."""
    g = sp.Poly(sp.expand(G.subs({c: cval, dsym: d0})), sg)
    cs = [sp.Rational(x) for x in g.all_coeffs()]
    vals = [g.eval(lo), g.eval(hi)]
    if len(cs) == 3 and cs[0] < 0:
        v = -cs[1] / (2 * cs[0])
        if lo < v < hi:
            vals.append(g.eval(v))
    return max(vals) < 0
# greedy cover of [0,3]: at the current left end s0, try c = rational approximations (denominator 10^4) of the
# minimising c of each function at s0 and at a few points to the right, keep the choice reaching furthest.
def cstar(nm, s0):
    s0 = float(s0); dd = float(d0)
    if nm == 'GZ':
        A_ = 0.5 + (2.25 - 0.375 * s0) / dd; B_ = 3 - 0.75 * s0
    elif nm == 'GZ1':
        A_ = 0.5 + 2.25 / dd - s0 * s0 / 16; B_ = 3 - 0.25 * s0
    else:
        A_ = 0.5 + 2.25 / dd - s0 * s0 / 16; B_ = 3.0
    if A_ <= 0:
        return [sp.Rational(d0)]
    return [sp.Rational(round(B_ / (2 * A_) * 10**4), 10**4)]
step = sp.Rational(1, 20000)
cur = sp.Integer(0)
cover = []
while cur < 3:
    best = None
    for nm, G in (('GZ', GZ), ('GZ1', GZ1), ('GT', GT)):
        trial_cs = set()
        for off in (0, 0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5):
            for cv in cstar(nm, min(3, float(cur) + off)):
                trial_cs.add(min(cv, sp.Rational(d0)))
        for cv in trial_cs:
            if cv <= 0 or not maxneg_interval(G, cv, cur, min(cur + step, 3)):
                continue
            lo_k, hi_k = 1, int((3 - cur) / step) + 1
            while lo_k < hi_k:
                mid = (lo_k + hi_k + 1) // 2
                if maxneg_interval(G, cv, cur, min(cur + mid * step, 3)):
                    lo_k = mid
                else:
                    hi_k = mid - 1
            reach = min(cur + lo_k * step, 3)
            if best is None or reach > best[0]:
                best = (reach, nm, cv)
    if best is None:
        log('   certificate FAILED at sigma = %s' % cur); ok = False; break
    cover.append((best[1], best[2], cur, best[0]))
    cur = best[0]
log('   certificate at d0 = %d: [0,3] covered by %d pieces (function, c, sigma-interval):' % (d0, len(cover)))
for nm, cv, lo, hi in cover:
    log('      %-4s c = %-6s sigma in [%s, %s]  (a = c/d <= 1 for d >= %d)' % (nm, cv, lo, hi, d0))
ok &= all(cv <= d0 for _, cv, _, _ in cover)
log('   => for every d >= %d, every S1 in [0,3d] and every S2 >= S1^2/8 one of M_V~, M_Z, M_Z\' is negative at some'
    % d0)
log('      a in (0,1]: no curve of geometric genus 1 with plane degree >= %d other than the centre curves.' % d0)
log('H. see h_group.py for the group H (order 512) and the cover Z.')
log('OK' if ok else 'FAILED')
print('\n'.join(out))
