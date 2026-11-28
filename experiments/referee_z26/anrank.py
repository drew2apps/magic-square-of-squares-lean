# Written by an AI model (reviewer z26), not read by a person; copied into the repository by the integrator I13 (run 13).
# z26: analytic rank of E_a(223,167) (PARI, numerical: a check only; with GZK it would give rank 1 if L'(E,1) != 0
# were certified, which this is not)
import cypari2, time; P=cypari2.Pari(); P.allocatemem(4*10**9, silent=True)
m,n=223,167; S=m*m+n*n; c=2*S*m*m*n*n; e=[c,2*S*m**4,2*S*n**4]
E=P.ellinit([0,sum(e),0,e[0]*e[1]+e[0]*e[2]+e[1]*e[2],e[0]*e[1]*e[2]]); Em=P.ellminimalmodel(E)
print('conductor', P.ellglobalred(Em)[0], 'root number', P.ellrootno(Em), flush=True)
t=time.time(); r=P.ellanalyticrank(Em); print('ellanalyticrank', r, 'time', round(time.time()-t,1), flush=True)
