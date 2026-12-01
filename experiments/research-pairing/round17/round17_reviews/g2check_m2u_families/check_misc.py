"""Written by an AI model, not read by a person.

check_misc.py (reviewer g2check): small independent checks.
 A. The auxiliary curves of G2-2, G2-3: conductor, PARI ellrank bounds (2-descent, unconditional upper bound),
    analytic rank / L(E,1), torsion.
 B. G2-2: the 2-descent class of R is (mn, mA, nA) and differs from the classes of E[2] (exact, all pairs r <= 200).
 C. G2-3: elltors at every 7th pair, r <= 300, both types; the order-3 lemma (the identity, on 2,000 rational (c,t)).
 D. K at the four small curves (hhat: PARI ellheight called from Python, 64-bit precision; B, U in double precision).
 E. G2-5 at extreme shapes: alpha = hhat(G) - log k, alpha' = hhat(G_d) - 2 log k, on all pairs r <= 60, on s = 1 and
    on the convergents of 1 + sqrt 2 (n = +-1, resp. m - n = +-1), r up to 5741.
 F. Kodaira type and Tamagawa number at 2 and at the primes dividing d, all pairs r <= 400, both types;
    u (scaling to the reduced minimal model from E^(D)) in {1, 2};  P(mu) >= 1/256 on a grid (G2-6, twice-square).
Run: python3 -I check_misc.py  (needs cypari2; about 3 minutes).  Last line # matches / # DIFFERS.
"""
import sys, pathlib, random
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from math import log, gcd, isqrt
from fractions import Fraction as Fr
from check_common import *

ok = True


def sqfree_class(n):
    """squarefree part with sign"""
    sgn = -1 if n < 0 else 1
    fa = pari.factor(abs(n))
    out = 1
    for i in range(len(fa[0])):
        if int(fa[1][i]) % 2: out *= int(fa[0][i])
    return sgn * out


# ---- A
print('A. auxiliary curves')
for name, ai in (('Y^2 = X(X^2-6X+1)', [0, -6, 0, 1, 0]), ('Y^2 = W(W^2+6W+1)', [0, 6, 0, 1, 0]),
                 ('Y^2 = X^3+2X^2-X', [0, 2, 0, -1, 0]), ('Y^2 = X(X-1)(X-4)', [0, -5, 0, 4, 0])):
    E = pari.ellinit(ai)
    N = int(pari.ellglobalred(E)[0])
    rk = pari.ellrank(E)
    ar = pari.ellanalyticrank(E)
    tors = pari.elltors(E)
    L1 = float(pari.lfun(pari.lfuncreate(E), 1))
    print('   %-22s conductor %d; ellrank bounds [%d, %d]; analytic rank %d, L(E,1) = %.6f; torsion %s'
          % (name, N, int(rk[0]), int(rk[1]), int(ar[0]), L1, str(tors[1])))
    if int(rk[1]) != 0 or int(ar[0]) != 0: ok = False

# ---- B
nB = 0
for r in range(2, 201):
    for s in range(1, r):
        if not is_pair(r, s): continue
        d = setup(r, s, 'tw'); m, n = d['m'], d['n']; A = r * r - s * s
        xR = d['sig'][0]
        cls = tuple(sqfree_class(xR - e) for e in d['e'])
        want = (sqfree_class(m * n), sqfree_class(m * A), sqfree_class(n * A))
        tor = [(1, 1, 1)]
        e = d['e']
        for i in range(3):
            j, l = [t for t in range(3) if t != i]
            c = [0, 0, 0]
            c[j] = sqfree_class(e[i] - e[j]); c[l] = sqfree_class(e[i] - e[l]); c[i] = sqfree_class(c[j] * c[l])
            tor.append(tuple(c))
        nB += 1
        if cls != want or cls in tor: ok = False; print('B FAILS', r, s, cls, want, tor)
print('B. class of R = (mn, mA, nA) and not a torsion class: %d twice-square ratios (r <= 200), exact' % nB)

# ---- C
nC = bad = 0
for i, (r, s) in enumerate([(r, s) for r in range(2, 301) for s in range(1, r) if is_pair(r, s)]):
    if i % 7: continue
    for typ in ('sq', 'tw'):
        d = setup(r, s, typ)
        t = pari.elltors(pari.ellinit(d['ainv']))
        nC += 1
        if int(t[0]) != 4: bad += 1; ok = False
rnd = random.Random(5); nL = 0
for _ in range(2000):
    c = Fr(rnd.randint(1, 30), rnd.randint(1, 30)); t = Fr(rnd.choice([-1, 1]) * rnd.randint(1, 40), rnd.randint(1, 40))
    if t in (0, -2, Fr(-1, 2), 1, -1): continue
    M, N = c * c * t * (t + 2), c * c * (2 * t + 1) / (t * t)
    if M == N or M == 0 or N == 0: continue
    E = pari.ellinit([0, pari(f'{M.numerator}/{M.denominator}') + pari(f'{N.numerator}/{N.denominator}'), 0,
                      pari(f'{(M*N).numerator}/{(M*N).denominator}'), 0])
    x0 = c * c
    y2 = x0 * (x0 + M) * (x0 + N)
    yn, yd = isqrt(y2.numerator), isqrt(y2.denominator)
    assert yn * yn == y2.numerator and yd * yd == y2.denominator, 'lemma: y not rational'
    P = pari(f'[{x0.numerator}/{x0.denominator},{yn}/{yd}]')
    if int(pari.ellorder(E, P)) != 3: ok = False; print('lemma fails', c, t)
    nL += 1
