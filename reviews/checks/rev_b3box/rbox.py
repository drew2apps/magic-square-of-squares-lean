# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); a program of the review rev_b3box. INT094 added this line and made the machine paths relative; nothing else changed.
# rbox: reviewer's own uniform exact box over Q(i)(t) on a random subset of (alpha, beta, T); own model (origin W1).
# psi_A = 2 Q with Q = a G+ + m H + T (my normalisation: P_M = G+ - G-'), so psi_A = (2a+m) G+ - m G-'.
import sys, time, random, json; sys.path.insert(0, '.')
from rb import *
setup(); maps()
seed, ncase, KB = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(seed)
pairs = [(al, be) for al in range(-KB, KB+1) for be in range(-KB, KB+1) if (al-be) % 2 == 0]
force = [(7, 7), (7, -7), (1, 7), (7, 1), (-7, 3), (0, 6), (6, 0), (1, 1), (1, -1), (-1, 1)] if KB >= 7 else []
sel = force + random.sample([p for p in pairs if p not in force], ncase)
t0 = time.time()
for (al, bp) in sel:
    m = -bp; a = (al - m)//2
    for k in range(1, 5):
        Q = gp(f'elladd(M, elladd(M, ellmul(M, Gp, {a}), ellmul(M, H, {m})), TT[{k}])')
        if len(Q) == 1: print(json.dumps(dict(al=al, be=bp, T=k, X='oo'))); continue
        gp(f'Qe = fromM({Q})')
        if gp('Qe[1] == 0'): print(json.dumps(dict(al=al, be=bp, T=k, X='W1'))); continue
        gp('XXv = Xof(Qe); xa = polcoef(lift(XXv), 0, w); xb = polcoef(lift(XXv), 1, w); nm = numerator(xa^2 + xb^2 - 1)')
        if gp('nm == 0'):
            print(json.dumps(dict(al=al, be=bp, T=k, ident=True, X=str(gp('lift(XXv)'))))); continue
        f = gp('factor(nm)')
        rts = [str(gp(f'-polcoef({f[0][j]}, 0)/polcoef({f[0][j]}, 1)')) for j in range(len(f[0])) if int(gp.poldegree(f[0][j])) == 1]
        print(json.dumps(dict(al=al, be=bp, T=k, deg=int(gp('poldegree(nm)')), roots=rts, sec=round(time.time()-t0, 1))), flush=True)
print('done', round(time.time()-t0, 1))
