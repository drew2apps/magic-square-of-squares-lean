# Written by an AI model (ms), not read by a person.
# E_04 and E_L4 have Phi_2(j_04(r), j_L4(r)) = 0 identically: find the twist d(r) with E_L4 = (E_04 / C2)^(d) over Q(r).
import sys
sys.argv = ['jexc.py', '1']
exec(open('jexc.py').read().split("atoms = genus1_atoms(r, pari(1))")[0])
A = genus1_atoms(r, pari(1))
E04 = pari.ellinit(pari.ellfromeqn(pari('y')**2 - A['E_04']))
EL4 = pari.ellinit(pari.ellfromeqn(pari('y')**2 - A['E_L4']))
print("E_04 a-invariants:", [pari.factor(E04[k]) if E04[k] != 0 else 0 for k in range(5)])
d2 = pari.factor(pari.numerator(pari.elldivpol(E04, 2)))
print("2-division polynomial of E_04 factors over Q(r):", d2)
res = []
for fac in d2[0]:
    if pari.poldegree(fac, 'x') != 1: continue
    x0 = -pari.polcoef(fac, 0, 'x') / pari.polcoef(fac, 1, 'x')
    y0 = -(E04[0] * x0 + E04[2]) / 2
    Ep = pari.ellinit(pari.ellisogeny(E04, [x0, y0], 1))
    jeq = pari.simplify(Ep[12] - EL4[12]) == 0
    d = pari.simplify((EL4[10] / Ep[10]) / (EL4[9] / Ep[9])) if jeq else None
    print("2-torsion x0 =", x0, " j(E_04/C) == j(E_L4):", jeq, " twist d(r) =", pari.factor(d) if d is not None else '-')

# Q(r)-identities, checked at a specialisation by PARI's own twist and isogeny-class routines:
q = pari('12201/7360'); A1 = genus1_atoms(pari(12201), pari(7360))
e08 = pari.ellinit(pari.ellfromeqn(pari('y')**2 - A1['E_08'])); eLU = pari.ellinit(pari.ellfromeqn(pari('y')**2 - A1['E_LU']))
e04 = pari.ellinit(pari.ellfromeqn(pari('y')**2 - A1['E_04'])); eL4 = pari.ellinit(pari.ellfromeqn(pari('y')**2 - A1['E_L4']))
def isog(E1, E2):
    cls = pari.ellisomat(pari.ellminimalmodel(E1), 0, 1)[0]
    return any(pari.ellisisom(pari.ellinit(c), pari.ellminimalmodel(E2)) != 0 for c in cls)
print("at 12201/7360: E_LU ~ twist(E_08, -4):", isog(pari.ellinit(pari.elltwist(e08, -4)), eLU), "; E_LU ~ E_08:", isog(e08, eLU))
print("at 12201/7360: E_L4 ~ twist(E_04, -8):", isog(pari.ellinit(pari.elltwist(e04, -8)), eL4), "; E_L4 ~ E_04:", isog(e04, eL4))
# CM by Q(sqrt(-2)) (D = -8, j = 8000) is the only way E_04(r), E_L4(r) can be Q-isogenous:
js04 = jinv(A['E_04']); print("rational r with j_04(r) = 8000:", pari.nfroots(None, pari.numerator(js04 - 8000)))
print("rational r with j_L4(r) = 8000:", pari.nfroots(None, pari.numerator(jinv(A['E_L4']) - 8000)))
