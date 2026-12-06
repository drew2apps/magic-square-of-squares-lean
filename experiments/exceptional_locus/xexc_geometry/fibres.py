"""Written by an AI model, not read by a person.

The fibration of X5 / X_exc by the ratio x = m/n (and, by the exchange, by t), the pencils s = x/t and p = x t, the
degenerate curves, and a sample of Mordell-Weil ranks.

  1. the pull-back identities defining X_exc (x^2+1 and 2(t^2+1) become squares);
  2. the ten branch points of the fibre over x: for all 210 four-element subsets, is the cross-ratio constant in x?
     (this decides whether any hyperelliptic quotient of the fibre of X_max, hence of X5 and X_exc, is isotrivial)
  3. the ten pair curves: the Jacobian of y^2 = F_i F_j from PARI's ellfromeqn compared (j and twist class) with
     the five models of the brief; Kodaira fibres over the x-line and over the y-line (x = (y^2-1)/(2y)) and the
     Shioda-Tate upper bound for the rank over C(x), C(y);
  4. the pencil s = x/t: the forms restricted to x = s t;
  5. the ten genus-2 quotients y^2 = F_i F_j F_k: Moebius symmetries of the six branch points at sample ratios, and
     irreducibility of the characteristic polynomial of Frobenius (a test of simplicity over Q);
     the splitting of y^2 = F0 F8 F4 as E_a^2;
  6. ranks (PARI ellrank, bounds only) of the pair curves and of E_a at the exceptional ratios with p <= 9;
  7. the degenerate fibres x, t in {0, oo, 1, -1}: the square classes of the six functions.

Run from the repository root:  python3 -I experiments/exceptional_locus/xexc_geometry/fibres.py
Prints only rank bounds and invariants (nothing that depends on PARI's choice of generators).
"""
import sys
import pathlib
import itertools
import collections
import cmath
from math import gcd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cypari2  # noqa: E402

pari = cypari2.Pari()
pari.allocatemem(1024 * 10**6, silent=True)
ok = True


def check(cond, msg):
    global ok
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        ok = False


x, t, y, w, s, X = (pari(v) for v in 'x t y w s X'.split())
I = pari('I')

FORMS = {
    '0': x**2 + t**2,
    '8': 1 + x**2 * t**2,
    'L': (x + 1)**2 * (t - 1)**2 + (x - 1)**2 * (t + 1)**2,
    'U': (x - 1)**2 * (t - 1)**2 + (x + 1)**2 * (t + 1)**2,
    '4': 2 * (x**2 + 1) * (t**2 + 1),
}

print('## 1. X_exc: pull-back by x = (y^2-1)/(2y), t = (z+1)/(z-1), z = (w^2-1)/(2w)')
xs = (y**2 - 1) / (2 * y)
zz = (w**2 - 1) / (2 * w)
ts = (zz + 1) / (zz - 1)
check(xs**2 + 1 == ((y**2 + 1) / (2 * y))**2, 'x^2 + 1 = ((y^2+1)/(2y))^2')
check(2 * (ts**2 + 1) == (2 * (w**2 + 1) / (w**2 - 2 * w - 1))**2, '2(t^2+1) = (2(w^2+1)/(w^2-2w-1))^2')
GAUSS = {'0': x + I * t, '8': 1 + I * x * t, 'L': (x + 1) * (t - 1) + I * (x - 1) * (t + 1),
         'U': (x - 1) * (t - 1) + I * (x + 1) * (t + 1)}
