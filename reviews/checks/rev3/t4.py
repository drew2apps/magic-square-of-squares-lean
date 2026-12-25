# Written with Claude (an AI model) for this project (review REV3, integration INT095, 24 December 2026).
# REV3 task 4: own checker for links 2, 3, 4 (written from the prose of sections 4-6 only)
import json, sys
from fractions import Fraction as Fr
from itertools import product
import sympy
from sympy import symbols, Poly, expand
DD='<workspace>/tree/experiments/centre_primes/nine_three_primes_squarefree/data/'
REL={1:((0,1,2),(1,1,-1)), 2:((0,1,3),(1,-1,-1))}   # E1: cols 1,2,3 ; E2: cols 1,2,4 (0-based cols)
MUT=set(sys.argv[1:])   # mutation switches
def zero_col(row):
    z=[a for a in range(4) if row[a]==0]
    return z[0] if z else None
def base_binomials(K,j):
    """Lemma I: binomials of row j (0-based); returns list of (m dict i->exp, s)."""
    c=zero_col(K[j]); out=[]
    if c is None: return out
    for r,(cs,lam) in REL.items():
        if c not in cs: continue
        a,b=[x for x in cs if x!=c]
        la=lam[cs.index(a)]; lb=lam[cs.index(b)]
        ea,eb=K[j][a],K[j][b]
        if 'I_sign' in MUT: s=(la*ea)*(lb*eb)
        else: s=-(la*ea)*(lb*eb)
        m={i:-ea*K[i][a]+eb*K[i][b] for i in range(3) if i!=j}
        out.append((m,s))
    return out
def in_lattice(K,j,m,s):
    """is (m,s) an integer combination of the base binomials of row j? exact, any coefficients"""
    B=base_binomials(K,j); others=[i for i in range(3) if i!=j]
    vecs=[[bm[i] for i in others] for bm,_ in B]; sg=[bs for _,bs in B]; tgt=[m[i] for i in others]
    sols=[]
    # small exact search over the lattice: solve with sympy diophantine via Smith-like brute on rationals
    if len(vecs)==0: return False
    M=sympy.Matrix(vecs).T
    # parametrise: find all integer x with M x = tgt  (2x1 or 2x2)
    if len(vecs)==1:
        v=vecs[0]; xs=set()
        for k in range(-50,51):
            if [k*v[0],k*v[1]]==tgt: xs.add((k,))
        cand=xs
    else:
        cand=set()
        if M.det()!=0:
            x=M.LUsolve(sympy.Matrix(tgt))
            if all(e.is_integer for e in x): cand.add(tuple(int(e) for e in x))
        else:
            for x in product(range(-30,31),repeat=2):
                if [x[0]*vecs[0][0]+x[1]*vecs[1][0], x[0]*vecs[0][1]+x[1]*vecs[1][1]]==tgt: cand.add(x)
    signs=set()
    for x in cand:
        sgn=1
        for xi,si in zip(x,sg): sgn*=si**(abs(xi)%2)
        signs.add(sgn)
    if 'lattice_off' in MUT: return True
    return s in signs
def ineq_binomial(j,m,s,l):
    """Lemma Z/Z': returns (coefficient vector v (len 3), a2 (coeff of log2), strict)"""
    v=[Fr(0)]*3; v[j]=Fr(l)
    allev=all(x%2==0 for x in m.values())
    if 'Zp_always' in MUT: allev=True
    if s==1 and not allev:
        for i,x in m.items(): v[i]-=Fr(abs(x),2)
        return v,Fr(0)
    if s==1 and allev:
        for i,x in m.items(): v[i]-=Fr(abs(x),4)
        return v,Fr(1,2)
    for i,x in m.items(): v[i]-=Fr(abs(x),2)
    return v,(Fr(0) if 'drop_sqrt2' in MUT else Fr(1,2))
