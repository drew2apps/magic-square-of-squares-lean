# Written with Claude (an AI model). Reviewer's own check of the algebra in claims (1), (2), (4).
import random, math, itertools, sys
import sympy as sp
random.seed(20261208)

# ---------- Gaussian integer helpers (pairs (a,b) = a+bi) ----------
def mul(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def conj(x): return (x[0],-x[1])
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def N(x): return x[0]*x[0]+x[1]*x[1]
def rdiv(a,b):  # nearest integer to a/b, b>0
    return (2*a+b)//(2*b)
def gdivmod(x,y):
    n=N(y); num=mul(x,conj(y)); q=(rdiv(num[0],n),rdiv(num[1],n)); r=add(x,(-mul(q,y)[0],-mul(q,y)[1])); return q,r
def gdiv_exact(x,y):
    n=N(y); num=mul(x,conj(y)); assert num[0]%n==0 and num[1]%n==0, (x,y); return (num[0]//n,num[1]//n)
def ggcd(x,y):
    while y!=(0,0):
        _,r=gdivmod(x,y); x,y=y,r
    return x
UNITS=[(1,0),(0,1),(-1,0),(0,-1)]
def issq(n): 
    if n<0: return False
    r=math.isqrt(n); return r*r==n
def sq_or_2sq(n): return issq(n) or (n%2==0 and issq(n//2))
def sqfree_part(n):
    f=sp.factorint(n); r=1
    for p,e in f.items():
        if e%2: r*=p
    return r

# Gaussian integers of norm e^2, from factorization
def reps_of_norm(n):
    out=[]
    r=math.isqrt(n)
    for a in range(-r,r+1):
        b2=n-a*a
        if issq(b2):
            b=math.isqrt(b2); out.append((a,b))
            if b: out.append((a,-b))
    return out

fails=0
# ---- (1) reduction: random edge pairs alpha=(1+i)a', beta=(1+i)b', N(a')=N(b')=e^2 ----
stats=dict(pairs=0,law1=0,law2=0,law1_eq_law2=0,note_label_1=0,note_label_2=0,W_form=0,zero_sum=0)
es=[5*13*17,5*5*13,25*29,65*37,5*13*29*2,3*5*13,85*41,5*17*37,5**3*13]
for e in es:
    R=reps_of_norm(e*e)
    for _ in range(400):
        a1=random.choice(R); b1=random.choice(R)
        al=mul((1,1),a1); be=mul((1,1),b1)
        s1=add(al,be); s2=add(al,conj(be))
        if s1==(0,0) or s2==(0,0): stats['zero_sum']+=1; continue
        stats['pairs']+=1
        L1=sq_or_2sq(N(s1)//math.gcd(s1[0],s1[1])**2)   # ratio (z2+z4):(z8+z6)
        L2=sq_or_2sq(N(s2)//math.gcd(s2[0],s2[1])**2)   # ratio (z2+z4):(z8-z6)
        g=ggcd(a1,b1); rho=gdiv_exact(a1,g); rho2=gdiv_exact(b1,g)
        # rho2 = unit * conj(rho)?
        ok=any(mul(u,conj(rho))==rho2 for u in UNITS)
        if not ok: fails+=1; print("rho' not unit*conj(rho)",a1,b1)
        Ng=sq_or_2sq(N(g)); Nr=sq_or_2sq(N(rho))
        if L1!=Ng: fails+=1; print("law1 != N(g) cond",a1,b1)
        if L2!=Nr: fails+=1; print("law2 != N(rho) cond",a1,b1)
        stats['law1']+=L1; stats['law2']+=L2; stats['law1_eq_law2']+=(L1==L2)
        # NOTE.md labels: law1 <-> rho square (up to unit, rational, 1+i); law2 <-> h/gcd(h,hbar) square
        # rho square up to unit and rational factor and power of 1+i:
        def sq_up_to(x):
            # remove rational content and (1+i) powers, then test unit*square
            c=math.gcd(x[0],x[1]); y=(x[0]//c,x[1]//c)
            while (y[0]-y[1])%2==0 and y!=(0,0) and N(y)%2==0: y=gdiv_exact(y,(1,1))
            return issq(N(y))
        gp=gdiv_exact(g,ggcd(g,conj(g)))
        stats['note_label_1']+=(L1==sq_up_to(rho)); stats['note_label_2']+=(L2==sq_up_to(gp))
        if L1 and L2:
            # find tau, sigma, c, units with alpha=(1+i)c u (tau sigma)^2, beta=(1+i)c u' (tau conj sigma)^2
            # g = c*unit*tau^2, rho=unit*sigma^2
            c=math.gcd(g[0],g[1]); gg=(g[0]//c,g[1]//c)
            # gg must be unit*square: find sqrt via norm
            nt=math.isqrt(N(gg)); found=None
            for t in reps_of_norm(nt):
                for u in UNITS:
                    if mul(u,mul(t,t))==gg: found=t
            ns=math.isqrt(N(rho)); fs=None
            for s in reps_of_norm(ns):
                for u in UNITS:
                    if mul(u,mul(s,s))==rho: fs=s
            if found is None or fs is None: fails+=1; print("no W form",a1,b1,g,rho); continue
            tau,sig=found,fs
            ts=mul(tau,sig); tsb=mul(tau,conj(sig))
            okA=any(mul((c,0),mul(u,mul(ts,ts)))==a1 for u in UNITS)
            okB=any(mul((c,0),mul(u,mul(tsb,tsb)))==b1 for u in UNITS)
            if okA and okB and c*N(tau)*N(sig)==e: stats['W_form']+=1
            else: fails+=1; print("W form mismatch",a1,b1)
print("(1) reduction:",stats,"fails",fails)

# ---- (2) corners on W, (4) swap ----
def square_from(tau,sig,u,up):
    ts=mul(tau,sig); tsb=mul(tau,conj(sig))
    al=mul((1,1),mul(u,mul(ts,ts))); be=mul((1,1),mul(up,mul(tsb,tsb)))
    b,h=al; d,f=be; E=(N(tau)*N(sig))**2
    # Lean param: A=E+u,B=E-u-v,C=E+v,D=E-u+v,F=E+u-v,G=E-v,H=E+u+v,I=E-u
    U=(h*h-b*b+f*f-d*d); V=(h*h-b*b-f*f+d*d)
    assert U%4==0 and V%4==0; U//=4; V//=4
    cells=[E+U,b*b,E+V,d*d,E,f*f,E-V,h*h,E-U]
    # magic check
    A,B,C,D,EE,F,G,H,I=cells; T=3*E
    assert A+B+C==T and D+EE+F==T and G+H+I==T and A+D+G==T and B+EE+H==T and C+F+I==T and A+EE+I==T and C+EE+G==T
    return cells
bad2=0; badswap=0; nt=0
for _ in range(3000):
    tau=(random.randint(-30,30),random.randint(-30,30)); sig=(random.randint(-30,30),random.randint(-30,30))
    if N(tau)==0 or N(sig)==0: continue
    u=random.choice(UNITS); up=random.choice(UNITS)
    cells=square_from(tau,sig,u,up)
    s1,s2=mul(tau,tau); t1,t2=mul(sig,sig)
    S=mul(sig,sig); Sb=conj(S); Tq=mul(tau,tau); Tb=conj(Tq)
    Z1=add(mul((s1,0),S),mul((s2,0),Sb)); Z2=add(mul((s1,0),S),mul((-s2,0),Sb))
    Z3=add(mul((t1,0),Tq),mul((t2,0),Tb)); Z4=add(mul((t1,0),Tq),mul((-t2,0),Tb))
    corners=sorted([cells[0],cells[2],cells[6],cells[8]])
    if corners!=sorted([N(Z1),N(Z2),N(Z3),N(Z4)]): bad2+=1
    # swap: Z1(tau,sig)=Z3(sig,tau) etc
    Z3s=add(mul((s1,0),S),mul((s2,0),Sb))  # Z3 with roles swapped = t1'tau'^2+t2' conj tau'^2 with tau'=sig,(t1',t2')=(s1,s2)
    if Z3s!=Z1: badswap+=1
    # C1 = N(Z1) formula
    if N(Z1)!=(s1+s2)**2*t1**2+(s1-s2)**2*t2**2 or N(Z3)!=(s1**2+s2**2)*(t1**2+t2**2)+2*(s1**2-s2**2)*t1*t2: bad2+=1
    nt+=1
print("(2) corners = {N(Z1..Z4)} for all unit choices:",nt,"tests, failures",bad2,"; swap failures",badswap)

# ---- symbolic: X+iY = 2(w+X) mod squares identity, Q(i)*^2 cap Q* ----
w,X,Y=sp.symbols('w X Y')
lhs=sp.expand(2*(w+X)*(X+sp.I*Y)-(w+X+sp.I*Y)**2)
print("2(w+X)(X+iY)-(w+X+iY)^2 mod w^2-X^2-Y^2:",sp.simplify(lhs.subs(w**2,X**2+Y**2)), sp.rem(sp.Poly(lhs,w),sp.Poly(w**2-X**2-Y**2,w)))
print("2 = -i(1+i)^2:",sp.expand(-sp.I*(1+sp.I)**2))
# special tau: tau^2 on diagonal impossible
cnt=0
for a in range(-60,61):
    for b in range(-60,61):
        s1,s2=a*a-b*b,2*a*b
        if (a,b)!=(0,0) and abs(s1)==abs(s2): cnt+=1
print("tau with |s1|=|s2| (tau^2 on a diagonal), |a|,|b|<=60:",cnt)
print("TOTAL FAILS",fails+bad2+badswap)