for j in '08LU':
    check(GAUSS[j] * pari.conj(GAUSS[j]) == FORMS[j], 'F_%s = gamma * conj(gamma) with gamma bilinear' % j)
    f = pari.numerator(pari.subst(pari.subst(FORMS[j], 'x', xs), 't', ts))
    facQ = pari.factor(f)
    nQ = sum(1 for k in range(facQ.nrows()) if pari.poldegree(facQ[k, 0], 'y') + pari.poldegree(facQ[k, 0], 'w') > 0)
    g = pari.numerator(pari.subst(pari.subst(GAUSS[j], 'x', xs), 't', ts))
    dy, dw = int(pari.poldegree(g, 'y')), int(pari.poldegree(g, 'w'))
    disc = pari.poldisc(g, 'w')                      # a quartic in y; squarefree => g irreducible, smooth of genus 1
    sqf = pari.poldegree(pari.gcd(disc, pari.deriv(disc, 'y'))) == 0 and pari.poldegree(disc, 'y') in (3, 4)
    print('   F_%s pulled back: bidegree (%d,%d), irreducible factors over Q: %d; gamma_%s pulled back: bidegree (%d,%d),'
          ' discriminant in w squarefree of degree 3 or 4 in y (4 distinct zeros on P^1): %s'
          % (j, int(pari.poldegree(f, 'y')), int(pari.poldegree(f, 'w')), nQ, j, dy, dw, bool(sqf)))
    check(nQ == 1 and (dy, dw) == (2, 2) and bool(sqf),
          'D_%s on the (y,w)-base: irreducible over Q of bidegree (4,4), the sum of two conjugate (2,2)-curves of genus 1' % j)

# ---------------------------------------------------------------------------------------------------------
print()
print('## 2. Cross-ratios of the ten branch points of the fibre over x')
ROOTS = {
    '0+': I * x, '0-': -I * x,
    '8+': I / x, '8-': -I / x,
    'L+': ((x + 1) + I * (x - 1)) / ((x + 1) - I * (x - 1)), 'L-': ((x + 1) - I * (x - 1)) / ((x + 1) + I * (x - 1)),
    'U+': ((x - 1) + I * (x + 1)) / ((x - 1) - I * (x + 1)), 'U-': ((x - 1) - I * (x + 1)) / ((x - 1) + I * (x + 1)),
    '4+': I + 0 * x, '4-': -I + 0 * x,
}
for j in '08LU4':
    for sg in '+-':
        check(pari.subst(FORMS[j], 't', ROOTS[j + sg]) == 0, 'root %s%s of F_%s' % (j, sg, j))


def jlam(lam):
    return 256 * (lam**2 - lam + 1)**3 / (lam**2 * (lam - 1)**2)


const = []
names = sorted(ROOTS)
for quad in itertools.combinations(names, 4):
    a, b, c, d = (ROOTS[k] for k in quad)
    lam = (a - c) * (b - d) / ((a - d) * (b - c))
    jj = jlam(lam)
    if pari.deriv(jj, 'x') == 0:
        const.append((quad, jj))
print('four-element subsets with constant j (isotrivial elliptic quotient of the fibre of X_max): %d of 210' % len(const))
for quad, jj in const:
    print('   %s  j = %s' % (quad, jj))
check(len(const) == 4 and all(jj == 1728 for _, jj in const)
      and all('4+' in q4 and '4-' in q4 and len(set(k[0] for k in q4)) == 3 for q4, _ in const),
      'exactly four subsets, all with j = 1728, each {a, b, i, -i} with a b = -1 (a, b from different forms); '
      'none is a union of two conjugate pairs')
print('   consequence: a hyperelliptic quotient of the fibre of X5 or X_exc is branched on a union of >= 2 conjugate')
print('   pairs {j+, j-}, which contains the four points {j+, j-, k+, k-}, not in the list: none is isotrivial.')
print('   On X_max (over Q(i)) the fibre over x has exactly four isotrivial elliptic quotients, all with j = 1728.')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 3. The ten pair curves')
A, B, C = x**2 - 1, 2 * x, x**2 + 1
MODELS = {
    'E_08': (A**2, C**2),
    'E_LU': (B**2, C**2),
    'E_mix': (2 * (C**2 - A * B), 2 * (C**2 + A * B)),
    'E_c1': (2 * C * (x - 1)**2, 2 * C * (x + 1)**2),
    'E_c2': (16 * C, 16 * C * x**2),
}


