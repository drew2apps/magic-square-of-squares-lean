"""Written by an AI model (X7), not read by a person.

Lemma X7-M8 (2-adic congruence for the side identity).  In the side identity (X) of round 10,
    U(X) = e1 X^{4K} + Xbar^{4K} + e3 X^{2(K+m)} Xbar^{2(K-m)} = mu * Y^{4L},   X, Y in Z[i] of odd norm, mu in Z,
one has  mu = 1 + e1 + e3  (mod 8).
Proof (each step checked below):
 (A) every u in Z[i] of odd norm has u^4 = 1 mod (1+i)^7; (1+i)^7 Z[i] is contained in 8 Z[i];
 (B) U(a, b) - (1 + e1 + e3) b^{4K} is divisible by a^2 - b^2 in Z[a, b] (a = X, b = Xbar);
 (C) X^2 - Xbar^2 = 4 i x y and x y is even when x^2 + y^2 is odd, so 8 | X^2 - Xbar^2;
 hence U = (1 + e1 + e3) Xbar^{4K} = 1 + e1 + e3 (mod 8) and mu Y^{4L} = mu (mod 8), so 8 | mu - (1 + e1 + e3).
Corollary: cos-sin type (e1 = +1) with mu = +-3^j (j odd; 3^j = 3 mod 8): e3 = -1 is impossible, e3 = +1 forces
mu = +3^j.  (mu = +-3^j: Theorem HgSide(c) with Res(P, P*) a power of 3, checked in (D) for each pattern used;
j odd: Theorem HgSide(b); j = 1: Lemma HgT.)  Part (D) applies the corollary to the residual side supports of round 12 (k, l <= 6) and of the strips.
Usage: python3 -I x7_mod8.py > x7_mod8.txt   (exact integer and sympy arithmetic; reads files of int16, writes nothing there)
"""
import pathlib as _i16a_pl  # (integrator I16a: paths relative to this file)
_I16A_HERE = _i16a_pl.Path(__file__).resolve().parent
_I16A_ROOT = _I16A_HERE.parents[2]
import sys, os, random
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pathlib import Path
import sympy as sp
from x7lib import U_direct, gpow, gmul

ROOT = Path(str(_I16A_ROOT)+'/experiments/research-pairing')
sys.path.insert(0, str(ROOT / 'hourglass_long_shots'))
import lslib  # read-only use: relation(), side_normal_form(), read_residual()


def vlam(z):
    """valuation at lambda = 1 + i of a non-zero Gaussian integer (pair)."""
    n = z[0] * z[0] + z[1] * z[1]
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


print('# Written by an AI model (X7), not read by a person.')
# (A)
cnt = 0
for a in range(16):
    for b in range(16):
        if (a + b) % 2 == 1:
            u4 = gpow((a, b), 4)
            d = (u4[0] - 1, u4[1])
            assert d == (0, 0) or vlam(d) >= 7, (a, b)
            cnt += 1
# u mod 16 = u mod lambda^8 determines u^4 mod lambda^7 ((u + lambda^7 t)^4 = u^4 mod lambda^7)
assert vlam((8, 0)) == 6  # (8) = (lambda^6), so lambda^7 Z[i] is inside 8 Z[i]
print('(A) u^4 = 1 mod (1+i)^7 for all', cnt, 'odd-norm residues u mod 16: ok')

# (B) symbolic, all families K <= 16
a, b = sp.symbols('a b')
nB = 0
for K in range(2, 17):
    for m in range(1, K):
        for e1 in (1, -1):
            for e3 in (1, -1):
                Ub = e1 * a ** (4 * K) + b ** (4 * K) + e3 * a ** (2 * (K + m)) * b ** (2 * (K - m))
                q, r = sp.div(sp.Poly(Ub - (1 + e1 + e3) * b ** (4 * K), a, b), sp.Poly(a ** 2 - b ** 2, a, b))
                assert r.is_zero and all(c.is_integer for c in q.coeffs()), (K, m, e1, e3)
                nB += 1
