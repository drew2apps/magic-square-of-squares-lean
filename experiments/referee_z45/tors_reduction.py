#!/usr/bin/env python3
"""Written by an AI model (z45), not read by a person.
A Najman-free route to "E(Q) has no point of order 3" for E(a, b): y^2 = x(x + a^2)(x - b^2) when 5 or 13 does not
divide k: for p in {5, 13}, p never divides ab (primes of ab are +-1 mod 8), so if p does not divide k the reduction is
good, and #E(F_p) is computed here for every (r, s) mod p with p not dividing k.  Expected: #E(F_p) in {8, 16} (never
divisible by 3); prime-to-p torsion injects into E(F_p) (Silverman AEC VII.3.1, quoted), so no 3-torsion.  Same for
E(b, a)."""
for p in (5, 13):
    counts = set()
    for r in range(p):
        for s in range(p):
            k = (r*r + s*s) % p
            a = (r*r + 2*r*s - s*s) % p; b = (r*r - 2*r*s - s*s) % p
            if k == 0 or a == 0 or b == 0 or (r, s) == (0, 0):
                continue
            for (A, B) in ((a, b), (b, a)):
                n = 1
                for x in range(p):
                    f = x * (x + A*A) * (x - B*B) % p
                    n += 1 if f == 0 else (2 if pow(f, (p - 1)//2, p) == 1 else 0)
                counts.add(n)
    print("p =", p, "possible #E(F_p) over all (r, s) mod p with p not dividing abk:", sorted(counts))
