# Written with Claude (an AI model). Distinct values of 8Psi_c over all cubic H-points (d = e0), to pick
# independent test points (points related by automorphisms of Y give the same |values|).
import cypari2, sys
pari = cypari2.Pari(); pari.allocatemem(1400*10**6); pari('default(realprecision,60)')
pari('read("killtest.gp")')
r, s, e0 = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
pari(f'P=hpoints({r},{s})'); n = int(pari('#P')); vals = {}
for k in range(1, n+1):
    v = pari(f'psid({r},{s},{e0},P[{k}][1],P[{k}][2])')
    if 'split' in str(v[2]): continue
    key = (round(abs(float(v[0])), 9), round(abs(float(v[1])), 9))
    vals.setdefault(key, []).append(k)
for kk, ks in vals.items(): print(r, s, kk, ks, flush=True)
