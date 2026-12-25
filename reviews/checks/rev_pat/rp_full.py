# Written with Claude (an AI model) for this project: program of the separate AI review REV_PAT, copied unedited below this line
# except machine paths (now <workspace>/); it ran in the review's own folder, beside files that are not in the repository.
# REV_PAT: own derivation of the "discriminant method" for full-support orbits of p*q*r.
# For a row j without zero: Y_a = Im(u * e_a * W_a^(e_a)), e_a = K[j][a], W_a = monomial in the other two blocks.
# E1 = Im(u V1), E2 = Im(u V2)  =>  G = Im(V1 conj(V2)) = 0.  If G has a single frequency f in the block X:
# G = A cos(f x) + B sin(f x) + c0 and D = A^2 + B^2 - c0^2 must be a rational square.
import json, sys
import sympy as sp
X,T,c,s,k=sp.symbols('X T c s k')
orb=json.load(open("<workspace>/rev_pat/rp_three_orbits.json"))
def conj(e): return sp.expand(e.subs({X:1/X,T:1/T},simultaneous=True))
def analyse(K, want):
    out=[]
    for j in range(3):
        if 0 in K[j]: continue
        others=[i for i in range(3) if i!=j]
        for (ix,iz) in (others, others[::-1]):
            W=[]
            for a in range(4):
                e=K[j][a]
                W.append(e*X**(e*K[ix][a])*T**(e*K[iz][a]))
            V1=W[2]-W[0]-W[1]; V2=W[3]-W[0]+W[1]
            G=sp.expand((V1*conj(V2)-conj(V1)*V2)/(2*sp.I))
            P=sp.Poly(sp.expand(G*X**8),X)   # Laurent in X shifted
            coeffs={m[0]-8:co for m,co in zip(P.monoms(),P.coeffs())}
            freqs=sorted(set(abs(f) for f in coeffs if f!=0))
            if len(freqs)!=1: out.append((j,ix,iz,"frequencies in X: %s"%freqs,None)); continue
            f=freqs[0]
            D=sp.expand(4*coeffs.get(f,0)*coeffs.get(-f,0)-coeffs.get(0,0)**2)
            Dcs=sp.expand(D.subs(T,c+sp.I*s))
            # 1/T = c - I s : handle negative powers by multiplying out
            Dcs=sp.expand(sp.together(D).subs(T,c+sp.I*s))
            num,den=sp.fraction(sp.together(D))
            # den is a power of T: |T| = 1 so 1/T^m = (c - I s)^m
            m=sp.degree(den,T) if den!=1 else 0
            expr=sp.expand(num.subs(T,c+sp.I*s)*(c-sp.I*s)**m/ (den/T**m if m else den))
            expr=sp.expand(sp.rem(sp.Poly(expr,s),sp.Poly(s**2+c**2-1,s)).as_expr())
            if expr.has(s) or sp.im(sp.expand(expr))!=0 and expr.has(sp.I):
                out.append((j,ix,iz,"f=%d, D not a function of cos alone: %s"%(f,sp.factor(expr)),None)); continue
            q=sp.factor(expr)
            # as a function of kappa = c^2 if even in c
            pc=sp.Poly(expr,c)
            even=all(mm[0]%2==0 for mm in pc.monoms())
            qk=sp.factor(sum(co*k**(mm[0]//2) for mm,co in zip(pc.monoms(),pc.coeffs()))) if even else None
            out.append((j,ix,iz,"f=%d, D = %s"%(f,q),qk))
    return out
for o in orb:
    key=(tuple(o["key"][0]),tuple(o["key"][1]))
    if key in (((1,1),(1,1)),((1,1),(2,2))):
        print("K =",o["K"],"mu =",o["mu"],"class",key)
        for r in analyse(o["K"],None):
            print("   full row %d, X = block %d, remaining block %d: %s"%(r[0],r[1],r[2],r[3]), ("; in kappa=cos^2: %s"%r[4]) if r[4] is not None else "")
