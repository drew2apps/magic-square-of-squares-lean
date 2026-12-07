# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
# PARI consistency: ellrank's s (rank of Sha[2]/2Sha[4], from PARI's own Cassels pairing) on family ratios;
# expect s >= 2 when s_par = 4 mod 8 (Theorem B gives <c, s0> = -1, so c is not in the image of S^4).
import sys, math, cypari2
pari = cypari2.Pari(); pari.allocatemem(4 * 10**9)
lo, hi = int(sys.argv[1]), int(sys.argv[2])
def Ep(m, n):
    b = m*m + n*n; e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    a2 = -(e[0]+e[1]+e[2]); a4 = e[0]*e[1]+e[0]*e[2]+e[1]*e[2]; a6 = -e[0]*e[1]*e[2]
    return pari.ellminimalmodel(pari.ellinit([0, a2, 0, a4, a6]))
cnt = {'pred-1': 0, 'pred+1': 0, 'bad': []}
svals = {}
for m in range(lo, hi, 2):
    for n in range(1, m, 2):
        if math.gcd(m, n) != 1: continue
        N = (m*m + n*n)//2
        if math.isqrt(N)**2 == N: continue
        if not all(int(p) % 8 == 1 for p in pari.factor(N)[0]): continue
        r, s = (m+n)//2, (m-n)//2
        if r % 2 == 0: r, s = s, r
        pred = -1 if s % 8 == 4 else 1
        E = Ep(m, n); rk = pari.ellrank(E)
        sv = int(rk[2])
        key = 'pred-1' if pred == -1 else 'pred+1'
        cnt[key] += 1
        svals.setdefault(key, {}).setdefault(sv, 0); svals[key][sv] += 1
        if pred == -1 and sv < 2: cnt['bad'].append((m, n))
        print(m, n, N, pred, [int(x) for x in rk[:3]], flush=True)
print('SUMMARY', lo, hi, cnt, svals)
