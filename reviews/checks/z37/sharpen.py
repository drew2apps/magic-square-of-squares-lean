# Written by an AI model (z37), not read by a person.
"""Check of a sharpening of Step B (ii) (it is block-balance.md (18)-(19) of the uwe-schwarz repository, in FC notation):
for w1, w2 of norm M^2 (M odd, q not | M) and f = w1 +- u w2, conj(f) = M^2 f / (w1 u w2), so v_sigma(f) = v_sigmabar(f)
and q^v | f in Z[i]; f is divisible by 1+i; hence sigmabar^(2h) | f implies 2 q^(4h) <= N(f) < 4 M^2, q^(2h) < sqrt(2) M.
Checked on all pairs, both u, both signs, all eligible M <= B."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fc_mine import Wlist, all_prime_1mod4, mul, nrm, cj, sigma_of, val_sigbar, divex
from sympy import factorint
B = int(sys.argv[1]); nf = 0; nq = 0; bad = 0; maxratio = 0.0
for M in range(5, B + 1):
    if not all_prime_1mod4(M): continue
    WL = Wlist(M); ws = [w for w, _ in WL]
    for i in range(len(ws)):
        for j in range(i + 1, len(ws)):
            for u in ((1, 0), (0, 1)):
                uw = mul(u, ws[j])
                for sg in (1, -1):
                    f = (ws[i][0] + sg*uw[0], ws[i][1] + sg*uw[1]); N = nrm(f); nf += 1
                    assert N % 2 == 0 and 0 < N < 4*M*M
                    for q, e in factorint(N).items():
                        if q % 4 != 1 or M % q == 0: continue
                        a, b = sigma_of(q); s1 = (a, b); s2 = (a, -b)
                        v1 = val_sigbar(f, cj(s1)); v2 = val_sigbar(f, cj(s2))
                        nq += 1
                        if v1 != v2 or e != 2*v1 or f[0] % q**v1 or f[1] % q**v1: bad += 1; print("BAD", M, f, q)
                        h = v1 // 2
                        if h >= 1: maxratio = max(maxratio, q**(2*h) / (math.sqrt(2)*M))
print(f"M <= {B}: factors {nf}, (factor, q) {nq}, violations {bad}, max q^(2h)/(sqrt2 M) = {maxratio:.4f}")
print("# matches" if bad == 0 and maxratio < 1 else "# DIFFERS")
