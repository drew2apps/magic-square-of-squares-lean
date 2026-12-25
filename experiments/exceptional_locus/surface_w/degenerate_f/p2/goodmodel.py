# Good-reduction model at 2 of E: W^2 = U^3 - 4U over a field of a 3-torsion point. Written with Claude (an AI model). Tier D.
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
gp = lambda s: pari(s)
gp('f = subst(polredbest(3*x^4 - 24*x^2 - 16), x, y)')
gp('K1 = nfinit(f)')
gp('x3 = nfroots(K1, 3*x^4 - 24*x^2 - 16)[1]')
gp('g = rnfequation(K1, x^2 - lift(x3^3 - 4*x3))')
gp('P = polredbest(g)')
print('deg', gp('poldegree(P)'), 'P =', gp('P'))
gp('K = nfinit([P, [2,3]])')
gp('E = ellinit([0,0,0,-4,0], K)')
gp('dec = idealprimedec(K, 2)')
print('primes above 2:', gp('vector(#dec,j,[dec[j].e, dec[j].f])'))
print(gp('vector(#dec, j, my(lr = elllocalred(E, dec[j])); [lr[1], lr[2], lr[3]])'))
gp('pr = dec[1]; lr = elllocalred(E, pr); u = lr[3][1]; r = lr[3][2]; s = lr[3][3]; t = lr[3][4]')
v = lambda e: pari('nfeltval(K, %s, pr)' % e)
for nm in ['u', 'r', 's', 't']:
    print(nm, 'v_P =', v(nm))
gp('q0 = (r^2 - 4)/(4*r); c = q0^2')
for nm in ['q0', 'c - 1', 'c + 1', 'q0 - 1', 'q0 + 1']:
    print(nm, 'v_P =', v(nm), '(v_2 = v_P/8)')
gp('E2 = ellchangecurve(E, lr[3])')
print('new model a-invariants valuations:', [v('E2.a%d' % k) if pari('E2.a%d' % k) != 0 else 'zero' for k in (1,2,3,4,6)], 'disc', v('E2.disc'))
# certificate: the changed model is integral at pr with unit discriminant; image of the genus-1 point in the U-line is
# zeta_{r, |u|^2}; centre of xi_X: c = q0^2, q0 = (r^2 - 4)/(4 r).
print('CERT: v_2(u) =', v('u')/8, ' v_2(r) =', v('r')/8, ' v_2(a_k new) =', [v('E2.a%d' % k)/8 for k in (1,2,3,4,6)], ' v_2(disc new) =', v('E2.disc')/8)
print('CERT: v_2(q0) =', v('q0')/8, ' v_2(c - 1) =', v('c - 1')/8, ' v_2(c + 1) =', v('c + 1')/8, ' v_2(r^2 + 4) =', v('r^2 + 4')/8)
print('K = Q(theta), theta root of', pari('P'))
print('r =', pari('lift(r)')); print('u =', pari('lift(u)'))
