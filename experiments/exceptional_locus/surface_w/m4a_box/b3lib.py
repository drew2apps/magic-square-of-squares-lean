# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# b3lib: pieces of the M4a class of the degenerate class cover over K = Q(i), their Jacobians (Connell models with
# origin (X, y) = (1, 1)), K-isomorphisms to the Q-model M = M4a^{ab}, the degenerate images, G+ and G-'.
# Written with Claude (an AI model), agent B3BOX, 23 Dec 2026. Tier D (exact PARI arithmetic over Q(i)).
import sys
sys.path.insert(0, '../parity/inputs')
from cf46 import curves, pari          # read-only import of wildA's closed-form Q-models
gp = pari
gp('[u, zz]')                            # create u, zz before w: both of higher priority than w
gp('KK = nfinit(w^2+1); ii = Mod(w, w^2+1)')
# L-forms alpha + beta X, order: 1, 2, 1b, 2b, 3, 4, 3b, 4b (as in rankstones/b3box.py, checked L_kb(X) = X conj(L_k)(1/X))
PIECES = {'A': [1, 2, 5, 6], 'B': [1, 2, 7, 8], 'C': [3, 4, 5, 6], 'D': [3, 4, 7, 8],
          'AB': [5, 6, 7, 8], 'AC': [1, 2, 3, 4], 'AD': [1, 2, 3, 4, 5, 6, 7, 8]}
def setup(R, S):
    gp(f'r = {R}; s = {S}; a = r^2+2*r*s-s^2; b = r^2-2*r*s-s^2; s1 = r^2-s^2; s2 = 2*r*s')
    gp('LF = [[s1, s2], [s1, -s2], [s2, s1], [-s2, s1], [(1+ii)*(-ii*b), (1+ii)*a], [(1-ii)*(ii*a), (1-ii)*b], '
       '[(1+ii)*(-ii*a), (1+ii)*b], [(1-ii)*(ii*b), (1-ii)*a]]')
    gp('Lv(k, X) = LF[k][1] + LF[k][2]*X')
    C = curves(R, S); Ep, Em = C[('M4a', 1)], C[('M4a', -1)]
    gp(f'MA = {Ep[3]}; MB = {Ep[4]}; MQ = ellinit([0,0,0,MA,MB]); MQm = ellinit([0,0,0,MA,-MB]); MK = ellinit([0,0,0,MA,MB], KK)')
    gp('MKg = ellinit([0,0,0,MA,MB]*Mod(1,w^2+1))')
def piece(name):
    """Connell model of y^2 = h(u) = prod L_k(1+u)/L_k(1) (deg 4); returns gp names. Origin <-> (u, y) = (0, 1)."""
    idx = PIECES[name]; n = name
    gp(f'h_{n} = prod(j=1, {len(idx)}, my(k = {idx}[j]); (Lv(k, 1) + LF[k][2]*u)/Lv(k, 1))')
    gp(f'cA_{n} = polcoef(h_{n}, 4, u); cB_{n} = polcoef(h_{n}, 3, u); cC_{n} = polcoef(h_{n}, 2, u); cD_{n} = polcoef(h_{n}, 1, u)')
    gp(f'a2_{n} = cC_{n} - cD_{n}^2/4; E_{n} = ellinit([cD_{n}, a2_{n}, 2*cB_{n}, -4*cA_{n}, a2_{n}*(-4*cA_{n})])')
    # P = image of (u, y) = (0, -1): limit along y = -sqrt(h)
    gp(f'my(ys = -sqrt(h_{n} + O(u^8)), xs, Ys); xs = (2*(ys+1) + cD_{n}*u)/u^2; '
       f'Ys = (4*(ys+1) + 2*(cD_{n}*u + cC_{n}*u^2) - cD_{n}^2*u^2/2)/u^3; '
       f'P_{n} = [polcoef(xs, 0, u), polcoef(Ys, 0, u)]')
    assert gp(f'ellisoncurve(E_{n}, P_{n})')
    gp(f'fwd_{n}(uu, yy) = if(uu == 0, if(yy == 1, [0], P_{n}), [(2*(yy+1) + cD_{n}*uu)/uu^2, '
       f'(4*(yy+1) + 2*(cD_{n}*uu + cC_{n}*uu^2) - cD_{n}^2*uu^2/2)/uu^3])')
    gp(f'Xof_{n}(Q) = my(Y); if(#Q == 1, return(1)); Y = Q[2]; if(Y == 0, return(oo)); 1 + (2*Q[1] + 2*cC_{n} - cD_{n}^2/2)/Y')
    gp(f'yof_{n}(Q) = my(uu); if(#Q == 1, return(1)); uu = (2*Q[1] + 2*cC_{n} - cD_{n}^2/2)/Q[2]; (Q[1]*uu^2 - cD_{n}*uu)/2 - 1')
    return n
