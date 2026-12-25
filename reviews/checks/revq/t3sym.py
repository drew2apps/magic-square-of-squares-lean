# Written with Claude (an AI model) for this project. REVQ task 3: trace identities of 3.5, symbolically.
import sympy as sp
a,b,c,e,h,d,s1,s2=sp.symbols('a b c e h d s1 s2',real=True); y=sp.Symbol('y')
I=sp.I
for u in (1,I,-1,-I):
    pi=a+I*b; sg=c+I*e
    cj=lambda z: z.subs(I,-I) if False else sp.conjugate(z)
    S=u*pi*sg**2/h
    Sb=sp.conjugate(u)*sp.conjugate(pi)*sp.conjugate(sg)**2/h
    k=a**2+b**2
    rho=u*pi/(sp.conjugate(u)*sp.conjugate(pi)); W=sg/sp.conjugate(sg); S1=s1*rho
    Z1=s1*S+s2*Sb; Z2=s1*S-s2*Sb
    ok1=sp.simplify(Z1*Z2-Sb**2*(S1**2*W**4-s2**2))==0
    lam=u*pi/k
    ok2=sp.simplify(rho-k*lam**2)==0
    X=d*S1**2*W**2; Xp=X/lam**2; m=d*s1*s2*k
    ok3=sp.simplify(Xp-m-d*S1*Z2/(Sb*lam**2))==0 and sp.simplify(Xp+m-d*S1*Z1/(Sb*lam**2))==0
    # curve: Y^2 = X^3-(d S1 s2)^2 X with d y^2 = S1^2 W^4 - s2^2
    Y=d**2*S1**2*W*y
    ok4=sp.simplify((Y**2-(X**3-(d*S1*s2)**2*X)).subs(y**2,(S1**2*W**4-s2**2)/d))==0
    ok5=sp.simplify((d*S1*s2/lam**2)-m)==0
    print('unit',u,ok1,ok2,ok3,ok4,ok5)
