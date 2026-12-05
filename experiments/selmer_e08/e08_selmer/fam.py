# Written by an AI model (Claude); not read by a person.
# Family: {m,n} = {p^e, 2^k}, p odd prime, b = m^2+n^2 prime, m^2-n^2 with <=1 prime = 1 mod 4.
import sys; sys.path.insert(0,'.')
from selm import seldim
from sympy import isprime, factorint, primerange
from collections import defaultdict, Counter
res=defaultdict(Counter); ex={}
for p in primerange(3,60000):
    for k in range(0,8):
        m,n=p,2**k
        if m<n: m,n=n,m
        b=m*m+n*n
        if not isprime(b): continue
        fa=factorint(abs(m*m-n*n))
        s1=[s for s in fa if s%4==1]
        if len(s1)>1: continue
        key=(p%8, k if k<3 else ('even' if k%2==0 else 'odd'), 'm>n' if m==p else 'm<n', tuple(s%8 for s in s1), b%8 if True else None, b%16)
        d=seldim(m,n); res[key][d]+=1; ex.setdefault((key,d),(m,n))
for k in sorted(res,key=str): print(k,dict(res[k]))