def jac_quartic(q, par):
    """Jacobian (ellinit over Q(par)) of y^2 = q(t), q a quartic in t with coefficients in Q(par).
    PARI's ellfromeqn uses its two main variables x, y, so the parameter is renamed first."""
    q2 = pari.subst(q, par, pari('kk'))
    q2 = pari.subst(q2, 't', pari('x'))
    co = pari.ellfromeqn(pari('y')**2 - q2)
    return pari.ellinit(pari.subst(co, 'kk', pari(par)))


def Ej(E):
    return E[12]


def ell_ab(a, b):
    return pari.ellinit([0, -(a + b), 0, a * b, 0])


def same_curve(E1, E2):
    """Isomorphic over Q(x): equal j and c6/c6' * c4'/c4 a square (j not 0, 1728)."""
    if Ej(E1) != Ej(E2):
        return False
    r = (E1[10] / E2[10]) * (E2[9] / E1[9])
    return bool(pari.issquare(r))


pair_model = {}
for i, j in itertools.combinations('08LU4', 2):
    q = FORMS[i] * FORMS[j]
    E = jac_quartic(q, 'x')                                  # Jacobian of y^2 = quartic(t) over Q(x)
    hit = [nm for nm, (a, b) in MODELS.items() if same_curve(E, ell_ab(a, b))]
    hitj = [nm for nm, (a, b) in MODELS.items() if Ej(E) == Ej(ell_ab(a, b))]
    pair_model[(i, j)] = hit[0] if hit else None
    print('   Jac(y^2 = F_%s F_%s): same j as %s; isomorphic over Q(x) to %s; j constant: %s'
          % (i, j, hitj, hit, pari.deriv(Ej(E), 'x') == 0))
check(all(v is not None for v in pair_model.values()), 'each of the ten pair curves is Q(x)-isomorphic to a model of the brief')
print('   multiplicities:', dict(collections.Counter(pair_model.values())))


def fibres(a, b, var):
    """Kodaira fibres of y^2 = X(X-a)(X-b), a, b polynomials in var over Q.  Returns list of (type, n, degree)."""
    out = []
    P = a * b * (a - b)
    fac = pari.factor(P)
    places = [fac[k, 0] for k in range(fac.nrows()) if pari.poldegree(fac[k, 0], var) > 0]
    for pl in places:
        oa, ob, oc = (int(pari.valuation(f, pl)) for f in (a, b, a - b))
        e = sorted((oa, ob, oc))[1] if sorted((oa, ob, oc))[0] != sorted((oa, ob, oc))[1] else min(oa, ob, oc)
        e = min(oa, ob, oc) if False else sorted((oa, ob, oc))[0]
        # two of the three orders are equal to the minimum
        n = 2 * (oa + ob + oc - 3 * e)
        out.append(('I*' if e % 2 else 'I', n, int(pari.poldegree(pl, var))))
    # the place at infinity: order = -degree
    oa, ob, oc = (-int(pari.poldegree(f, var)) for f in (a, b, a - b))
    e = min(oa, ob, oc)
    n = 2 * (oa + ob + oc - 3 * e)
    if n or e % 2:
        out.append(('I*' if e % 2 else 'I', n, 1))
    return out


def shioda_tate(fl):
    euler = sum((n + (6 if ty == 'I*' else 0)) * d for ty, n, d in fl)
    triv = 2 + sum((n + 4 if ty == 'I*' else max(n - 1, 0)) * d for ty, n, d in fl)
    chi = euler // 12
    assert euler % 12 == 0
    return euler, chi, triv, 10 * chi - triv


def poly_ab(a, b, var):
    """Clear denominators of a, b by a common even power (the curve does not change)."""
    d = pari.lcm(pari.denominator(a), pari.denominator(b))
    return a * d**2, b * d**2


