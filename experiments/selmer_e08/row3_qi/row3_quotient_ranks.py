# Written by an AI model (Claude); not read by a person.
import sys, itertools; sys.argv=[sys.argv[0]]
exec(open('qi_sel2.py').read())
M=191789801
th=[(F(0),F(1)),(F(0),F(13899,1180)),(F(32801640,194574601),F(M,194574601))]
roots=[th[0],conj(th[0]),th[1],conj(th[1]),th[2],conj(th[2])]
names=['t1','t1b','t2','t2b','t3','t3b']
def one(t0,sub):
    T=(F(t0),F(0)); c=(F(1),F(0))
    for s in sub: c=gm(c,gs(T,s))
    if len(sub)==3: e=[gm(c,s) for s in sub]
    else:
        s4=sub[3]; C=c
        for s in sub[:3]: C=gm(C,gs(s4,s))
        e=[gm(C,gs((F(0),F(0)),ginv(gs(s4,s)))) for s in sub[:3]]
    random.seed(7); return selmer_dim(e)[0]-2
res=[]
for t0 in (1,-1):
    for r in (3,4):
        for idx in itertools.combinations(range(6),r):
            if r==4 and all((i^1) in idx for i in idx): continue
            b=one(t0,[roots[i] for i in idx]); res.append((b,t0,[names[i] for i in idx]))
            print("t0",t0,[names[i] for i in idx],"rank bound",b,flush=True)
print("best:",sorted(res,key=lambda x:x[0])[:6])
