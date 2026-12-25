Written with Claude (an AI model)
# REV_PG: check of the assembly in proof_g 4.6: flag(pi) + sum_{p|k}[p = 9 mod 16] = sum_{p|k}[(2/p)_4 = -1] (mod 2),
# for every admissible pi (all choices of conjugates / signs), k a product of 1-3 distinct primes = 1 mod 8.
# python3 -I -c "$(tail -n +2 gauss_pg.py)"
import itertools
def isp(n): return n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
def gp(p):
    x = 1
    while True:
        y2 = p - x * x; y = int(round(y2 ** 0.5))
        if y * y == y2 and y % 2 == 0: return (x, y)
        x += 2
def m(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def flag(pi):
    a, b = pi
    assert a % 2 == 1 and b % 4 == 0, pi
    return ((a % 8 in (3, 5)) + (b % 8 == 4)) % 2
P1 = [p for p in range(17, 3000) if isp(p) and p % 8 == 1]
nk = nf = nbad = 0
for size in (1, 2, 3):
    for ps in itertools.combinations(P1[:40] if size < 3 else P1[:14], size):
        rhs = sum(1 for p in ps if pow(2, (p - 1) // 4, p) != 1) % 2
        lhs0 = sum(1 for p in ps if p % 16 == 9) % 2
        flags = set()
        for conj in itertools.product((1, -1), repeat=size):
            pi = (1, 0)
            for p, c in zip(ps, conj):
                g = gp(p); pi = m(pi, (g[0], c * g[1]))
            for sgn in (1, -1):
                q = (sgn * pi[0], sgn * pi[1])
                flags.add(flag(q))
                nf += 1
                if (flag(q) + lhs0) % 2 != rhs:
                    nbad += 1
        nk += 1
print('k tested:', nk, 'pi choices:', nf, 'failures of flag + #9mod16 = #(2/p)_4=-1:', nbad)