print('   Kodaira fibres, chi(O) of the elliptic surface, rank of the trivial lattice, Shioda-Tate bound')
print('   rank(C(base)) <= 10*chi - trivial rank  (uses rho <= h^{1,1} = 10 chi):')
st = {}
for nm, (a, b) in MODELS.items():
    for base, sub in (('x-line', None), ('y-line', xs)):
        aa, bb = (a, b) if sub is None else poly_ab(pari.subst(a, 'x', sub), pari.subst(b, 'x', sub), 'y')
        fl = fibres(aa, bb, 'x' if sub is None else 'y')
        euler, chi, triv, bound = shioda_tate(fl)
        st[(nm, base)] = (chi, bound)
        desc = ', '.join('%d x %s_%d' % (sum(d for ty2, n2, d in fl if (ty2, n2) == (ty, n)), ty, n)
                         for ty, n in sorted(set((ty, n) for ty, n, d in fl)))
        print('   %-6s over the %s: fibres %s; e = %d, chi = %d, trivial rank %d, rank <= %d'
              % (nm, base, desc, euler, chi, triv, bound))
check(st[('E_08', 'x-line')] == (2, 0), 'E_08 over the x-line: a K3 with rank 0 over C(x)')
check(st[('E_08', 'y-line')][1] == 0, 'E_08 over the y-line (the base of X_exc): rank 0 over C(y)')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 4. The pencil s = x/t (x = s t); p = x t is its image under t -> 1/t')
for j in '08LU4':
    f = pari.subst(FORMS[j], 'x', s * t)
    fac = pari.factor(f)
    print('   F_%s restricted to x = s t: %s' % (j, ' * '.join('(%s)^%d' % (fac[k, 0], int(fac[k, 1])) for k in range(fac.nrows()))))
E_s = jac_quartic(1 + s**2 * t**4, 's')
print('   Jac(y^2 = 1 + s^2 t^4): j = %s' % Ej(E_s))
check(Ej(E_s) == 1728, 'on the pencil s = x/t the factor y^2 = F8 = 1 + s^2 t^4 is isotrivial with j = 1728')
Ecn = pari.ellinit([0, 0, 0, -4 * s**2, 0])
check(E_s[10] == 0 and Ecn[10] == 0 and bool(pari.ispower(E_s[9] / Ecn[9], 4)),
      'Jac(y^2 = 1 + s^2 t^4) is Q(s)-isomorphic to Y^2 = X^3 - 4 s^2 X (c6 = 0 and the ratio of c4 a fourth power)')
print('   (Y^2 = X^3 - 4 s^2 X is the twist of Y^2 = X^3 - X by 2s: the congruent-number curve of 2s.)')

# ---------------------------------------------------------------------------------------------------------
print()
print('## 5. The ten genus-2 quotients y^2 = F_i F_j F_k')


def exceptional(pmax):
    out = []
    for p in range(2, pmax + 1):
        for q in range(1, p):
            if gcd(p, q) == 1 and (p - q) % 2 == 1:
                m, n = p * p - q * q, 2 * p * q
                out.append((max(m, n), min(m, n)))
    return sorted(set(out))


def roots_num(m, n):
    xv = m / n
    r = {}
    for k, v in ROOTS.items():
        r[k] = complex(pari.subst(v, 'x', pari(m) / pari(n)))
    return r


def moebius_syms(pts6):
    """Number of non-trivial Moebius maps permuting the six points (numerically)."""
    def mob(src, dst):
        # matrix sending src[0..2] to dst[0..2]
        def to01inf(z):
            a, b, c = z
            return ((b - c), -a * (b - c), (b - a), -c * (b - a))
        p = to01inf(src)
        q = to01inf(dst)
        # M = Q^{-1} P
        a, b, c, d = p
        e, f, g, h = q
        det = e * h - f * g
        qi = (h / det, -f / det, -g / det, e / det)
        return (qi[0] * a + qi[1] * c, qi[0] * b + qi[1] * d, qi[2] * a + qi[3] * c, qi[2] * b + qi[3] * d)
    cnt = 0
    src = pts6[:3]
    for dst in itertools.permutations(pts6, 3):
        if list(dst) == list(src):
            continue
        M = mob(src, dst)
        good = True
        for z in pts6:
            den = M[2] * z + M[3]
            if abs(den) < 1e-9:
                good = False
                break
            im = (M[0] * z + M[1]) / den
            if min(abs(im - z2) for z2 in pts6) > 1e-7:
                good = False
                break
        if good:
            cnt += 1
    return cnt


