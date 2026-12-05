# Written by an AI model (Claude); not read by a person.
# dim Sel2(E_08) on ratios passing Result 1b (5 mod 8 condition and the 484 mod-p classes), opposite parity.
import sys, math, collections
sys.path.insert(0, sys.argv[1]); from selm import seldim
from sympy import factorint
R=sys.argv[2]
cls=collections.defaultdict(set)
for line in open(R):
    p,r=line.split()[:2]; cls[int(p)].add(int(r))
def odd5(N): return any(p%8==5 and k%2 for p,k in factorint(N).items())
def inclass(m,n): return any(n%p and (m*pow(n,-1,p))%p in rs for p,rs in cls.items())
M=int(sys.argv[3]); cnt=collections.Counter(); two=[]
for m in range(2,M+1):
  for n in range(1,m):
    if math.gcd(m,n)!=1 or (m-n)%2==0: continue
    b=m*m+n*n
    if odd5(b) or inclass(m,n): continue
    d=seldim(m,n); cnt[d]+=1
    if d==2: two.append((m,n))
print(sorted(cnt.items())); print(len(two)); print(two[:80])
iss=lambda x: math.isqrt(x)**2==x
print('dim2 with b non-square:', [(m,n) for m,n in two if not iss(m*m+n*n)])
