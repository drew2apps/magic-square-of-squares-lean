# Written with Claude (an AI model). Reviewer's own exact checks per fibre (uses r_fibre.gp helpers):
# degenerate images = {0,1,i,1+i}G + {O,(0,0)}; image of P_tri = 2*eps*G; conj(G) vs iG; kappa; (1+i)-divisibility
# of G + T via the 2-isogeny criterion (P in (1+i)S(Q(i)) iff x(P) is a square in Q(i)).
import cypari2, json
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
pari('read("r_fibre.gp")')
def run(r, s):
    pari(f'F=fib({r},{s}); n=F[5]; ch=F[6]; ab=F[3]; M=F[4]; E=ellinit([0,0,0,4*n^2,0]); nf=nfinit(a^2+1)')
    pari('TT=[[0],[0,0],[2*I*n,0],[-2*I*n,0]]; G=dmap(F,I,1); BB=[[0],G,mulI(G),elladd(E,G,mulI(G))]')
    names = ['0','1','i','1+i']; out = {}
    for xv in ['1','-1','I','-I']:
        for sg in (1,-1):
            pari(f'P=dmap(F,{xv},{sg})'); assert pari('ellisoncurve(E,P)')
            hits = [f'{names[j]}+T{m}' for j in range(4) for m in range(4) if pari(f'elladd(E,BB[{j+1}],TT[{m+1}])==P')]
            out[f'x={xv}{"+" if sg>0 else "-"}'] = hits
    pari('Pt=[ch^2/4, ch*(ab^2-4*M^2)/8]'); assert pari('ellisoncurve(ellinit([0,0,0,-n^2,0]),Pt)')
    pari('PtS=[2*I*Pt[1],(2*I-2)*Pt[2]]'); assert pari('ellisoncurve(E,PtS)')
    rel = [nm for nm, ex in [('G','G'),('-G','ellneg(E,G)'),('iG','mulI(G)'),('-iG','ellneg(E,mulI(G))')] if pari(f'ellmul(E,{ex},2)==PtS')]
    kap = [f'T{m}' for m in range(4) if pari(f'elladd(E,BB[4],TT[{m+1}])==[4*M^2,4*M^2*ch]')]
    cg = (bool(pari('conjP(G)==mulI(G)')), bool(pari('conjP(G)==ellneg(E,mulI(G))')))
    dv = []
    for m in range(4):
        pari(f'P=elladd(E,G,TT[{m+1}])')
        dv.append(int(pari('if(#P==1,1,#nfroots(nf,x^2-gauss2nf(P[1]))>0)')))
    # G' with 2G' = Ptri on E_n(Q): saturation of the rational half point
    pari('En=ellinit([0,0,0,-n^2,0]); H=ellmul(En,Pt,1); hv=elldivpol(En,2)')
    return dict(tau=f'{r}+{s}i', ab=int(pari('ab')), images=out, PtriS_eq_2x=rel, kappa_eq_1piG_plus=kap,
                conjG_eq=dict(iG=cg[0], minus_iG=cg[1]), xGplusT_square=dv)
if __name__ == '__main__':
    res = [run(r,s) for (r,s) in [(2,1),(4,1),(5,4),(8,3),(12,5),(22,19),(31,10),(3,2),(7,2),(6,1),(9,4)]]
    for d in res: print(json.dumps(d))
    json.dump(res, open('r_fibre.json','w'), indent=1)