samples = [(4, 3), (12, 5), (15, 8), (21, 20)]
print('   number of non-trivial Moebius symmetries of the six branch points, at the ratios %s;' % samples)
print('   and: for how many of the primes 11 <= p < 60 of good reduction is the characteristic polynomial of Frobenius')
print('   irreducible over Q (irreducible at one prime => the Jacobian is simple over Q)')
g2 = {}
for trip in itertools.combinations('08LU4', 3):
    symc = []
    irr = []
    for m, n in samples:
        r = roots_num(m, n)
        pts6 = [r[j + sg] for j in trip for sg in '+-']
        symc.append(moebius_syms(pts6))
        f = 1
        for j in trip:
            f = f * pari.subst(FORMS[j], 'x', pari(m) / pari(n))
        f = f * pari(n)**12
        f = pari.subst(f, 't', X)
        ni = 0
        ng = 0
        for p in pari.primes([11, 60]):
            fp = f * pari.Mod(1, p)
            if pari.poldegree(fp) < 6 or pari.poldisc(fp) == 0:
                continue
            ng += 1
            cp = pari.hyperellcharpoly(fp)
            if pari.polisirreducible(cp):
                ni += 1
        irr.append('%d/%d' % (ni, ng))
    g2[trip] = (symc, irr)
    print('   {%s}: Moebius symmetries %s; irreducible Frobenius polynomials %s' % (','.join(trip), symc, irr))
split = [tr for tr, (sc, ir) in g2.items() if min(sc) >= 1]
simple = [tr for tr, (sc, ir) in g2.items() if max(sc) == 0]
print('   with an extra involution at every sample (Jacobian splits into two elliptic curves): %d: %s' % (len(split), split))
print('   with no Moebius symmetry at any sample: %d: %s' % (len(simple), simple))
check(len(split) == 6 and len(simple) == 4, 'six of the ten genus-2 quotients split, four have no extra automorphism')
check(all(all(int(v.split('/')[0]) > 0 for v in g2[tr][1]) for tr in simple),
      'the four without symmetry have a Q-simple Jacobian at every sample ratio')
# y^2 = F0 F8 F4 = h(t^2), h(T) = 2C (T + x^2)(x^2 T + 1)(T + 1) is reciprocal: T^3 h(1/T) = h(T)
T = pari('T')
h = 2 * (x**2 + 1) * (T + x**2) * (x**2 * T + 1) * (T + 1)
check(pari.subst(FORMS['0'] * FORMS['8'] * FORMS['4'], 't', pari('t')) == pari.subst(h, 'T', t**2), 'F0 F8 F4 = h(t^2)')
check(pari.subst(h, 'T', 1 / T) * T**3 == h, 'T^3 h(1/T) = h(T): (T, y) -> (1/T, y/T^2) maps y^2 = T h(T) to y^2 = h(T)')
print('   hence Jac(y^2 = F0 F8 F4) is isogenous to E_a x E_a, E_a: y^2 = h(T); by the partner the same for F_L F_U F4')
Ea_gen = jac_quartic(pari.subst(h, 'T', t), 'x')
nsq = ntot = 0
for m, n in samples:
    hh = pari.subst(pari.subst(h, 'x', pari(m) / pari(n)), 'T', X) * pari(n)**6
    Ea = pari.ellinit(pari.ellfromeqn(pari('y')**2 - pari.subst(hh, 'X', pari('x'))))
    f6 = pari.subst(hh, 'X', X**2)
    for p in pari.primes([11, 60]):
        fp = f6 * pari.Mod(1, p)
        if pari.poldegree(fp) < 6 or pari.poldisc(fp) == 0:
            continue
        ntot += 1
        cp = pari.hyperellcharpoly(fp)
        ap = pari.ellap(Ea, p)
        if cp == (x**2 - ap * x + p)**2:
            nsq += 1
