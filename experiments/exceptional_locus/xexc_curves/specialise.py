"""Written by an AI model, not read by a person.

Task B: exact generic ranks by an injective specialisation.

Criterion used (I. Gusic, P. Tadic, "Injectivity of the specialization homomorphism of elliptic curves",
arXiv:1211.3851; the statement is quoted from memory, only the abstract was opened in this session): for
E: y^2 = (x - e1)(x - e2)(x - e3) over Q(t) with e_i in Z[t], the specialisation at t0 in Q is injective if h(t0)
is not a rational square for every non-constant squarefree divisor h in Z[t] of (e1-e2)(e1-e3)(e2-e3).
Here a stronger condition is tested: the values at t0 of the irreducible non-constant factors are independent in
Q^*/(Q^*2 <-1, 2>)  (so no product of them times a constant +-1, +-2 is a square; the only prime in the constants
of the curves below is 2).

Then: if the specialised curve has rank at most r over Q (PARI ellrank upper bound: 2-descent and Cassels
pairing), the rank over Q(t) is at most r.  Together with the sections of emix_rank.py (rank >= r) this gives the
rank exactly.

Run from the repository root:  python3 -I experiments/exceptional_locus/xexc_curves/specialise.py
"""
import pathlib
import sys
from math import gcd

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from xc_emix import pari, X, emix   # noqa: E402

pari.setrand(1)
OK = True


def check(cond, msg):
    global OK
    print(('ok   ' if cond else 'FAIL ') + msg)
    if not cond:
        OK = False


def irreducible_factors(e):
    prod = (e[0] - e[1]) * (e[0] - e[2]) * (e[1] - e[2])
    fa = pari.factor(prod)
    out = []
    for k in range(len(fa[0])):
        if int(pari.poldegree(fa[0][k])) > 0:
            out.append(fa[0][k])
    content = pari.content(prod)
    return out, content


def classes_independent(fs, t0):
    """Are the values f(t0) independent modulo squares, -1 and 2?"""
    primes = {}
    vecs = []
    for f in fs:
        val = pari.subst(f, X, t0)
        if val == 0:
            return False
        c = abs(int(pari.core(pari.numerator(val) * pari.denominator(val))))
        vec = 0
        fa = pari.factor(c)
        for k in range(len(fa[0])):
            pr = int(fa[0][k])
            if pr == 2:
                continue
            if pr not in primes:
                primes[pr] = len(primes)
            vec |= 1 << primes[pr]
        vecs.append(vec)
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v == 0:
            return False
        basis.append(v)
    return True


def mini(E):
    return pari.ellminimalmodel(E)


Hp = X**4 - 2 * X**3 + 2 * X**2 + 2 * X + 1
Hm = X**4 + 2 * X**3 + 2 * X**2 - 2 * X + 1
C = X**2 + 1
xy = (X**2 - 1) / (2 * X)                         # x as a function of y (the variable is called x in PARI)


def pull(f, d):
    """(2y)^d f((y^2-1)/(2y)) as a polynomial in y."""
    return pari.subst(f, X, xy) * (2 * X)**d


def ec1(m, n):
    Cc = m * m + n * n
    return pari.ellinit([0, -(2 * Cc * (m - n)**2 + 2 * Cc * (m + n)**2), 0, 4 * Cc * Cc * (m * m - n * n)**2, 0])


def ec2(m, n):
    Cc = m * m + n * n
    return pari.ellinit([0, -(16 * Cc * n * n + 16 * Cc * m * m), 0, 256 * Cc * Cc * m * m * n * n, 0])


CASES = [
    ('E_mix over Q(x)', (pari(0), 2 * Hp, 2 * Hm), 'x', emix, 1),
    ('E_mix over Q(y)', (pari(0), pull(2 * Hp, 4), pull(2 * Hm, 4)), 'y', emix, 3),
    ('E_c1 over Q(x)', (pari(0), 2 * C * (X - 1)**2, 2 * C * (X + 1)**2), 'x', ec1, 1),
    ('E_c2 over Q(x)', (pari(0), 16 * C, 16 * C * X**2), 'x', ec2, 1),
]
for name, e, base, curve, target in CASES:
    fs, content = irreducible_factors(e)
    print('## %s' % name)
    print('   irreducible non-constant factors of (e1-e2)(e1-e3)(e2-e3): %s; content %s'
          % ([str(f) for f in fs], content))
    cont_ok = all(int(pr) == 2 for pr in pari.factor(abs(content))[0]) if abs(content) != 1 else True
    check(cont_ok, 'the content is, up to sign, a power of 2')
    found = []
    tried = 0
    for a in range(2, 41):
        for b in range(1, a):
            if gcd(a, b) != 1:
                continue
            if base == 'y' and (a - b) % 2 == 0:
                continue
            t0 = pari(a) / pari(b)
            if not classes_independent(fs, t0):
                continue
            tried += 1
            m, n = (a, b) if base == 'x' else (a * a - b * b, 2 * a * b)
            r = pari.ellrank(mini(curve(m, n)))
            if int(r[1]) <= target:
                found.append((a, b, m, n, int(r[1])))
            if len(found) >= 5:
                break
        if len(found) >= 5:
            break
    print('   specialisations %s = a/b meeting the criterion, examined in order until five have rank <= %d: %d'
          % (base, target, tried))
    for a, b, m, n, hi in found:
        print('   %s = %d/%d (ratio %d:%d): criterion holds, PARI upper bound for the rank over Q: %d' % (base, a, b, m, n, hi))
    check(len(found) == 5, '%s: rank over the function field <= %d (five specialisations)' % (name, target))
print()
print('Given the criterion and the lower bounds of emix_rank.py: rank E_mix(Q(x)) = 1, rank E_mix(Q(y)) = 3,')
print('rank E_c1(Q(x)) = rank E_c2(Q(x)) = 1 (and the same over Q(y), emix_rank.py section 1).')
print('# matches' if OK else '# DIFFERS')
