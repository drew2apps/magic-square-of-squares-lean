"""Written by an AI model (g1f), not read by a person.
Every number of G1B_NOTE.md, recomputed exactly (Fractions / sympy), written from scratch (no import of g1c's code).
Parts (numbered as the note's sections):
  1  the arrangement: 9 cell lines, 8 triple points = the 8 progressions, 12 double points, incidences;
     e(V) = 512, K_V^2 = 576; invariants of V~, Z, Z' (K^2, c2, chi) and the orbifold Euler number;
  2  Lemma G1-Z (explicit equation): the progression identities, the chart identity, the 56 ordered pairs;
  3  Lemma G1-n: the pull-back of a germ of multiplicity m under the local chart has multiplicity 4m (generic and
     worst-case examples), and the projection-formula consistency (2 sum E_x)^2 = 256 F_P^2;
  4  the intersection numbers and the three normalised inequalities (symbolic), d/dr >= 0;
  5  the certificate at d0 = 154 (monotonicity in d, three exact pieces) and the lattice scan d <= 153;
  6  controls: known curves (positive), boundary cases and mutations (negative).
Exit status 0 and last line 'ALL CHECKS PASS' iff every check holds.
usage: python3 g1b_note_check.py > g1b_note_check.txt   (about 1-2 minutes)"""
import itertools, sys
from fractions import Fraction as Fr
from collections import Counter
import sympy as sp

OK = True
def check(label, cond):
    global OK
    OK &= bool(cond)
    print('  [%s] %s' % ('ok' if cond else 'FAIL', label))
print('Written by an AI model (g1f), not read by a person. Output of g1b_note_check.py.')