def iso_to_M(n):
    """K-isomorphism E_n -> M (short model over Q). Defines toM_n(Q). Returns False if not K-isomorphic."""
    gp(f'my(c4S = E_{n}.c4, c6S = E_{n}.c6, c4M = MQ.c4, c6M = MQ.c6, m2, rt); m2 = (c6M*c4S)/(c6S*c4M); '
       f'rt = nfroots(KK, x^2 - lift(m2)); if(#rt == 0, mu_{n} = 0, mu_{n} = Mod(rt[1], w^2+1))')
    if gp(f'mu_{n} == 0'): return False
    gp(f'toM_{n}(Q) = if(#Q == 1, [0], my(X1 = 36*Q[1] + 3*E_{n}.b2, Y1 = 108*(2*Q[2] + E_{n}.a1*Q[1] + E_{n}.a3)); '
       f'[mu_{n}^2*X1/36, mu_{n}^3*Y1/216])')
    gp(f'fromM_{n}(Q) = if(#Q == 1, [0], my(X1 = 36*Q[1]/mu_{n}^2, Y1 = 216*Q[2]/mu_{n}^3, x0, y0); x0 = (X1 - 3*E_{n}.b2)/36; '
       f'y0 = (Y1/108 - E_{n}.a1*x0 - E_{n}.a3)/2; [x0, y0])')
    assert gp(f'ellisoncurve(MKg, toM_{n}(P_{n}))')
    return True
conjK = lambda nm: f'[subst(lift({nm}[1]), w, -w)*Mod(1, w^2+1), subst(lift({nm}[2]), w, -w)*Mod(1, w^2+1)]'
def gens():
    """G+ in M(Q) and G- in M^{(-1)}(Q) from the degenerate image P_A; G-' = image of G- in M(K)."""
    gp('PM = toM_A(P_A); PMc = ' + conjK('PM'))
    gp('Pp = elladd(MKg, PM, PMc); Pm = ellsub(MKg, PM, PMc)')
    gp('Ppq = [polcoef(lift(Pp[1]), 0, w), polcoef(lift(Pp[2]), 0, w)]')
    assert gp('polcoef(lift(Pp[1]), 1, w) == 0 && polcoef(lift(Pp[2]), 1, w) == 0 && polcoef(lift(Pm[1]), 1, w) == 0 && polcoef(lift(Pm[2]), 0, w) == 0')
    # Pm = (x, y) with x in Q, y in iQ; image on M^{(-1)}: (-x, i y) = (-x, -Im(y))
    gp('Pmq = [-polcoef(lift(Pm[1]), 0, w), -polcoef(lift(Pm[2]), 1, w)]')
    assert gp('ellisoncurve(MQ, Ppq)') and gp('ellisoncurve(MQm, Pmq)')
    okp = gp('ellisdivisible(MQ, Ppq, 2, &Gpq)'); okm = gp('ellisdivisible(MQm, Pmq, 2, &Gmq)')
    assert okp and okm, 'half-trace not divisible'
    gp('Gp = Gpq*Mod(1, w^2+1); Gm = [-Gmq[1], -ii*Gmq[2]]*Mod(1, w^2+1)')   # (x', y') on M^{(-1)} -> (-x', -i y')
    assert gp('ellisoncurve(MKg, Gp)') and gp('ellisoncurve(MKg, Gm)')
def torsK():
    """Torsion of M over K as a list of points (gp 'TT')."""
    gp('TO = elltors(MK); TT = [[0]]; '
       'if(TO[1] > 1, my(g = TO[3], o = TO[2]); TT = []; '
       'if(#o == 1, for(i=0, o[1]-1, TT = concat(TT, [ellmul(MK, g[1], i)])), '
       'for(i=0, o[1]-1, for(j=0, o[2]-1, TT = concat(TT, [elladd(MK, ellmul(MK, g[1], i), ellmul(MK, g[2], j))])))))')
    gp('TT = vector(#TT, k, if(#TT[k] == 1, [0], TT[k]*Mod(1, w^2+1)))')
    return [int(x) for x in gp('TO[2]')]
def issq(z):
    z = gp.lift(z) if str(gp.type(z)) == 't_POLMOD' else z
    if z == 0: return True
    return len(gp.nfroots(gp('KK'), gp('x')**2 - z)) > 0
