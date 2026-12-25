# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# rb: independent construction (reviewer's own code) of the piece C_A, its Jacobian with origin at the
# Weierstrass point W1 (root of L1), the K(t)-isomorphism to M = M4a^{ab}, H, P_M, E[2], G+, G-'.
# Written with Claude (an AI model), reviewer REV_B3BOX, 23 Dec 2026. Tier D.
import cypari2
gp = cypari2.Pari(); gp.allocatemem(1500*10**6)

gp('w'); gp('t'); gp('XX')            # priorities: w > t > XX
gp('ii = Mod(w, w^2+1); one = Mod(1, w^2+1)')
def cj(z):  # complex conjugation on Q(i)(t) (t real)
    return gp(f'subst(lift({z}), w, -w)*Mod(1, w^2+1)')
def setup(r='t', s='1'):
    gp(f'r = {r}; s = {s}; a = r^2+2*r*s-s^2; b = r^2-2*r*s-s^2; s1 = r^2-s^2; s2 = 2*r*s; NN = r^2+s^2')
    # L1, L2, L3, L4 (piece A) as [c0, c1]: L = c0 + c1 X
    gp('LA = [[s1, s2], [s1, -s2], [(1+ii)*(-ii*b), (1+ii)*a], [(1-ii)*(ii*a), (1-ii)*b]]*one')
    gp('gA(X) = prod(k=1,4, LA[k][1] + LA[k][2]*X)')
    gp('rts = vector(4, k, -LA[k][1]/LA[k][2]); X0 = rts[1]')
    gp('kq = prod(k=1,4, LA[k][2])/gA(1)')      # q(X) = gA(X)/gA(1) = kq prod (X - rts[k])
    gp('dd = vector(3, j, X0 - rts[j+1]); cc = kq*dd[1]*dd[2]*dd[3]')
    # E': y^2 = prod (x + cc/dd[j]);  map p=(X,y) -> (cc/(X-X0), cc*y/(X-X0)^2)
    gp('ee = vector(3, j, -cc/dd[j]); A2 = -(ee[1]+ee[2]+ee[3]); A4 = ee[1]*ee[2]+ee[1]*ee[3]+ee[2]*ee[3]; A6 = -ee[1]*ee[2]*ee[3]')
    gp('pp = A4 - A2^2/3; qq = 2*A2^3/27 - A2*A4/3 + A6')
    gp('P16 = r^16-72*r^14*s^2+124*r^12*s^4-888*r^10*s^6+1926*r^8*s^8-888*r^6*s^10+124*r^4*s^12-72*r^2*s^14+s^16')
    gp('R16 = r^16+120*r^14*s^2+508*r^12*s^4-1080*r^10*s^6+1158*r^8*s^8-1080*r^6*s^10+508*r^4*s^12+120*r^2*s^14+s^16')
    gp('MA = -108*P16*(a*b)^2; MB = 432*(a*b)^5*R16; M = ellinit([0,0,0,MA,MB]*one)')
    # mu^2 = MB pp/(MA qq); need MA = mu^4 pp, MB = mu^6 qq
    gp('m2 = MB*pp/(MA*qq)')
    ok = gp('m2^2*pp == MA*one && m2^3*qq == MB*one')
    return bool(ok)
def sqrtK(z):
    """square root in Q(i)(t) of z = A + B w (A, B in Q(t)), or None."""
    gp(f'zA = polcoef(lift({z}), 0, w); zB = polcoef(lift({z}), 1, w)')
    if not gp('issquare(zA^2 + zB^2, &nq)'): return None
    for sg in (1, -1):
        gp(f'za2 = (zA + ({sg})*nq)/2')
        if gp('za2 == 0'):
            if gp('issquare(-zA, &bq)'): return gp('bq*ii')
            continue
        if gp('issquare(za2, &aq)'):
            return gp('aq + zB/(2*aq)*ii')
    return None
def maps():
    mu = sqrtK(gp('m2'))
    assert mu is not None, 'mu not in K(t)'

    gp(f'mu = {mu}'); assert gp('mu^2 == m2')
    # E' -> M: x_M = mu^2 (x + A2/3), y_M = mu^3 y ; inverse
    gp('toM(Q) = if(#Q == 1, [0], [mu^2*(Q[1] + A2/3), mu^3*Q[2]])')
    gp('fromM(Q) = if(#Q == 1, [0], [Q[1]/mu^2 - A2/3, Q[2]/mu^3])')
    gp('phi(X, y) = [cc/(X - X0), cc*y/(X - X0)^2]')   # p -> [p - W1] on E'
    gp('Xof(Q) = X0 + cc/Q[1]')                          # X-coordinate of the point p with [p - W1] = Q (E' coords)
    gp('Ep = ellinit([0, A2, 0, A4, A6]*one)')
    assert gp('ellisoncurve(Ep, phi(1, 1))')
    assert gp('ellisoncurve(M, toM(phi(1, 1)))')
    gp('H = toM(ellneg(Ep, phi(1, 1))); PM = toM(elladd(Ep, phi(1, -1), ellneg(Ep, phi(1, 1))))')
    gp('TT = [[0], toM([ee[1], 0]), toM([ee[2], 0]), toM([ee[3], 0])]')
    gp('Gp = [24*(r^4+s^4)*(a*b)^2, 108*(r^2-s^2)*NN^4*(a*b)^2]*one')
    gp('Gm = [-12*(a*b)^2*(r^4+6*r^2*s^2+s^4), ii*216*r*s*NN^4*(a*b)^2]*one')
    return mu
