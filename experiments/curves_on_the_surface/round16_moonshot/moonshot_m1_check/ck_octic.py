"""Written by an AI model, not read by a person.

ck_octic.py: the reviewer's checks of the inputs of Lemma M1-B and of Theorem M1-H (ii).  Needs sympy, cypari2.

Part 1.  Discriminants and resultants of the five norm forms (sympy): which primes can make two of the ten roots
         collide; the bounds of Lemma M1-X recomputed.
Part 2.  The octic primes, exactly (own PARI computation in L = Q(zeta_12), not lg_octic.py): at each of the eight
         roots mu of m^8 + 14 m^4 n^4 + n^8 (n = 1) the eight components of g0, g8, gL, gU fall into four proportional
         pairs l_b = lambda l_a; the types of the pairs and whether lambda or 2 lambda is a square in L.
         (M1-B uses: for q = 1 mod 24 all four lambda reduce to squares.)  Also: the two components of g4 are
         proportional to none of them.
Part 3.  The same modulo q for every prime q = 1 (mod 12), q < 3000: number of distinct roots of the ten components
         at a root of Q1, Q2 modulo q, and the Legendre symbols of the four lambda.
Part 4.  Lemma M1-B below and inside its proved range, exhaustively in q: for every prime q = 1 (mod 8), 17 <= q < 3000
         and every kind (m [the larger of the pair divisible by q], n, m-n, m+n, S with valuation 1, S with valuation 2, Q1, Q2) the tuple (1,1,1,1,1) (which
         stands for every tuple of squares modulo q) is tested with the exact local test at 3 ratios, five and four forms.
Part 5.  Lemma M1-B at large primes q = 1 (mod 24): unit witnesses by random search modulo q (kinds m, n, m-n, m+n,
         Q1, Q2) and the point of the proof for the kind S (certified with the third criterion of ck_lib).
Run from the repository root:  python3 -I experiments/research-pairing/moonshot_m1_check/ck_octic.py   (about 3 min)
"""
import sys, pathlib, random
from math import gcd, isqrt, sqrt
import numpy as np
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import ck_lib as L
import sympy as sp
import cypari2

random.seed(1612)
ok = True
pari = cypari2.Pari()

# ------------------------------------------------------------------ Part 1
print('Part 1: discriminants, resultants, bounds')
m, n, u, v = sp.symbols('m n u v')
I = sp.I
G = [m*v + I*n*u, n*v - I*m*u, (m + n)*(u - v) + I*(m - n)*(u + v), (m - n)*(u - v) + I*(m + n)*(u + v), (1 + I)*(m + I*n)*(u + I*v)]
F = [sp.expand(g*sp.conjugate(g).subs({sp.conjugate(m): m, sp.conjugate(n): n, sp.conjugate(u): u, sp.conjugate(v): v})) for g in G]
F = [sp.expand(sp.simplify(f)) for f in F]
names = ['F0', 'F8', 'GL', 'GU', 'F4']
S_ = m*m + n*n
Q1s = m**4 - 2*m**3*n + 2*m*m*n*n + 2*m*n**3 + n**4
Q2s = sp.expand(Q1s + 4*m*n*(m*m - n*n))
allowed = {m, n, m - n, m + n, S_, Q1s, Q2s}
bad = False
for a in range(5):
    fa = sp.Poly(F[a].subs(v, 1), u)
    d = sp.factor(sp.discriminant(fa, u))
    print('  disc(%s) = %s' % (names[a], d))
    for b in range(a + 1, 5):
        r = sp.factor(sp.resultant(fa, sp.Poly(F[b].subs(v, 1), u), u))
        print('  Res(%s, %s) = %s' % (names[a], names[b], r))
        for fac, e in sp.factor_list(r)[1]:
            if not any(sp.expand(fac - x) == 0 or sp.expand(fac + x) == 0 for x in allowed):
                bad = True
print('  every factor of the ten resultants is one of m, n, m-n, m+n, m^2+n^2, Q1, Q2 (up to sign and constants): %s' % (not bad))
if bad:
    ok = False
print('  Q1*Q2 - (m^8 + 14 m^4 n^4 + n^8) = %s' % sp.expand(Q1s*Q2s - (m**8 + 14*m**4*n**4 + n**8)))
for r_ in (4, 6, 8, 10):
    g = 1 + 2**(r_ - 3)*(r_ - 4); lost = r_*2**(r_ - 2)
    q = 3
    while not (q + 1 - 2*g*sqrt(q) > lost):
        q += 1
    # exact integer check of the threshold: (q + 1 - lost)^2 > 4 g^2 q
    while not ((q + 1 - lost) > 0 and (q + 1 - lost)**2 > 4*g*g*q):
        q += 1
    print('  r = %2d: genus %d, points over the roots %d, least q with q + 1 - 2g sqrt(q) > that number: %d' % (r_, g, lost, q))
