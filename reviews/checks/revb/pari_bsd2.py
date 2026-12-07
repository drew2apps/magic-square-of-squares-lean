# Written with Claude (an AI model): a program of the separate AI review REV-B, 6 December 2026 (UTC), of the forced-class
# research rounds r27-r28; copied by INT31 (release 0.9.1) with its paths changed to the script's own folder. Not checked by a person.
import sys, math, time, cypari2
pari = cypari2.Pari(); pari.allocatemem(6 * 10**9); pari.set_real_precision(19)
def Ep(m, n):
    b = m*m + n*n; e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
    a2 = -(e[0]+e[1]+e[2]); a4 = e[0]*e[1]+e[0]*e[2]+e[1]*e[2]; a6 = -e[0]*e[1]*e[2]
    return pari.ellminimalmodel(pari.ellinit([0, a2, 0, a4, a6]))
for t in sys.argv[1:]:
    m, n = map(int, t.split(':'))
    E = Ep(m, n); t0 = time.time()
    cond = int(pari.ellglobalred(E)[0])
    L1 = pari.lfun(E, 1); sha = L1 / pari.ellbsd(E)
    r, s = (m+n)//2, (m-n)//2
    if r % 2 == 0: r, s = s, r
    print(m, n, 's mod 8', s % 8, 'conductor', cond, 'Sha_an', sha, round(time.time()-t0, 1), 's', flush=True)
