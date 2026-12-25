# Written with Claude (an AI model) for this project. REVQ task 4: L_2 by residue cells, bilinear decision rule.
# Gamma1 = (2,y3) + (s1, 2 y3 (y3+Y3)) + (s2, y3 (y3+Y3)) at 2 (k a 2-adic square). A symbol whose second entry is a
# square class is 0 whatever the first entry. Class of y3+Y3 taken from y3-Y3 when it is the smaller (product X3^2).
import sys, time
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t4pt import hil, flag, gm
def v2i(x):
    if x==0: return 10**9
    v=0
    while x%2==0: x//=2; v+=1
    return v
def cls(x): v=v2i(x); return (v,(x>>v)%8)
def det(x,lim):  # class of integer value x known to precision 2^lim (absolute); None if undetermined
    if x==0: return None
    v=v2i(x)
    return cls(x) if v+3<=lim else None
def issqc(c): return c[0]%2==0 and c[1]==1
def mulc(a,b): return (a[0]+b[0],(a[1]*b[1])%8)
def isqrt2(F,prec):
    v=v2i(F); u=F>>v; r=1
    for j in range(3,prec+2):
        if (r*r-u)%(2**(j+1)): r+=2**(j-1)
    return r<<(v//2)
def run(pi,maxdepth,maxcells):
    def Tp(ch,x):
        t=(x,1) if ch==0 else (1,x)
        return gm(pi,gm(t,t))
    stack=[(c1,a1,1,c2,a2,1) for c1,a1 in [(0,0),(0,1),(1,0)] for c2,a2 in [(0,0),(0,1),(1,0)]]
    st=dict(decided=0,failed=0,undecided=0,umeas=0.0,cells=0); vals=set()
    while stack:
        ch1,a1,n1,ch2,a2,n2=stack.pop(); st['cells']+=1
        if st['cells']>maxcells: st['stopped']=len(stack); break
        p=min(n1,n2)
        s1,s2=Tp(ch1,a1); t1,t2=Tp(ch2,a2)
        A,B=t1+t2,t1-t2
        X3,Y3=A*s1,B*s2; X4,Y4=B*s1,A*s2
        F=[X3*X3+Y3*Y3, X4*X4+Y4*Y4, ((s1+s2)*t1)**2+((s1-s2)*t2)**2, ((s1-s2)*t1)**2+((s1+s2)*t2)**2]
        ok=True; fail=False
        for f in F:
            c=det(f,p)
            if c is None: ok=False
            elif not issqc(c): fail=True
        if fail: st['failed']+=1; continue
        if ok:
            vy=v2i(F[0])//2
            # y3 known to absolute precision 2^(p-vy-1)
            lim=p-vy-1
            y=isqrt2(F[0],p+6)
            res=set()
            for sg in (1,-1):
                yy=sg*y
                cy=det(yy,lim)
                if cy is None: ok=False;break
                ap=yy+Y3; am=yy-Y3
                if ap!=0 and am!=0 and v2i(ap)>v2i(am):
                    cam=det(am,lim)
                    if cam is None or X3==0: ok=False;break
                    cp=cam   # (y3+Y3)(y3-Y3) = X3^2
                else:
                    cp=det(ap,lim)
                    if cp is None: ok=False;break
                b2=mulc(cy,cp)          # y3(y3+Y3)
                b1=mulc((1,1),b2)        # 2 y3 (y3+Y3)
                inv=0  # MUTATION: (2,y3) dropped
                for a,b in ((s1,b1),(s2,b2)):
                    if issqc(b): continue
                    ca=det(a,p)
                    if ca is None: ok=False;break
                    inv^=hil(ca,b)
                if not ok: break
                res.add(inv)
            if ok and len(res)==1: st['decided']+=1; vals|=res; continue
        if n1>=maxdepth and n2>=maxdepth:
            st['undecided']+=1; st['umeas']+=2.0**(-n1-n2); continue
        if n1<=n2:
            for e in (0,1): stack.append((ch1,a1+e*2**n1,n1+1,ch2,a2,n2))
        else:
            for e in (0,1): stack.append((ch1,a1,n1,ch2,a2+e*2**n2,n2+1))
    st['vals']=vals
    return st
if __name__=='__main__':
    pi=(int(sys.argv[1]),int(sys.argv[2])); D=int(sys.argv[3]); M=int(sys.argv[4])
    t0=time.time(); r=run(pi,D,M)
    print(pi,(pi[0]%8,pi[1]%8),'flag',flag(pi),'depth',D,r,'%.1fs'%(time.time()-t0),flush=True)