q = 3
while not (q + 1)**2 > 4*49*49*q:
    q += 1
print('  genus 49: least q with q + 1 > 98 sqrt(q): %d; least prime = 3 (mod 4) from there: %d' % (q, next(p for p in range(q, q + 200) if sp.isprime(p) and p % 4 == 3)))

# ------------------------------------------------------------------ Part 2
print('Part 2: the octic in L = Q(zeta_12), exact (PARI)')
pari('T = polcyclo(12, z); nf = nfinit(T); ii = Mod(z^3, T)')
roots = pari('nfroots(nf, x^8 + 14*x^4 + 1)')
print('  roots of x^8 + 14 x^4 + 1 in L: %d' % len(roots))


def comps_L(mu):
    """the ten components (a, b) of a u + b v at m = mu, n = 1, as PARI elements; index (j, s)"""
    out = {}
    for s in (1, -1):
        e = 'ii' if s == 1 else '(-ii)'
        mm = '(%s)' % mu
        out[(0, s)] = (pari('%s*1' % e), pari(mm))                                    # m v + i n u
        out[(1, s)] = (pari('-%s*%s' % (e, mm)), pari('Mod(1, T)'))                      # n v - i m u
        out[(2, s)] = (pari('(%s+1) + %s*(%s-1)' % (mm, e, mm)), pari('-(%s+1) + %s*(%s-1)' % (mm, e, mm)))
        out[(3, s)] = (pari('(%s-1) + %s*(%s+1)' % (mm, e, mm)), pari('-(%s-1) + %s*(%s+1)' % (mm, e, mm)))
        out[(4, s)] = (pari('(1+%s)*(%s+%s)' % (e, mm, e)), pari('(1+%s)*(%s+%s)*%s' % (e, mm, e, e)))
    return out


def is_sq_L(x):
    return len(pari('nfroots(nf, y^2 - (%s))' % x)) > 0


nm = {0: '0', 1: '8', 2: 'L', 3: 'U', 4: '4'}
summary = {}
for mu in roots:
    mus = str(pari('lift(%s)' % mu))
    mus = 'Mod(%s, T)' % mus
    which = 'Q1' if pari('(%s)^4 - 2*(%s)^3 + 2*(%s)^2 + 2*(%s) + 1' % (mus, mus, mus, mus)) == 0 else 'Q2'
    C = comps_L(mus)
    keys = [(j, s) for j in range(4) for s in (1, -1)]
    pairs = []
    for i1 in range(8):
        for i2 in range(i1 + 1, 8):
            a1, b1 = C[keys[i1]]; a2, b2 = C[keys[i2]]
            if a1*b2 - a2*b1 == 0:
                lam = a2/a1 if a1 != 0 else b2/b1
                pairs.append((keys[i1], keys[i2], lam))
    g4free = all(C[(4, s)][0]*C[k][1] - C[(4, s)][1]*C[k][0] != 0 for s in (1, -1) for k in keys) and \
        C[(4, 1)][0]*C[(4, -1)][1] - C[(4, 1)][1]*C[(4, -1)][0] != 0
    desc = []
    for (k1, k2, lam) in pairs:
        ty = '{%s,%s}' % (nm[k1[0]], nm[k2[0]])
        lams = 'Mod(%s, T)' % str(pari('lift(%s)' % lam))
        cls = 'lambda square' if is_sq_L(lams) else ('2 lambda square' if is_sq_L('2*(%s)' % lams) else 'NEITHER')
        desc.append('%s: %s' % (ty, cls))
    key = (which, len(pairs), tuple(sorted(desc)), g4free)
    summary[key] = summary.get(key, 0) + 1
for key in sorted(summary):
    print('  %d roots of %s: %d proportional pairs among the eight components [%s]; components of g4 proportional to none: %s'
          % (summary[key], key[0], key[1], '; '.join(key[2]), key[3]))
    if key[1] != 4 or any('NEITHER' in x for x in key[2]) or not key[3]:
        ok = False