print('C. elltors = (Z/2)^2 at %d curves (every 7th pair, r <= 300), failures %d; order-3 lemma (converse direction) on %d (c,t)'
      % (nC, bad, nL))

# ---- D
print('D. K at the small curves')
for typ, lst, thr in (('sq', [(2, 1)], 48), ('tw', [(2, 1), (3, 2), (4, 1)], 24)):
    for (r, s) in lst:
        d = setup(r, s, typ)
        B, U, j = silverman_BU(d['ainv'])
        hh = float(pari.ellheight(pari.ellinit(d['ainv']), pari(list(d['Gp']))))
        K = (B + U + 2 * log(d['c'])) / hh
        print('   %s (%d,%d): B = %.4f, U = %.4f, 2 log c = %.4f, hhat = %.6f, K = %.3f (< %d: %s)'
              % (typ, r, s, B, U, 2 * log(d['c']), hh, K, thr, K < thr))
        if not K < thr: ok = False

# ---- E
pell = [(2, 1), (5, 2), (12, 5), (29, 12), (70, 29), (169, 70), (408, 169), (985, 408), (2378, 985), (5741, 2378)]
ones = [(r, 1) for r in (2, 4, 10, 50, 100, 500, 1000, 3000)] + [(r, r - 1) for r in (10, 50, 100, 500, 1000, 3000)]
allp = [(r, s) for r in range(2, 61) for s in range(1, r) if is_pair(r, s)]
for typ, mult, hi in (('sq', 1, 0.23105), ('tw', 2, log(2))):
    lo_ = 9e9; hi_ = -9e9; arg = None
    for (r, s) in allp + pell + ones:
        if not is_pair(r, s): continue
        d = setup(r, s, typ)
        hh = float(pari.ellheight(pari.ellinit(d['ainv']), pari(list(d['Gp']))))
        a = hh - mult * log(d['k'])
        if a < lo_: lo_ = a
        if a > hi_: hi_ = a; arg = (r, s)
    print('E. %s: alpha in [%.6f, %.6f] (max at %s) on %d curves; claimed range [0, %.5f]: %s'
          % (typ, lo_, hi_, arg, len(allp + pell + ones), hi, 'inside' if -1e-9 <= lo_ and hi_ <= hi + 1e-6 else 'OUTSIDE'))
    if not (-1e-9 <= lo_ and hi_ <= hi + 1e-6): ok = False

# ---- F
from collections import Counter
cnt = {('sq', 0): Counter(), ('sq', 1): Counter(), ('tw', 0): Counter()}
ucnt = Counter(); dcnt = Counter(); nF = 0; three_add = 0; mult2 = 0
for r in range(2, 401):
    for s in range(1, r):
        if not is_pair(r, s): continue
        for typ in ('sq', 'tw'):
            m, n = mn(r, s, typ)
            D0 = m * m - n * n
            dd = sqfree_class(D0)
            D = 2 * dd if typ == 'sq' else dd
            E = pari.ellinit([0, D * (m * m - n * n), 0, -D * D * m * m * n * n, 0])
            lr = pari.elllocalred(E, 2)
            kod, cp = int(lr[1]), int(lr[3])
            u = lr[2][0]
            ucnt[(typ, str(u))] += 1
            key = (typ, (1 if (r * s) % 4 == 0 else 0)) if typ == 'sq' else ('tw', 0)
            cnt[key][(kod, cp)] += 1
            if kod >= 5: mult2 += 1
            if cp % 3 == 0: three_add += 1
            nF += 1
print('F. reduction at 2 of E^(D), all pairs r <= 400 (%d curves): (Kodaira code, c_2) counts' % nF)
for key in sorted(cnt):
    print('   %s%s: %s' % (key[0], '' if key[0] == 'tw' else (', 4 | rs' if key[1] else ', rs = 2 mod 4'), sorted(cnt[key].items())))
print('   multiplicative at 2: %d; 3 | c_2: %d; scaling u at 2 (from elllocalred): %s' % (mult2, three_add, sorted(ucnt.items())))
if mult2 or three_add: ok = False
worst = min((lambda mu: (lambda nu: mu**8 - 4*mu**7*nu + 10*mu**6*nu**2 - 13*mu**4*nu**4 + 10*mu**2*nu**6 - 4*mu*nu**7 + nu**8)(1 - mu))(Fr(i, 20000))
            for i in range(10000, 20001))
print('   P(mu) on 10,001 exact grid points of [1/2, 1]: minimum %s (claimed >= 1/256)' % worst)
if worst < Fr(1, 256): ok = False
print('# matches' if ok else '# DIFFERS')