# ---------------------------------------------------------------- 1
print('1. Arrangement and invariants')
CELLS = [(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]
def cross(u, v): return (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
def normp(v):
    lead = next(x for x in v if x != 0); return tuple(Fr(x, 1) / lead for x in v)
line = {c: (1, c[0], c[1]) for c in CELLS}          # l_c = E + i al + j be
pts = {}
for c1, c2 in itertools.combinations(CELLS, 2):
    pts.setdefault(normp(cross(line[c1], line[c2])), set()).update({c1, c2})
mult = Counter(len(s) for s in pts.values())
check('special points: 8 triple, 12 double, no point on 4 or more lines', mult == Counter({3: 8, 2: 12}))
progs = set()
for a, b in itertools.combinations(CELLS, 2):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    if m[0] == int(m[0]) and m[1] == int(m[1]) and (int(m[0]), int(m[1])) not in (a, b):
        progs.add(frozenset({a, b, (int(m[0]), int(m[1]))}))
triples = {frozenset(s) for s in pts.values() if len(s) == 3}
check('the 8 triple points are exactly the 8 three-term progressions of the 3x3 grid', triples == progs and len(progs) == 8)
inc = {c: sum(1 for s in pts.values() if c in s) for c in CELLS}
inc3 = {c: sum(1 for s in pts.values() if c in s and len(s) == 3) for c in CELLS}
check('incidences: centre line 4 triple + 0 double, corner lines 3 + 2, edge lines 2 + 4 (total 48)',
      inc3[(0, 0)] == 4 and inc[(0, 0)] == 4 and all(inc3[c] == 3 and inc[c] == 5 for c in CELLS if abs(c[0]) == abs(c[1]) == 1)
      and all(inc3[c] == 2 and inc[c] == 6 for c in CELLS if abs(c[0]) + abs(c[1]) == 1) and sum(inc.values()) == 48)
e_union = 9 * 2 - sum(len(s) - 1 for s in pts.values())
e_open = 3 - e_union
e_lines_open = sum(2 - inc[c] for c in CELLS)
eV = 256 * e_open + 128 * e_lines_open + 64 * mult[2] + 32 * mult[3]
print('   e(union of lines) = %d, e(P2 - lines) = %d, sum e(line - special points) = %d' % (e_union, e_open, e_lines_open))
check('e(V) = 256*13 + 128*(-30) + 64*12 + 32*8 = 512', (e_open, e_lines_open, eV) == (13, -30, 512))
K2V = 256 * Fr(3, 2) ** 2           # K_V = pi^*(K_P2 + 1/2 sum l) = pi^* O(-3 + 9/2)
eorb = e_open + Fr(1, 2) * e_lines_open + Fr(1, 4) * mult[2] + Fr(1, 16) * mult[3]
inv = {'V~': (K2V, eV + 256), 'Z': (2 * K2V, 2 * eV - 256), "Z'": (2 * K2V - 256, 2 * eV - 256 + 256)}
for nm, (K2, c2) in inv.items():
    print('   %-3s K^2 = %s, c2 = %s, chi(O) = (K^2 + c2)/12 = %s, 3c2 - K^2 = %s' % (nm, K2, c2, (K2 + c2) / 12, 3 * c2 - K2))
check('K_V^2 = 576; V~: (576, 768), Z: (1152, 768), Z\': (896, 1024); chi = 112, 160, 160 (integers)',
      K2V == 576 and inv['V~'] == (576, 768) and inv['Z'] == (1152, 768) and inv["Z'"] == (896, 1024)
      and [(K2 + c2) / 12 for K2, c2 in inv.values()] == [112, 160, 160])
check('orbifold Euler number e_orb(P2, 1/2 sum l) = 3/2 and 512 * 3/2 = e(Z) = 768 (Z -> P2 is an orbifold cover)', eorb == Fr(3, 2) and 512 * eorb == 768)
check('3c2 - K^2 per unit of orbit size: V~ 1728/256 = 27/4, Z 1152/512 = 9/4, Z\' 2176/512 = 17/4', 
      (Fr(1728, 256), Fr(1152, 512), Fr(3 * 1024 - 896, 512)) == (Fr(27, 4), Fr(9, 4), Fr(17, 4)))

# ---------------------------------------------------------------- 2
print('2. Lemma G1-Z (explicit equation)')
E, al, be = sp.symbols('E al be')
ell = {c: E + c[0] * al + c[1] * be for c in CELLS}
APS = []
for P in progs:
    a, b = sorted(c for c in P if 2 * ((c[0] - sum(x[0] for x in P) / 3) ** 2 + (c[1] - sum(x[1] for x in P) / 3) ** 2) > 0)
    m = next(c for c in P if c not in (a, b))
    APS.append((a, m, b))
check('l_i + l_k = 2 l_m for each progression (i, m, k), m the middle cell', all(sp.expand(ell[i] + ell[k] - 2 * ell[m]) == 0 for i, m, k in APS))
x1, x2 = sp.symbols('xi1 xi2')
zi, zk, zm = x1**2 + x2**2, -sp.I * (x1**2 - x2**2), sp.sqrt(2) * x1 * x2
check('chart: z_i = xi1^2 + xi2^2, z_k = -I(xi1^2 - xi2^2), z_m = sqrt2 xi1 xi2 satisfy z_i^2 + z_k^2 = 2 z_m^2, '
      'z_i + I z_k = 2 xi1^2, z_i - I z_k = 2 xi2^2; all three even in xi',
      sp.expand(zi**2 + zk**2 - 2 * zm**2) == 0 and sp.expand(zi + sp.I * zk - 2 * x1**2) == 0 and sp.expand(zi - sp.I * zk - 2 * x2**2) == 0
      and all(sp.expand(z.subs({x1: -x1, x2: -x2}, simultaneous=True) - z) == 0 for z in (zi, zk, zm)))
bad = [(P, Q) for P in APS for Q in APS if Q != P and Q[1] in set(P) and (Q[0] in set(P) or Q[2] in set(P))]
check('for all 56 ordered pairs (P, Q): middle cell of Q not in P, or neither outer cell of Q in P', not bad and len(APS) * (len(APS) - 1) == 56)
check('two progressions share at most one cell', max(len(set(P) & set(Q)) for P, Q in itertools.combinations(APS, 2)) == 1)
cnt_mid00 = sum(1 for P in APS if P[1] == (0, 0))
check('the centre cell is the middle cell of 4 progressions and an outer cell of none (z_00 vanishes at nodes only over those 4, as z_m)',
      cnt_mid00 == 4 and all((0, 0) not in (P[0], P[2]) for P in APS))
# divisor bookkeeping on V: div(z_i + I z_k) = 2 R_m^-; F = prod / z_00^8 has degree 8 - 8 = 0
check('F = prod_P (z_iP + I z_kP) / z_00^8 is homogeneous of degree 8 - 8 = 0', len(APS) - 8 == 0)

# ---------------------------------------------------------------- 3
print('3. Lemma G1-n: n_x = 4 mult_P(Gamma)')
# local plane coordinates at P: u = l_i, v = l_k (two of the three lines); u = z_i^2, v = z_k^2 are quartic forms in xi.
u4, v4 = sp.expand(zi**2), sp.expand(zk**2)
import random
random.seed(1)
okm = True
for m in range(1, 7):
    hm = sum(random.randint(-5, 5) * sp.Symbol('u')**k * sp.Symbol('v')**(m - k) for k in range(m + 1))
    if hm == 0:
        hm = sp.Symbol('u')**m
    pull = sp.Poly(sp.expand(hm.subs({sp.Symbol('u'): u4, sp.Symbol('v'): v4})), x1, x2)
    okm &= pull.total_degree() == 4 * m and all(sum(mon) == 4 * m for mon in pull.monoms())
# worst cases: tangent branches (h_m a power of one line, or of the third line u + v)
for m in range(1, 7):
    for hm in (sp.Symbol('u')**m, sp.Symbol('v')**m, (sp.Symbol('u') + sp.Symbol('v'))**m):
        pull = sp.Poly(sp.expand(hm.subs({sp.Symbol('u'): u4, sp.Symbol('v'): v4})), x1, x2)
        okm &= pull.total_degree() == 4 * m and not pull.is_zero
check('the leading form h_m(u, v) of a germ of multiplicity m pulls back to a nonzero form of degree 4m in xi (m <= 6, random and tangent h_m): '
      'u, v algebraically independent quartics', okm)
check('consistency of psi^*F_P = 2 sum_{x/P} E_x: (2 sum E_x)^2 = 4*32*(-2) = -256 = 256 * F_P^2', 4 * 32 * (-2) == 256 * (-1))

# ---------------------------------------------------------------- 4
print('4. Intersection numbers and the three inequalities')
a_, d, N1, N2, r, S1, S2 = sp.symbols('alpha d N1 N2 r S1 S2', real=True)
def Mpoly(C2, CK, gm1, K2, c2):
    return sp.expand(a_**2 / 2 * (C2 + 3 * CK - 6 * gm1) - 2 * a_ * (CK - 3 * gm1) + 3 * c2 - K2)
MV = Mpoly(256 * d**2 - N2 / 2, 384 * d, 0, 576, 768)
MZ = Mpoly(512 * d**2, 768 * d, r / 2, 1152, 768)
MZ1 = Mpoly(512 * d**2 - N2, 768 * d + N1, r / 2, 896, 1024)
check('dM/d(g-1) = 3 alpha (2 - alpha) >= 0 on [0,1], so g - 1 = r/2 <= N1/2 is the worst case',
      sp.expand(sp.diff(Mpoly(0, 0, sp.Symbol('G'), 0, 0), sp.Symbol('G')) - 3 * a_ * (2 - a_)) == 0)
FV = sp.expand(MV.subs(N2, 512 * S2) / 256)
FZ = sp.expand(MZ.subs(r, N1).subs(N1, 128 * S1) / 512)
FZ1 = sp.expand(MZ1.subs(r, N1).subs({N1: 128 * S1, N2: 512 * S2}) / 512)
target = {
    'FV': Fr(27, 4) - 3 * a_ * d + a_**2 * (d**2 / 2 + Fr(9, 4) * d) - a_**2 * S2 / 2,
    'FZ': Fr(9, 4) - 3 * a_ * d + Fr(3, 4) * a_ * S1 + a_**2 * (d**2 / 2 + Fr(9, 4) * d - Fr(3, 8) * S1),
    'FZ1': Fr(17, 4) - 3 * a_ * d + Fr(1, 4) * a_ * S1 + a_**2 * (d**2 / 2 + Fr(9, 4) * d - S2 / 2)}
for nm, F in (('FV', FV), ('FZ', FZ), ('FZ1', FZ1)):
    print('   %-3s = %s' % (nm, F))
check('normalised forms: F_V~ = 27/4 - 3ad + a^2(d^2/2 + 9d/4) - a^2 S2/2, F_Z = 9/4 - 3ad + (3/4)aS1 + a^2(d^2/2 + 9d/4 - 3S1/8), '
      'F_Z\' = 17/4 - 3ad + aS1/4 + a^2(d^2/2 + 9d/4 - S2/2)',
      all(sp.expand(F - sp.sympify(target[nm])) == 0 for nm, F in (('FV', FV), ('FZ', FZ), ('FZ1', FZ1))))
check('F_V~ and F_Z\' are non-increasing in S2 (coefficient -a^2/2); F_Z does not involve S2', 
      sp.diff(FV, S2) == -a_**2 / 2 and sp.diff(FZ1, S2) == -a_**2 / 2 and sp.diff(FZ, S2) == 0)

# exact evaluation of the three quadratics in alpha
def coeffs(dd, s1, s2):
    return {'V': (Fr(dd * dd, 2) + Fr(9 * dd, 4) - s2 / 2, Fr(-3 * dd), Fr(27, 4)),
            'Z': (Fr(dd * dd, 2) + Fr(9 * dd, 4) - Fr(3, 8) * s1, -3 * dd + Fr(3, 4) * s1, Fr(9, 4)),
            'Z1': (Fr(dd * dd, 2) + Fr(9 * dd, 4) - s2 / 2, -3 * dd + s1 / 4, Fr(17, 4))}
for (dd, s1, s2) in ((7, Fr(5), Fr(9, 2)), (152, Fr(173), Fr(173**2, 8)), (40, Fr(3, 4), Fr(11))):
    sym = {nm: tuple(Fr(str(sp.Poly(F.subs({d: dd, S1: sp.Rational(str(s1)), S2: sp.Rational(str(s2))}), a_).coeff_monomial(a_**k))) for k in (2, 1, 0))
           for nm, F in (('V', FV), ('Z', FZ), ('Z1', FZ1))}
    OK &= sym == coeffs(dd, s1, s2)
check('exact Fraction coefficients agree with the symbolic forms (three test points)', OK)
def minq(A, B, C):
    cand = [C, A + B + C]
    if A > 0 and 0 < -B / (2 * A) < 1:
        cand.append(C - B * B / (4 * A))
    return min(cand)
def survives(dd, s1, s2=None):
    if s2 is None:
        s2 = s1 * s1 / 8
    return all(minq(*q) >= 0 for q in coeffs(dd, s1, s2).values())

# ---------------------------------------------------------------- 5
print('5. Certificate at d0 = 154 and the lattice scan')
c, sg, D = sp.symbols('c sigma D', positive=True)
G = {nm: sp.expand(F.subs({a_: c / D, d: D, S1: sg * D, S2: sg**2 * D**2 / 8})) for nm, F in (('V', FV), ('Z', FZ), ('Z1', FZ1))}
dG = {nm: sp.simplify(sp.diff(g, D)) for nm, g in G.items()}
for nm in G:
    print('   d/dD G_%s = %s' % (nm, sp.factor(dG[nm])))
check('dG_V/dD = -9c^2/(4D^2), dG_Z/dD = 3c^2(sigma - 6)/(8D^2), dG_Z\'/dD = -9c^2/(4D^2): all <= 0 for sigma <= 3',
      sp.simplify(dG['V'] + 9 * c**2 / (4 * D**2)) == 0 and sp.simplify(dG['Z'] - 3 * c**2 * (sg - 6) / (8 * D**2)) == 0
      and sp.simplify(dG['Z1'] + 9 * c**2 / (4 * D**2)) == 0)
d0 = 154
pieces = [('Z', Fr(5113, 2000), Fr(0), Fr(21627, 20000)), ('Z', Fr(21017, 10000), Fr(21627, 20000), Fr(4553, 4000)),
          ('Z1', Fr(3131, 1000), Fr(4553, 4000), Fr(3))]
def g_at(nm, cv, s):          # G_nm(c, sigma) at D = d0, S2 = sigma^2 d0^2 / 8, alpha = c/d0
    A, B, C = coeffs(d0, s * d0, (s * d0) ** 2 / 8)[nm]
    al = cv / d0
    return A * al * al + B * al + C
okc = pieces[0][2] == 0 and pieces[-1][3] == 3 and all(pieces[k][3] == pieces[k + 1][2] for k in range(2))
for nm, cv, lo, hi in pieces:
    # G is a polynomial of degree <= 2 in sigma: evaluate at lo, hi and (if a maximum inside) at the vertex
    # the quadratic in sigma, exactly, by interpolation at three points (checked at four more)
    pts3 = [Fr(0), Fr(1), Fr(2)]
    vals = [g_at(nm, cv, p) for p in pts3]
    a2 = (vals[2] - 2 * vals[1] + vals[0]) / 2; a1 = vals[1] - vals[0] - a2; a0 = vals[0]
    q = lambda x: a2 * x * x + a1 * x + a0
    okq = all(q(x) == g_at(nm, cv, x) for x in (lo, hi, Fr(3, 7), Fr(5, 2)))
    cands = [q(lo), q(hi)]
    if a2 < 0 and lo < -a1 / (2 * a2) < hi:
        cands.append(q(-a1 / (2 * a2)))
    mx = max(cands)
    print('   G_%-2s c = %-11s sigma in [%s, %s]: max = %.4e (exact %s)' % (nm, cv, lo, hi, float(mx), 'negative' if mx < 0 else 'NOT NEGATIVE'))
    okc &= okq and mx < 0 and 0 < cv <= d0
check('the three pieces cover [0,3] and each G is negative on its whole interval at D = 154, with 0 < alpha = c/D <= 1', okc)
# lattice scan
last, table, surv_set = 0, {}, []
for dd in range(1, 154):
    for k in range(0, 4 * 3 * dd + 1):          # S1 in (1/4)Z, 0 <= S1 <= 3d (a superset of the integers)
        s1 = Fr(k, 4)
        if survives(dd, s1):
            if s1.denominator == 1:
                table[int(s1)] = max(table.get(int(s1), 0), dd)
            if dd >= 150:
                surv_set.append((dd, s1))
            last = max(last, dd)
print('   survivors with d >= 150 (S1 in Z/4):', [(dd, str(s)) for dd, s in surv_set])
check('lattice scan d <= 153, S1 in Z/4 cap [0,3d] (a superset of the integers), S2 = S1^2/8: largest surviving d = 152, '
      'only at S1 = 173; nothing at d = 153; integer survivors with d >= 150: (150, 171), (151, 172), (152, 173)',
      last == 152 and [s for dd, s in surv_set if dd == 152] == [173] and [s for dd, s in surv_set if dd == 153] == []
      and [(dd, s) for dd, s in surv_set if s.denominator == 1] == [(150, 171), (151, 172), (152, 173)])
Dtab = [table.get(s, None) for s in range(13)]
print('   D(S1) for S1 = 0..12:', Dtab)
check('D(S1) = 4,5,6,7,7,8,9,10,11,12,12,13,14 for S1 = 0..12', Dtab == [4, 5, 6, 7, 7, 8, 9, 10, 11, 12, 12, 13, 14])
check('max over integer S1 of D(S1) = 152 and S1 = 173 is the only integer survivor at d = 152', max(table.values()) == 152)
check('edge: S1 = 0, d = 5 fails already in F_Z at alpha = 3/10 (F_Z = -9/80)', 
      coeffs(5, Fr(0), Fr(0))['Z'][0] * Fr(9, 100) + coeffs(5, Fr(0), Fr(0))['Z'][1] * Fr(3, 10) + Fr(9, 4) == Fr(-9, 80))

# ---------------------------------------------------------------- 6
print('6. Controls')
def M_known(C2, CK, gm1, K2, c2):
    A = Fr(C2 + 3 * CK) / 2 - 3 * gm1; B = -2 * (CK - 3 * gm1); C0 = 3 * c2 - K2
    return minq(Fr(A), Fr(B), Fr(C0))
def known(name, dd, eD, n1, n2, rr):
    gV = Fr(-eD, 2); eZ = 2 * eD - rr; gZ = Fr(-eZ, 2)
    vals = (M_known(256 * dd * dd - Fr(n2, 2), 384 * dd, gV, 576, 768), M_known(512 * dd * dd, 768 * dd, gZ, 1152, 768),
            M_known(512 * dd * dd - n2, 768 * dd + n1, gZ, 896, 1024))
    print('   %-52s min_alpha M on V~, Z, Z\' = %s' % (name, [str(v) for v in vals]))
    return all(v >= 0 for v in vals)
# data of known curves (M3 paper / g1c): (plane degree, e of the normalised orbit on V~, N1, N2, ramification r on Z)
okk = known('alpha = 0: 64 conics (genus 0), 3 triple points', 1, 128, 384, 96 * 16, 384)
okk &= known('alpha = beta: 32 curves of genus 5, 1 triple point', 1, -256, 128, 512, 128)
okk &= known('a + b = sqrt 3: 4 curves of genus 49, no triple point', 1, 4 * (2 - 98), 0, 0, 0)
check('positive controls: the three inequalities hold for known curves (genus 0, 5, 49)', okk)
check('negative control: (d, S1) = (153, 174) and (154, 175) do not survive; (152, 173) survives', 
      not survives(153, Fr(174)) and not survives(154, Fr(175)) and survives(152, Fr(173)))
# mutation tests: weaken each inequality in turn -> the bound must get worse (each one matters), or certificate breaks
def scan_last(mut, dmax=400):
    last = 0
    for dd in range(1, dmax):
        for s1 in range(0, 3 * dd + 1):
            s1 = Fr(s1); s2 = s1 * s1 / 8
            qs = coeffs(dd, s1, s2)
            if mut == 'noZ1':
                qs.pop('Z1')
            if mut == 'noZ':
                qs.pop('Z')
            if mut == 'Z_r0':        # forget the genus of D_Z (r = 0): stronger F_Z, must not increase the bound
                qs['Z'] = (Fr(dd * dd, 2) + Fr(9 * dd, 4), Fr(-3 * dd), Fr(9, 4))
            if all(minq(*q) >= 0 for q in qs.values()):
                last = max(last, dd)
    return last
lz1, lz, lr0 = scan_last('noZ1'), scan_last('noZ'), scan_last('Z_r0')
print('   mutations (scan d < 400, integer S1): without F_Z\' last survivor %d; without F_Z %d; with r = 0 in F_Z %d' % (lz1, lz, lr0))
check('mutations: dropping F_Z\' or F_Z leaves survivors beyond 152 (both are needed); r = 0 does not raise the bound',
      lz1 > 152 and lz > 152 and lr0 <= 152)
print('ALL CHECKS PASS' if OK else 'SOME CHECK FAILED')
sys.exit(0 if OK else 1)
