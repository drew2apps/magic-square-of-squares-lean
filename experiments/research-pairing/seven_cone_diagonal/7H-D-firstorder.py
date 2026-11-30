"""Written by an AI model, not read by a person.

7H-D-firstorder.py -- independent check of the Coleman integrals used in 7H-D-chabauty.py.  NEEDS SAGE
(passagemath), and imports the functions of 7H-D-chabauty.py (same folder).

Idea.  Let G_1, ..., G_n be the known classes in J(Q) (rational points and conjugate pairs), p a prime of good
reduction.  For integers n_i with  sum n_i G_i = 0 in J(F_p)  the class  T = sum n_i G_i  lies in the kernel of
reduction, and its logarithm is known modulo p^2 without any Frobenius computation: if Q0 is a divisor of degree
g with Mumford representation (a0, b0), squarefree and prime to b0 modulo p, and E = Q0 + T has Mumford
representation (aE, bE) (computed EXACTLY over Q by Cantor's algorithm), then aE = a0 + p*delta modulo p^2 and

      log_j(T) / p  =  - [x^(g-1)] ( x^j * delta * (2 b0)^(-1)  mod a0 )      (mod p),   j = 0..g-1

(move each point of Q0 by its first-order displacement and use Euler's formula sum_l h(x_l)/a0'(x_l)).
This is compared with sum n_i * (Sage's Coleman integral of G_i) / p mod p.  The relations are found by a
meet-in-the-middle search in J(F_p) with |n_i| <= B; relations whose first-order logarithm is 0 (for example
the relations that hold in J(Q)) carry no information and are only counted.
Finally the annihilator computed from the first-order logarithms alone is compared with omega-bar of
7H-D-chabauty.txt.

Run from the repository root (several minutes; an argument k restricts to one k):
    python3 -I experiments/research-pairing/seven_cone_diagonal/7H-D-firstorder.py
"""
import importlib.util
import itertools
import pathlib
import sys

_here = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("chab", str(_here / "7H-D-chabauty.py"))
chab = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chab)
from sage.all__sagemath_schemes import *  # noqa: E402,F401,F403

Rx = chab.Rx
x = chab.x


