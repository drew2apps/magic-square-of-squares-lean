# Written with Claude (an AI model). Tier D. push2_aprime step 4: the factor Res E_F of the e = 1 curve is
# E_m x E_m with m = s1 s2 (NOT 2 s1 s2; checked by a_p in the session log).  For tau in T' (r <= RMAX):
#   rank E_m(Q) (ellrank bounds), torsion of E^+ : y^2 = x^3 + 4 m^2 x over Q(i) (PARI elltors over nf),
#   and the list D(Q(i)) of small points found on D: y^2 = s1^2 u^4 - s2^2 v^4 (sanity).
# Theorem 1 (session log): if rank E_m(Q) = 0 and E^+(Q(i))_tors has order 4, then (*) has no solution sigma != 0.
import sys, json
from math import gcd
sys.dont_write_bytecode = True
import cypari2
pari = cypari2.Pari(); pari.allocatemem(1500 * 10**6)
sys.path.insert(0, '.')
from step2_tprime_ranks import in_Tprime
K = pari.nfinit(pari('t^2+1'))
def run(r, s):
    s1, s2 = r*r - s*s, 2*r*s; m = s1*s2
    Em = pari.ellminimalmodel(pari.ellinit([0, 0, 0, -m*m, 0]))
    R = pari.ellrank(Em)
    Ep = pari.ellinit([0, 0, 0, 4*m*m, 0], K)
    tor = int(pari.elltors(Ep)[0])
    return [int(R[0]), int(R[1])], tor
if __name__ == '__main__':
    RMAX = int(sys.argv[1]); allfib = len(sys.argv) > 3 and sys.argv[3] == 'all'
    out = {}
    cnt = dict(T=0, rank0=0, undecided=0)
    for r in range(2, RMAX + 1):
        for s in range(1, r):
            if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
            ok = in_Tprime(r, s)[0]
            if not ok and not allfib: continue
            R, tor = run(r, s)
            out[f'{r},{s}'] = dict(T=ok, rankEm=R, torsQi=tor)
            if ok:
                cnt['T'] += 1; cnt['rank0'] += R[1] == 0; cnt['undecided'] += R[0] != R[1]
                print((r, s), 'm=s1s2', (r*r - s*s)*2*r*s, 'rank E_m', R, 'tors E+(Q(i))', tor, flush=True)
    print(cnt)
    json.dump(out, open(sys.argv[2], 'w'))
