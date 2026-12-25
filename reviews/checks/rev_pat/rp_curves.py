# Written with Claude (an AI model) for this project: program of the separate AI review REV_PAT, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_PAT: checks on the "closed" classes of p*q*r, own derivation.
import json, math, random, cmath
import cypari2
pari=cypari2.Pari(); pari.allocatemem(10**9)
orb=json.load(open("<workspace>/rev_pat/rp_three_orbits.json"))
LAM={3:(1,1,-1,0),2:(1,-1,0,-1),1:(-2,0,1,1),0:(0,-2,1,-1)}
# (a) numeric check of the three-term discriminant on every orbit with |mu| = {0,1,1,2}:
#     pick theta_a at random; solve P cos(tb) + Q sin(tb) = R for tb; set theta_c from the monomial relation; test the linear relation.
random.seed(20261224)
bad=0; n=0; realsol=0
for o in orb:
    mu=o["mu"]; am=[abs(x) for x in mu]
    if sorted(am)!=[0,1,1,2]: continue
    n+=1
    d=am.index(0); lam=LAM[d]; a=am.index(2); b,c=[i for i in range(4) if am[i]==1]
    # relation: mu_a ta + mu_b tb + mu_c tc = 0 (mod 2 pi)  ->  tc = -(mu_a ta + mu_b tb)/mu_c
    beta=-mu[b]*mu[c]; alpha=-mu[a]*mu[c]//2
    c0=(lam[b]+beta*lam[c])**2; c2=-(4*beta*lam[b]*lam[c]+lam[a]**2)
    for trial in range(20):
        ta=random.uniform(-3.1,3.1); s=math.sin(ta)
        P=lam[c]*alpha*math.sin(2*ta); Q=lam[b]+lam[c]*beta*math.cos(2*ta); R=-lam[a]*s
        D=P*P+Q*Q-R*R
        if abs(D-(c0+c2*s*s))>1e-9: bad+=1
        if D>1e-6:
            # solve
            r=math.hypot(P,Q); ph=math.atan2(Q,P)   # P cos t + Q sin t = r cos(t - ph)
            for sg in (1,-1):
                tb=ph+sg*math.acos(max(-1,min(1,R/r)))
                tc=2*alpha*ta+beta*tb
                # check monomial relation with the actual mu: mu_a ta + mu_b tb + mu_c tc = 0 mod 2pi
                z=cmath.exp(1j*(mu[a]*ta+mu[b]*tb+mu[c]*tc))
                lin=lam[a]*math.sin(ta)+lam[b]*math.sin(tb)+lam[c]*math.sin(tc)
                if abs(z-1)>1e-9 or abs(lin)>1e-9: bad+=1
                else: realsol+=1
print("(a) three-term orbits with a doubled exponent:",n,"; numeric failures of the discriminant formula:",bad,"; real solutions verified:",realsol)
# (b) the quartics
def quartic(c, name):
    E=pari("ellinit(ellfromeqn(y^2-(t^4+(%d)*t^2+1)))"%c)
    Em=pari.ellminimalmodel(E)
    cond=pari.ellglobalred(Em)[0]
    rk=pari.ellrank(Em)
    tors=pari.elltors(Em)
    pts=pari("hyperellratpoints(t^4+(%d)*t^2+1, 100000)"%c)
    an=pari.ellanalyticrank(Em)[0]
    print("(b) y^2 = t^4 %+d t^2 + 1 [%s]: Jacobian %s, conductor %s, ellrank %s, analytic rank %s, torsion %s, affine rational points (height 1e5): %s  (+2 at infinity)"%(c,name,[Em[i] for i in range(5)],cond,rk,an,tors[:2],pts))
quartic(-14,"(0,1,1,1): 1-s^2, 1-4s^2 squares")
quartic(1,"pattern.md's second model for (0,1,1,1)")
quartic(-3,"4-5s^2")
quartic(-6,"1-2s^2")
quartic(30,"1+7s^2")
# direct search in s as well: s = a/b, height <= 3000, 1-s^2 and second form both squares
def issq(n): 
    if n<0: return False
    r=math.isqrt(n); return r*r==n
for (A0,A2,nm) in ((1,-4,"1-4s^2"),(4,-5,"4-5s^2"),(1,-2,"1-2s^2"),(1,7,"1+7s^2")):
    found=[]
    for b in range(1,3001):
        for a in range(0,b+1):
            if math.gcd(a,b)!=1: continue
            if issq(b*b-a*a) and issq(A0*b*b+A2*a*a): found.append((a,b))
    print("    direct search s=a/b, 0<=s<=1, b<=3000, 1-s^2 and %s squares:"%nm, found)
