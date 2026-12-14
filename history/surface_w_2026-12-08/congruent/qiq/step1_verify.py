# Written with Claude (an AI model). Tier D. Step 1: verify the sigma-model formulas on 200 random (tau, sigma).
import random, sys
sys.path.insert(0, '.')
from qiq_lib import *
random.seed(1)
bad = 0
for it in range(200):
    while True:
        r, s = random.randint(2, 300), random.randint(1, 299)
        if r > s and (r - s) % 2 and gcd(r, s) == 1: break
    p, q = random.randint(-500, 500), random.randint(-500, 500)
    if p == 0 and q == 0: continue
    tau = complex(r, s)
    T = fibre_data(r, s)
    s1, s2, a, b = T['s1'], T['s2'], T['a'], T['b']
    sig = (p, q); sb = (p, -q)
    sig2 = gauss_mul(sig, sig); t1, t2 = sig2
    tau2 = (s1, s2); taub2 = (s1, -s2)
    # definitions
    Z1 = (s1*t1 + s2*t1, s1*t2 - s2*t2)        # s1 sigma^2 + s2 conj(sigma)^2
    Z2 = (s1*t1 - s2*t1, s1*t2 + s2*t2)
    Z3 = (t1*s1 + t2*s1, t1*s2 - t2*s2)        # t1 tau^2 + t2 conj(tau)^2
    Z4 = (t1*s1 - t2*s1, t1*s2 + t2*s2)
    # model: U = sigma, V = conj sigma
    y = pari('Mod(y,y^2+1)')
    U = p + q*y; V = p - q*y
    Zm = {}
    for j, (cu, cv) in forms_tau((r, s)).items():
        Zm[j] = cu*U**2 + cv*V**2
    for j, Zd in zip((1, 2, 3, 4), (Z1, Z2, Z3, Z4)):
        if Zm[j] != Zd[0] + Zd[1]*y: bad += 1; print('mismatch', r, s, p, q, j, Zm[j], Zd)
    # Z3 Z4 closed form: [ab(U^4+V^4) + i(a^2-b^2) U^2 V^2]/2
    if Zm[3]*Zm[4] != (a*b*(U**4 + V**4) + y*(a*a - b*b)*U**2*V**2)/2: bad += 1; print('Z3Z4 mismatch')
print('sigma-model checks on 200 random (tau, sigma): mismatches =', bad)
# gcd-form check of kappa on random genuine square-norm cases is not possible (no W-points); check the gcd lemma itself
bad2 = 0
for it in range(2000):
    m_, n_ = random.randint(-60, 60), random.randint(-60, 60)
    g = random.randint(1, 50)
    if m_ == 0 and n_ == 0: continue
    z = gauss_mul((m_, n_), (m_, n_)); z = (z[0]*g, z[1]*g)
    if random.random() < 0.5: z = (-z[1], z[0])  # times i
    if z == (0, 0): continue
    gg = gcd(z[0], z[1])
    lem = core(core(gg) * (2 if (z[0] // gg) % 2 == 0 else 1))
    if lem != kappa_of(z): bad2 += 1
print('gcd lemma kappa(z) = core(g) 2^[x/g even] on 2000 random square-norm z: mismatches =', bad2)
