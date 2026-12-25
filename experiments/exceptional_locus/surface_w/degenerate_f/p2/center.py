# Distance from c (center of xi_X = zeta_{c,1/4}) to small fields. Written with Claude (an AI model). Tier D.
import cypari2, itertools
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
gp = lambda s: pari(s)
gp('f = subst(polredbest(3*x^4 - 24*x^2 - 16), x, y); K1 = nfinit(f); x3 = nfroots(K1, 3*x^4 - 24*x^2 - 16)[1]')
gp('g = rnfequation(K1, x^2 - lift(x3^3 - 4*x3)); P = polredbest(g); K = nfinit([P,[2,3]]); E = ellinit([0,0,0,-4,0], K)')
gp('pr = idealprimedec(K,2)[1]; lr = elllocalred(E, pr); r = lr[3][2]; q0 = (r^2-4)/(4*r); c = lift(q0^2)')
# compositum with Q(zeta8): L = Q(theta), express c and zeta8
gp('cpz = polcompositum(P, polcyclo(8), 1)[1]; PL = polredbest(cpz[1], 1)')
gp('Lp = PL[1]; mp = lift(PL[2]); al = subst(lift(cpz[2]), x, mp) % Lp; be = subst(lift(cpz[3]), x, mp) % Lp')
gp('L = nfinit([Lp,[2,3]]); prL = idealprimedec(L,2); print("L deg ", poldegree(Lp), " primes over 2: ", vector(#prL,j,[prL[j].e,prL[j].f]))')
gp('cL = subst(c, x, al) % Lp; z8 = be')
vL = lambda e: int(pari('nfeltval(L, %s, prL[1])' % e))
eL = int(pari('prL[1].e'))
print('e(L/Q) =', eL, ' v_2(c-1) =', vL('cL-1')/eL, ' v_2(c+1) =', vL('cL+1')/eL)
best = {}
for name, basis in (('Z[i]', ['1', 'z8^2']), ('Z[sqrt2]', ['1', 'z8+z8^7']), ('Z[sqrt-2]', ['1', 'z8+z8^3']), ('Z[zeta8]', ['1','z8','z8^2','z8^3'])):
    m = -1; arg = None
    for co in itertools.product(range(8), repeat=len(basis)):
        Xs = '+'.join('%d*%s' % (k, b) for k, b in zip(co, basis))
        val = vL('(%s) - cL' % Xs)
        if val > m: m, arg = val, co
    best[name] = (m/eL, arg)
    print(name, 'max v_2(X - c) over X mod 8 =', m/eL, 'at', arg, flush=True)
