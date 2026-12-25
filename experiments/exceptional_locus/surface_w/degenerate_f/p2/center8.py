# X in Z[zeta8] (small) with prescribed v_2(X - c), v_2(X + 1). Written with Claude (an AI model). Tier D.
import cypari2, itertools
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
gp = lambda s: pari(s)
gp('f = subst(polredbest(3*x^4 - 24*x^2 - 16), x, y); K1 = nfinit(f); x3 = nfroots(K1, 3*x^4 - 24*x^2 - 16)[1]')
gp('g = rnfequation(K1, x^2 - lift(x3^3 - 4*x3)); P = polredbest(g); K = nfinit([P,[2,3]]); E = ellinit([0,0,0,-4,0], K)')
gp('pr = idealprimedec(K,2)[1]; lr = elllocalred(E, pr); r = lr[3][2]; q0 = (r^2-4)/(4*r); c = lift(q0^2)')
gp('cpz = polcompositum(P, polcyclo(8), 1)[1]; PL = polredbest(cpz[1], 1)')
gp('Lp = PL[1]; mp = lift(PL[2]); al = subst(lift(cpz[2]), x, mp) % Lp; be = subst(lift(cpz[3]), x, mp) % Lp')
gp('L = nfinit([Lp,[2,3]]); prL = idealprimedec(L,2)')
gp('cL = subst(c, x, al) % Lp; z8 = be')
vL = lambda e: int(pari('nfeltval(L, %s, prL[1])' % e)); eL = int(pari('prL[1].e'))
print('v2(c - (3+2i)) =', vL('cL - (3 + 2*z8^2)')/eL)
found = {}
for co in itertools.product(range(-2, 3), repeat=4):
    Xs = '(%d + %d*z8 + %d*z8^2 + %d*z8^3)' % co
    if co == (-1, 0, 0, 0): continue
    a = vL(Xs + ' - cL')/eL; b = vL(Xs + ' + 1')/eL
    key = (a, b)
    if key not in found: found[key] = co
for k in sorted(found): print('v2(X-c), v2(X+1) =', k, 'X coeffs (1, z8, z8^2, z8^3) =', found[k])
