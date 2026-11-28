"""Written by an AI model (z23), not read by a person.
Self-test of z23_local.class_at: for z = r * s^2 (r a random non-zero integer, s a random Gaussian integer) the
computed class must be the class of r in Q_p^x/+-Q_p^x2, at p = 2, 3, 5, 7, 13, 17, 29."""
import sys, random
sys.argv = ['x', '0', '1']
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import z23_local as T
rng = random.Random(5); bad = 0; tot = 0
for p in (2, 3, 5, 7, 13, 17, 29):
    IOTA = T.iota(p, 40) if p % 4 == 1 else None
    for _ in range(3000):
        r = rng.choice([1, -1]) * rng.randrange(1, 10**6)
        a, b = rng.randrange(-10**5, 10**5), rng.randrange(-10**5, 10**5)
        if a == 0 and b == 0: continue
        s2 = (a*a - b*b, 2*a*b)
        z = (r*s2[0], r*s2[1])
        want = T.class_mul(r, 1, p)
        got = T.class_at(z, p, IOTA, 40)
        tot += 1; bad += T.class_mul(got, 1, p) != want
print('class_at self-test:', tot, 'cases,', bad, 'wrong')
print('# matches' if bad == 0 else '# DIFFERS')
