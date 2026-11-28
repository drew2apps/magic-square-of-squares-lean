"""Written by an AI model (z27), not read by a person.
Review z27: ellrank's 2-descent uses bnfinit of the factors of the 2-division polynomial, which PARI computes
under GRH unless certified. For the rule-E curve (conductor 34) certify those class groups with bnfcertify, then
rerun ellrank and ell2cover-free sanity: E(Q)_tors and the rank bounds.
"""
import cypari2
pari = cypari2.Pari()
E = pari.ellinit([1, 0, 0, -43, 105])
b2, b4, b6 = E[5], E[6], E[7]
x = pari('x')
f = 4 * x ** 3 + b2 * x ** 2 + 2 * b4 * x + b6
fac = pari.factor(f)
print("2-division polynomial:", f, "factors:", [str(fac[0][i]) for i in range(len(fac[0]))])
ok = True
for i in range(len(fac[0])):
    g = fac[0][i]
    if pari.poldegree(g) > 1:
        nf = pari.bnfinit(g, 1)
        cert = pari.bnfcertify(nf)
        print("  field", g, "class group", nf.bnf_get_cyc(), "bnfcertify =", cert)
        ok &= int(cert) == 1
rk = pari.ellrank(E)
print("ellrank:", rk[0], rk[1], "; torsion:", pari.elltors(E)[1])
ok &= int(rk[1]) == 0
print("# matches" if ok else "# DIFFERS")
