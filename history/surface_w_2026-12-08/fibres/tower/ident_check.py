# Written with Claude (an AI model). Identification of the fibre F_tau with the corner-law curve of COMPLETE.md:
# with u = t1+t2, v = t1-t2, m = s2, n = s1:  C3 = F0 = m^2 v^2 + n^2 u^2,  C4 = F8 = m^2 u^2 + n^2 v^2,
# 4 C1 = GU = (m+n)^2 (u+v)^2 + (m-n)^2 (u-v)^2,  4 C2 = GL = (m+n)^2 (u-v)^2 + (m-n)^2 (u+v)^2,  2 Wt = u^2 + v^2.
# (F0, GL as written in docs/LAST_PAIR.md around line 347; F8, GU by the symmetry stated there.) Random integer test.
import random
bad = 0
for _ in range(10000):
    s1, s2, t1, t2 = (random.randint(-50, 50) for _ in range(4))
    u, v, m, n = t1 + t2, t1 - t2, s2, s1
    C1 = (s1+s2)**2*t1**2 + (s1-s2)**2*t2**2; C2 = (s1-s2)**2*t1**2 + (s1+s2)**2*t2**2
    C3 = s1**2*(t1+t2)**2 + s2**2*(t1-t2)**2; C4 = s1**2*(t1-t2)**2 + s2**2*(t1+t2)**2
    bad += (C3 != m*m*v*v + n*n*u*u) + (C4 != m*m*u*u + n*n*v*v)
    bad += (4*C1 != (m+n)**2*(u+v)**2 + (m-n)**2*(u-v)**2) + (4*C2 != (m+n)**2*(u-v)**2 + (m-n)**2*(u+v)**2)
    bad += (2*(t1*t1 + t2*t2) != u*u + v*v)
print('identity failures in 10000 random tests:', bad)
