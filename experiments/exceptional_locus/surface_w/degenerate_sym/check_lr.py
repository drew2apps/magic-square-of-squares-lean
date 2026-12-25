# Written with Claude (an AI model). Tier D. Numerical checks of Lemma R_r and Lemma LR (c0sym).
import sys, math, cmath
sys.path.insert(0, '.')
import geval_hp as G
import largerho as L
r = 0.25
for rho in (0.85, 0.891125, 0.95, 0.99, 0.999):
    R = G.Rho(rho); b = L.bounds(rho, r)
    for c, cn in ((1, '1'), (1j, 'i')):
        # max of F = f + 4 log+|t| on |t| = r and of f_r over the plane (f_r = F - 2log max(r,|t|) - 2 log max(1/r,|t|))
        Fc = -1e9
        for k in range(360):
            t = r*cmath.exp(1j*2*math.pi*(k + 0.5)/360)
            for sh in (1, -1):
                f, fi, s = R.fs(t, c, 1, sh); Fc = max(Fc, f, fi)
        fr_plane = -1e9
        for i in range(-30, 31):
            rad = math.exp(i*0.1)
            for k in range(48):
                t = rad*cmath.exp(1j*2*math.pi*(k + 0.31)/48)
                if abs(abs(t**4) - 1) < 1e-3: continue
                for sh in (1, -1):
                    f, fi, s = R.fs(t, c, 1, sh)
                    phi = 2*math.log(max(r, abs(t))) + 2*math.log(max(1/r, abs(t))) - 4*math.log(max(1, abs(t)))
                    fr_plane = max(fr_plane, f - phi, fi - phi)
        s0 = R.fs(1e-8, c, 1, 1)[2]
        Bnum = 2*Fc - s0 + 4*math.log(1/r)
        print('rho=%.6f c=%s: max_{|t|=r} F = %.4f, max over plane of f_r = %.4f (<= ?), B_r numeric (K_W=0) = %.4f <= Lemma LR bound %.4f'
              % (rho, cn, Fc, fr_plane, Bnum, float(b[cn].upper())))
