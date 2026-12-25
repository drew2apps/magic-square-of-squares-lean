# Written with Claude (an AI model) for this project (wall_r3 MASTER agent, 23 December 2026; this line added by PACKW, the rest unchanged).
# MASTER's own recomputation of the joint fine-class test for e = 1 (written from the prose of rev_fc.md sections 1-2;
# no code of other agents read or run). Exact integers. Input: the list of fibres (data only).
import sys, itertools
def factor(n):
    f=[];p=2
    while p*p<=n:
        while n%p==0: f.append(p); n//=p
        p+=1 if p==2 else 2
    if n>1: f.append(n)
    return f
def chi(x,l):
    x%=l
    return 0 if x==0 else (1 if pow(x,(l-1)//2,l)==1 else -1)
PR=[l for l in range(5,1000,4) if all(l%q for q in range(2,int(l**.5)+1))]
def ach(r,s,l):
    s1,s2=(r*r-s*s)%l,(2*r*s)%l; a,b=(s1+s2)%l,(s1-s2)%l
    io=next(x for x in range(2,l) if (x*x+1)%l==0)
    out=set()
    for (u,v) in [(1,v) for v in range(l)]+[(0,1)]:
        t1,t2=(u*u-v*v)%l,(2*u*v)%l; A,B=(t1+t2)%l,(t1-t2)%l
        z1=(chi(a*t1+io*b*t2,l),chi(a*t1-io*b*t2,l)); z2=(chi(b*t1+io*a*t2,l),chi(b*t1-io*a*t2,l))
        if min(z1+z2)<0: continue
        z3=(chi(A*s1+io*B*s2,l),chi(A*s1-io*B*s2,l)); z4=(chi(B*s1+io*A*s2,l),chi(B*s1-io*A*s2,l))
        def feas(c):
            nz=set(x for x in c if x!=0)
            return [1,-1] if not nz else (list(nz) if len(nz)==1 else [])
        for e3 in feas(z3):
            for e4 in feas(z4): out.add((e3,e4))
    return out
tot=0; worst=0
for line in open(sys.argv[1]):
    if not line.strip() or line[0]=='#': continue
    r,s=map(int,line.split()[:2])
    primes=sorted(set(p for n in (r,s,r-s,r+s) for p in factor(n) if p%8 in (1,7)))
    if len(sys.argv)>2 and sys.argv[2]=='all': primes=sorted(set(p for n in (r,s,r-s,r+s) for p in factor(n) if p!=2))
    A={l:ach(r,s,l) for l in PR}
    surv=0; Lmin=0
    for assign in itertools.product((0,1,2),repeat=len(primes)):
        d3=[p for p,x in zip(primes,assign) if x==1]; d4=[p for p,x in zip(primes,assign) if x==2]
        killed=None
        for l in PR:
            if any(p==l for p in d3+d4): continue
            c3=1
            for p in d3: c3*=chi(p,l)
            c4=1
            for p in d4: c4*=chi(p,l)
            if (c3,c4) not in A[l]: killed=l; break
        if killed is None: surv+=1
        else: Lmin=max(Lmin,killed)
    tot+=surv; worst=max(worst,Lmin)
    print(r,s,"primes",primes,"pairs",3**len(primes),"survivors",surv,"Lmin",Lmin)
print("TOTAL surviving pairs:",tot,"; largest Lmin:",worst)
