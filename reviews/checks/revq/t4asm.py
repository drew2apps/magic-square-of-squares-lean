# Written with Claude (an AI model) for this project. REVQ task 4: assembly S13 on admissible pi.
import itertools, random, math, time
from sympy import primerange
t0=time.time()
def gm(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def quart(x,p): return 1 if pow(x%p,(p-1)//4,p)==1 else -1
def gp(p):
    for a in range(1,int(p**.5)+1):
        b=math.isqrt(p-a*a)
        if b*b==p-a*a: return (a,b) if a%2 else (b,a)
P=[p for p in primerange(3,1500) if p%8==1]
def norm(z):
    for u in [(1,0),(0,1),(-1,0),(0,-1)]:
        w=gm(z,u)
        if w[0]%2 and w[1]%4==0: return w
def flag(pi): return ((pi[0]%8 in (3,5))+(pi[1]%8==4))%2
random.seed(2)
n=0;bad=0;bad2=0;ks=set()
for r in (1,2,3):
    combos=list(itertools.combinations(P,r)); random.shuffle(combos)
    for c in combos[:150]:
        for conj in itertools.product((1,-1),repeat=r):
            pi=(1,0)
            for p,s in zip(c,conj):
                a,b=gp(p); pi=gm(pi,(a,s*b))
            pi=norm(pi); k=math.prod(c)
            lhs=(flag(pi)+sum(p%16==9 for p in c))%2
            rhs=sum(quart(2,p)==-1 for p in c)%2
            n+=1; bad+=(lhs!=rhs); ks.add(k)
            # full total for random d with (d/p)=1
            for _ in range(3):
                d=random.choice([1,-1])*random.randint(1,10**6)
                if any(d%p==0 or pow(d%p,(p-1)//2,p)!=1 for p in c): continue
                tot=(lhs+sum(quart(d,p)==-1 for p in c))%2
                bad2+=(tot!=(math.prod(quart(2*d,p) for p in c)==-1))
print('admissible pi',n,'values of k',len(ks),'assembly mismatches',bad,'full-total mismatches',bad2,'%.1fs'%(time.time()-t0))
