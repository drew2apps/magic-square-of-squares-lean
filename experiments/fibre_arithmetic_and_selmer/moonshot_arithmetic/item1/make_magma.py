# Written by an AI model (ms), not read by a person.
# Writes magma_gamma.m: the orbifold groups Gamma(cells9), Gamma(A3) (control) and the questions asked of Magma.
from cover_h1 import gamma_rels
from arr_pi1 import CELLS
def mword(w):
    return "*".join(("x%d" % g) if g > 0 else ("x%d^-1" % -g) for g in w) if w else "Id(F)"
out = []
out.append("// Written by an AI model (ms), not read by a person. Orbifold groups pi_1^orb(P^2, 1/2 A).")
for name, L in [("A3", [(1,0,0),(0,1,0),(0,0,1),(1,-1,0),(0,1,-1),(1,0,-1)]), ("C9", CELLS)]:
    n, R, mult = gamma_rels(L)
    gens = ",".join("x%d" % (k+1) for k in range(n))
    out.append("F<%s> := FreeGroup(%d);" % (gens, n))
    out.append("%s := quo<F | %s>;" % (name, ", ".join(mword(r) for r in R)))
    out.append('print "%s: AbelianQuotientInvariants", AbelianQuotientInvariants(%s);' % (name, name))
    # kernel of the map to the elementary abelian 2-group
    out.append("A := AbelianGroup([%s]);" % ",".join(["2"]*(n-1)))
    imgs = ["A.%d" % (k+1) for k in range(n-1)] + ["&+[A.i : i in [1..%d]]" % (n-1)]
    out.append("f := hom<%s -> A | [%s]>;" % (name, ", ".join(imgs)))
    out.append("K := Kernel(f); print \"%s: index of K =\", Index(%s, K);" % (name, name))
    out.append('print "%s: H_1(K) = H_1 of the smooth locus of the Kummer cover:", AbelianQuotientInvariants(K);' % name)
    out.append('t := Cputime(); for c in [1..8] do P := pQuotient(%s, 2, c); print "%s: 2-quotient class", c, "order 2 ^", Ilog(2, #P); if Cputime(t) gt 30 then break; end if; end for;' % (name, name))
out.append("quit;")
open("magma_gamma.m", "w").write("\n".join(out) + "\n")
print(len(open("magma_gamma.m").read()), "bytes")
