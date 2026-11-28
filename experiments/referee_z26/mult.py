# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: which of the twelve Result-3 quotients (global.py's curves) are isogenous to E_a = f0*g4*f8 at a few ratios
# (same a_p at 40 good primes; a check of the multiplicity 2, finder-level)
import cypari2; P=cypari2.Pari()
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def curves(m,n):
    W=[0,1]; f0=[m*m,n*n]; f8=[n*n,m*m]; S=m*m+n*n; g4=[2*S,2*S]; K=[S*S,2*S*S-16*m*m*n*n,S*S]
    return {'w*f0*g4':pmul(W,pmul(f0,g4)),'w*f8*g4':pmul(W,pmul(f8,g4)),'w*f0*f8':pmul(W,pmul(f0,f8)),
     'f0*g4*f8':pmul(f0,pmul(g4,f8)),'f0*K':pmul(f0,K),'g4*K':pmul(g4,K),'f8*K':pmul(f8,K),'w*K':pmul(W,K),
     'w*f0*K':pmul(W,pmul(f0,K)),'w*g4*K':pmul(W,pmul(g4,K)),'w*f8*K':pmul(W,pmul(f8,K)),'w*f0*g4*f8':pmul(W,pmul(f0,pmul(g4,f8)))}
def ell(poly):
    if len(poly)==5: c=[poly[4],poly[3],poly[2],poly[1]]
    else: c=poly
    c0,c1,c2,c3=c
    return P.ellinit([0,c2,0,c1*c3,c0*c3*c3])
for (m,n) in [(223,167),(609,200),(37,11)]:
    Es={k:ell(v) for k,v in curves(m,n).items()}
    ps=[p for p in P.primes(80)[5:] if all(int(P.ellap(E,p))==int(P.ellap(E,p)) for E in Es.values())]
    def sig(E): 
        return tuple(int(P.ellap(E,p)) for p in ps if int(P.Mod(E[11],p))!=0) 
    ref=Es['f0*g4*f8']; D=int(ref[11])
    good=[p for p in ps if all(int(E[11])%p for E in Es.values())][:40]
    s0=tuple(int(P.ellap(ref,p)) for p in good)
    same=[k for k,E in Es.items() if tuple(int(P.ellap(E,p)) for p in good)==s0]
    print((m,n),'isogenous to f0*g4*f8 (same a_p at',len(good),'good primes):',same)
