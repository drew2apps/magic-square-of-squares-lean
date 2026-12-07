# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# Analytic order of Sha (BSD, rank 0) on small family members; expect 4 | Sha_an when s = 4 mod 8.
import sys, math, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9); pari.set_real_precision(38)
mmax = int(sys.argv[1]); Nmax = float(sys.argv[2])
def Ep(m, n):
    b = m*m + n*n; e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    a2 = -(e[0]+e[1]+e[2]); a4 = e[0]*e[1]+e[0]*e[2]+e[1]*e[2]; a6 = -e[0]*e[1]*e[2]
    return pari.ellminimalmodel(pari.ellinit([0, a2, 0, a4, a6]))
for m in range(3, mmax, 2):
    for n in range(1, m, 2):
        if math.gcd(m, n) != 1: continue
        N = (m*m + n*n)//2
        if math.isqrt(N)**2 == N or not all(int(p) % 8 == 1 for p in pari.factor(N)[0]): continue
        r, s = (m+n)//2, (m-n)//2
        if r % 2 == 0: r, s = s, r
        E = Ep(m, n); cond = int(pari.ellglobalred(E)[0])
        rk = pari.ellrank(E)
        if cond > Nmax:
            print(m, n, 'N', N, 's mod 8', s % 8, 'conductor', cond, 'skipped (too large)', [int(x) for x in rk[:3]], flush=True); continue
        t0 = time.time()
        L1 = pari.lfun(E, 1)
        bsd = pari.ellbsd(E)
        sha = L1 / bsd
        print(m, n, 'N', N, 's mod 8', s % 8, 'conductor', cond, 'ellrank', [int(x) for x in rk[:3]],
              'L(E,1)', pari.round(L1 * 10**6) / 10**6 if True else L1, 'Sha_an', sha, round(time.time()-t0, 1), 's', flush=True)
