# Trace step (X6) re-derived: with S/conj(S) = rho*W^2, S1 = s1*rho, M' = d*S1*s2, X = d*S1^2*W^2, Y = d^2*S1^2*W*y,
# where d*y^2 = S1^2*W^4 - s2^2 (i.e. Z1 Z2 = d*(conj(S)*y)^2): check Y^2 = X(X-M')(X+M') and the Kummer components
# X - M' = d*S1*Z2/conj(S) * W^2... exactly (sympy).  REV2_WK.
import sympy as sp
s1,s2,t1,t2,d=sp.symbols('s1 s2 t1 t2 d')
I=sp.I
S=t1+I*t2; Sb=t1-I*t2
Z1=s1*S+s2*Sb; Z2=s1*S-s2*Sb
# choose rho, W with S/Sb = rho*W^2 : take W free, rho = S/(Sb*W^2)
W=sp.symbols('W')
rho=S/(Sb*W**2); S1=s1*rho
y=sp.sqrt((S1**2*W**4-s2**2)/d)   # formal; only y^2 used
y2=(S1**2*W**4-s2**2)/d
X=d*S1**2*W**2; Mp=d*S1*s2
lhs=(d**2*S1**2*W)**2*y2; rhs=X*(X-Mp)*(X+Mp)
print('Y^2 = X(X-M)(X+M):', sp.simplify(lhs-rhs)==0)
print('Z1*Z2 = d*(Sb*y)^2:', sp.simplify(Z1*Z2-d*Sb**2*y2)==0)
print('X-M = d*S1*Z2/Sb (times W^0):', sp.simplify((X-Mp)-d*S1*Z2/Sb)==0, '; X+M = d*S1*Z1/Sb:', sp.simplify((X+Mp)-d*S1*Z1/Sb)==0)
# norms: N(d*S1*Z2/Sb) = d^2 s1^2 N(rho) N(Z2)/N(S); N(rho) = 1/N(W)^2 * ... with W = sigma/conj(sigma), N(W)=1
