# Written with Claude (an AI model), reviewer rev_c4k. Independent k-free box (Proposition B5) over Q(u)(i):
# E_u: y^2 = x^3 + (u c/2)^2 x, c = (u^2+1)/2, P = (c/2, c^2/2); for all mu = m + n i (m >= n >= 0, m > 0, N(mu) < NB)
# and T in E[2]: e(u) = x(R) conj(x(R)) - (c/2)^2, R = mu P + T. Report: identically 0?  rational roots of numerator?
import sys, time, json
import cypari2; pari = cypari2.Pari(); pari.allocatemem(4*10**9, silent=True)
NB = int(sys.argv[1]) if len(sys.argv) > 1 else 145
pari('u = varhigher("u")')
pari('c = (u^2+1)/2; A = (u*c/2)^2; E = ellinit([0,0,0,A,0]); P = [c/2, c^2/2]')
pari('Ti(Q) = if(#Q==1, Q, [-Q[1], I*Q[2]])')

assert int(pari('ellisoncurve(E, P)')) == 1
T2 = ['[0]', '[0,0]', '[I*u*c/2, 0]', '[-I*u*c/2, 0]']
for t in T2[1:]: assert int(pari(f'ellisoncurve(E, {t})')) == 1
mus = [(m, n) for m in range(1, 13) for n in range(0, m+1) if m*m + n*n < NB]
if len(sys.argv) > 2: mus = [mu for mu in mus if mu[0]*mu[0] + mu[1]*mu[1] >= int(sys.argv[2])]
print('representatives', len(mus), flush=True)
out = []; t0 = time.time(); ident = []; withroots = []
for (m, n) in mus:
    pari(f'M = ellmul(E, P, {m}); Nn = ellmul(E, P, {n}); Q = elladd(E, M, Ti(Nn))')
    for ti, t in enumerate(T2):
        pari(f'R = elladd(E, Q, {t})')
        if int(pari('#R')) == 1:
            out.append((m, n, ti, 'O')); continue
        pari('x = R[1]; e = x*conj(x) - (c/2)^2')
        if int(pari('e == 0')):
            ident.append((m, n, ti)); out.append((m, n, ti, 'IDENT')); continue
        # e should be in Q(u)
        assert int(pari('e == conj(e)')), (m, n, ti)
        pari('e = real(e); f = numerator(e); f = f / content(f)')
        deg = int(pari('poldegree(f, u)'))
        roots = [str(z) for z in pari('nfroots(, f)')]
        dden = pari('denominator(e)')
        # also rational zeros of the denominator of x (R = O at such u) are irrelevant; record roots of numerator
        out.append((m, n, ti, deg, roots))
        if [r for r in roots if r not in ('1', '-1')]: withroots.append((m, n, ti, roots))
    print(m, n, round(time.time()-t0, 1), flush=True)
print('identically real:', ident)
print('cases with rational roots other than +-1:', withroots)
print('max degree', max(o[3] for o in out if isinstance(o[3], int)), 'time', round(time.time()-t0, 1))
json.dump(out, open(f'boxu_rev_{NB}_{sys.argv[2] if len(sys.argv) > 2 else 0}.json', 'w'))
