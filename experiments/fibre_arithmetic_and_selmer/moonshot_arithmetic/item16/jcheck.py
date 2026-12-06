# Written by an AI model (ms), not read by a person. Sanity check of jexc.py's j-invariants against PARI ellj(ellfromeqn),
# and the twist relating E_08 and E_LU (identical j(r)).
import sys
sys.argv = ['jexc.py', '1']
src = open('jexc.py').read().split("atoms = genus1_atoms(r, pari(1))")[0]
exec(src)
A = genus1_atoms(r, pari(1))
for k, h in A.items():
    jr = jinv(h)
    sp = genus1_atoms(pari(12201), pari(7360))[k]
    E = ell_of(sp)
    ok = pari.subst(jr, r, pari('12201/7360')) == E[12]
    print("%-10s deg num j %3d  den %3d  matches ellj at 12201/7360: %s" % (k, int(pari.poldegree(pari.numerator(jr), 'r')), int(pari.poldegree(pari.denominator(jr), 'r')), ok))
# twist parameter between E_08 and E_LU: d = (c6'/c6) / (c4'/c4) up to squares, as a function of r
def c46(h):
    E = pari.ellinit(pari.ellfromeqn(pari('y')**2 - h)); return E[9], E[10]
c4a, c6a = c46(A['E_08']); c4b, c6b = c46(A['E_LU'])
d = pari.factor(pari.simplify((c6b / c6a) / (c4b / c4a)))
print("twist E_LU = E_08^(d), d(r) =", d)
