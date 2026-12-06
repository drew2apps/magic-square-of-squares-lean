# Written by an AI model (z36), not read by a person.
# Independent recomputation of the genus-1 curves behind Theorems P and Q (nine_three_primes).
import sympy as sp, cypari2
pari = cypari2.Pari(); pari.allocatemem(512*10**6, silent=True)
t1, t2, x = sp.symbols('t1 t2 x')
quartics = {}
# Theorem P
quartics['P: T^4-3T^2+1'] = sp.Poly(x**4 - 3*x**2 + 1, x)
# Theorem Q (2,2) curves: discriminant in t2 as polynomial in t1, from my own derivation of the factors
for name, F in [('Q56', t1**2*t2 + 2*t1*t2**2 - 4*t1 - t2), ('Q80', 2*t1**2*t2 + t1*t2**2 + t1 - 2*t2),
                ('Q32', t1**2*t2 + t1*t2**2 + t1 - t2)]:
    D = sp.discriminant(F, t2)
    quartics[name + ': disc ' + str(sp.factor(D))] = sp.Poly(D.subs(t1, x), x)
for q in [x**4 + 10*x**2 + 9, 9*x**4 + 10*x**2 + 1, 9*x**4 - 14*x**2 + 9]:
    quartics['stage2: ' + str(q)] = sp.Poly(q, x)
for name, Q in quartics.items():
    cs = [int(c) for c in Q.all_coeffs()]
    while len(cs) < 5: cs = [0] + cs
    E = pari.ellinit(pari("ellfromeqn(y^2-(%d*x^4+(%d)*x^3+(%d)*x^2+(%d)*x+(%d)))" % tuple(cs)))
    E = pari.ellminimalmodel(E)
    N = pari.ellglobalred(E)[0]
    rk = pari.ellrank(E)
    tor = pari.elltors(E)
    ar = pari.ellanalyticrank(E)
    try:
        ident = pari.ellidentify(E)[0][0]
    except Exception as ex:
        ident = 'n/a (%s)' % type(ex).__name__
    cov = pari.ell2cover(E)
    print(name)
    print('   minimal model a-invariants', [int(a) for a in E[:5]], 'conductor', N, 'torsion', tor[0], tor[1])
    print('   ellrank [r,R,s]', rk[0], rk[1], rk[2], ' ellanalyticrank', ar[0], 'L^(r)(E,1) =', ar[1])
    print('   ell2cover: number of basis covers', len(cov), ' Cremona', ident)
    print('   squarefree quartic:', sp.Poly(sp.sqf_part(Q.as_expr()), x).degree() == Q.degree(), 'degree', Q.degree())
    # integrator (run 15): the claims as assertions (rank bounds (0, 0), analytic rank 0)
    assert int(rk[0]) == 0 and int(rk[1]) == 0 and int(ar[0]) == 0, name
print('# z36 curves: OK')
