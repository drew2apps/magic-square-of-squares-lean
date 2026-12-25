# Written with Claude (an AI model) for this project: program of the separate AI review REV_PAT, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_PAT: own check of the "class level" closures added to pattern.md after 05:40 UTC:
# (1,1,2,2) all 8 orbits and (2,2,1,1) 8 orbits, with a basis Kt of the lattice orthogonal to mu (index 1).
import sys, json
sys.path.insert(0,'<workspace>/rev_pat')
import sympy as sp
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import rp_full as F
from rp_three import kernel, rank
import cypari2
pari=cypari2.Pari(); pari.allocatemem(10**9)
t=sp.symbols('t')
def show(Kt):
    mu,g=kernel(tuple(tuple(r) for r in Kt))
    print("Kt =",Kt,"rank",rank(Kt),"mu =",mu,"gcd of 3x3 minors (index) =",g)
    for r in F.analyse(Kt,None):
        if r[0]==0 and r[1]==1: print("   eliminated block = row 0, x = row 1, y = row 2:",r[3],("; in kappa = cos^2(y): %s"%r[4]) if r[4] is not None else "")
print("== class (1,1,2,2) ==")
show([[1,1,1,1],[1,1,0,0],[1,-1,1,0]])
print("== class (2,2,1,1) ==")
Kt=[[1,1,1,-1],[1,1,0,0],[-1,0,0,2]]
show(Kt)
# explicit branch analysis for (2,2,1,1), exact in the slope t of the block y
y=(1+sp.I*t)/(1-sp.I*t); yb=1/y
def Im(z): return sp.simplify((z-sp.conjugate(z))/(2*sp.I))
tt=sp.symbols('t',real=True)
y=y.subs(t,tt); yb=1/y
beta=sp.simplify(y**2+y+yb-1); c0=sp.simplify(sp.im(sp.simplify(-y**2-yb+y)))
c=(1-tt**2)/(1+tt**2)
D=sp.simplify(sp.re(beta)**2+sp.im(beta)**2-c0**2)
print("   G = Im(x*beta) + c0 with beta = y^2 + y + 1/y - 1, c0 = Im(-y^2 - 1/y + y);  D = |beta|^2 - c0^2 =",sp.factor(D)," ; D - 4 cos^4 =",sp.simplify(D-4*c**4))
for sgn in (1,-1):
    x=sp.simplify((sgn*2*c**2-sp.I*c0)/beta)
    chk=sp.simplify(sp.im(sp.simplify(x*beta))+c0)
    V1=sp.simplify(1-x*(yb+1)); V2=sp.simplify(-yb**2+x*(1-yb))
    N1=sp.factor(sp.simplify(sp.re(V1)**2+sp.im(V1)**2)); N2=sp.factor(sp.simplify(sp.re(V2)**2+sp.im(V2)**2))
    par=sp.simplify(sp.im(sp.simplify(V1*sp.conjugate(V2))))
    isdeg=sp.simplify(x+yb)
    print("   branch %+d: |x| = 1: %s ; G = %s ; x = -1/y identically: %s ; N(V1) = %s ; N(V2) = %s"%(sgn,sp.simplify(sp.re(x)**2+sp.im(x)**2),chk,isdeg==0,N1,N2))
P12=sp.expand((tt**6-5*tt**4+11*tt**2+1)*(tt**6+11*tt**4-5*tt**2+1))
print("   (t^6-5t^4+11t^2+1)(t^6+11t^4-5t^2+1) =",P12)
s=sp.symbols('s'); h=s**3+6*s**2-52*s+136
print("   t^6 * h(t^2 + 1/t^2) - P12 =",sp.simplify(sp.expand(tt**6*h.subs(s,tt**2+1/tt**2))-P12))
for expr,name in (("(s+2)*(s^3+6*s^2-52*s+136)","(s+2)h(s)"),("s^3+6*s^2-52*s+136","h(s)"),("(s-2)*(s^3+6*s^2-52*s+136)","(s-2)h(s)")):
    E=pari("ellinit(ellfromeqn(y^2-(%s)))"%expr); Em=pari.ellminimalmodel(E)
    print("   y^2 = %s: Jacobian %s, conductor %s, ellrank %s, analytic rank %s, torsion %s, rational points (height 1e5): %s"%(name,[Em[i] for i in range(5)],pari.ellglobalred(Em)[0],pari.ellrank(Em),pari.ellanalyticrank(Em)[0],pari.elltors(Em)[:2],pari("hyperellratpoints(%s,100000)"%expr)))
print("   y^2 = P12(t): rational points, height <= 1e5:",pari("hyperellratpoints(t^12 + 6*t^10 - 49*t^8 + 148*t^6 - 49*t^4 + 6*t^2 + 1,100000)"))
E=pari("ellinit(ellfromeqn(y^2-(t^4-3*t^2+1)))")
print("== class (1,1,1,1): already closed orbit by orbit in rp_full.py / rp_curves2.py; class-level curve of pattern.md y^2 = t^4-3t^2+1 has rank",pari.ellrank(pari.ellminimalmodel(E)))
