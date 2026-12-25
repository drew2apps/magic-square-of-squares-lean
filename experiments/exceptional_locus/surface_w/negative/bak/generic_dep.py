# Written with Claude (an AI model). BAK_W: are Bak's marks generically dependent on W (or on a fibre F_tau)?
# A relation sum c_j P_j = torsion holding over the function field Q(W) (or Q(F_tau)) would hold at every real point.
# At random rational (tau, sigma) (real points) we compute the elliptic logarithms z_j of the marks on E_{D1}(R)
# (x = E + j D2) and on E_{D2}(R) (x = E + i D1), all on the identity component, and lindep (z_-1, z_0, z_1, omega/2)
# at 150 digits. A generic relation would appear with the same small coefficients at every sample.
import sys, random, cypari2
pari = cypari2.Pari()
pari('default(realprecision, 150)')
pari('''mk(r,s,p,q) = my(s1=r^2-s^2, s2=2*r*s, t1=p^2-q^2, t2=2*p*q, E0=((r^2+s^2)*(p^2+q^2))^2,
   D1=2*s1*s2*(t1^2-t2^2), D2=2*t1*t2*(s1^2-s2^2), out=vector(2));
   for(k=1,2, my(D=if(k==1,D1,D2), S=if(k==1,D2,D1), e=ellinit([0,0,0,-D^2,0]), om=real(e.omega[1]), z=vector(3));
     for(j=1,3, my(x=E0+(j-2)*S, y=sqrt(x*(x^2-D^2))); z[j]=real(ellpointtoz(e,[x,y])));
     my(rel=lindep(concat(z,[om/2]))); out[k]=vecmax(abs(rel)));
   out''')
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def rnd(): return f'{random.randint(5*10**5, 35*10**5)}/10^6'
res_W = [list(map(int, pari(f'mk({rnd()},{rnd()},{rnd()},{rnd()})'))) for _ in range(10)]
res_F = [list(map(int, pari(f'mk(2,1,{rnd()},{rnd()})'))) for _ in range(10)]
print('generic W, [max|c| on E_D1, on E_D2] per sample:', res_W)
print('fibre tau=2+i, same:', res_F)
mn = min(min(v) for v in res_W + res_F)
print('smallest max|c|:', mn, '(150 digits; a generic relation would give a small fixed vector at every sample)')
# control: a planted relation is found: replace z_1 by 3 z_-1 - 2 z_0 (mod omega)
ctl = pari('my(e=ellinit([0,0,0,-34^2,0]),g=ellrank(e)[4],P=g[1],Q=g[2],om=real(e.omega[1])); if(P[1]<0,P=elladd(e,P,[0,0])); if(Q[1]<0,Q=elladd(e,Q,[0,0])); if(P[1]<34,P=elladd(e,P,[34,0])); if(Q[1]<34,Q=elladd(e,Q,[34,0])); my(R=elladd(e,ellmul(e,P,3),ellmul(e,Q,-2))); if(R[1]<34, R=elladd(e,R,[34,0])); [lindep([real(ellpointtoz(e,P)),real(ellpointtoz(e,Q)),real(ellpointtoz(e,R)),om/2]), lindep([real(ellpointtoz(e,P)),real(ellpointtoz(e,Q)),om/2])]')
print('control on E_34 (rank 2): planted R = 3P - 2Q (+ torsion) gives', ctl[0], '; independent P, Q give max|c| =', max(abs(int(c)) for c in ctl[1]))
