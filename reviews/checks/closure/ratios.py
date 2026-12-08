# Written with Claude (an AI model). The two edge ratios of the square at (tau, sigma, u, u'), against
# G1_FULL_SYSTEM.md "A primitive square": b = s(mm'+nn'), d = s(mm'-nn'), f = s(nm'+mn'), h = s(nm'-mn'),
# a^2 = n^2m'^2+m^2n'^2, i^2 = m^2m'^2+n^2n'^2, c^2, g^2 = e^2 -+ 2mnm'n', (m^2+n^2)(m'^2+n'^2) = 2e^2 (up to scaling).
import random, math
from fractions import Fraction
random.seed(9)
def mul(x,y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])
def conj(x): return (x[0],-x[1])
def N(x): return x[0]**2+x[1]**2
def red(a,b):
    g=math.gcd(a,b); a//=g; b//=g
    if b<0 or (b==0 and a<0): a,b=-a,-b
    return (a,b)
bad=0; n=0
for _ in range(2000):
    tau=(random.randint(1,40),random.randint(1,40)); sig=(random.randint(1,40),random.randint(1,40))
    ts=mul(tau,sig); tsb=mul(tau,conj(sig))
    al=mul((1,1),mul(ts,ts)); be=mul((1,1),mul(tsb,tsb))     # u = u' = 1
    b,h=al; d,f=be
    if h+f==0 or f-h==0 or b==d: continue
    s1,s2=mul(tau,tau); t1,t2=mul(sig,sig)
    r1=red(b+d,h+f); r2=red(b+d,f-h)
    # predicted: ratio 1 ~ (s1-s2):(s1+s2) (twice-square type), ratio 2 ~ t1:t2 up to sign/order (square type)
    p1=red(s1-s2,s1+s2); p2=red(t1,t2)
    ok1 = r1 in (p1, red(-p1[0],p1[1])); ok2 = r2 in (p2, red(-p2[0],p2[1]))
    # corners vs primitive-square formulas with (m,n)=r1, (m',n')=r2
    m,nn=r1; m2,n2=r2
    S=(m*m+nn*nn)*(m2*m2+n2*n2)
    E2=Fraction(S,2)
    e2=N(tau)**2*N(sig)**2
    k2=Fraction(e2)/E2                       # common scale factor
    cor=sorted([nn*nn*m2*m2+m*m*n2*n2, m*m*m2*m2+nn*nn*n2*n2, E2-2*m*nn*m2*n2, E2+2*m*nn*m2*n2])
    s1_,s2_=s1,s2
    Z=sorted([(s1+s2)**2*t1**2+(s1-s2)**2*t2**2,(s1-s2)**2*t1**2+(s1+s2)**2*t2**2,
              (s1*s1+s2*s2)*(t1*t1+t2*t2)+2*(s1*s1-s2*s2)*t1*t2,(s1*s1+s2*s2)*(t1*t1+t2*t2)-2*(s1*s1-s2*s2)*t1*t2])
    ok3 = sorted(c*k2 for c in cor)==[Fraction(z) for z in Z]
    sq1=math.isqrt(m*m+nn*nn)**2==m*m+nn*nn; sq2=math.isqrt(m2*m2+n2*n2)**2==m2*m2+n2*n2
    ok4 = (not sq1) and sq2      # ratio 1 twice-square type, ratio 2 square type
    n+=1; bad+= not(ok1 and ok2 and ok3 and ok4)
print("tests",n,"failures",bad)
