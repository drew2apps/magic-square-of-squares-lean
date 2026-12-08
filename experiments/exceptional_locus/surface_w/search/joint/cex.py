# Written with Claude (an AI model). Tier D. Full prime data of a joint-test survivor (tau, sigma), recomputed
# independently with PARI (every prime certified by isprime). Usage: cex.py r s p q
# Release 0.9.2 (R092): the full prime data of a joint-test survivor (tau, sigma), recomputed: the pair (10+7i,
# 468+379i) that refutes Conjecture J. Supports the LEDGER row "Negative results (Conjecture J)" (section "The surface
# W", tier D); README: experiments/exceptional_locus/surface_w/README.md. Run from this folder.
import sys
sys.path.insert(0, '.')
from fibdata import compute, fac
from jtest import jtest, prod
from math import gcd
import cypari2; pari = cypari2.Pari()
r, s, p, q = map(int, sys.argv[1:5])
T = compute(r, s, prove=True); S = compute(p, q, prove=True)
for nm, F in (('tau=%d+%di' % (r, s), T), ('sigma=%d+%di' % (p, q), S)):
    print(nm, 's1', F.s1, 's2', F.s2, '|ab|', F.ab, fac(F.ab), '|s1s2|', fac(F.s12), 'N', F.N, fac(F.N), 'W', fac(F.W))
    print('   cA', F.cA, ' cB', F.cB, ' uB', F.uB, " in T'", F.Tp, ' K_A', [sorted(x) for x in F.KA], ' K_B', [sorted(x) for x in F.KB])
c1, c2, g, h, g2, h2 = jtest(T, S)
print('G1 = gcd(|ab_tau|, |s1s2_sigma|) =', gcd(T.ab, S.s12), fac(gcd(T.ab, S.s12)), '  G2 = gcd(|s1s2_tau|, |ab_sigma|) =', gcd(T.s12, S.ab), fac(gcd(T.s12, S.ab)))
print('c1', c1, 'c2', c2, ' g', prod(g), ' h', prod(h), " g'", prod(g2), " h'", prod(h2))
L = lambda x, p: int(pari.kronecker(x, p))
print('  (h/p), p in cA(tau):     ', [(p, L(prod(h), p)) for p in T.cA])
print('  (g/p), p in cB(sigma):   ', [(p, L(prod(g), p)) for p in S.cB])
print("  (g'/p), p in cB(tau):    ", [(p, L(prod(g2), p)) for p in T.cB])
print("  (h'/p), p in cA(sigma):  ", [(p, L(prod(h2), p)) for p in S.cA])
print("  tau in T'? (core|ab|/p), p in cA(tau):", [(p, L(prod(T.coreab), p)) for p in T.cA])
print("  sigma in T'? (core|ab|/p), p in cA(sigma):", [(p, L(prod(S.coreab), p)) for p in S.cA])