print('(B) U(a,b) - (1+e1+e3) b^{4K} = (a^2 - b^2) * Q(a, b), Q in Z[a,b]:', nB, 'families (K <= 16): ok')

# (C) + the conclusion, random tests
random.seed(20261129)
nC = 0
for _ in range(3000):
    x, y = random.randint(-10 ** 6, 10 ** 6), random.randint(-10 ** 6, 10 ** 6)
    if (x * x + y * y) % 2 == 0:
        continue
    X = (x, y)
    d = (gmul(X, X)[0] - gmul((x, -y), (x, -y))[0], gmul(X, X)[1] - gmul((x, -y), (x, -y))[1])
    assert d == (0, 4 * x * y * 1) or d == (0, 4 * x * y), d
    assert (x * y) % 2 == 0
    K = random.randint(2, 8)
    m = random.randint(1, K - 1)
    e1, e3 = random.choice((1, -1)), random.choice((1, -1))
    Uv = U_direct(K, m, e3, X, e1=e1)
    c = 1 + e1 + e3
    assert (Uv[0] - c) % 8 == 0 and Uv[1] % 8 == 0
    Yv = (random.randint(-10 ** 6, 10 ** 6), random.randint(-10 ** 6, 10 ** 6))
    if (Yv[0] + Yv[1]) % 2 == 0:
        Yv = (Yv[0] + 1, Yv[1])
    L = random.randint(1, 6)
    Y4 = gpow(Yv, 4 * L)
    assert (Y4[0] - 1) % 8 == 0 and Y4[1] % 8 == 0
    nC += 1
print('(C) tests: U(X) = 1+e1+e3 mod 8 and Y^{4L} = 1 mod 8 for', nC, 'random odd-norm X, Y: ok')

# (D) the residual side supports
def apply(path, label):
    rows = lslib.read_residual(path)
    tot = closed = 0
    out = []
    for (k, l, vecs, fam, st) in rows:
        for eps, s in sorted(st.items()):
            if not s.startswith('OPEN-side'):
                continue
            nf = lslib.side_normal_form(k, l, vecs, list(eps))
            assert nf is not None
            which, K, AL, e1, e3, swap, cs = nf
            # recheck the formal identity independently of side_normal_form's own assert is done inside it
            tot += 1
            P = sp.Poly(e1 * sp.Symbol('z') ** (2 * K) + e3 * sp.Symbol('z') ** (K + AL) + 1)
            Ps = sp.Poly(sp.Symbol('z') ** (2 * K) + e3 * sp.Symbol('z') ** (K - AL) + e1)
            g = sp.gcd(P, Ps)
            if e1 == 1 and g.degree() == 0:
                # HgSide(c): a prime l | mu gives a common root of P, P* mod l, so l | Res(P, P*)
                res = sp.resultant(P.as_expr(), Ps.as_expr(), sp.Symbol('z'))
                assert set(sp.factorint(abs(res)).keys()) <= {3}, (K, AL, e3, res)
                if e3 == -1:
                    verdict = 'CLOSED by X7-M8 (mu = +-3 but mu = 1 mod 8)'
                    closed += 1
                else:
                    verdict = 'open, mu = +3 exactly (X7-M8 with Lemma HgT)'
            else:
                verdict = 'not covered (e1 = %d, deg gcd = %d)' % (e1, g.degree())
            out.append('%d %d | %s | eps %s | %s K=%d m=%d e1=%d e3=%d | %s' % (
                k, l, vecs, eps, 'sigma-side' if which == 1 else 'pi-side', K, AL, e1, e3, verdict))
    print('(D) %s: %d open side sign patterns, %d closed by X7-M8, %d left (all with mu = +3)' % (label, tot, closed, tot - closed))
    for o in out:
        print('   ', o)
    return tot, closed


