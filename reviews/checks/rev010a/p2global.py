# Written with Claude (an AI model). Reviewer A (rev010). OWN code: informative cubic points of H on new fibres, lifted to
# Y_d (d = ab, base point O = (t, y) = (1, 1)), global 8 Psi_c = sum chi hhat(Q_tau) by PARI over nfinit(L) / [L:Q],
# archimedean part = average over the 12 embeddings of MY g_oo (my_ginf.gevw, c -> sigma(i) at each embedding),
# remainder = sum of non-archimedean terms, identified by lindep against log p, p | 2 s1 s2 ab c_h.
# usage: python3 -I p2global.py r s choice   (choice: 'ts:eps,...;einf' e.g. '0,1,-1,I:1,1,1,1;1')
import sys, math, time
sys.path.insert(0, '.')
from my_ginf import pari
pari.allocatemem(1500*10**6)
pari.set_real_precision(60)
r, s = int(sys.argv[1]), int(sys.argv[2]); choice = sys.argv[3]
tsp, rest = choice.split(':'); epsp, einf = rest.split(';')
pari(f'r={r}; s={s}; s1=r^2-s^2; s2=2*r*s; M=s1*s2; ab=s1^2-s2^2; ch=s1^2+s2^2; ii=Mod(a,a^2+1);')
pari(f'TS=[{tsp}]; EPS=[{epsp}]; EINF={einf};')
pari('F8(z) = (s1^2 - s2^2*z^4)*(s1^2*z^4 - s2^2);')
pari(r'''TSm = vector(4, j, if(TS[j]==I, ii, if(TS[j]==-I, -ii, TS[j]*Mod(1,a^2+1))));''')
pari(r'''Wv(z) = if(z == 0, ii*M, ab*Mod(1,a^2+1));''')
pari(r'''a4c = EINF*ii*M; mat = matrix(4,4,j,k, TSm[j]^(4-k)); rhs = vector(4,j, EPS[j]*Wv(TSm[j]) - a4c*TSm[j]^4)~;
  sol = matsolve(mat, rhs); pp = a4c*x^4 + sol[1]*x^3 + sol[2]*x^2 + sol[3]*x + sol[4];
  num = pp^2 - F8(x); den = prod(j=1,4, x - TSm[j]); cub = num \ den; remd = num % den; cub = cub/pollead(cub);''')
print('remainder zero:', pari('remd == 0'), ' cubic:', pari('lift(cub)'))
K = pari('K = nfinit(a^2+1)')
print('factor over Q(i):', pari('nffactor(K, lift(cub))[,1]~'))
assert int(pari('matsize(nffactor(K, lift(cub)))[1]')) == 1 and int(pari('poldegree(cub)')) == 3, 'cubic not irreducible'
# absolute field of degree 6: x = theta - k a
pari(r'''DD = lcm(apply(c -> denominator(content(c)), Vec(lift(cub)))); cubI = DD^3*subst(lift(cub), x, x/DD); RE = rnfequation(K, cubI, 1); P6 = RE[1]; amod = Mod(RE[2], P6); k6 = RE[3]; tmod = (Mod(x, P6) - k6*amod)/DD;''')
print('P6 monic integral:', pari('[pollead(P6), denominator(P6)]'), 'cubic root check:', pari('subst(lift(cub), a, amod)') if False else '')
pari('t6 = tmod')
pari(r'''w6 = Mod(substvec(lift(pp), [x, a], [lift(t6), lift(amod)]), P6);''')
print('check w^2 = F8(t) in L6:', pari('w6^2 - F8(t6) == 0'))
# L = L6(y1), ab*y1^2 = s1^2 - s2^2 t^4
pari(r'''P6b = subst(P6, x, b); t6b = Mod(subst(lift(t6), x, b), P6b); w6b = Mod(subst(lift(w6), x, b), P6b); amodb = Mod(subst(lift(amod), x, b), P6b);''')
pari(r'''nf6 = nfinit(P6b); ff = lift((s1^2 - s2^2*t6b^4)/ab); D2 = lcm(apply(c -> denominator(c), Vec(ff))); rel = x^2 - D2^2*ff; RE2 = rnfequation(nf6, rel, 1); P12 = RE2[1]; bexpr = RE2[2]; k12 = RE2[3];''')
pari(r'''toL(e) = Mod(subst(lift(e), b, bexpr), P12)''')
pari(r'''y1 = (Mod(x, P12) - k12*Mod(bexpr, P12))/D2; tL = toL(t6b); wL = toL(w6b); iL = toL(amodb);''')
pari(r'''y1L = y1;''')
print('P12 degree', pari('poldegree(P12)'), 'checks:', pari('[ab*y1L^2 == s1^2 - s2^2*tL^4, iL^2 == -1, wL^2 == F8(tL)]'))
t0 = time.time()
pari(r'''PB = polredbest(P12, 1); P12b = PB[1]; mp = PB[2];''')
pari(r'''red(e) = Mod(subst(lift(e), x, lift(mp)), P12b)''')
pari(r'''tL = red(tL); wL = red(wL); iL = red(iL); y1L = red(y1L);''')
print('polredbest done', round(time.time() - t0, 1), 's; P12b =', str(pari('P12b'))[:120], flush=True)
t0 = time.time()
pari(r'''nfL = nfinit(P12b);''')
print('nfinit done', round(time.time() - t0, 1), 's', flush=True)
# second coordinate y2: w = ab*y1*y2*t^2
pari(r'''y2L = wL/(ab*y1L*tL^2); okY2 = (ab*y2L^2 == s1^2 - s2^2/tL^4);''')
print('y2 on D at 1/t:', pari('okY2'))
# Washington map, u = t - 1, Yq = ab*y, quartic coeffs
pari(r'''qa = -ab*s2^2; qb = -4*ab*s2^2; qc = -6*ab*s2^2; qd = -4*ab*s2^2; qq = ab;
  a1w = qd/qq; a2w = qc - qd^2/(4*qq^2); a3w = 2*qq*qb; a4w = -4*qq^2*qa; a6w = a2w*a4w;
  Ew0 = ellinit([a1w, a2w, a3w, a4w, a6w]); b2w = Ew0.b2; c4w = Ew0.c4; c6w = Ew0.c6; Ash = -c4w/48;''')
