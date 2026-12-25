# Written with Claude (an AI model) for this project. REVQ task 3: C4_d falsifier with PARI ellrank (no Cassels evaluator).
import random, math, time, sys
import cypari2; pari=cypari2.Pari(); pari.allocatemem(2*10**9)
from sympy import factorint
t0=time.time()
def quart(x,p): return 1 if pow(x%p,(p-1)//4,p)==1 else -1
def leg(x,p): return 1 if pow(x%p,(p-1)//2,p)==1 else -1
def sqf(x):
    s=-1 if x<0 else 1; r=1
    for p,e in factorint(abs(x)).items():
        if e%2: r*=p
    return s*r
def vec(t, primes):  # F2 vector of a triple of squarefree ints
    v=[]
    for x in t:
        v.append(1 if x<0 else 0)
        for p in primes: v.append(1 if x%p==0 else 0)
    return v
def inspan(target, gens):
    rows=[int(''.join(map(str,g)),2) for g in gens]
    basis=[]
    for r in rows:
        for b in basis: r=min(r,r^b)
        if r: basis.append(r)
    t=int(''.join(map(str,target)),2)
    for b in sorted(basis,reverse=True): t=min(t,t^b)
    # proper reduction: Gaussian elimination by leading bit
    return t==0
def inspan2(target,gens):
    n=len(target); M=[g[:] for g in gens]; piv=[]
    rows=[]
    for g in M:
        r=g[:]
        for (c,pr) in rows:
            if r[c]: r=[a^b for a,b in zip(r,pr)]
        c=next((i for i in range(n) if r[i]),None)
        if c is not None:
            rows=[(cc,[a^b for a,b in zip(pr,r)] if pr[c] else pr) for cc,pr in rows]
            rows.append((c,r))
    t=target[:]
    for c,pr in rows:
        if t[c]: t=[a^b for a,b in zip(t,pr)]
    return not any(t)
random.seed(7)
Ks=[17,41,97,113,73,89,1513,697]
res=dict(tested=0,pred_minus=0,minus_contra=0,plus=0,plus_A_in_image=0,skipped=0)
for k in Ks:
    ps=list(factorint(k))
    sols=[(a,b) for a in range(1,400) for b in range(1,400) if math.gcd(a,b)==1 and (a*a+b*b)%k==0 and math.isqrt((a*a+b*b)//k)**2==(a*a+b*b)//k and (a%2==1) and b%4==0]
    random.shuffle(sols)
    cnt=0
    for (s1,s2) in sols:
        if cnt>=6: break
        # d: squarefree, p∤d, (d/p)=1, (k/q)=1 for odd q|d, q∤s1s2 ; take d from small primes and primes of s1s2
        cand=[q for q in factorint(s1*s2) if q!=2]+[3,5,7,11,13,19,23,29]
        for _ in range(4):
            sub=random.sample(cand,min(len(cand),random.randint(0,2)))
            d=random.choice([1,-1,2,-2])*math.prod(set(sub))
            d=sqf(d)
            if any(d%p==0 for p in ps): continue
            if not all(leg(d,p)==1 for p in ps): continue
            if not all(leg(k,q)==1 for q in factorint(abs(d)) if q!=2 and (s1*s2)%q): continue
            m=d*s1*s2*k
            E=pari.ellinit([0,0,0,-m*m,0])
            try:
                r=pari.ellrank(E)
            except Exception as e:
                res['skipped']+=1; continue
            pts=[ [int(pari.numerator(P[0]))*1, P] for P in r[3]]
            primes=sorted(set(list(factorint(abs(m)))+[2]))
            gens=[]
            # torsion images
            for t in [(-1,-m,m),(m,2*m*m,2*m),(-m,-2*m,2*m*m)]:
                gens.append(vec(tuple(sqf(x) for x in t),primes))
            okp=True
            for P in r[3]:
                x=pari.Fraction if False else P[0]
                xn=int(pari.numerator(x)); xd=int(pari.denominator(x))
                trip=[xn*xd, (xn-m*xd)*xd, (xn+m*xd)*xd]
                if 0 in trip: okp=False; break
                sq=[sqf(t) for t in trip]
                if any(abs(s)>1 and any(abs(s)%p==0 for p in factorint(abs(s)) if p not in primes) for s in sq):
                    okp=False;break
                gens.append(vec(tuple(sq),primes))
            if not okp: res['skipped']+=1; continue
            A=vec((1,sqf(k),sqf(k)),primes)
            Ain=inspan2(A,gens)
            pair=math.prod(quart(2*d,p) for p in ps)
            res['tested']+=1; cnt+=1
            if pair==-1:
                res['pred_minus']+=1
                if Ain: res['minus_contra']+=1; print('CONTRADICTION',k,s1,s2,d,r)
            else:
                res['plus']+=1; res['plus_A_in_image']+=int(Ain)
            print(k,(s1,s2),'d',d,'pair',pair,'rank bounds',int(r[0]),int(r[1]),'A in delta(E(Q))',Ain,flush=True)
print(res,'%.1fs'%(time.time()-t0))
