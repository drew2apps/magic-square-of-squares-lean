# Written with Claude (an AI model). rev_wildC: for wildC's 8 fibres tau = q t + i (q = 130841), full factorization of
# a, b, N, W+, W-; list the condition primes p = 1 mod 4 with (q/p) = -1 (if any) and whether trial division to 1e6
# (wildC's a2lawBlib.kernels) would have seen them.
import cypari2, math
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
q = 130841
def leg(a, p): return pow(a % p, (p-1)//2, p) == 1
for t in (24, 34, 72, 76, 88, 170, 210, 268):
    r = q*t; s1, s2 = r*r - 1, 2*r; a, b = s1 + s2, s1 - s2; N = r*r + 1
    Wp = s1**4 + 2*s1**3*s2 + 2*s1**2*s2**2 - 2*s1*s2**3 + s2**4; Wm = s1**4 - 2*s1**3*s2 + 2*s1**2*s2**2 + 2*s1*s2**3 + s2**4
    bad = []
    for nm, n in (("a", a), ("b", b), ("N", N), ("W+", Wp), ("W-", Wm)):
        for p in pari.factor(abs(n))[0]:
            p = int(p); assert pari.isprime(p)
            if p % 4 == 1 and not leg(q, p): bad.append((nm, p, len(str(p))))
    print("t =", t, "condition primes with (q/p) = -1:", bad if bad else "none (q in the certified B-kernel)", flush=True)
