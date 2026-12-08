# Written with Claude (an AI model). Cross-check of r_boxK.gp: the generic x_D(alpha G + T)(t) specialised at
# t = r/s equals x_D computed on the fibre tau = r + s i with exact Q(i) arithmetic (independent per-fibre code).
import cypari2
pari = cypari2.Pari(); pari.allocatemem(4*10**9)
pari('read("r_boxK.gp")')
pari('read("r_fibre.gp")')
pari('G = fwdK(J, 1); iG = mulIK(G); TT = [[0],[0,0],[2*J*NN,0],[-2*J*NN,0]]')
pari(r'''xinv(F, P) = { my(s2=F[2], ab=F[3], A=F[7], q=F[8], a1=F[9], a2=F[10], a3=F[11], d=4*A, c=6*A, X, Yw, Nu);
   if(#P==1, return(1)); X=P[1]+2*ab*s2^2; Yw=P[2]-(a1*X+a3)/2; Nu=2*q*(X+c)-d^2/(2*q);
   if(Yw==0 && Nu==0, return(1+(X*d/(2*q^2)+4*A)/(X^2/(4*q^2)-A))); 1+Nu/Yw }''')
bad = 0; tot = 0
for (r, s) in [(2,1),(4,1),(5,4),(8,3)]:
    pari(f'F=fib({r},{s}); n=F[5]; E=ellinit([0,0,0,4*n^2,0]); Gf=dmap(F,I,1); Tf=[[0],[0,0],[2*I*n,0],[-2*I*n,0]]')
    for (a, b) in [(2,1),(-3,2),(0,3),(5,-4),(1,1),(2,0)]:
        for j in range(4):
            gen = pari(f'my(P=addK(addK(ellmul_(G,{a}),ellmul_(iG,{b})),TT[{j+1}])); xDK(P)') if False else None
            pari(f'Pg = TT[{j+1}]; for(k=1,abs({a}), Pg = addK(Pg, if({a}>0,G,negK(G)))); for(k=1,abs({b}), Pg = addK(Pg, if({b}>0,iG,negK(iG))))')
            xg = pari(f'my(z=xDK(Pg)); subst(lift(z), ww, I)')
            xg = pari(f'subst({xg}, tt, {r}/{s})')
            xf = pari(f'xinv(F, elladd(E, elladd(E, ellmul(E,Gf,{a}), ellmul(E, mulI(Gf), {b})), Tf[{j+1}]))')
            tot += 1
            if pari(f'{xg} != {xf}'): bad += 1; print('MISMATCH', r, s, a, b, j, xg, xf)
print('cross-checked', tot, 'values; mismatches', bad)