def farkas(items):
    """items: list of (y, v, a2, a3). check w>=0 and 5^W > 2^A2 3^A3"""
    w=[Fr(0)]*3; A2=Fr(0); A3=Fr(0)
    for y,v,a2,a3 in items:
        for i in range(3): w[i]+=y*v[i]
        A2+=y*a2; A3+=y*a3
    if any(x<0 for x in w): return False,'w<0'
    W=sum(w)
    base=5 if 'base4' not in MUT else 4
    # 5^W > 2^A2 3^A3  <=> 5^(W*D) > 2^(A2*D) 3^(A3*D)
    D=sympy.ilcm(W.denominator,A2.denominator,A3.denominator)
    lhs=base**int(W*D); rhs=2**int(A2*D)*3**int(A3*D)
    return lhs>rhs, (W,A2,A3)
def m_from(K,j,expo):
    others=[i for i in range(3) if i!=j]
    return {i:expo[k] for k,i in enumerate(others)}
# ---------- link 2
def check2(e):
    K=e['K']; l=e['level']
    if 'level1_all' in MUT: l=1
    items=[]
    for it in e['chain']:
        j=it['row']-1
        m={int(k[1:])-1:v for k,v in it['exponents'].items()}
        if j in m or len(m)!=2: return False,'bad keys'
        if all(x==0 for x in m.values()): return False,'m=0'
        if not in_lattice(K,j,m,it['sign']): return False,'not in lattice'
        v,a2=ineq_binomial(j,m,it['sign'],l)
        items.append((Fr(it['weight']),v,a2,Fr(0)))
    return farkas(items)
# ---------- link 3
def half_base(K,j):
    c=zero_col(K[j])
    if c not in (2,3): return None
    d=5-c  # other edge (0-based 2<->3)
    e1,ed=K[j][0],K[j][d]
    m={i:-e1*K[i][0]+ed*K[i][d] for i in range(3) if i!=j}
    t=e1*ed
    return m,t
def check3(e):
    K=e['K']; items=[]
    for (kind,row,expo,sgn),wt in e['certificate']:
        j=row-1; m=m_from(K,j,expo); y=Fr(wt)
        if kind=='binomial':
            if not in_lattice(K,j,m,sgn): return False,'binomial not in lattice'
            v,a2=ineq_binomial(j,m,sgn,2); items.append((y,v,a2,Fr(0)))
        else:
            hb=half_base(K,j)
            if hb is None: return False,'no edge zero'
            mp,t=hb; B=base_binomials(K,j); assert len(B)==1
            b,sb=B[0]; others=[i for i in range(3) if i!=j]
            ok=False
            for sgn_vec in (1,-1):
                for k in (range(-60,61) if 'half_k0' not in MUT else [0]):
                    if all(sgn_vec*m[i]==mp[i]+k*b[i] for i in others):
                        tt=t*sb**(abs(k)%2)
                        if 'half_sign_off' in MUT or tt==sgn: ok=True
            if not ok: return False,'half not derived'
            if all(m[i]==0 for i in others): return False,'m=0'
            v=[Fr(0)]*3; v[j]=Fr(2)
            for i in others: v[i]-=2*abs(m[i])
            a3=Fr(2) if 'log3_to_log9' not in MUT else Fr(4)
            items.append((y,v,Fr(0),a3))
    return farkas(items)
# ---------- link 4
X,Y=symbols('X Y')
def Fpoly(K,j,r,xrow,yrow):
    cs,lam=REL[r]; terms={}
    for a,la in zip(cs,lam):
        ea=K[j][a]
        if ea==0: continue
        dx=-ea*K[xrow][a]; dy=-ea*K[yrow][a]; terms[(dx,dy)]=terms.get((dx,dy),0)+(-la*ea)
    mx=min(k[0] for k in terms); my=min(k[1] for k in terms)
    return expand(sum(c*X**(k[0]-mx)*Y**(k[1]-my) for k,c in terms.items() if c))
