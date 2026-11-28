# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: independent symbolic check of the geometry (written from the prose, before reading ea_dm.py)
import sympy as sp
m,n,t,y=sp.symbols('m n t y')
S=m**2+n**2; c=2*S*m**2*n**2
F0=m**2+n**2*t**2; F8=n**2+m**2*t**2; F4=S*(t**2+1)/2
L=F4-2*m*n*t; U=F4+2*m*n*t
fC=sp.expand(F0*F8*F4)
cub=lambda X:(X+c)*(X+2*S*m**4)*(X+2*S*n**4)
# phi1: (c t^2, 2 c y), phi2: (c/t^2, 2 c y/t^3); on C, y^2=fC
for name,(X,Y) in {'phi1':(c*t**2,2*c*y),'phi2':(c/t**2,2*c*y/t**3)}.items():
    d=sp.simplify((Y**2-cub(X)).subs(y**2,fC).subs(y,sp.sqrt(fC)))
    print(name,'on E_a:',sp.simplify(sp.expand(Y**2).subs(y**2,fC)-sp.expand(cub(X)))==0)
# z24 form 2S(T+1)(n^2T+m^2)(m^2T+n^2) with X=cT, Y = c*Yz
T,Yz=sp.symbols('T Yz')
print('X=cT form:',sp.expand(cub(c*T)-c**2*2*S*(T+1)*(n**2*T+m**2)*(m**2*T+n**2))==0)
# involutions: sigma(t,y)=(-t,y), iota(t,y)=(1/t, y/t^3)
print('C iota-invariant:',sp.simplify(fC.subs(t,1/t)*t**6-fC)==0)
# phi2 = phi1 o iota ; phi1 o sigma = phi1 ; phi2 o sigma = -phi2
print('phi2=phi1∘iota: X', sp.simplify(c*(1/t)**2 - c/t**2)==0, ' Y', sp.simplify(2*c*(y/t**3)-2*c*y/t**3)==0)
print('phi2∘sigma: X', sp.simplify(c/(-t)**2-c/t**2)==0, ' Y = -Y(phi2):', sp.simplify(2*c*y/(-t)**3 + 2*c*y/t**3)==0)
# five forms under t->1/t and t->-t (up to squares)
for f,nm in [(F0,'F0'),(F8,'F8'),(F4,'F4'),(L,'L'),(U,'U')]:
    print(nm,'(1/t)*t^2 =',sp.factor(sp.simplify(f.subs(t,1/t)*t**2)),' (-t)=',sp.factor(f.subs(t,-t)))