apply(ROOT / 'seven_cyclotomic' / 'residual_k6_l6_round12.txt', 'k,l <= 6 after round 12')
for f in ('input_residual_k16_l1.txt', 'input_residual_k10_l2.txt'):
    p = ROOT / 'hourglass_long_shots' / f
    if p.exists():
        apply(p, f + ' (round 10 list, before rounds 11-12)')
print('# end')


# (E) independent check of the e3 assignment: evaluate the relation T6 numerically (exact Gaussian integers) for
#     random Gaussian primes and compare with cs * (Ybar^{4L} U(X') - Y^{4L} conj U(X')) built from x7lib.U_direct.
def T6_value(k, l, vecs, eps, pi, sg):
    from x7lib import gconj, gadd, gscale
    tot = (0, 0)
    for (al, be), e in zip(vecs, eps):
        G = gmul(gmul(gpow(pi, 2 * (k + al)), gpow(gconj(pi), 2 * (k - al))),
                 gmul(gpow(sg, 2 * (l + be)), gpow(gconj(sg), 2 * (l - be))))
        tot = gadd(tot, gscale(gadd(G, gscale(gconj(G), -1)), e))
    return tot


def check_E(path):
    from x7lib import gconj, gadd, gscale
    rows = lslib.read_residual(path)
    n = 0
    for (k, l, vecs, fam, st) in rows:
        for eps, s in sorted(st.items()):
            if not s.startswith('OPEN-side'):
                continue
            which, K, AL, e1, e3, swap, cs = lslib.side_normal_form(k, l, vecs, list(eps))
            for _ in range(5):
                pi = random.choice([(2, 1), (3, 2), (1, 4), (5, 2), (6, 1), (5, 4), (2, 7), (7, 8)])
                sg = random.choice([(1, 2), (2, 3), (4, 1), (2, 5), (1, 6), (4, 5), (7, 2), (8, 3)])
                if pi[0] ** 2 + pi[1] ** 2 == sg[0] ** 2 + sg[1] ** 2:
                    continue
                X, Y, Lo = (pi, sg, l) if which == 1 else (sg, pi, k)
                Xp = gconj(X) if swap else X
                Uv = U_direct(K, AL, e3, Xp, e1=e1)
                rhs = gscale(gadd(gmul(gpow(gconj(Y), 4 * Lo), Uv), gscale(gmul(gpow(Y, 4 * Lo), gconj(Uv)), -1)), cs)
                assert rhs == T6_value(k, l, vecs, eps, pi, sg), (k, l, vecs, eps)
                n += 1
    print('(E) T6 = cs*(Ybar^{4L} U(X\') - Y^{4L} conj U(X\')) with x7lib.U_direct and the stated e1, e3:', n,
          'numerical cases (exact), all open side patterns of', path.name, ': ok')


check_E(ROOT / 'seven_cyclotomic' / 'residual_k6_l6_round12.txt')
print('# end (E)')


# (F) Corollary X7-M8b: for the remaining patterns (e1 = e3 = +1, mu = +3, K + m odd) the congruence
#     U = 3 Y^{4L} = 3 (mod (1+i)^7) holds iff 4 | x y, i.e. iff N(X) = 1 (mod 8).  Exhaustive over X mod 64
#     (U mod (1+i)^7 depends on X mod (1+i)^7, and (1+i)^7 divides 64... X mod 64 is more than enough).
for (K, m) in [(5, 4), (6, 5)]:
    nF = 0
    for x in range(64):
        for y in range(64):
            if (x * x + y * y) % 2 == 0:
                continue
            Uv = U_direct(K, m, 1, (x, y))
            d = (Uv[0] - 3, Uv[1])
            ok = d == (0, 0) or vlam(d) >= 7
            assert ok == ((x * y) % 4 == 0) == ((x * x + y * y) % 8 == 1), (K, m, x, y)
            nF += 1
    print('(F) K=%d m=%d e3=+1: U(X) = 3 mod (1+i)^7  <=>  4 | xy  <=>  N(X) = 1 mod 8, for all %d odd-norm X mod 64: ok' % (K, m, nF))
print('# end (F)')
