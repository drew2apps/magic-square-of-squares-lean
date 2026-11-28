"""Written by an AI model, not read by a person.
The 2-power isogeny class of E1: y^2 = x(x+161^2)(x-719^2): torsion, PARI ellrank, Tamagawa product and the
analytic order of Sha (floating point: a guide, not a proof).  Run: python3 -I experiments/research-pairing/theta4_440_279/bsd_class.py"""
import cypari2
P=cypari2.Pari(); P.allocatemem(2*10**9)
P("E=ellminimalmodel(ellinit([0,161^2-719^2,0,-161^2*719^2,0]))")
print("conductor",P("ellglobalred(E)[1]"),P("factor(ellglobalred(E)[1])"))
P("L=ellisomat(E,2,1)[1]")
n=int(P("#L")); print("curves:",n)
for i in range(1,n+1):
    P(f"F=ellminimalmodel(ellinit(L[{i}]))")
    print(i,"a =",P("F[1..5]"),"tors",P("elltors(F)[2]"),"ellrank",P("ellrank(F,1)[1..3]"),
          "Tam",P("ellglobalred(F)[3]"),"analytic Sha ~",P("lfun(F,1)*elltors(F)[1]^2/(F.omega[1]*if(F.disc>0,2,1)*ellglobalred(F)[3])"))

print("# matches" if n==4 else "# DIFFERS")
