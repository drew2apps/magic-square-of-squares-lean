"""Written by an AI model (X7), not read by a person.

Lower bounds for the Mordell-Weil rank of the Jacobians of the four route-2 quotients over Q of the remaining
side families (mu = +3, e1 = e3 = +1):  y^2 = F(c)  with F = D, 2(1-c)D, 2(1+c)D, (1-c^2)D, where
D(c) = 4 T_K(c)^2 + 4 T_K(c) T_m(c) + 1  (|U|^2 = p^{4K} D(c), c = Re(X^4)/p^2; route 2 of round 11).
Method (no class groups): the descent map delta: J(Q)/2J(Q) -> (Q[T]/F)^x / squares * Q^x sends [P - P'] to
(x(P) - T)/(x(P') - T) (points at infinity: lc(F) is a rational scalar, trivial in the target).  Its kernel has
order <= 2 (even degree) or 1 (odd degree), so rank >= r0 - dim J(Q)[2], where r0 is the dimension of the span of the
images of known divisors (the kernel can only help).  J(Q)[2] = 0 when F is irreducible of even degree mod a good
prime (Frobenius a full cycle: no invariant even subset modulo complementation); otherwise we use the crude bound
dim J(Q)[2] <= (number of irreducible Q-factors of F) - 1 (odd degree: equality).  Only the component in
L = Q[T]/D(T) is used (projection; lower bounds stay valid); a character kills squares and rational scalars.  The span is bounded below by the
F_2-rank of the matrix of characters a -> Legendre(a(r1) a(r2) / l) for primes l and roots r1 != r2 of F mod l
(r = a root; such a character kills squares and rational scalars).  Exact; PARI for rational points and roots.
Usage: python3 -I x7_rank_lower.py > x7_rank_lower.txt
"""
import sys, os
sys.dont_write_bytecode = True
import sympy as sp
import cypari2
pari = cypari2.Pari()
c = sp.Symbol('c')
print('# Written by an AI model (X7), not read by a person.')


def rank_f2(rows):
    rows = [r[:] for r in rows]
    rk, ncol = 0, len(rows[0]) if rows else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][col]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][col]:
                rows[i] = [(a ^ b) for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


for (K, m) in [(5, 4), (6, 5)]:
    D = sp.expand(4 * sp.chebyshevt(K, c) ** 2 + 4 * sp.chebyshevt(K, c) * sp.chebyshevt(m, c) + 1)
    Dpol = sp.Poly(D, c)
    Dp = pari(str(D).replace('**', '^'))
    discD = int(pari.poldisc(Dp))
    for name, extra in (('D', 1), ('2(1-c)D', 2 * (1 - c)), ('2(1+c)D', 2 * (1 + c)), ('(1-c^2)D', 1 - c ** 2)):
        F = sp.Poly(sp.expand(extra * D), c)
        Fp = pari(str(F.as_expr()).replace('**', '^'))
        deg = F.degree()
        genus = (deg - 1) // 2
        lc = int(F.LC())
        pts = pari.hyperellratpoints(Fp, 10 ** 4)
        xs = sorted({sp.Rational(str(P[0])) for P in pts}, key=lambda t: (t.q, t.p))
        nfac = len(sp.factor_list(F.as_expr())[1])
        inf_rational = (deg % 2 == 1) or sp.sqrt(sp.Integer(lc)).is_rational
        # d2 = upper bound for dim J(Q)[2]
        if deg % 2 == 1:
            d2 = nfac - 1
            d2why = '#Q-factors - 1'
        else:
            d2, d2why = nfac - 1, 'crude bound #Q-factors - 1'
            if nfac == 1:
                for l in pari.primes(400):
                    l = int(l)
                    if l > 2 and discD % l and lc % l and pari.polisirreducible(Fp * pari('Mod(1,%d)' % l)):
                        d2, d2why = 0, 'F irreducible mod %d' % l
                        break
        # generators of the L-component (L = Q[T]/D) of delta(J(Q)): x - T if a rational point at infinity exists,
        # otherwise ratios (x - T)/(x0 - T); characters a -> Legendre(a(r1) a(r2)), r1 != r2 roots of D mod l
        if inf_rational:
            gens = [(x, None) for x in xs]
        else:
            gens = [(x, xs[0]) for x in xs[1:]]
        rows = []
        for l in pari.primes(3000):
            l = int(l)
            if l < 3 or discD % l == 0 or lc % l == 0 or any(x.q % l == 0 for x in xs):
                continue
            roots = [int(r.lift()) for r in pari.polrootsmod(Dp, l)]
            if len(roots) < 2:
                continue
            r1 = roots[0]
            for r2 in roots[1:]:
                row = []
                okrow = True
                for (x, x0) in gens:
                    a = 1
                    for (xx, ee) in ((x, 1), (x0, 1)):
                        if xx is None:
                            continue
                        xv = (xx.p * pow(xx.q, -1, l)) % l
                        a = a * (xv - r1) * (xv - r2) % l
                    if a == 0:
                        okrow = False
                        break
                    row.append(0 if pow(a, (l - 1) // 2, l) == 1 else 1)
                if okrow:
                    rows.append(row)
        r0 = rank_f2([list(col) for col in zip(*rows)]) if rows and gens else 0
        print('K=%d m=%d  y^2 = %s: genus %d; rational x of points (height <= 1e4): %s; rational point at infinity: %s'
              % (K, m, name, genus, [str(x) for x in xs], 'yes' if inf_rational else 'no'))
        print('    F_2-rank of %d characters on the %d generators: %d; dim J(Q)[2] <= %d (%s)  =>  rank J(Q) >= %d'
              % (len(rows), len(gens), r0, d2, d2why, max(0, r0 - d2)))
print('# end')