exp1 = ('{0,L}: lambda square', '{0,U}: 2 lambda square', '{8,L}: 2 lambda square', '{8,U}: lambda square')
exp2 = ('{0,L}: 2 lambda square', '{0,U}: lambda square', '{8,L}: lambda square', '{8,U}: 2 lambda square')
agree = set(summary) == {('Q1', 4, exp1, True), ('Q2', 4, exp2, True)}
print('  this is the statement of LG-6 (LG.md section 3) as quoted by M1-B: %s' % agree)
if not agree:
    ok = False

# ------------------------------------------------------------------ Part 3
print('Part 3: the octic primes below 3000, modulo q')


def Q1(m_, n_):
    return m_**4 - 2*m_**3*n_ + 2*m_*m_*n_*n_ + 2*m_*n_**3 + n_**4


def Q2(m_, n_):
    return Q1(m_, n_) + 4*m_*n_*(m_*m_ - n_*n_)


def chi(a, q):
    a %= q
    return 0 if a == 0 else (1 if pow(a, (q - 1)//2, q) == 1 else -1)


def comps_q(mm, nn, q, io):
    out = {}
    co = L.coeffs(mm, nn)
    for j in range(5):
        (ar, ai), (br, bi) = co[j]
        for s in (1, -1):
            out[(j, s)] = ((ar + s*io*ai) % q, (br + s*io*bi) % q)
    return out


PR = L.primes_upto(3000)
stat = {}
nprimes = 0
for q in PR:
    if q % 12 != 1:
        continue
    nprimes += 1
    io = L.iota(q, 1)
    for name, Qf in (('Q1', Q1), ('Q2', Q2)):
        rts = [x for x in range(q) if Qf(x, 1) % q == 0]
        for mu in rts:
            C = comps_q(mu, 1, q, io)
            keys = list(C)
            roots_ = {}
            for k in keys:
                a, b = C[k]
                rt = ('inf',) if a == 0 else ((-b*pow(a, -1, q)) % q,)
                roots_.setdefault(rt, []).append(k)
            ndist = len(roots_)
            sym = []
            for rt, ks in roots_.items():
                if len(ks) == 2:
                    (a1, b1), (a2, b2) = C[ks[0]], C[ks[1]]
                    lam = a2*pow(a1, -1, q) if a1 else b2*pow(b1, -1, q)
                    sym.append(chi(lam, q))
            key = (name, q % 24, len(rts), ndist, tuple(sorted(sym)))
            stat[key] = stat.get(key, 0) + 1
print('  primes q = 1 (mod 12) below 3000: %d' % nprimes)
for key in sorted(stat):
    print('  roots of %s, q = %2d (mod 24): %4d roots (%d per prime); distinct roots of the ten components: %d; Legendre symbols of the four lambda: %s'
          % (key[0], key[1], stat[key], key[2], key[3], key[4]))
    if key[1] == 1 and (key[3] != 6 or key[4] != (1, 1, 1, 1)):
        ok = False

# ------------------------------------------------------------------ Part 4
print('Part 4: Lemma M1-B for every prime q = 1 (mod 8), 17 <= q < 3000: the tuple (1,1,1,1,1)')
ONE = (1, 1, 1, 1, 1)
fail = {}
tested = {}
for q in PR:
    if q % 8 != 1:
        continue
    io2 = L.iota(q, 3)
    kinds = {}
    rr = random.Random(q)
    def pick(cond, make):
        out = []
        while len(out) < 3:
            a = rr.randint(1, 10**6); b = rr.randint(1, 10**6)
            mm, nn = make(a, b)
            if mm < nn:
                mm, nn = nn, mm
            if nn <= 0 or mm == nn or gcd(mm, nn) != 1:
                continue
            if cond(mm, nn):
                out.append((mm, nn))
        return out
    kinds['m'] = pick(lambda a, b: (a % q == 0) != (b % q == 0), lambda a, b: (q*a, b))
    kinds['n'] = pick(lambda a, b: b % q == 0 and a % q != 0, lambda a, b: (q*a + 1 + 10**7, q*b))
    kinds['m-n'] = pick(lambda a, b: (a - b) % q == 0, lambda a, b: (q*a + b, b))
    kinds['m+n'] = pick(lambda a, b: (a + b) % q == 0, lambda a, b: (q*a - b, b))
    kinds['S1'] = pick(lambda a, b: L.vp(a*a + b*b, q) == 1, lambda a, b: ((io2*b) % q + q*(a % 1000), b))
    kinds['S2'] = pick(lambda a, b: L.vp(a*a + b*b, q) == 2, lambda a, b: ((io2*b) % q**2 + q*q*(a % 1000), b))
    if q % 24 == 1:
        r1 = [x for x in range(q) if Q1(x, 1) % q == 0]
        r2 = [x for x in range(q) if Q2(x, 1) % q == 0]
        kinds['Q1'] = pick(lambda a, b: Q1(a, b) % q == 0, lambda a, b: ((rr.choice(r1)*b) % q + q*(a % 1000), b))
        kinds['Q2'] = pick(lambda a, b: Q2(a, b) % q == 0, lambda a, b: ((rr.choice(r2)*b) % q + q*(a % 1000), b))
    for kd, rs in kinds.items():
        for (mm, nn) in rs:
            for five in (True, False):
                if kd == 'S2' and five:
                    key = ('S2', 'five (not claimed by M1-B)')
                else:
                    key = (kd, 'five' if five else 'four')
                s = L.soluble(mm, nn, ONE, q, (0, 1, 2, 3, 4) if five else (0, 1, 2, 3))
                tested[key] = tested.get(key, 0) + 1
                if not s:
                    fail.setdefault(key, []).append(q)
for key in sorted(tested):
    fl = sorted(set(fail.get(key, [])))
    print('  kind %-3s %-27s: %4d (prime, ratio) cases, not soluble %3d; primes with a failure: %s' % (key[0], key[1], tested[key], len(fail.get(key, [])), fl if fl else 'none'))
    thr = 29 if key[1] == 'four' else 1361
    if 'not claimed' not in key[1] and any(x >= thr for x in fl):
        ok = False

# ------------------------------------------------------------------ Part 5
print('Part 5: Lemma M1-B at large primes q = 1 (mod 24)')


def unit_witness(mm, nn, q, io, tries):
    C = comps_q(mm % q, nn % q, q, io)
    for _ in range(tries):
        uu = random.randrange(q); vv = random.randrange(1, q)
        if all(chi(a*uu + b*vv, q) == 1 for (a, b) in C.values()):
            return (uu, vv)
    return None


tot5 = 0; found5 = 0
for start in (2370560, 10**9, 10**12, 10**15):
    q = start + 1
    while not (q % 24 == 1 and sp.isprime(q)):
        q += 1
    io = L.iota(q, 1)
    r1 = [int(x) for x in pari('lift(polrootsmod(x^4 - 2*x^3 + 2*x^2 + 2*x + 1, %d))' % q)]
    r2 = [int(x) for x in pari('lift(polrootsmod(x^4 + 2*x^3 + 2*x^2 - 2*x + 1, %d))' % q)]
    res = []
    for kd in ('m', 'n', 'm-n', 'm+n', 'Q1', 'Q2'):
        got = 0
        for rep in range(3):
            a = random.randint(2, 10**6); b = random.randint(1, 10**6)
            if kd == 'm':
                mm, nn = q*a, b
            elif kd == 'n':
                mm, nn = a, q*b
            elif kd == 'm-n':
                mm, nn = q*a + b, b
            elif kd == 'm+n':
                mm, nn = q*a - b, b
            elif kd == 'Q1':
                mm, nn = (min(r1) if rep == 0 else random.choice(sorted(r1)))*b % q + q*a, b
            else:
                mm, nn = (min(r2) if rep == 0 else random.choice(sorted(r2)))*b % q + q*a, b
            w = unit_witness(mm, nn, q, io, 4000)
            got += w is not None
            tot5 += 1; found5 += w is not None
        res.append('%s %d/3' % (kd, got))
    # kind S, odd valuation: the point of the proof u = iota v + q w
    K = 6; ioK = L.iota(q, K); gotS = 0
    for rep in range(3):
        b = random.randint(1, 10**6)
        mm = (ioK*b) % q + q*random.randint(1, 50); nn = b
        while gcd(mm, nn) != 1 or L.vp(mm*mm + nn*nn, q) != 1:
            mm += q
        e = L.vp(mm*mm + nn*nn, q)
        iot = ioK if (mm - ioK*nn) % q == 0 else (-ioK) % q**K
        found = False
        for vv in range(1, 40):
            for ww in range(1, 40):
                uu = (iot*vv) % q**K + q*ww
                if L.certify(mm, nn, ONE, q, (uu, vv)):
                    found = True; break
            if found:
                break
        gotS += found and e % 2 == 1
        tot5 += 1; found5 += found
    res.append('S (odd valuation, point u = iota v + q w, third criterion) %d/3' % gotS)
    print('  q = %d: witnesses found: %s' % (q, ', '.join(res)))
print('  total %d of %d (prime, kind, ratio) cases with a witness' % (found5, tot5))
if found5 != tot5:
    ok = False
print('# matches' if ok else '# DIFFERS')
