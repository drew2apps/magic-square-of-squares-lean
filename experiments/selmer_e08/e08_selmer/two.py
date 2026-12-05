# Written by an AI model (Claude); not read by a person.
import random,sys,itertools
sys.path.insert(0,'.')
from sel08 import *
from math import gcd
from tab import spanset
rng=random.Random(7); d={}
def fmt2(W):
    out=[]
    for w in sorted(W):
        b=format(w,'06b')
        def g(s): 
            t=('2' if s[0]=='1' else '')+('-1' if s[1]=='1' else '')+('5' if s[2]=='1' else '')
            return t or '1'
        out.append('(%s,%s)'%(g(b[:3]),g(b[3:])))
    return ' '.join(out)
cnt=0
while cnt<600:
    m=rng.randint(2,5000);n=rng.randint(1,m-1)
    if gcd(m,n)!=1 or (m-n)%2==0: continue
    cnt+=1
    a=m*m-n*n;b=m*m+n*n;A,B=a*a,b*b
    W=frozenset(spanset(local_image(A,B,2,3,rng)))
    e=m if m%2==0 else n; o=n if m%2==0 else m
    key=('m even' if m%2==0 else 'n even', min(vp(e,2),4), o%8)
    d.setdefault(key,set()).add(W)
for k in sorted(d):
    print(k,len(d[k]),[fmt2(W) for W in d[k]])
