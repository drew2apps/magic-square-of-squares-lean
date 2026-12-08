# Written with Claude (an AI model). Ranks of the elliptic curves E' (from H12: y^2 = C1*C2*Wt) and E'' (from
# H34: y^2 = C3*C4*Wt) on the 14 bad fibres. Both genus-2 curves are y^2 = h(x^2) with T^3 h(1/T) = h(T), so each has
# two independent maps to one elliptic curve (x -> T = x^2 and x -> T = 1/x^2), as in experiments/census/ea_dm.
import cypari2, math, sys, json
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
BAD=[(4,1),(5,2),(8,7),(9,4),(10,1),(10,3),(11,2),(11,8),(11,10),(12,7),(12,11),(13,6),(13,8),(13,10)]
out={}
for r,s in BAD:
    s1,s2=r*r-s*s,2*r*s; A,B=s1+s2,s1-s2; N=s1*s1+s2*s2; M=s1*s1-s2*s2
    # E': Y^2 = (X+A^2B^2)(X+A^4)(X+B^4), X = A^2 B^2 x^2  (c = A^2 B^2)
    Ep=pari.ellinit(pari(f"[0,{A**4+B**4+A*A*B*B},0,{A**4*B**4+A**2*B**2*(A**4+B**4)},{A**6*B**6}]"))
    # E'': Y^2 = (X+N^2)(X^2+(2N^2-4M^2)X+N^4), X = N^2 x^2 (c = N^2)
    pol=pari(f"(x+{N*N})*(x^2+({2*N*N-4*M*M})*x+{N**4})")
    Epp=pari.ellinit(pari(f"[0,{pari.polcoef(pol,2)},0,{pari.polcoef(pol,1)},{pari.polcoef(pol,0)}]"))
    # E_T (isogenous to E1w): Y^2 = X(X+A^2)(X+B^2), X = A^2 x^2 ; E3w image: Y^2 = X*(N^2 X^2+(2N^2-4M^2)... skipped
    row={}
    for name,E in (("Ep",Ep),("Epp",Epp)):
        R=pari.ellrank(E,3); T=pari.elltors(E)
        row[name]=dict(rank=[int(R[0]),int(R[1])],tors=str(T[1]),cond_bits=len(str(pari.ellglobalred(E)[0])))
    out[f"{r},{s}"]=row
    print((r,s),row,flush=True)
json.dump(out,open('ranks_h.json','w'),indent=1)
