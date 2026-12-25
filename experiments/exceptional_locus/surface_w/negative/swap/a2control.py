# Written with Claude (an AI model), 22-23 December 2026 (UTC), research on the surface W (tier D); from the research folder. INT094 added this line and made the machine paths relative; nothing else changed.
# wildC control: (i) the degenerate pair (1, 1) must survive every good prime; (ii) repository fact (fibre_laws):
# on tau = 180+143i the class e = 1 (g_A = core|ab|) with f = 1 is removed by p = 97, while e = 1 "whatever f" is
# removed by no good prime < 3000.
import sys; sys.dont_write_bytecode = True; sys.path.insert(0, '.')
from a2lawBlib import *
r, s = 180, 143
s1, s2 = r*r - s*s, 2*r*s; ab = abs((s1 + s2)*(s1 - s2))
core = 1
for q, e in zip(pari.factor(ab)[0], pari.factor(ab)[1]):
    if int(e) % 2: core *= int(q)
A, B = kernels(r, s); print("A basis", A, "B basis", B, "core|ab|", core)
bad11 = []; kill_c1 = []; kill_call = []
for p in range(5, 3000, 4):
    if not pari.isprime(p) or not is_good(r, s, p): continue
    img = good_pair_image(r, s, p, sqrt_tab(p))
    if (0, 0) not in img: bad11.append(p)
    if (chi(core, p), 0) not in img: kill_c1.append(p)
    if (chi(core, p), 0) not in img and (chi(core, p), 1) not in img: kill_call.append(p)
print("primes killing (1,1):", bad11, "| killing (core|ab|, f=1):", kill_c1[:10], "| killing core|ab| whatever f:", kill_call[:10])
