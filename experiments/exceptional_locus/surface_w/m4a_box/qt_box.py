# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# qt_box: the exact box UNIFORMLY in tau, over Q(i)(t) (s = 1, r = t; all forms are homogeneous, so t = r/s covers
# every tau). Full lattice M(K(t)) >= Z G+ + Z H + E[2], H = image of the Weierstrass point over the root of L1
# (2H = P_M, checked symbolically below). R_A = a G+ + b H + T, psi_A = 2 R_A - P_M = alpha G+ + beta G-' with
# alpha = 2a + b - 1, beta = b - 1; |alpha|, |beta| <= KB, alpha = beta (mod 2), T in E[2](K(t)).
# For each case: X(R_A) in Q(i)(t); is N(X) = 1 identically, else the rational roots t of numerator(N(X) - 1).
# A non-degenerate real candidate for some primitive tau needs a rational root t = r/s with rs(r^2 - s^2) != 0.
# Written with Claude (an AI model), agent B3BOX, 23 Dec 2026. Tier D (exact PARI arithmetic over Q(i)(t)).
import sys, time
sys.path.insert(0, '.')
from b3lib import *
KB = int(sys.argv[1]); t0 = time.time()
gp('t')                                   # created after w: lower priority, so Mod(f(t) + g(t) w, w^2+1) is legal
gp('r = t; s = 1; a = r^2+2*r*s-s^2; b = r^2-2*r*s-s^2; s1 = r^2-s^2; s2 = 2*r*s; NN = r^2+s^2')
gp('LF = [[s1, s2], [s1, -s2], [s2, s1], [-s2, s1], [(1+ii)*(-ii*b), (1+ii)*a], [(1-ii)*(ii*a), (1-ii)*b], '
   '[(1+ii)*(-ii*a), (1+ii)*b], [(1-ii)*(ii*b), (1-ii)*a]]*Mod(1, w^2+1)')
gp('Lv(k, X) = LF[k][1] + LF[k][2]*X')
gp('P16 = r^16-72*r^14*s^2+124*r^12*s^4-888*r^10*s^6+1926*r^8*s^8-888*r^6*s^10+124*r^4*s^12-72*r^2*s^14+s^16')
gp('R16 = r^16+120*r^14*s^2+508*r^12*s^4-1080*r^10*s^6+1158*r^8*s^8-1080*r^6*s^10+508*r^4*s^12+120*r^2*s^14+s^16')
gp('MA = -108*P16*(a*b)^2; MB = 432*(a*b)^5*R16; MKg = ellinit([0,0,0,MA,MB]*Mod(1, w^2+1))')
piece('A')
gp('mu_A = 6*(t + ii)^2*a*b')
gp('toM_A(Q) = if(#Q == 1, [0], my(X1 = 36*Q[1] + 3*E_A.b2, Y1 = 108*(2*Q[2] + E_A.a1*Q[1] + E_A.a3)); [mu_A^2*X1/36, mu_A^3*Y1/216])')
gp('fromM_A(Q) = if(#Q == 1, [0], my(X1 = 36*Q[1]/mu_A^2, Y1 = 216*Q[2]/mu_A^3, x0, y0); x0 = (X1 - 3*E_A.b2)/36; y0 = (Y1/108 - E_A.a1*x0 - E_A.a3)/2; [x0, y0])')
assert gp('ellisoncurve(MKg, toM_A(P_A))'), 'mu_A wrong'
gp('Gp = [24*(r^4+s^4)*(a*b)^2, 108*(r^2-s^2)*NN^4*(a*b)^2]*Mod(1, w^2+1)')
gp('Gm = [-12*(a*b)^2*(r^4+6*r^2*s^2+s^4), ii*216*r*s*NN^4*(a*b)^2]*Mod(1, w^2+1)')
assert gp('ellisoncurve(MKg, Gp)') and gp('ellisoncurve(MKg, Gm)')
gp('e0 = -12*(a*b)^3; e1 = 6*r^12+72*ii*r^11*s-108*r^10*s^2-360*ii*r^9*s^3+666*r^8*s^4-432*ii*r^7*s^5-1512*r^6*s^6+432*ii*r^5*s^7+666*r^4*s^8+360*ii*r^3*s^9-108*r^2*s^10-72*ii*r*s^11+6*s^12; e2 = -e0-e1')
gp('TT = [[0], [e0, 0]*Mod(1, w^2+1), [e1, 0]*Mod(1, w^2+1), [e2, 0]*Mod(1, w^2+1)]')
assert all(gp(f'ellisoncurve(MKg, TT[{k}])') for k in (2, 3, 4))
gp('X0 = -LF[1][1]/LF[1][2]; Hh = toM_A(fwd_A(X0 - 1, 0)); PM = toM_A(P_A)')
assert gp('ellisoncurve(MKg, Hh)')
print('2H == P_M identically:', gp('ellmul(MKg, Hh, 2) == PM'), flush=True)
# P_M - G+ - G-' in E[2]?
SG = None
for sg in (1, -1):
    for k in range(4):
        if gp(f'ellsub(MKg, ellsub(MKg, PM, ellmul(MKg, Gp, {sg})), Gm) == TT[{k+1}]'):
            print('P_M = %d G+ + G-\' + T[%d] identically' % (sg, k), flush=True); SG = sg
assert SG is not None
gp('conjK(z) = subst(lift(z), w, -w)')
print('setup', round(time.time() - t0, 1), 's', flush=True)
ident = []; cand = []; cnt = 0
pairs = [((al - SG*be) // 2, be + 1, al, be) for al in range(-KB, KB + 1) for be in range(-KB, KB + 1) if (al - be) % 2 == 0]
cA = {}; cB = {}
for (a_, b_, al, be) in pairs:
    if a_ not in cA: cA[a_] = gp(f'ellmul(MKg, Gp, {a_})')
    if b_ not in cB: cB[b_] = gp(f'ellmul(MKg, Hh, {b_})')
    Bm = gp.elladd(gp('MKg'), cA[a_], cB[b_])
    for k in range(4):
        Rm = gp.elladd(gp('MKg'), Bm, gp(f'TT[{k+1}]'))
        RA = gp('fromM_A')(Rm); XX = gp('Xof_A')(RA)
        if str(gp.type(XX)) == 't_INFINITY': continue
        cnt += 1
        nm = gp('numerator(simplify(lift(Mod(lift(%s) * conjK(%s), w^2+1)) - 1))' % (XX, XX))
        if nm == 0: ident.append((al, be, k, str(gp.lift(XX))[:10])); continue
        roots = [str(x) for x in gp.nfroots(None, nm)] if str(gp.type(nm)) == 't_POL' else []
        bad = [x for x in roots if x not in ('0', '1', '-1')]
        cand.append((al, be, k, roots, int(gp.poldegree(nm)) if str(gp.type(nm)) == 't_POL' else 0))
        if bad: print('NON-TRIVIAL ROOT', al, be, k, bad, flush=True)
    print('alpha =', al, 'beta =', be, 'done', round(time.time() - t0, 1), 's', flush=True)
print('cases', cnt, '| N(X) = 1 identically:', ident)
print('rational roots of N(X) - 1 outside {0, 1, -1}:', [c for c in cand if any(x not in ('0', '1', '-1') for x in c[3])])
print('max degree of numerator:', max(c[4] for c in cand))
