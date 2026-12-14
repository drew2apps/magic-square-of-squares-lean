# Written with Claude (an AI model). Tier D. Ranks of E_{n(tau)} (via ellrank on E_{core n}) for primitive tau, r <= RMAX.
import cypari2, math, json, sys
pari = cypari2.Pari(); pari.allocatemem(6*10**8)
RMAX = int(sys.argv[1]); RMIN = int(sys.argv[2]) if len(sys.argv) > 2 else 2
for r in range(RMIN, RMAX+1):
    for s in range(1, r):
        if (r - s) % 2 == 0 or math.gcd(r, s) != 1: continue
        s1, s2 = r*r - s*s, 2*r*s
        n = int(pari.core(abs(s1*s2*(s1*s1 - s2*s2))))
        E = pari.ellinit([0,0,0,-n*n,0])
        R = pari.ellrank(E, 2)
        print(json.dumps(dict(tau=[r, s], core_n=n, lo=int(R[0]), hi=int(R[1]),
                              pts=[[str(c) for c in p] for p in R[3]])), flush=True)
