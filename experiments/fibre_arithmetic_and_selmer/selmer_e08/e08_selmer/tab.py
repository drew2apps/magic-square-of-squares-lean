# Written by an AI model (Claude); not read by a person.
import random,sys
sys.path.insert(0,'.')
from sel08 import *
from math import gcd
def span(vs):
    d,b=rank2([list(v) for v in vs]); return d,set(b)
def spanset(vs):
    # full set of span as ints
    _,b=rank2([list(v) for v in vs]); S={0}
    for x in b: S|={s^x for s in S}
    return S
if __name__=="__main__":
    rng=random.Random(3); out={}
    cnt=0
    while cnt<400:
        m=rng.randint(2,3000);n=rng.randint(1,m-1)
        if gcd(m,n)!=1 or (m-n)%2==0: continue
        cnt+=1
        a=m*m-n*n;b=m*m+n*n;c=2*m*n;A,B=a*a,b*b
        for p in factorint(a*b*c):
            if p==2: continue
            W=spanset(local_image(A,B,p,2,rng))
            where=[nm for nm,v in (('m',m),('n',n),('m-n',m-n),('m+n',m+n),('b',b)) if v%p==0][0]
            val=vp([v for nm,v in (('m',m),('n',n),('m-n',m-n),('m+n',m+n),('b',b)) if nm==where][0],p)%2
            cand={'T':cls(1,1,p)+cls(-1,1,p),'R':cls(b,1,p)+cls(c,1,p)}
            if p%4==1:
                cand['R1']=cls(a*b,1,p)+cls(2*a,1,p)
            ci={k:int(''.join(map(str,v)),2) for k,v in cand.items()}
            S=spanset([cand[k] for k in cand])
            key=(where,val,p%8, 'W=span(cands)' if S==W else ('W>span' if S<W else 'other'))
            out[key]=out.get(key,0)+1
    for k in sorted(out): print(k,out[k])
    