check(nsq == ntot and ntot > 0, 'Frobenius polynomial of y^2 = F0 F8 F4 equals (X^2 - a_p(E_a) X + p)^2: %d of %d (ratio, prime) cases' % (nsq, ntot))
print('   E_a: j constant: %s; same j as a pair curve: %s'
      % (pari.deriv(Ej(Ea_gen), 'x') == 0, [nm for nm, (a, b) in MODELS.items() if Ej(ell_ab(a, b)) == Ej(Ea_gen)]))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 6. Ranks at the exceptional ratios m:n = p^2-q^2 : 2pq, p <= 9 (PARI ellrank: [lower, upper])')
ratios = exceptional(9)
print('   %d ratios' % len(ratios))
tally = collections.Counter()
zero_any = 0
zero_pair = collections.Counter()
for m, n in ratios:
    row = []
    anyzero = False
    for nm in list(MODELS) + ['E_a']:
        if nm == 'E_a':
            hh = pari.subst(pari.subst(h, 'x', pari(m) / pari(n)), 'T', pari('x')) * pari(n)**6
            E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - hh))
        else:
            a, b = MODELS[nm]
            a = pari.subst(a, 'x', pari(m) / pari(n)) * pari(n)**4
            b = pari.subst(b, 'x', pari(m) / pari(n)) * pari(n)**4
            E = ell_ab(a, b)
        E = pari.ellinit(pari.ellminimalmodel(E))
        rk = pari.ellrank(E)
        lo, hi = int(rk[0]), int(rk[1])
        row.append('%s:[%d,%d]' % (nm, lo, hi))
        tally[(nm, lo, hi)] += 1
        if hi == 0:
            anyzero = True
            zero_pair[nm] += 1
    zero_any += anyzero
    print('   (%d,%d)  %s' % (m, n, '  '.join(row)))
print('   ratios with at least one of these six curves of rank 0 (upper bound 0): %d of %d' % (zero_any, len(ratios)))
print('   rank-0 counts by curve:', dict(zero_pair))

# ---------------------------------------------------------------------------------------------------------
print()
print('## 7. Degenerate fibres: the six functions restricted to x in {0, oo, 1, -1} and t in {0, oo, 1, -1}')
print('   (core = squarefree part as a polynomial in the remaining variable; X_exc needs x^2+1, 2(t^2+1) and')
print('    F0, F8, L, U squares; X5 needs F0, F8, L, U and 2(x^2+1)(t^2+1))')
FX = dict(FORMS)
FX['x'] = x**2 + 1
FX['t'] = 2 * (t**2 + 1)
del FX['4']


def core_str(f):
    """Squarefree part of a rational number or of a polynomial in one variable over Q."""
    f = pari(f)
    if str(pari.type(f)) in ('t_INT', 't_FRAC'):
        return str(pari.core(pari.numerator(f) * pari.denominator(f)))
    fac = pari.factor(f)
    c = pari.content(f)
    out = pari.core(pari.numerator(c) * pari.denominator(c))
    for k in range(fac.nrows()):
        if str(pari.type(fac[k, 0])) == 't_POL' and int(fac[k, 1]) % 2:
            out = out * (fac[k, 0] / pari.content(fac[k, 0]))
    return '(' + str(out) + ')'


for var, other in (('x', 't'), ('t', 'x')):
    for val in ('0', 'oo', '1', '-1'):
        row = []
        for nm in ('0', '8', 'L', 'U', 'x', 't'):
            f = FX[nm]
            if val == 'oo':
                if int(pari.poldegree(f, var)) > 0:
                    f = pari.subst(f, var, 1 / pari('e'))
                    f = pari.subst(f * pari('e')**2, 'e', 0)
            else:
                f = pari.subst(f, var, pari(val))
            row.append('%s~%s' % (nm, core_str(f)))
        print('   %s = %-2s : %s' % (var, val, '  '.join(row)))
print('   reading: on X_exc the fibres t = 1, -1 and x = 0, oo consist of conics k^2 = x^2+1, resp. k^2 = 2(t^2+1),')
print('   with rational points; the fibres t = 0, oo and x = 1, -1 need sqrt 2, so their components are defined over')
print('   Q(sqrt 2) and not over Q.  On X5 all eight fibres consist of conics over Q with rational points.')

print('# matches' if ok else '# DIFFERS')
