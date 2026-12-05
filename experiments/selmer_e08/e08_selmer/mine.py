# Written by an AI model (Claude); not read by a person.
import random,sys,itertools,pickle
sys.path.insert(0,'.')
from sel08 import *
from math import gcd
from tab import spanset
rng=random.Random(11); rows=[]
cnt=0
while cnt<1500:
    m=rng.randint(2,4000);n=rng.randint(1,m-1)
    if gcd(m,n)!=1 or (m-n)%2==0: continue
    cnt+=1
    a=m*m-n*n;b=m*m+n*n;c=2*m*n;A,B=a*a,b*b
    Q={'m':m,'n':n,'m-n':m-n,'m+n':m+n,'b':b}
    for p in factorint(a*b*c):
        if p==2: continue
        W=frozenset(spanset(local_image(A,B,p,2,rng)))
        where=[k for k,v in Q.items() if v%p==0][0]
        val=vp(Q[where],p)
        feat={'p8':p%8,'v':val%2,'v4':val}
        for k,v in Q.items():
            u=v//p**vp(v,p); feat[k]=leg(u,p)
        rows.append((where,feat,W))
pickle.dump(rows,open('rows.pkl','wb'))
print(len(rows))
