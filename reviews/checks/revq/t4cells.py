# Written with Claude (an AI model) for this project. REVQ task 4: L_2 by residue cells, from the note's description.
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4pt import hil, flag, gm
from fractions import Fraction as Fr
def v2i(x):
    if x==0: return 10**9
    v=0
    while x%2==0: x//=2; v+=1
    return v
def cls(x):  # (v, unit mod 8) of nonzero integer
    v=v2i(x); return (v,(x>>v)%8)
def isqrt2(F,prec):  # F integer, square class decided; return y with y^2=F to rel. precision prec bits
    v=v2i(F); u=F>>v; r=1
    for j in range(3,prec+2):
        if (r*r-u)%(2**(j+1)): r+=2**(j-1)
    return r<<(v//2)
def run(pi,maxdepth,maxcells=400000):
    a0,b0=pi
    def Tpoly(ch,x):  # chart 0: tau=(x:1); chart 1: tau=(1:y), y in 2Z2 -> pass y
        t=(x,1) if ch==0 else (1,x)
        return gm(pi,gm(t,t))
    stack=[]
    for ch1,a1,n1 in [(0,0,1),(0,1,1),(1,0,1)]:
        for ch2,a2,n2 in [(0,0,1),(0,1,1),(1,0,1)]:
            stack.append((ch1,a1,n1,ch2,a2,n2))
    decided=0; failed=0; undecided=0; vals=set(); cells=0; umeas=0.0
    while stack:
        c=stack.pop(); cells+=1
        if cells>maxcells: return dict(stopped=True,decided=decided,failed=failed,undecided=undecided+len(stack),vals=vals)
        ch1,a1,n1,ch2,a2,n2=c
        p=min(n1,n2)
        s1,s2=Tpoly(ch1,a1); t1,t2=Tpoly(ch2,a2)
        A,B=t1+t2,t1-t2
        X3,Y3=A*s1,B*s2; X4,Y4=B*s1,A*s2
        F=[X3*X3+Y3*Y3, X4*X4+Y4*Y4, ((s1+s2)*t1)**2+((s1-s2)*t2)**2, ((s1-s2)*t1)**2+((s1+s2)*t2)**2]
        status='ok'; fail=False
        for f in F:
            if f==0 or v2i(f)+3>p: status='split'; continue
            v,u=cls(f)
            if v%2 or u!=1: fail=True
        if fail: failed+=1; continue
        if status=='ok':
            q=[s1*s2,s1]
            if any(x==0 or v2i(x)+3>p for x in q): status='split'
        if status=='ok':
            vy=v2i(F[0])//2
            if 2*vy+4>p: status='split'
        if status=='ok':
            y=isqrt2(F[0],p+4)
            res=set()
            for sg in (1,-1):
                yy=sg*y; ypl=yy+Y3
                lim=p-vy-1
                if ypl==0 or v2i(ypl)+3>lim: status='split'; break
                cy=cls(yy); cp=cls(ypl)
                b=(cy[0]+cp[0],(cy[1]*cp[1])%8)
                inv=(hil((1,1),cy)+hil(cls(s1*s2),b)+hil((1,1),cls(s1)))%2
                res.add(inv)
        if status=='ok':
            if len(res)==1: decided+=1; vals|=res; continue
            status='split'
        # split
        if max(n1,n2)>=maxdepth and min(n1,n2)>=maxdepth:
            undecided+=1; umeas+=2.0**(-n1-n2); continue
        if n1<=n2 and n1<maxdepth:
            for e in (0,1): stack.append((ch1,a1+e*2**n1,n1+1,ch2,a2,n2))
        else:
            for e in (0,1): stack.append((ch1,a1,n1,ch2,a2+e*2**n2,n2+1))
    return dict(stopped=False,decided=decided,failed=failed,undecided=undecided,umeas=umeas,vals=vals,cells=cells)
if __name__=='__main__':
    for pi in [(1,4*int(sys.argv[2])) ] if len(sys.argv)>2 else []:
        pass
    pis=[(-31,-16),(-31,-20),(-29,-16),(-29,-20),(-27,-32),(-27,-28),(-25,-32),(-25,-28)]
    D=int(sys.argv[1]) if len(sys.argv)>1 else 14
    for pi in pis:
        t0=time.time(); r=run(pi,D)
        print(pi,(pi[0]%8,pi[1]%8),'flag',flag(pi),r,'%.1fs'%(time.time()-t0),flush=True)