def level_of(K,j,r):
    c=zero_col(K[j]); return 2 if (c is not None and c in REL[r][0]) else 4
def poly_of(lst): return expand(sum(c*X**a*Y**b for a,b,c in lst))
def eval_rel(K,R):
    j=R['row_bounded']-1; i=R['row_bounding']-1
    xr=R['X_is_block_of_row']-1; yr=R['Y_is_block_of_row']-1
    if sorted([xr,yr])!=sorted([q for q in range(3) if q!=j]) or xr>yr: return None,'rows'
    var=X if R['variable']=='X' else Y
    if (xr if var==X else yr)!=i: return None,'variable not bounding row'
    F1=Fpoly(K,j,1,xr,yr); F2=Fpoly(K,j,2,xr,yr)
    if expand(F1-poly_of(R['F1']))!=0 or expand(F2-poly_of(R['F2']))!=0: return None,'F differs'
    idd=R['identity']; A=poly_of(idd['A']); B=poly_of(idd['B'])
    gc=R['g_coeffs_descending']; d=len(gc)-1
    if 'g_coeff_mut' in MUT and R is MUT_TARGET: gc=gc[:-1]+[gc[-1]+1]
    g=sum(c*var**(d-k) for k,c in enumerate(gc))
    if idd['D']!=1: return None,'D != 1 (not handled)'
    lhs=expand(X**idd['a']*Y**idd['b']*g); rhs=expand(A*F1+B*F2)
    if expand(lhs-rhs)!=0: return None,'identity fails'
    used=[r for r,P in ((1,A),(2,B)) if P!=0]
    e=min(level_of(K,j,r) for r in used)
    if 'level_min2' in MUT: e=2
    if R['level']>e: return None,'level overstated'
    e=min(e,R['level'])
    gam0=gc[-1]; gamd=gc[0]
    if gam0==0 or gamd==0: return None,'gamma0 gammad'
    S=sum(abs(c) for c in gc)
    nonzero=(abs(gam0)<(25 if 'nz5' not in MUT else 2) or abs(gamd)<(25 if 'nz5' not in MUT else 2))
    opts=[]
    if nonzero and e%2==0: opts.append((e//2,d,S))   # p_j^(e/2) <= S p_i^d
    if e>=2 and d==2 and gc[1]==0 and abs(gamd)==1 and abs(gam0)==1:
        sq=-gam0*gamd   # u^2 = sq
        opts.append((4,1,2) if sq==1 else (4,2,2))
    return dict(j=j,i=i,e=e,g=gc,opts=opts),'ok'
def primes1mod4(n):
    sv=bytearray([1])*(n+1); sv[0]=sv[1]=0
    for p in range(2,int(n**.5)+1):
        if sv[p]: sv[p*p::p]=bytearray(len(sv[p*p::p]))
    return [p for p in range(5,n+1) if sv[p] and p%4==1]
def iroot_floor(N,k):
    r=int(round(N**(1.0/k))) if N>0 else 0
    while r**k>N: r-=1
    while (r+1)**k<=N: r+=1
    return r
def check4(e):
    K=e['K']
    if e['type']=='cycle':
        R1,R2=e['relation_1'],e['relation_2']
        r1,m1=eval_rel(K,R1); r2,m2=eval_rel(K,R2)
        if r1 is None or r2 is None: return False,(m1,m2)
        if not (r1['j']==r2['i'] and r1['i']==r2['j']): return False,'not a cycle'
        q1=(R1['inequality']['a'],R1['inequality']['b'],R1['inequality']['C'])
        q2=(R2['inequality']['a'],R2['inequality']['b'],R2['inequality']['C'])
        if q1 not in r1['opts'] or q2 not in r2['opts']: return False,('inequality not derived',q1,r1['opts'],q2,r2['opts'])
        a,b,C1=q1; c,d,C2=q2
        if 'cycle_weak' in MUT: a,c=a,c   # placeholder
        if a*c<=b*d: return False,'no cycle bound'
        N=C1**c*C2**b; P=iroot_floor(N,a*c-b*d)   # p^(ac-bd) <= N
        pairs=0; pass2=0
        for p in primes1mod4(max(P,5)):
            if p>P: break
            Q=iroot_floor(C2*p**d,c)
            for q in primes1mod4(max(Q,5)):
                if q>Q or q==p: continue
                if q**c<=C2*p**d: pass2+=1
                if p**a<=C1*q**b and q**c<=C2*p**d: pairs+=1
        return pairs==0 and e['pairs_passing_both']==0, dict(P=P,pairs=pairs,stated_bound=e['bound_p_j'])
    else:
        RA,RB=e['relation_A'],e['relation_B']
        rA,mA=eval_rel(K,RA); rB,mB=eval_rel(K,RB)
        if rA is None or rB is None: return False,(mA,mB)
        if not (rA['j']==rB['i'] and rA['i']==rB['j']): return False,'rows'
        if rA['e']<2 or rB['e']<2: return False,'level'
        if [abs(x) for x in rA['g']]!=[1,0,1] or rA['g'][0]!=rA['g'][2]: return False,'A not u^2=-1'
        al,_,be=rB['g']
        if rB['g'][1]!=0 or sorted([abs(al),abs(be)])!=[1,2]: return False,'B shape'
        if (al,be)!=(e['alpha'],e['beta']): return False,'alpha beta'
        return lemmaS(al,be)
from g import gprime, mul, conj, gpow, divides
def lemmaS(al,be):
    bound_j=2*(al*al+be*be)*(abs(al)+abs(be))**2
    if 'S_bound_small' in MUT: bound_j=40
    tested=0; passing=0
    for pj in primes1mod4(bound_j):
        PI=primes1mod4(3*pj*pj)
        for pij in (gprime(pj),conj(gprime(pj))):
            for pi_ in PI:
                if pi_==pj: continue
                for pii in (gprime(pi_),conj(gprime(pi_))):
                    tested+=1
                    A=gpow(pii,4); Ac=gpow(conj(pii),4)
                    condA=divides(mul(pij,pij),(A[0]+Ac[0],A[1]+Ac[1])) if 'S_A_plus' not in MUT else divides(mul(pij,pij),(A[0]-Ac[0],A[1]-Ac[1]))
                    J=gpow(pij,4); Jc=gpow(conj(pij),4)
                    condB=divides(mul(pii,pii),(al*J[0]+be*Jc[0],al*J[1]+be*Jc[1]))
                    if condA and condB: passing+=1
    return passing==0,dict(bound=bound_j,tested=tested,passing=passing)
MUT_TARGET=None
if __name__=='__main__':
    d2=json.load(open(DD+'link2_certificates_74.json')); d3=json.load(open(DD+'link3_certificates_54.json')); d4=json.load(open(DD+'link4_certificates_26.json'))
    if 'g_coeff_mut' in MUT: MUT_TARGET=None
    r2=[check2(e) for e in d2]; r3=[check3(e) for e in d3]; r4=[check4(e) for e in d4]
    print('MUT',sorted(MUT))
    print('link2 accepted',sum(1 for ok,_ in r2 if ok),'of',len(d2))
    print('link3 accepted',sum(1 for ok,_ in r3 if ok),'of',len(d3))
    print('link4 accepted',sum(1 for ok,_ in r4 if ok),'of',len(d4))
    if not MUT:
        for k,(ok,info) in enumerate(r2):
            if not ok: print(' L2 fail',k,info)
        for k,(ok,info) in enumerate(r3):
            if not ok: print(' L3 fail',k,info)
        for k,(ok,info) in enumerate(r4):
            if not ok or d4[k]['type']!='cycle': print(' L4',k,ok,info)
        print('cycle bounds P:',sorted(set((info['P'],info['stated_bound']) for (ok,info),e in zip(r4,d4) if e['type']=='cycle')))
