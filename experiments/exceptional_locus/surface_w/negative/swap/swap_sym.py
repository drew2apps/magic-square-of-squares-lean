# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# Swap route check (wildC). Exact sympy identities:
# (1) Z1(sigma,tau)=Z3(tau,sigma), Z2(sigma,tau)=Z4(tau,sigma)  (W symmetric under swap)
# (2) classes of the degenerate points of F_tau (sigma = 1, i, 1+i, 1-i) and of F_sigma (tau = 1, i, 1+-i)
# (3) a^2 + b^2 = 2 N^2  (a = s1+s2, b = s1-s2), so a, b both +-squares (or both +-2*squares) forces Fermat x^4+y^4=2z^2
import sympy as sp
r,s,p,q = sp.symbols('r s p q', integer=True)
I = sp.I
def Zs(tau, sig):
    t2 = sp.expand(tau**2); s1, s2 = sp.re(t2), sp.im(t2)
    g2 = sp.expand(sig**2); t1, tt2 = sp.re(g2), sp.im(g2)
    sb2 = sp.expand(sp.conjugate(sig)**2); tb2 = sp.expand(sp.conjugate(tau)**2)
    Z1 = sp.expand(s1*g2 + s2*sb2); Z2 = sp.expand(s1*g2 - s2*sb2)
    Z3 = sp.expand(t1*t2 + tt2*tb2); Z4 = sp.expand(t1*t2 - tt2*tb2)
    return [Z1,Z2,Z3,Z4]
R,S,P,Q = sp.symbols('R S P Q', real=True)
tau = R + I*S; sig = P + I*Q
A = Zs(tau, sig); B = Zs(sig, tau)
print("swap Z1<->Z3:", sp.simplify(B[0]-A[2])==0, " Z2<->Z4:", sp.simplify(B[1]-A[3])==0,
      " Z3<->Z1:", sp.simplify(B[2]-A[0])==0, " Z4<->Z2:", sp.simplify(B[3]-A[1])==0)
s1 = R**2 - S**2; s2 = 2*R*S; a = s1 + s2; b = s1 - s2; N = R**2 + S**2
print("a^2+b^2-2N^2 =", sp.expand(a**2 + b**2 - 2*N**2))
for name, sg in [("sigma=1",1),("sigma=i",I),("sigma=1+i",1+I),("sigma=1-i",1-I)]:
    Z = [sp.factor(sp.expand(z.subs({P:sp.re(sg),Q:sp.im(sg)}))) for z in A]
    print(name, Z, " Z1Z2 =", sp.factor(sp.expand(Z[0]*Z[1])), " Z3Z4 =", sp.factor(sp.expand(Z[2]*Z[3])))
t1 = P**2-Q**2; t2 = 2*P*Q
for name, tu in [("tau=1",1),("tau=i",I),("tau=1+i",1+I)]:
    Z = [sp.factor(sp.expand(z.subs({R:sp.re(tu),S:sp.im(tu)}))) for z in A]
    print(name, Z, " Z1Z2 =", sp.factor(sp.expand(Z[0]*Z[1])), " Z3Z4 =", sp.factor(sp.expand(Z[2]*Z[3])))
