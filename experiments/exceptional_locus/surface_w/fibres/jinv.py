# Written with Claude (an AI model). j-invariants and torsion of the fibre quotients, as functions of lambda.
# Release 0.9.2 (R092): the j-invariants and torsion of the fibre quotients as functions of lambda. Supports the
# LEDGER row "The surface W and its fibres" (section "The surface W", tier D); README:
# experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import cypari2; pari=cypari2.Pari(); pari.allocatemem(10**9)
for L in ['1/7','7/23','-17/31','1/41','23/47']:
    row=[]
    for name,q in [('E1w',f"(x^2+1)*(x^2+({L})^2)"),('E12',f"(x^2+({L})^2)*(({L})^2*x^2+1)"),('Ea',f"(x+({L})^2)*(({L})^2*x+1)*(x+1)")]:
        E=pari.ellinit(pari.ellfromeqn(pari(f"y^2-({q})")))
        row.append((name,str(E[12]),str(pari.elltors(E)[1])))
    print(L,row)
# symbolic j of E12 and E1w in lambda
for name,q in [('E1w',"(x^2+1)*(x^2+l^2)"),('E12',"(x^2+l^2)*(l^2*x^2+1)")]:
    c=pari.ellfromeqn(pari(f"y^2-({q})"))
    E=pari.ellinit(c)
    print(name,"j =",pari.factor(E[12]))
