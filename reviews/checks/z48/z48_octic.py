"""Written by an AI model (z48), not read by a person.
z48_octic.py: independent recomputation (own code, PARI) of the pair structure behind LG-6.  L = Q(zeta_12) =
Q(i, sqrt 3) as nfinit(y^4 - y^2 + 1), i = y^3.  For each root mu of Q1(x, 1) and Q2(x, 1) in L: the eight components
A u + B v (forms g0, g8, gL, gU at (m, n) = (mu, 1), coefficients with i and with -i), the proportional pairs
(A_a B_b = A_b B_a exactly in L), and lambda = A_b / A_a: is lambda, or 2 lambda, a square in L?
Then the pair conditions chi(d_a d_b lambda) for tau+ = (2,1,1,7) and tau- = (2,1,14,2) as products of chi(2), chi(7)."""
import os as _os, sys as _sys
from pathlib import Path as _P
_HERE = _P(__file__).resolve().parent
_REPO = _P(_os.environ.get('MSS_REPO') or _HERE.parents[2])   # reviews/referee_z48/ -> repository root
_sys.path.insert(0, str(_HERE))
import cypari2
pari = cypari2.Pari()
L = pari.nfinit('y^4 - y^2 + 1')
I = pari('Mod(y^3, y^4 - y^2 + 1)')
assert I**2 == -1
def issq(z):
    return len(pari.nfroots(L, pari('x^2') - pari.lift(z))) > 0
def comps(mu, s):
    i = s * I; m, n = mu, 1
    return {('0', s): (i*n, m), ('8', s): (-i*m, n), ('L', s): ((m + n) + i*(m - n), -(m + n) + i*(m - n)),
            ('U', s): ((m - n) + i*(m + n), -(m - n) + i*(m + n))}
names = {'0': 0, '8': 1, 'L': 2, 'U': 3}
res = {}
for qname, pol in (('Q1', 'x^4 - 2*x^3 + 2*x^2 + 2*x + 1'), ('Q2', 'x^4 + 2*x^3 + 2*x^2 - 2*x + 1')):
    roots = pari.nfroots(L, pari(pol))
    assert len(roots) == 4
    pats = set()
    for r in roots:
        mu = pari.Mod(pari.lift(r), 'y^4 - y^2 + 1') if str(pari.type(r)) != 't_INT' else r
        C = {}; C.update(comps(mu, 1)); C.update(comps(mu, -1))
        keys = list(C); pairs = []
        for a in range(8):
            for b in range(a + 1, 8):
                Aa, Ba = C[keys[a]]; Ab, Bb = C[keys[b]]
                if Aa * Bb - Ab * Ba == 0:
                    lam = Ab / Aa
                    cls = 'square' if issq(lam) else ('2*square' if issq(2 * lam) else 'other')
                    pairs.append((keys[a][0] + keys[b][0], cls))
        assert len(pairs) == 4 and all(len({p[0][0] for p in pairs}) >= 1 for _ in [0])
        used = sorted(k for p in pairs for k in p[0])
        pats.add(tuple(sorted(pairs)))
    res[qname] = pats
    print('%s: pairs at its 4 roots (form letters, class of lambda): %s' % (qname, sorted(pats)))
# conditions: chi(d_a d_b lambda) with chi(lambda) = 1 (square) or chi(2) (2*square); write chi(2) = a, chi(7) = b
def cond(tau, pats):
    d = dict(zip('08LU', tau)); out = set()
    for pat in pats:
        cs = []
        for pr, cls in pat:
            x, y = pr[0], pr[1]; prod = d[x] * d[y]
            e2 = (1 if cls == '2*square' else 0); e7 = 0
            while prod % 2 == 0: prod //= 2; e2 += 1
            while prod % 7 == 0: prod //= 7; e7 += 1
            assert prod == 1
            cs.append(('chi(2)' if e2 % 2 else '') + ('chi(7)' if e7 % 2 else '') or '1')
        out.add(tuple(sorted(cs)))
    return out
for qname in ('Q1', 'Q2'):
    for tname, tau in (('tau+', (2, 1, 1, 7)), ('tau-', (2, 1, 14, 2))):
        print('  %s, %s: the four pair conditions (each must be +1): %s' % (qname, tname, sorted(cond(tau, res[qname]))))
# the constants are q-units for q not dividing 6: norms of every coefficient A, B at every root
primes_seen = set()
for pol in ('x^4 - 2*x^3 + 2*x^2 + 2*x + 1', 'x^4 + 2*x^3 + 2*x^2 - 2*x + 1'):
    for r in pari.nfroots(L, pari(pol)):
        mu = pari.Mod(pari.lift(r), 'y^4 - y^2 + 1')
        C = {}; C.update(comps(mu, 1)); C.update(comps(mu, -1))
        for A, B in C.values():
            for z in (A, B):
                nz = pari.norm(z)
                if nz != 0:
                    primes_seen |= {int(p) for p in pari.factor(abs(nz))[0]} if abs(nz) > 1 else set()
print('primes dividing the norm of some coefficient A, B at a root of the octic: %s (LG-6 needs them to divide 6)' % sorted(primes_seen))
print('# matches' if primes_seen <= {2, 3} else '# DIFFERS')
