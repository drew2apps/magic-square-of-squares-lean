# Task 1: from a magic square (two ratios alpha=m+in, beta=m'+in') to W_k's (T,S); symbolic check.
import sympy as sp
s1,s2,t1,t2=sp.symbols('s1 s2 t1 t2',integer=True)
I=sp.I
T=s1+I*s2; S=t1+I*t2
def N(z): z=sp.expand(z); return sp.expand(sp.re(z)**2+sp.im(z)**2)
Z1=s1*S+s2*sp.conjugate(S); Z2=s1*S-s2*sp.conjugate(S)
Z3=t1*T+t2*sp.conjugate(T); Z4=t1*T-t2*sp.conjugate(T)
for eps in (1,0):
    al=sp.expand((1+I)*T) if eps else T
    be=S if eps else sp.expand((1+I)*S)
    m,n=sp.re(al),sp.im(al); mp,np_=sp.re(be),sp.im(be)
    b=m*mp+n*np_; d=m*mp-n*np_; f=n*mp+m*np_; h=n*mp-m*np_
    e2=sp.Rational(1,2)*N(al)*N(be)
    a2=n**2*mp**2+m**2*np_**2; i2=m**2*mp**2+n**2*np_**2
    c2=e2-2*m*n*mp*np_; g2=e2+2*m*n*mp*np_
    sq=[[a2,b**2,c2],[d**2,e2,f**2],[g2,h**2,i2]]
    M=3*e2
    lines=[sq[0],sq[1],sq[2],[r[0] for r in sq],[r[1] for r in sq],[r[2] for r in sq],[sq[0][0],sq[1][1],sq[2][2]],[sq[0][2],sq[1][1],sq[2][0]]]
    ok=all(sp.expand(sum(L)-M)==0 for L in lines)
    # corners vs N(Zj): with e2 = N(T)N(S) (eps-dependent scaling 1)
    corners={'a2':a2,'i2':i2,'c2':c2,'g2':g2}
    match={}
    for nm,cv in corners.items():
        for zn,Z in (('Z1',Z1),('Z2',Z2),('Z3',Z3),('Z4',Z4)):
            for sc in (1,sp.Rational(1,2),2):
                if sp.expand(cv-sc*N(Z))==0: match[nm]=(zn,sc)
    print('eps',eps,'magic sums ok',ok,'e^2 = N(T)N(S):',sp.expand(e2-N(T)*N(S))==0,'corner matches',match)
    print('  (b+d):(h+f) = m:n ?', sp.simplify((b+d)*n-(h+f)*m)==0, '; m^2+n^2 =',sp.factor(N(al)))
