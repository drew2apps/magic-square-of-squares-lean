# X9 control: own 2-isogeny bound vs PARI ellrank on random curves y^2 = x(x^2+ax+b). Written by an AI model (X9).
import random, json, cypari2
from isog import isogeny_bound
pari = cypari2.Pari()
random.seed(7); bad = 0; n = 0; eq = 0; zero = 0
for _ in range(80):
    a = random.randint(-60, 60); b = random.randint(-300, 300)
    if b == 0 or a*a - 4*b == 0: continue
    E = pari.ellinit([0, a, 0, b, 0]); rk = pari.ellrank(E, 2)
    r = isogeny_bound(a, b)
    n += 1
    lo, sel = int(rk[0]), int(rk[1]) + int(rk[2])
    if r['bound'] < lo: bad += 1; print('BELOW LOWER BOUND', a, b, r['bound'], rk)
    if r['bound'] % 2 != lo % 2 and False: pass
    eq += (r['bound'] == sel); zero += (r['bound'] == 0)
print('curves %d, own 2-isogeny bound below PARI lower bound: %d, equal to PARI R+s: %d, bound 0: %d' % (n, bad, eq, zero))