pari(r'''toW(tt, yy) = my(u = tt - 1, Yq = ab*yy, X, Yw); X = (2*qq*(Yq + qq) + qd*u)/u^2;
     Yw = (4*qq^2*(Yq + qq) + 2*qq*(qd*u + qc*u^2) - qd^2*u^2/(2*qq))/u^3; [X, Yw]''')
pari(r'''toS(P) = my(X = P[1], Yw = P[2], yp, xp); yp = Yw + (a1w*X + a3w)/2; xp = X + b2w/12; [xp, yp];''')
print('c6 = 0 (j = 1728):', pari('c6w == 0'), ' A =', pari('Ash'))
pari(r'''ES = ellinit([0, 0, 0, Ash, 0], nfL); R1 = toS(toW(tL, y1L)); R2 = toS(toW(1/tL, y2L)); KAP = toS([-a2w, a1w*a2w - a3w]);
  onc = [ellisoncurve(ES, R1), ellisoncurve(ES, R2), ellisoncurve(ES, KAP)];''')
print('on curve:', pari('onc'))
pari(r'''mulc(P, c) = if(c == 1, P, if(P == [0], P, [-P[1], iL*P[2]]))''')
pari(r'''Qt(c) = [elladd(ES, R1, mulc(R2, c)), elladd(ES, R1, mulc(elladd(ES, KAP, ellneg(ES, R2)), c)),
           elladd(ES, elladd(ES, KAP, ellneg(ES, R1)), mulc(R2, c)),
           elladd(ES, elladd(ES, KAP, ellneg(ES, R1)), mulc(elladd(ES, KAP, ellneg(ES, R2)), c))]''')
pari('dL = poldegree(P12b)')
pari(r'''hh(P) = if(P == [0], 0, ellheight(ES, P)/dL)''')
t0 = time.time()
res = {}
for c, cg in (('1', '1'), ('i', 'iL')):
    pari(f'QQ = Qt({cg}); EP = hh(QQ[1]) - hh(QQ[2]) - hh(QQ[3]) + hh(QQ[4]);')
    res[c] = pari('EP')
    print('8 Psi_' + c, '=', pari('EP'), round(time.time() - t0, 1), 's', flush=True)
# archimedean average with my evaluator
pari(r'''rts = polroots(P12b); Gd = ginit(s2/s1, 1);''')
pari(r'''garch(cflag) = my(S = 0, th, tc, wc, ic, cc); for(k = 1, #rts, th = rts[k]; tc = subst(lift(tL), x, th);
   wc = subst(lift(wL), x, th); ic = subst(lift(iL), x, th); cc = if(cflag == 1, 1, ic);
   S += gevw(Gd, tc, wc/s1^2, cc)); S/#rts;''')
pr = pari('Vec(factor(2*s1*s2*ab*ch)[,1])')
print('primes:', pr)
out = {}
for c, flag in (('1', 1), ('i', 2)):
    ga = pari(f'garch({flag})')
    rem = res[c] - ga
    v = pari(f'lindep(concat([{rem}], apply(p -> log(p), {pr})))')
    out[c] = (ga, rem, v)
    co = [-pari(f'{v}[{j+2}]/{v}[1]') for j in range(len(pr))]
    print(f'c={c}: 8Psi={float(res[c]):.12f}  avg g_oo={float(ga):.12f}  nonarch={float(rem):.12f}  lindep={v}  -> coeffs on log p:',
          dict(zip([int(p) for p in pr], [str(x) for x in co])), flush=True)
    resid = rem - sum(pari(f'{x}*log({p})') for x, p in zip(co, pr))
    print('    residual after identification:', float(resid))
print('valuations: v_p(s1), v_p(s2), v_p(ab), v_p(ch):', {int(p): [int(pari(f'valuation({q},{p})')) for q in ('s1', 's2', 'ab', 'ch')] for p in pr})
