# Written with Claude (an AI model). Which kinds of bad primes do the work in the criterion: kernel of the A-system with
# conditions at primes of (i) s1 s2, (ii) s1 s2 N, (iii) s1 s2 N W; B-system with (i) N, (ii) N ab, (iii) N ab W.
import sys
from math import gcd
sys.dont_write_bytecode = True
sys.path.insert(0, '.')
import lawcrit as L
R0, R1 = int(sys.argv[1]), int(sys.argv[2])
cnt = dict(n=0, A1=0, A2=0, A3=0, B1=0, B2=0, B3=0)
for r in range(R0, R1 + 1):
    for s in range(1, r):
        if gcd(r, s) != 1 or (r - s) % 2 == 0: continue
        s1, s2 = r*r - s*s, 2*r*s; a, b = s1 + s2, s1 - s2; N = r*r + s*s
        P = lambda n: L.primes_of(n)
        Ps, Pab, PN, PW = sorted(set(P(s1) + [q for q in P(s2) if q > 2])), P(a*b), P(N), P(L.octic(s1, s2))
        one = lambda S: sorted(p for p in set(S) if p % 4 == 1)
        uA = Pab; uB = sorted(q for q in Ps if q % 8 in (1, 7))
        cnt['n'] += 1
        cnt['A1'] += L.kernel_dim(uA, one(Ps))[0] == 0
        cnt['A2'] += L.kernel_dim(uA, one(Ps + PN))[0] == 0
        cnt['A3'] += L.kernel_dim(uA, one(Ps + PN + PW))[0] == 0
        cnt['B1'] += L.kernel_dim(uB, one(PN))[0] == 0
        cnt['B2'] += L.kernel_dim(uB, one(PN + Pab))[0] == 0
        cnt['B3'] += L.kernel_dim(uB, one(PN + Pab + PW))[0] == 0
print(f'r in [{R0},{R1}]', cnt)
