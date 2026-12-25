# Written with Claude (an AI model) for this project. REVQ task 1b: c invariance, AP family.
import random, math, itertools
from sympy import factorint
def sqf_odd(x):
    x=abs(x); r=1
    for p,e in factorint(x).items():
        if p!=2 and e%2: r*=p
    return r
def cvals(b,d,f,h):
    out=set()
    for sb,sd,sf,sh in itertools.product((1,-1),repeat=4):
        B,D,F,H=sb*b,sd*d,sf*f,sh*h
        if B==D or H+F==0 or F==H: continue
        X,Y=B+D,H+F
        g=math.gcd(X,Y); m,n=X//g,Y//g
        out.add(sqf_odd(m*m+n*n))
    return out
def orients(M):
    R=lambda M:[[M[2-j][i] for j in range(3)] for i in range(3)]
    Fm=lambda M:[row[::-1] for row in M]
    res=[];X=M
    for _ in range(4):
        res.append(X); res.append(Fm(X)); X=R(X)
    return res
random.seed(1)
bad=0;tot=0
for _ in range(300):
    # Lemma 1.1 array from random T, S with N(T)N(S) square: S = T*z^2*q? take S = conj-free: S=T*w^2 scaled
    s1,s2=random.randint(-30,30),random.randint(-30,30)
    w1,w2=random.randint(-6,6),random.randint(-6,6)
    if s1*s2==0 or w1==w2==0: continue
    T=complex(s1,s2)
    # integer arithmetic in Z[i]
    def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    Ti=(s1,s2); Si=mul(Ti,mul((w1,w2),(w1,w2)))
    al=mul((1,1),Ti); be=Si
    conjb=(be[0],-be[1])
    b,h=mul(al,conjb); d,f=mul(al,be)
    if 0 in (b,d,f,h): continue
    M=[[0,b,0],[d,0,f],[0,h,0]]
    cs=set()
    for O in orients(M):
        cs|=cvals(O[0][1],O[1][0],O[1][2],O[2][1])
    tot+=1
    if len(cs)!=1: bad+=1; print('VAR',Ti,Si,cs)
print('arrays',tot,'with non-unique c',bad)
# AP family y^2 x^2 z^2 / z^2 y^2 x^2 / x^2 z^2 y^2
for x,y,z in [(1,5,7),(7,13,17),(7,17,23),(1,29,41)]:
    M=[[y,x,z],[z,y,x],[x,z,y]]
    cs=set()
    for O in orients(M): cs|=cvals(O[0][1],O[1][0],O[1][2],O[2][1])
    print('AP',(x,y,z),'c values',cs)
