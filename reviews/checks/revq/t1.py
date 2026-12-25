# Written with Claude (an AI model) for this project. REVQ task 1.
import sympy as sp
s1,s2,t1,t2=sp.symbols('s1 s2 t1 t2',integer=True)
I=sp.I
T=s1+I*s2; S=t1+I*t2
def N(z): return sp.expand(z*sp.conjugate(z))
Z1=s1*S+s2*sp.conjugate(S); Z2=s1*S-s2*sp.conjugate(S); Z3=t1*T+t2*sp.conjugate(T); Z4=t1*T-t2*sp.conjugate(T)
for eps in (1,0):
    al=(1+I)*T if eps else T; be=S if eps else (1+I)*S
    al=sp.expand(al); be=sp.expand(be)
    m,n=sp.re(al),sp.im(al); mp,np_=sp.re(be),sp.im(be)
    ab=sp.expand(al*sp.conjugate(be)); abb=sp.expand(al*be)
    b,h=sp.re(ab),sp.im(ab); d,f=sp.re(abb),sp.im(abb)
    E2=sp.expand(N(T)*N(S))
    A2=n**2*mp**2+m**2*np_**2; I2=m**2*mp**2+n**2*np_**2
    C2=E2-2*m*n*mp*np_; G2=E2+2*m*n*mp*np_
    M=[[A2,b**2,C2],[d**2,E2,f**2],[G2,h**2,I2]]
    lines=[M[0],M[1],M[2],[M[r][0] for r in range(3)],[M[r][1] for r in range(3)],[M[r][2] for r in range(3)],[M[0][0],M[1][1],M[2][2]],[M[0][2],M[1][1],M[2][0]]]
    ok=all(sp.expand(sum(L)-3*E2)==0 for L in lines)
    corners=[sp.expand(x) for x in (A2,I2,C2,G2)]
    NZ=[N(Z1),N(Z2),N(Z3),N(Z4)]
    match=[[sp.expand(c-z)==0 for z in NZ] for c in corners]
    # (b+d):(h+f)=m:n
    r=sp.simplify((b+d)*n-(h+f)*m)
    print('eps',eps,'magic',ok,'corner->NZ index',[row.index(True) if True in row else None for row in match],'ratio',sp.expand(r))