def cantor_add(D1, D2, f, g):
    (a1, b1), (a2, b2) = D1, D2
    d0, s1, s2 = a1.xgcd(a2)
    d, t1, t2 = d0.xgcd(b1 + b2)
    a = (a1 * a2) // (d * d)
    b = ((t1 * s1 * a1 * b2 + t1 * s2 * a2 * b1 + t2 * (b1 * b2 + f)) // d) % a
    while a.degree() > g:
        a = (f - b * b) // a
        a = a / a.leading_coefficient()
        b = (-b) % a
    return (a / a.leading_coefficient(), b)


def mult(D, n, f, g, zero):
    if n < 0:
        D, n = (D[0], -D[1]), -n
    R = zero
    for _ in range(n):
        R = cantor_add(R, D, f, g)
    return R


def run(k, p, B, omega_expected):
    d = chab.setup(k)
    f1 = d['f1']
    g = (f1.degree() - 1) // 2
    rat, quad = chab.known(d)
    gens, labels = [], []
    for (x0, X, Y) in rat:
        gens.append((x - X, Rx(Y)))
        labels.append('x=%s' % x0)
    for (q, a, b) in quad:
        gens.append((a, b))
        labels.append('{%s = 0}' % q)
    Fp = GF(p)
    Rp = PolynomialRing(Fp, 'x')
    f1p = Rp(f1)
    zero_p, zero = (Rp(1), Rp(0)), (Rx(1), Rx(0))
    K = Qp(p, 12)
    CK = HyperellipticCurve(f1).change_ring(K)

    def half_int(X, Y):
        v = CK.coleman_integrals_on_basis(CK(K(X), K(-Y)), CK(K(X), K(Y)))
        return vector(K, [v[i] / 2 for i in range(g)])
    vs, use = [], []
    for idx, (a, b) in enumerate(gens):
        rts = a.change_ring(K).roots()
        if len(rts) != a.degree() or any(b(r).valuation() != 0 for (r, _) in rts):
            continue
        vs.append(sum(half_int(r, b(r)) for (r, _) in rts))
        use.append(idx)
    m = len(use)
    gp = [(Rp(gens[i][0]), Rp(gens[i][1])) for i in use]
    tabs = [[mult(gp[i], n, f1p, g, zero_p) for n in range(-B, B + 1)] for i in range(m)]
    h1 = m // 2
    table = {}
    for ns in itertools.product(range(-B, B + 1), repeat=h1):
        S = zero_p
        for i, n in enumerate(ns):
            S = cantor_add(S, tabs[i][n + B], f1p, g)
        table.setdefault((tuple(S[0].list()), tuple(S[1].list())), []).append(ns)
    rels = []
    for ns in itertools.product(range(-B, B + 1), repeat=m - h1):
        S = zero_p
        for i, n in enumerate(ns):
            S = cantor_add(S, tabs[h1 + i][-n + B], f1p, g)   # minus the second half
        for first in table.get((tuple(S[0].list()), tuple(S[1].list())), []):
            full = tuple(first) + tuple(ns)
            if any(full) and full > tuple(-n for n in full):
                rels.append(full)
    rels.sort(key=lambda r: (sum(abs(n) for n in r), r))
    # base divisor
    Q0 = None
    for q0 in itertools.product(range(-2, 3), repeat=m):
        C0 = zero
        for i, n in zip(use, q0):
            C0 = cantor_add(C0, mult(gens[i], n, f1, g, zero), f1, g)
        a0, b0 = C0
        if a0.degree() != g:
            continue
        if any(ZZ(c.denominator()) % p == 0 for c in a0.list() + b0.list()):
            continue
        a0p, b0p = Rp(a0), Rp(b0)
        if a0p.is_squarefree() and a0p.gcd(b0p).degree() == 0:
            Q0 = C0
            break
    assert Q0 is not None
    inv2b = (2 * b0p).inverse_mod(a0p)
    nzero = nagree = ndiff = 0
    Lrows = []
    nused = 0
    for full in rels:
        if nused >= 300 or (Lrows and matrix(Fp, Lrows).rank() == g - 1 and nagree >= 6):
            break
        nused += 1
        E = Q0
        for i, n in zip(use, full):
            E = cantor_add(E, mult(gens[i], n, f1, g, zero), f1, g)
        aE = E[0]
        assert Rp(aE) == a0p
        delta = Rp((aE - a0) / p)
        L = [-(((Rp.gen() ** j) * delta * inv2b) % a0p)[g - 1] for j in range(g)]
        Sg = sum(n * v for n, v in zip(full, vs))
        Sv = [Fp(ZZ((e / p).lift())) if e.valuation() >= 1 else None for e in Sg]
        if all(c == 0 for c in L) and Sv == L:
            nzero += 1
        elif Sv == L:
            nagree += 1
            Lrows.append(L)
        else:
            ndiff += 1
    Mrank = matrix(Fp, Lrows).rank() if Lrows else 0
    line = ("k = %d, p = %d: %d classes, relations modulo p with |n_i| <= %d: %d (%d used); first-order "
            "logarithm zero in %d, non-zero and equal to Sage's Coleman integrals in %d, different in %d; rank of "
            "the non-zero ones %d (g - 1 = %d)" % (k, p, m, B, len(rels), nused, nzero, nagree, ndiff, Mrank, g - 1))
    good = (ndiff == 0)
    if Mrank == g - 1:
        ker = matrix(Fp, Lrows).right_kernel().basis()[0]
        cpol = Rp(list(ker))
        cpol = cpol / cpol.leading_coefficient()
        same = (str(cpol).replace('x', 'X') == omega_expected)
        line += "; annihilator from the first-order logarithms: %s, equal to omega-bar of 7H-D-chabauty.txt: %s" % (
            str(cpol).replace('x', 'X'), same)
        good = good and same
    else:
        line += "; not enough non-zero relations to recompute omega-bar"
    print(line, flush=True)
    return good, Mrank == g - 1


if __name__ == '__main__':
    print("Written by an AI model, not read by a person.")
    cases = [(4, 5, 2, "X^2 + 3*X + 4"), (4, 7, 5, "X^2 + 6*X + 5"),
             (5, 23, 14, "X^3 + 11*X^2 + 11*X + 21"), (5, 19, 6, "X^3 + 16*X^2 + 15*X + 2"),
             (6, 13, 9, "X^4 + 4*X^3 + 8*X^2 + 10"), (6, 11, 3, "X^4 + 3*X^3 + 5*X^2 + 6*X + 6")]
    if len(sys.argv) > 1:
        cases = [c for c in cases if c[0] == int(sys.argv[1])]
    ok = True
    nfull = 0
    for (k, p, B, om) in cases:
        good, full = run(k, p, B, om)
        ok = ok and good
        nfull += full
    print("omega-bar recomputed from first-order logarithms in %d of %d cases" % (nfull, len(cases)))
    print("# matches" if ok else "# DIFFERS")
