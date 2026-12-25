# Written with Claude (an AI model) for this project. Tests the reviewer's READING of the Lean definitions, not Lean.
import itertools, random
def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def sc(k,a): return (k*a[0],k*a[1])
def cj(a): return (a[0],-a[1])
def pw(a,n):
    r=(1,0)
    for _ in range(n): r=mul(r,a)
    return r
def bk(p,k): return pw(p,4) if k==1 else (pw(cj(p),4) if k==-1 else mul(pw(p,2),pw(cj(p),2)))
def prod(l):
    r=(1,0)
    for x in l: r=mul(r,x)
    return r
def col(P,K,a): return prod([bk(P[i],K[i][a]) for i in range(3)])
def step(P,K,a): return col(P,K,a)[1]
def W(P,K,j,a): return prod([bk(P[i],K[i][a]) for i in range(3) if i!=j])
def V(P,K,j,a): return prod([bk(P[i],-K[j][a]*K[i][a]) for i in range(3) if i!=j])
twoI=(0,2)
def dvd(d,x):  # d | x in Z[i]
    n=d[0]**2+d[1]**2; q=mul(x,cj(d)); return q[0]%n==0 and q[1]%n==0
def phi(P,K,j,cols,ls): 
    r=(0,0)
    for a,l in zip(cols,ls): r=add(r, mul(sc(-l*K[j][a],(1,0)), V(P,K,j,a)))
    return r
def acol(P,K,j,a): c=col(P,K,a); return c if K[j][a]==-1 else sc(-1,cj(c))
ok=0; bad=[]
def check(P,K,tag):
    global ok
    for j in range(3):
        pj=P[j]
        for a in range(4):
            e=K[j][a]
            if e in (1,-1):
                lhs=sc(step(P,K,a),twoI); rhs=sc(-e,sub(mul(pw(cj(pj),4),V(P,K,j,a)),mul(pw(pj,4),cj(V(P,K,j,a)))))
                assert lhs==rhs,(tag,j,a); ok+=1
                # forged sign (no minus) false unless n_a=0
                if step(P,K,a)!=0: assert sc(e,sub(mul(pw(cj(pj),4),V(P,K,j,a)),mul(pw(pj,4),cj(V(P,K,j,a)))))!=lhs
                assert dvd(pw(pj,4), sub(lhs, acol(P,K,j,a))); ok+=1
                # at the conjugate: 2i n ≡ -conj(a_x) mod conj(pi)^4
                assert dvd(pw(cj(pj),4), add(lhs, cj(acol(P,K,j,a)))); ok+=1
            else:
                p=pj[0]**2+pj[1]**2
                if e==0: assert step(P,K,a)%(p*p)==0; ok+=1
        # identity of Lemma R with arbitrary lambdas, including a zero (extra term)
        for cols in itertools.combinations(range(4),3):
            ls=[random.randint(-3,3) for _ in cols]
            E=sum(l*step(P,K,a) for a,l in zip(cols,ls))
            ph=phi(P,K,j,[a for a in cols if K[j][a]!=0],[l for a,l in zip(cols,ls) if K[j][a]!=0])
            p=pj[0]**2+pj[1]**2
            extra=(0,0)
            for a,l in zip(cols,ls):
                if K[j][a]==0: extra=add(extra, sc(l*p*p, sub(W(P,K,j,a),cj(W(P,K,j,a)))))
            assert sc(E,twoI)==add(sub(mul(pw(cj(pj),4),ph),mul(pw(pj,4),cj(ph))),extra); ok+=1
Pex=[(2,1),(3,2),(4,1)]; Kex=[[-1,-1,-1,-1],[-1,1,0,1],[1,1,1,-1]]
check(Pex,Kex,'ex')
print('ex steps',[step(Pex,Kex,a) for a in range(4)])
print('forge1 lhs/rhs differ:', sc(step(Pex,Kex,0),twoI), sc(Kex[0][0],sub(mul(pw(cj(Pex[0]),4),V(Pex,Kex,0,0)),mul(pw(Pex[0],4),cj(V(Pex,Kex,0,0))))))
print('proposed forge A (row 2, col 0, eps=+1): n0 =',step(Pex,Kex,0),'Kex[2][0]=',Kex[2][0])
random.seed(1)
P2=[(1,2),(2,3),(1,4)]
for t in range(300):
    K=[[random.choice([-1,0,1]) for _ in range(4)] for _ in range(3)]
    check(P2,K,t)
    check([(5,2),(6,1),(5,4)],K,t)
print('reading checks passed:',ok)
# lemma I monomial equivalence sanity: with zero at c, phi2 divisible by pi^2 iff binomial; here test p_j^2 | la na+lb nb <-> pi_j^2 | phi2 on random K (no relation)
cnt=[0,0]
for t in range(2000):
    K=[[random.choice([-1,0,1]) for _ in range(4)] for _ in range(3)]
    j=random.randrange(3); zs=[a for a in range(4) if K[j][a]==0]
    nz=[a for a in range(4) if K[j][a]!=0]
    if len(nz)<2: continue
    a,b=nz[:2]; la,lb=random.choice([1,-1]),random.choice([1,-1])
    P=P2; p=P[j][0]**2+P[j][1]**2
    i1=(la*step(P,K,a)+lb*step(P,K,b))%(p*p)==0
    i2=dvd(pw(P[j],2),phi(P,K,j,[a,b],[la,lb]))
    cnt[i1==i2]+=1
print('integer vs Gaussian level-2 agree (no relation imposed; expected to differ in general):',cnt)
# degenerate: K entry 2 treated as 0
print('bk(2) == bk(0):', bk((2,1),2)==bk((2,1),0))
