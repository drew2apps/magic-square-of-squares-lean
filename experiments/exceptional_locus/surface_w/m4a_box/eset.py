# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# eset: the exceptional set E of the reduction, per fibre, exactly: points x of Y_AD = C_A x_{P1} C_D with
# psi_A(x) = +- psi_D(x) + T (T in M(K)[2]); at a real point psi_D = conj psi_A, so these are exactly the real points
# with psi_A in the plus- or minus-eigenspace (alpha1 = 0 or beta1 = 0 mod torsion). Eliminate y_A, y_D from
# x(psi_A) = x(psi_D + T); report the K-roots X with N(X) = 1 and whether they lift to real points of Z / W.
# Written with Claude (an AI model), agent B3BOX, 23 Dec 2026. Tier D (exact PARI over Q(i)(u)).
import sys, time; sys.path.insert(0, '.')
from b3lib import *
gp('YA = varhigher("YA"); YD = varhigher("YD")')
def run(R, S):
    t0 = time.time()
    setup(R, S)
    for n in 'AD': piece(n); assert iso_to_M(n)
    torsK()
    gp('yA = Mod(YA, YA^2 - h_A); yD = Mod(YD, YD^2 - h_D)')
    gp('sA = toM_A(ellsub(E_A, ellmul(E_A, fwd_A(u, yA), 2), P_A)); sD = toM_D(ellsub(E_D, ellmul(E_D, fwd_D(u, yD), 2), P_D))')
    gp('xA = lift(sA[1]); a0 = polcoef(xA, 0, YA); a1 = polcoef(xA, 1, YA)')
    out = []
    for k in range(int(gp('#TT'))):
        gp(f'sDT = elladd(MKg, sD, TT[{k+1}]); xD = lift(sDT[1]); d0 = polcoef(xD, 0, YD); d1 = polcoef(xD, 1, YD)')
        # a0 + a1 yA = d0 + d1 yD  ->  (a0 - d0 + a1 yA)^2 = d1^2 hD -> e0 + e1 yA = 0 -> e0^2 = e1^2 hA
        gp('e0 = (a0 - d0)^2 + a1^2*h_A - d1^2*h_D; e1 = 2*a1*(a0 - d0); F = numerator(e0^2 - e1^2*h_A)')
        deg = int(gp('poldegree(F, u)'))
        gp('Fl = lift(F); rts = nfroots(KK, Fl)')
        roots = [gp(f'Mod(rts[{j+1}], w^2+1)') for j in range(int(gp('#rts')))]
        for z in roots:
            X = gp(f'1 + {z}')
            if gp.norm(X) == 1: out.append((k, str(gp.lift(X))))
        print(R, S, 'T', k, 'deg', deg, 'K-roots', len(roots), 'with N(X)=1:', [o for o in out if o[0] == k], round(time.time()-t0, 1), 's', flush=True)
    return out
if __name__ == '__main__':
    for f in sys.argv[1].split(','):
        R, S = map(int, f.split('+')); run(R, S)
