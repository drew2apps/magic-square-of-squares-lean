# Written by an AI model (Claude); not read by a person. Lists ratios m:n (coprime, opposite parity):
# all with m <= A, plus those with m <= B passing odd5 and the mod-p classes. Prints "m n f" (f=1 if it passes).
import sys, math, collections
from sympy import factorint
cls=collections.defaultdict(set)
for line in open(sys.argv[1]):
    p,r=line.split()[:2]; cls[int(p)].add(int(r))
def odd5(N): return any(p%8==5 and k%2 for p,k in factorint(N).items())
def inclass(m,n): return any(n%p and (m*pow(n,-1,p))%p in rs for p,rs in cls.items())
A,B=int(sys.argv[2]),int(sys.argv[3])
for m in range(2,B+1):
  for n in range(1,m):
    if math.gcd(m,n)!=1 or (m-n)%2==0: continue
    f = 0 if (odd5(m*m+n*n) or inclass(m,n)) else 1
    if f or m<=A: print(m,n,f)
