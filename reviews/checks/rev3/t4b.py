# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 4b: coverage of certificates vs orbits; random tests of the exact identities; Lemma S teeth
import json, random
from t2 import images
from g import *
from t4 import primes1mod4, DD
O=json.load(open(DD+'orbits_356.json'))
link={}
orbsets=[]
for e in O:
    S,_=images(tuple(map(tuple,e['K']))); orbsets.append((S,e['link']))
def which(K):
    K=tuple(map(tuple,K)); h=[l for S,l in orbsets if K in S]; return h
for name,n in (('link2_certificates_74',2),('link3_certificates_54',3),('link4_certificates_26',4)):
    d=json.load(open(DD+name+'.json')); hits=[which(e['K']) for e in d]
    ks=set()
    for e in d:
        K=tuple(map(tuple,e['K']))
        ks.add([i for i,(S,l) in enumerate(orbsets) if K in S][0])
    print(name,'certs',len(d),'each in one orbit:',all(len(h)==1 for h in hits),'labelled link',set(h[0] for h in hits),'distinct orbits',len(ks),'orbits with that label',sum(1 for _,l in orbsets if l==n))
# Lemma R identity: 2i E_r = c^4 Phi - pi^4 conj(Phi) + lam_c p^2 (W_c - conj W_c)
random.seed(7)
P=primes1mod4(2000)
def b(pi,k): return gpow(mul(gpow(pi,1+k),gpow(conj(pi),1-k)),2)
REL={1:((0,1,2),(1,1,-1)),2:((0,1,3),(1,-1,-1))}
mats=[e['K'] for e in random.sample(O,60)]
tests=0;fails=0
for K in mats:
    ps=random.sample(P,3); pis=[gprime(p)if random.random()<.5 else conj(gprime(p)) for p in ps]
    w=[]
    for a in range(4):
        x=(1,0)
        for j in range(3): x=mul(x,b(pis[j],K[j][a]))
        w.append(x)
    n=[x[1] for x in w]
    for j in range(3):
        i1,i2=[q for q in range(3) if q!=j]
        for r,(cs,lam) in REL.items():
            E=sum(l*n[a] for a,l in zip(cs,lam))
            Phi=(0,0); extra=(0,0)
            for a,l in zip(cs,lam):
                ea=K[j][a]
                if ea==0:
                    Wc=mul(b(pis[i1],K[i1][a]),b(pis[i2],K[i2][a])); p2=ps[j]**2
                    extra=(extra[0]+l*p2*(Wc[0]-Wc[0]), extra[1]+l*p2*(2*Wc[1])); continue
                V=mul(b(pis[i1],-ea*K[i1][a]),b(pis[i2],-ea*K[i2][a]))
                Phi=(Phi[0]-l*ea*V[0],Phi[1]-l*ea*V[1])
            c4=gpow(conj(pis[j]),4); p4=gpow(pis[j],4)
            L=mul(c4,Phi); R=mul(p4,conj(Phi))
            rhs=(L[0]-R[0]+extra[0],L[1]-R[1]+extra[1])
            tests+=1
            if rhs!=(0,2*E): fails+=1
print('Lemma R identity: tests',tests,'failures',fails,'(60 random orbit representatives, 3 rows x 2 relations, random primes < 2000 and random conjugates)')
# N(G) = 5N(B)^2 - 4t Re(B^4), and N(B)^2 < N(G) < 9 N(B)^2
f=0;f2=0
for _ in range(2000):
    ps=random.sample(P,2); m=[random.randint(-4,4) for _ in ps]
    if m==[0,0]: continue
    B=(1,0)
    for p,mi in zip(ps,m):
        pi=gprime(p); B=mul(B,gpow(pi if mi>0 else conj(pi),abs(mi)))
    t=random.choice((1,-1)); B2=mul(B,B); Bc2=conj(B2)
    G=(2*B2[0]-t*Bc2[0],2*B2[1]-t*Bc2[1]); NB=norm(B)
    if norm(G)!=5*NB*NB-4*t*gpow(B,4)[0]: f+=1
    if not (NB*NB<norm(G)<9*NB*NB): f2+=1
print('N(G) identity: 2000 random (B,t): failures',f,'; strict bounds failures',f2)
# Lemma S: teeth of each condition separately
for al,be in ((2,1),(1,2)):
    cA=cB=cAB=tot=0
    for pj in primes1mod4(90):
        for pij in (gprime(pj),conj(gprime(pj))):
            for q in primes1mod4(3*pj*pj):
                if q==pj: continue
                for pii in (gprime(q),conj(gprime(q))):
                    tot+=1
                    A=gpow(pii,4);Ac=gpow(conj(pii),4);J=gpow(pij,4);Jc=gpow(conj(pij),4)
                    a=divides(mul(pij,pij),(A[0]+Ac[0],A[1]+Ac[1])); bb=divides(mul(pii,pii),(al*J[0]+be*Jc[0],al*J[1]+be*Jc[1]))
                    cA+=a;cB+=bb;cAB+=a and bb
    print('Lemma S (alpha,beta)=',(al,be),'pairs',tot,'(A) alone',cA,'(B) alone',cB,'both',cAB)
