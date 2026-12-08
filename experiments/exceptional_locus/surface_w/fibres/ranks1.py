# Written with Claude (an AI model). Ranks of the genus-1 quotients of the fibre F_tau of W (fixed tau).
# Release 0.9.2 (R092): the ranks of the genus-1 quotients of a fibre F_tau. Supports the LEDGER row "The surface W
# and its fibres" (section "The surface W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run
# from this folder.
import cypari2, itertools, math
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
print(pari('version()'))
def lam(r,s):
    s1,s2=r*r-s*s,2*r*s
    return pari(f"({s1}-{s2})/({s1}+{s2})")
def rank(quartic):
    E=pari.ellinit(pari.ellfromeqn(pari(f"y^2-({quartic})")))
    E=pari.ellminimalmodel(E)
    R=pari.ellrank(E)   # [r_lower, r_upper, ...]
    return int(R[0]),int(R[1])
taus=[(r,s) for r in range(2,9) for s in range(1,r) if math.gcd(r,s)==1]
for r,s in taus[:14]:
    L=lam(r,s)
    qs={'E1w':f"(x^2+1)*(x^2+({L})^2)", 'E12':f"(x^2+({L})^2)*(({L})^2*x^2+1)",
        'Ea':f"(x+({L})^2)*(({L})^2*x+1)*(x+1)", 'Eb':f"x*(x+({L})^2)*(({L})^2*x+1)*(x+1)"}
    out={k:rank(v) for k,v in qs.items()}
    print((r,s),'lambda',L,out)
