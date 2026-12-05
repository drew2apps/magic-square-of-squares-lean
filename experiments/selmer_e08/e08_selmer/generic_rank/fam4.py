# Written by an AI model (Claude); not read by a person. Families (p, 2^k) and (2^k p, 1), p and m^2+n^2 prime.
import sys, collections, math
sys.path.insert(0, sys.argv[1]); from selm import seldim
from sympy import isprime, primerange, factorint
for name,f in [('(p,4)',lambda p:(p,4)),('(p,8)',lambda p:(p,8)),('(p,16)',lambda p:(p,16)),('(4p,1)',lambda p:(4*p,1)),('(8p,1)',lambda p:(8*p,1)),('(p,4) b any',None)]:
    c=collections.Counter()
    for p in primerange(5,20000):
        if f is None:
            m,n=p,4
        else:
            m,n=f(p)
            if not isprime(m*m+n*n): continue
        if math.gcd(m,n)!=1: continue
        b=m*m+n*n
        if any(q%8==5 and k%2 for q,k in factorint(b).items()): continue
        c[seldim(*(max(m,n),min(m,n)))]+=1
    print(name, sorted(c.items()))
