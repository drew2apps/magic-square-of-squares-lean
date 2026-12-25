# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# efast: the E-type real points per fibre, fast: rational th with X = (1+i th)/(1-i th) (and X = -1) such that
# x(psi_A) is in Q (T = O) or |x(psi_A) - e0|^2 = f'(e0) (T = T0). Then: is X on C_A(K), C_B(K)? Reviewer's own code.
import sys, time, json; sys.path.insert(0, '.')
from rb import *
from math import gcd
gp('th'); gp('KQ = nfinit(y^2+1)')
def issqK(z):
    z = gp(f'subst(lift({z}), w, y)')
    if gp(f'{z} == 0'): return True
    return int(gp(f'#nfroots(KQ, x^2 - ({z}))')) > 0
def fibre(R, S):
    assert setup(str(R), str(S)); maps()
    gp('Xr = (1 + ii*th)/(1 - ii*th); xp = cc/(Xr - X0); b2 = 4*A2; b4 = 2*A4; b6 = 4*A6; b8 = 4*A2*A6 - A4^2')
    gp('dup(z) = (z^4 - b4*z^2 - 2*b6*z - b8)/(4*z^3 + b2*z^2 + 2*b4*z + b6)')
    gp('F = mu^2*(dup(xp) + A2/3); FA = polcoef(lift(F), 0, w); FB = polcoef(lift(F), 1, w)')
    k0 = [k for k in (2, 3, 4) if gp(f'polcoef(lift(TT[{k}][1]), 1, w) == 0')]
    assert len(k0) == 1
    gp(f'e0 = polcoef(lift(TT[{k0[0]}][1]), 0, w); fp = 3*e0^2 + MA')
    gp('CO = numerator(FB); CT = numerator((FA - e0)^2 + FB^2 - fp)')
    out = []
    for nm, T in (('CO', 'O'), ('CT', 'T0')):
        if gp(f'{nm} == 0'): out.append(dict(T=T, ident=True)); continue
        f = gp(f'factor({nm})')
        for j in range(len(f[0])):
            p = f[0][j]
            if int(gp.poldegree(p)) != 1: continue
            th = gp(f'-polcoef({p}, 0)/polcoef({p}, 1)')
            out.append(dict(T=T, th=str(th), deg=int(gp(f'poldegree({nm})'))))
        # th = oo  <=>  X = -1 : leading behaviour; test directly
    # X = -1 directly
    gp('Xm = -1; xpm = cc/(Xm - X0); Fm = mu^2*(dup(xpm) + A2/3)')
    if gp('polcoef(lift(Fm), 1, w) == 0'): out.append(dict(T='O', th='oo'))
    if gp('(polcoef(lift(Fm),0,w) - e0)^2 + polcoef(lift(Fm),1,w)^2 == fp'): out.append(dict(T='T0', th='oo'))
    tau = gp(f'({R} + {S}*ii)'); known = {'i': gp('ii'), '-i': gp('-ii'), 'tb/t^2': gp(f'(conj_tau/{tau})^2'.replace('conj_tau', f'({R} - {S}*ii)')),
             '-(t/tb)^2': gp(f'-({tau}/({R} - {S}*ii))^2'), '-1': gp('-1*one')}
    for d in out:
        if d.get('ident'): continue
        X = gp('-1*one') if d['th'] == 'oo' else gp(f'(1 + ii*{d["th"]})/(1 - ii*{d["th"]})')
        d['X'] = str(gp.lift(X)); d['known'] = [k for k, v in known.items() if gp(f'{X} == {v}')]
        d['onA'] = issqK(gp(f'gA({X})/gA(1)'))
        gp('LB = [LA[1], LA[2], [(1+ii)*(-ii*a), (1+ii)*b]*one, [(1-ii)*(ii*b), (1-ii)*a]*one]')
        d['onB'] = issqK(gp(f'prod(k=1,4, LB[k][1] + LB[k][2]*{X})/prod(k=1,4, LB[k][1] + LB[k][2])'))
    return out
if __name__ == '__main__':
    rmax, lim = int(sys.argv[1]), float(sys.argv[2]); rmin = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    t0 = time.time()
    for R in range(rmin, rmax + 1):
        for S in range(1, R):
            if gcd(R, S) != 1 or (R - S) % 2 == 0: continue
            if time.time() - t0 > lim: print('TIME'); sys.exit()
            try: o = fibre(R, S)
            except Exception as e: print(json.dumps(dict(r=R, s=S, err=str(e)[:150]))); continue
            print(json.dumps(dict(r=R, s=S, E=o)), flush=True)
