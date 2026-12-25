# Written with Claude (an AI model) for this project: program of the separate AI review REV_PAT, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_PAT: own enumeration of the pattern matrices for M = M0 p q r (entries in {-1,0,1}), orbits, rank, relation mu.
import itertools, json, sys
from fractions import Fraction
from collections import Counter, defaultdict
V=[-1,0,1]
rows_all=[r for r in itertools.product(V,repeat=4) if any(r)]
rows_lem=[r for r in rows_all if sum(1 for x in r if x==0)<=1]
def cols(K): return tuple(tuple(K[i][a] for i in range(3)) for a in range(4))
def valid(K):
    c=cols(K)
    for a in range(4):
        if not any(c[a]): return False
        for b in range(a+1,4):
            if c[a]==c[b] or c[a]==tuple(-x for x in c[b]): return False
    return True
def rank(K):
    M=[[Fraction(x) for x in r] for r in K]; rk=0
    for col in range(4):
        piv=None
        for i in range(rk,3):
            if M[i][col]!=0: piv=i;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        for i in range(3):
            if i!=rk and M[i][col]!=0:
                f=M[i][col]/M[rk][col]; M[i]=[x-f*y for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
def kernel(K):
    # integer primitive kernel vector of a rank 3 3x4 matrix: signed maximal minors
    def det3(m):
        return (m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0]))
    mu=[]
    for a in range(4):
        sub=[[K[i][b] for b in range(4) if b!=a] for i in range(3)]
        mu.append((-1)**a*det3(sub))
    from math import gcd
    g=0
    for x in mu: g=gcd(g,abs(x))
    mu=[x//g for x in mu]
    for i in range(3): assert sum(K[i][a]*mu[a] for a in range(4))==0
    return tuple(mu), g
def orbit(K):
    seen=set(); todo=[K]
    while todo:
        k=todo.pop()
        if k in seen: continue
        seen.add(k)
        for i in range(3):
            todo.append(tuple(tuple(-x for x in r) if j==i else r for j,r in enumerate(k)))
        todo.append((k[1],k[0],k[2])); todo.append((k[0],k[2],k[1]))
        todo.append(tuple((r[1],r[0],r[2],-r[3]) for r in k))   # n1 <-> n2
        todo.append(tuple((r[0],-r[1],r[3],r[2]) for r in k))   # n2 -> -n2
    return seen
LAM={3:(1,1,-1,0),2:(1,-1,0,-1),1:(-2,0,1,1),0:(0,-2,1,-1)}   # linear relation avoiding index d (0-based)
def classify(mu):
    am=tuple(abs(x) for x in mu)
    # class key up to n1<->n2 and n3<->n4
    key=(tuple(sorted(am[:2])),tuple(sorted(am[2:])))
    info=""
    if 0 in am:
        d=am.index(0); idx=[a for a in range(4) if a!=d]; ex=[am[a] for a in idx]
        lam=LAM[d]
        if sorted(ex)==[1,1,1]:
            info="111"
        elif sorted(ex)==[1,1,2]:
            a=[i for i in idx if am[i]==2][0]; b,c=[i for i in idx if am[i]==1]
            beta=-mu[b]*mu[c]
            c0=(lam[b]+beta*lam[c])**2; c2=-(4*beta*lam[b]*lam[c]+lam[a]**2)
            info="disc %d%+d s^2 (beta=%+d)"%(c0,c2,beta)
        else: info="other3:"+str(ex)
    return key,info
if __name__=="__main__":
    for name,rows in (("all rows (no lemma)",rows_all),("rows with at most one zero (lemma)",rows_lem)):
        mats=[K for K in itertools.product(rows,repeat=3) if valid(K)]
        seen=set(); reps=[]
        for K in mats:
            if K in seen: continue
            o=orbit(K); seen|=o; reps.append((K,len(o)))
        rk=Counter(rank(K) for K,_ in reps)
        print(name,": matrices",len(mats),"orbits",len(reps),"by rank",dict(rk),"orbit sizes",dict(Counter(l for _,l in reps)))
        if rows is rows_lem:
            cls=defaultdict(list)
            for K,l in reps:
                if rank(K)==3:
                    mu,g=kernel(K); key,info=classify(mu)
                    cls[(key,info)].append((K,mu,g))
            print("classes by |mu| up to n1<->n2, n3<->n4 (and discriminant type for three-term relations):",len(cls))
            tot=0
            for (key,info),L in sorted(cls.items()):
                tot+=len(L)
                print("  |mu| corners",key[0],"edges",key[1],info,": orbits",len(L),"; minors gcd",dict(Counter(g for _,_,g in L)))
            print("  total rank-3 orbits",tot,"; distinct |mu| keys",len(set(k for k,_ in cls)))
            json.dump([{"K":K,"mu":mu,"g":g,"key":classify(mu)[0],"info":classify(mu)[1]} for K,l in reps if rank(K)==3 for mu,g in [kernel(K)]],open("<workspace>/rev_pat/rp_three_orbits.json","w"))
            json.dump([K for K,l in reps if rank(K)==2],open("<workspace>/rev_pat/rp_three_rank2.json","w"))
