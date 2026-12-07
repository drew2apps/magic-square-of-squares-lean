# Written with Claude (an AI model): a program of the separate AI review REV-L, 6 December 2026 (UTC), of the forced-class
# research rounds r30-r33; copied by INT31 (release 0.9.1), unchanged below these two lines. Not checked by a person.
# REV-L: PARI consistency. For ratios where the law predicts <c, s> = -1, Sha(E')[2] must be nonzero with the Cassels
# pairing nontrivial, so ellrank's s (PARI's lower bound from its own Cassels pairing) should be >= 2.
import sys, json, cypari2
pari = cypari2.Pari(); pari.allocatemem(3*10**9)
out = open(sys.argv[1], 'w'); mmax = int(sys.argv[2])
for fn in sys.argv[3:]:
    for l in open(fn):
        r = json.loads(l)
        if 'pair' not in r or r['m'] >= mmax: continue
        m, n = r['m'], r['n']; b = m*m + n*n
        e = [-2*b*m*m*n*n, -2*b*m**4, -2*b*n**4]
        s1 = sum(e); s2 = e[0]*e[1] + e[0]*e[2] + e[1]*e[2]; s3 = e[0]*e[1]*e[2]
        E = pari.ellinit([0, -s1, 0, s2, -s3])
        try:
            R = pari.ellrank(E)
            row = {'g': r['g'], 'm': m, 'n': n, 'pair': r['pair'], 'r': int(R[0]), 'R': int(R[1]), 's': int(R[2])}
        except Exception as ex:
            row = {'g': r['g'], 'm': m, 'n': n, 'pair': r['pair'], 'err': str(ex)[:80]}
        out.write(json.dumps(row) + '\n'); out.flush()
