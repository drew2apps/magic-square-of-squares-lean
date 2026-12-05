# Written by an AI model (Claude); not read by a person.
# E_08: y^2 = x(x-a^2)(x-b^2), a=m^2-n^2, b=m^2+n^2, c=2mn (gcd(m,n)=1, m-n odd).
# Explicit 2-Selmer matrix from the local images found by p-adic sampling (sel08.py, mine.py, two.py):
#   real place: d1 > 0
#   p | mn odd:            W_p = {(1, *)}            (d1 a local square)
#   q | b:                 W_q = {(*, 1)}            (d2 a local square)
#   p | m+-n, p = 1 mod 4: W_p = {(d, d)}            (d1*d2 a local square)
#   p | m+-n, p = 3 mod 4: W_p = units x units
#   p = 2, v2(mn) = 1:     W_2 = {d1 in {1,5}, d2 odd}
#   p = 2, v2(mn) >= 2:    W_2 = {d1 = 1, d2 any}
# Selmer = kernel of the F2 matrix M(m,n) built from these rules. One program.
from sympy import factorint
def leg(u,p):
    u%=p
    return 0 if pow(u,(p-1)//2,p)==1 else 1
def vp(x,p):
    v=0
    while x%p==0: x//=p; v+=1
    return v
def unitpart(x,p): return x//p**vp(x,p)
def matrix(m,n):
    a=m*m-n*n; b=m*m+n*n; c=2*m*n
    fa=factorint(abs(a)); fb=factorint(b); fmn=factorint(m*n)
    Pb=sorted(fb); Pmn=sorted(p for p in fmn if p>2); Ppm1=sorted(p for p in fa if p%4==1); Ppm3=sorted(p for p in fa if p%4==3)
    v2=vp(m*n,2)
    # unknown vector: d1 = 2^al * prod_{Pb} q^x * prod_{Ppm1} p^y ; d2 = (-1)^be 2^ga prod_{Pmn} p^z prod_{Ppm1} p^y
    # real: d1>0 already. 2-adic: al=0 always; ga free iff v2>=2.
    var=['be']+(['ga'] if v2>=2 else [])+['x%d'%q for q in Pb]+['z%d'%p for p in Pmn]+['y%d'%p for p in Ppm1]
    idx={v:i for i,v in enumerate(var)}
    def d1vec(p):  # Legendre bits of each d1-generator at prime p (unit primes only)
        r=[0]*len(var)
        for q in Pb:
            if q!=p: r[idx['x%d'%q]]^=leg(q,p)
        for s in Ppm1:
            if s!=p: r[idx['y%d'%s]]^=leg(s,p)
        return r
    def d2vec(p):
        r=[0]*len(var)
        r[idx['be']]^=leg(-1,p)
        if 'ga' in idx: r[idx['ga']]^=leg(2,p)
        for s in Pmn:
            if s!=p: r[idx['z%d'%s]]^=leg(s,p)
        for s in Ppm1:
            if s!=p: r[idx['y%d'%s]]^=leg(s,p)
        return r
    rows=[]; labels=[]
    for p in Pmn: rows.append(d1vec(p)); labels.append('p|mn %d'%p)
    for q in Pb: rows.append(d2vec(q)); labels.append('q|b %d'%q)
    for p in Ppm1:
        r=[x^y for x,y in zip(d1vec(p),d2vec(p))]
        # p appears with exponent y_p in both; unit part of d1*d2/p^2y: leg contributions of other primes already; p itself contributes nothing
        rows.append(r); labels.append('p|a %d'%p)
    if v2>=2:
        r=[0]*len(var)
        for q in Pb: r[idx['x%d'%q]]=1 if q%8==5 else 0
        for p in Ppm1: r[idx['y%d'%p]]=1 if p%8==5 else 0
        rows.append(r); labels.append('2-adic: d1 = 1 mod 8')
    return var,rows,labels
def rank2(rows):
    basis=[]
    for r in rows:
        x=int(''.join(map(str,r)) or '0',2)
        for b_ in basis: x=min(x,x^b_)
        if x: basis.append(x)
    return len(basis)
def seldim(m,n):
    var,rows,_=matrix(m,n)
    return len(var)-rank2(rows)
if __name__=='__main__':
    import sys
    m,n=int(sys.argv[1]),int(sys.argv[2])
    var,rows,labels=matrix(m,n)
    print('unknowns',var)
    for l,r in zip(labels,rows): print(l.ljust(24),''.join(map(str,r)))
    print('dim Sel2 =',len(var)-rank2(rows))
